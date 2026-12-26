"""Stage C — claim-level verification (pluggable verifier interface).

The default verifier is a **deterministic lexical/structural baseline**
(``deterministic-lexical-v1``), not a semantic proof: it checks technique-ID
grounding, name consistency, detector-number transcription, mitigation
quoting, and evidence-scope boundaries. It must be treated as a heuristic
until semantic verification against evidence is independently validated.

Rules honored by every verifier implementation:

- Never infer ``SUPPORTED`` merely because no contradiction was found.
- Never infer ``CONTRADICTED`` merely because supporting evidence is absent.
- Conflicting, ambiguous, irrelevant, or incomplete evidence is represented
  explicitly via per-evidence findings (mixed support is never fused into a
  misleading single verdict without a record).
- Detector anomaly scores are never treated as calibrated probabilities and
  never dictate a factual verdict; at most, stated detector numbers are
  checked for transcription consistency against the supplied context.
- ``support_score`` stays ``None`` until a validated scorer exists.

:func:`verify_explanation` orchestrates Stages A–E for one explanation and
is the single entry point used by the ``/verify-claims`` endpoint.
"""
import re
import time
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Tuple

from app.schemas.llm import EvidenceTechnique, LLMExplanationOutput
from app.schemas.verification import (
    AbstentionState,
    Claim,
    ClaimCategory,
    ClaimNature,
    ClaimVerification,
    ClaimVerdict,
    DetectorContext,
    EvidenceFinding,
    EvidenceItem,
    EvidenceKind,
    EvidenceStance,
    RewriteChange,
    ScoreAvailability,
    VerificationReport,
)
from app.services.abstention import decide_abstention
from app.services.claim_evidence import associate_evidence
from app.services.claim_extraction import extract_claims
from app.services.explanation_rewrite import rewrite_explanation
from app.services.risk_band import assign_risk_band, risk_band_status
from app.services.support_score import support_score_status
from app.services.verification_policy import PolicyBlockedError, get_policy
from app.services.verification_runs import (
    build_run_record,
    code_revision,
    explanation_digest,
)

BASELINE_LIMITATION = (
    "Deterministic lexical baseline (deterministic-lexical-v1): checks ID "
    "grounding, name consistency, number transcription, and evidence scope. "
    "Not a semantic proof; semantic claims require independently validated "
    "verification."
)
_FLOAT_RE = re.compile(r"\b\d+(?:\.\d+)?\b")
_MITIGATION_TEMPLATE_RE = re.compile(
    r"mitigation\s*\(per\s+(T\d{4}(?:\.\d{3})?)\s*\):", re.IGNORECASE
)
_HIGH_IMPACT_RE = re.compile(
    r"\b(isolat\w*|quarantin\w*|disabl\w*|shut\s?down|wip\w*|delet\w*|"
    r"block|disconnect\w*|revok\w*|reboot\w*|suspend\w*|terminat\w*)\b",
    re.IGNORECASE,
)
_NUMERIC_TOLERANCE = 1e-3
_MIN_MITIGATION_QUOTE_CHARS = 30


class ClaimVerifier(ABC):
    """Pluggable per-claim verifier interface."""

    method: str = "base"
    version: str = "v0"

    @abstractmethod
    def verify(
        self, claim: Claim, evidence: List[EvidenceItem]
    ) -> ClaimVerification:
        """Assess one claim against its associated evidence items."""


class DeterministicLexicalVerifier(ClaimVerifier):
    """Lexical/structural baseline verifier (heuristic, not semantic proof)."""

    method = "deterministic-lexical"
    version = "deterministic-lexical-v1"

    def verify(
        self, claim: Claim, evidence: List[EvidenceItem]
    ) -> ClaimVerification:
        available = {item.evidence_kind.value for item in evidence}
        considered = [item.evidence_id for item in evidence]

        if claim.nature == ClaimNature.PREDICTIVE:
            return self._verdict(
                claim,
                considered,
                [],
                ClaimVerdict.UNVERIFIABLE,
                "Predictive claims about future impact cannot be assessed "
                "from retrieval evidence.",
                human_review=True,
            )
        if claim.category == ClaimCategory.CVE:
            return self._verdict(
                claim,
                considered,
                [],
                ClaimVerdict.UNVERIFIABLE,
                "No CVE data exists anywhere in the pipeline, so CVE claims "
                "cannot be reliably assessed.",
                human_review=True,
            )
        if not evidence and claim.category != ClaimCategory.LIMITATION:
            return self._empty_evidence_verdict(claim, considered, available)

        if claim.category == ClaimCategory.LIMITATION:
            return self._verify_limitation(claim, evidence, considered)
        if claim.category == ClaimCategory.TECHNIQUE_ATTRIBUTION:
            return self._verify_attribution(claim, evidence, considered)
        if claim.category == ClaimCategory.ATTACK_CONFIRMATION:
            return self._verify_confirmation(claim, evidence, considered)
        if claim.category == ClaimCategory.DETECTOR_OBSERVATION:
            return self._verify_detector_numbers(claim, evidence, considered)
        if claim.category == ClaimCategory.REMEDIATION:
            return self._verify_remediation(claim, evidence, considered)
        findings = [
            EvidenceFinding(
                evidence_id=item.evidence_id,
                stance=EvidenceStance.IRRELEVANT,
                note="No direct grounding rule links this evidence to the claim.",
            )
            for item in evidence
        ]
        return self._verdict(
            claim,
            considered,
            findings,
            ClaimVerdict.INSUFFICIENT_EVIDENCE,
            "Evidence exists, but none of it directly establishes the claim.",
        )

    def _empty_evidence_verdict(
        self, claim: Claim, considered: List[str], available: set
    ) -> ClaimVerification:
        required = set(claim.required_evidence_kinds or [])
        missing = sorted(required - available)
        if missing:
            return self._verdict(
                claim,
                considered,
                [],
                ClaimVerdict.UNVERIFIABLE,
                "Required evidence kinds are absent from the supplied "
                f"evidence ({', '.join(missing)}); the claim cannot be "
                "assessed.",
            )
        if required:
            return self._verdict(
                claim,
                considered,
                [],
                ClaimVerdict.INSUFFICIENT_EVIDENCE,
                "No associated evidence was found, although evidence of the "
                "required kinds exists elsewhere.",
            )
        if available:
            return self._verdict(
                claim,
                considered,
                [],
                ClaimVerdict.INSUFFICIENT_EVIDENCE,
                "Evidence exists, but none of it directly establishes the claim.",
            )
        return self._verdict(
            claim,
            considered,
            [],
            ClaimVerdict.UNVERIFIABLE,
            "No evidence of any kind was supplied for this claim.",
        )

    def _verify_attribution(
        self, claim: Claim, evidence: List[EvidenceItem], considered: List[str]
    ) -> ClaimVerification:
        wanted = {
            str(t).upper() for t in (claim.entities.get("technique_ids") or [])
        }
        findings: List[EvidenceFinding] = []
        supports: List[str] = []
        contradicts: List[str] = []
        for item in evidence:
            if item.evidence_kind != EvidenceKind.RETRIEVED_TECHNIQUE:
                findings.append(
                    EvidenceFinding(
                        evidence_id=item.evidence_id,
                        stance=EvidenceStance.IRRELEVANT,
                        note="Not a retrieved-technique record.",
                    )
                )
                continue
            item_id = (item.source_id or "").upper()
            if wanted and item_id in wanted:
                expected = (item.provenance.get("technique_name") or "").strip()
                if expected and expected.lower() in claim.normalized_text:
                    supports.append(item.evidence_id)
                    findings.append(
                        EvidenceFinding(
                            evidence_id=item.evidence_id,
                            stance=EvidenceStance.SUPPORTS,
                            note=f"Retrieved record {item_id} matches the "
                            "claimed technique (candidate, not confirmed).",
                        )
                    )
                else:
                    contradicts.append(item.evidence_id)
                    findings.append(
                        EvidenceFinding(
                            evidence_id=item.evidence_id,
                            stance=EvidenceStance.CONTRADICTS,
                            note=f"Retrieved record {item_id} carries a "
                            "different technique name than the claim states.",
                        )
                    )
            else:
                findings.append(
                    EvidenceFinding(
                        evidence_id=item.evidence_id,
                        stance=EvidenceStance.IRRELEVANT,
                        note="Retrieved technique does not match the claimed ID.",
                    )
                )
        if contradicts:
            return self._verdict(
                claim,
                considered,
                findings,
                ClaimVerdict.CONTRADICTED,
                "A directly relevant retrieved record conflicts with the "
                "claimed technique details; mixed findings are recorded "
                "separately.",
                supporting=supports,
                contradicting=contradicts,
                human_review=True,
            )
        if supports:
            return self._verdict(
                claim,
                considered,
                findings,
                ClaimVerdict.SUPPORTED,
                "A retrieved record directly supports the technique "
                "reference (candidate only, not a confirmed attack).",
                supporting=supports,
            )
        return self._verdict(
            claim,
            considered,
            findings,
            ClaimVerdict.INSUFFICIENT_EVIDENCE,
            "Retrieved techniques exist but none matches the claimed ID.",
        )

    def _verify_confirmation(
        self, claim: Claim, evidence: List[EvidenceItem], considered: List[str]
    ) -> ClaimVerification:
        findings = [
            EvidenceFinding(
                evidence_id=item.evidence_id,
                stance=EvidenceStance.IRRELEVANT,
                note="Retrieved candidates cannot confirm an attack; they "
                "only establish candidacy.",
            )
            for item in evidence
        ]
        return self._verdict(
            claim,
            considered,
            findings,
            ClaimVerdict.INSUFFICIENT_EVIDENCE,
            "The claim asserts confirmation, but retrieved techniques are "
            "candidates by construction and cannot establish confirmation.",
            human_review=True,
        )

    def _verify_detector_numbers(
        self, claim: Claim, evidence: List[EvidenceItem], considered: List[str]
    ) -> ClaimVerification:
        facts = [
            item
            for item in evidence
            if item.evidence_kind == EvidenceKind.DETECTOR_FACT
        ]
        if not facts:
            return self._verdict(
                claim,
                considered,
                [],
                ClaimVerdict.UNVERIFIABLE,
                "No detector facts were supplied, so stated detector numbers "
                "cannot be checked.",
            )
        claim_numbers = [float(m) for m in _FLOAT_RE.findall(claim.text)]
        stated: List[float] = []
        for item in facts:
            stated.extend(float(m) for m in _FLOAT_RE.findall(item.passage))
        if not claim_numbers:
            return self._verdict(
                claim,
                considered,
                [
                    EvidenceFinding(
                        evidence_id=item.evidence_id,
                        stance=EvidenceStance.IRRELEVANT,
                        note="No checkable numbers in the claim text.",
                    )
                    for item in facts
                ],
                ClaimVerdict.INSUFFICIENT_EVIDENCE,
                "The claim discusses detector output without stating "
                "checkable numbers.",
            )
        matched = [
            n for n in claim_numbers
            if any(abs(n - s) <= _NUMERIC_TOLERANCE for s in stated)
        ]
        if len(matched) == len(claim_numbers):
            return self._verdict(
                claim,
                considered,
                [
                    EvidenceFinding(
                        evidence_id=item.evidence_id,
                        stance=EvidenceStance.SUPPORTS,
                        note="Stated numbers match the supplied detector "
                        "context (transcription check only; not proof of an "
                        "attack).",
                    )
                    for item in facts
                ],
                ClaimVerdict.SUPPORTED,
                "All stated numbers match the supplied detector context. "
                "This checks transcription only; scores are uncalibrated "
                "ranks, not probabilities.",
                supporting=[item.evidence_id for item in facts],
            )
        return self._verdict(
            claim,
            considered,
            [
                EvidenceFinding(
                    evidence_id=item.evidence_id,
                    stance=EvidenceStance.CONTRADICTS,
                    note="At least one stated number conflicts with the "
                    "supplied detector context.",
                )
                for item in facts
            ],
            ClaimVerdict.CONTRADICTED,
            "Stated detector numbers conflict with the supplied detector "
            "context.",
            contradicting=[item.evidence_id for item in facts],
            human_review=True,
        )

    def _verify_remediation(
        self, claim: Claim, evidence: List[EvidenceItem], considered: List[str]
    ) -> ClaimVerification:
        mitigations = [
            item
            for item in evidence
            if item.evidence_kind == EvidenceKind.RETRIEVED_MITIGATION
        ]
        techniques = [
            item
            for item in evidence
            if item.evidence_kind == EvidenceKind.RETRIEVED_TECHNIQUE
        ]
        allowed_ids = {
            (item.source_id or "").upper()
            for item in techniques
            if item.source_id
        }
        quoted: List[str] = []
        for item in mitigations:
            needle = (item.passage or "").strip()
            if len(needle) >= _MIN_MITIGATION_QUOTE_CHARS and (
                needle.lower() in claim.normalized_text
                or needle[:80].lower() in claim.normalized_text
            ):
                quoted.append(item.evidence_id)
        template_ids = {
            m.group(1).upper()
            for m in _MITIGATION_TEMPLATE_RE.finditer(claim.text)
        }
        grounded_template = bool(template_ids and template_ids <= allowed_ids)
        high_impact = bool(_HIGH_IMPACT_RE.search(claim.text))
        if quoted or grounded_template:
            refs = quoted or [
                item.evidence_id
                for item in mitigations
                if (item.provenance.get("technique_id", "").upper()
                    in template_ids)
            ]
            return self._verdict(
                claim,
                considered,
                [
                    EvidenceFinding(
                        evidence_id=item.evidence_id,
                        stance=EvidenceStance.SUPPORTS,
                        note="Recommendation quotes retrieved mitigation text.",
                    )
                    for item in mitigations
                    if item.evidence_id in refs
                ],
                ClaimVerdict.SUPPORTED,
                "The recommendation is grounded in retrieved mitigation text.",
                supporting=refs,
                human_review=high_impact,
            )
        return self._verdict(
            claim,
            considered,
            [
                EvidenceFinding(
                    evidence_id=item.evidence_id,
                    stance=EvidenceStance.IRRELEVANT,
                    note="Mitigation record does not ground this advice.",
                )
                for item in mitigations
            ],
            ClaimVerdict.INSUFFICIENT_EVIDENCE,
            "No retrieved mitigation grounds this recommendation; it stays "
            "an unverified candidate suggestion.",
            human_review=high_impact,
        )

    def _verify_limitation(
        self, claim: Claim, evidence: List[EvidenceItem], considered: List[str]
    ) -> ClaimVerification:
        absence_markers = re.compile(
            r"\b(no|none|without|unable|cannot|can't|not confirmed|"
            r"insufficient|never)\b",
            re.IGNORECASE,
        )
        claims_absence = bool(absence_markers.search(claim.text))
        if claims_absence and evidence:
            return self._verdict(
                claim,
                considered,
                [
                    EvidenceFinding(
                        evidence_id=item.evidence_id,
                        stance=EvidenceStance.CONTRADICTS,
                        note="The caveat claims an absence that the supplied "
                        "evidence contradicts.",
                    )
                    for item in evidence
                ],
                ClaimVerdict.CONTRADICTED,
                "The caveat asserts an absence contradicted by supplied evidence.",
                contradicting=[item.evidence_id for item in evidence],
                human_review=True,
            )
        return self._verdict(
            claim,
            considered,
            [
                EvidenceFinding(
                    evidence_id=item.evidence_id,
                    stance=EvidenceStance.IRRELEVANT,
                    note="Caveat text; consistent with evidence provenance.",
                )
                for item in evidence
            ],
            ClaimVerdict.SUPPORTED,
            "Caveat preserved as stated; consistent with the evidence state.",
        )

    def _verdict(
        self,
        claim: Claim,
        considered: List[str],
        findings: List[EvidenceFinding],
        verdict: ClaimVerdict,
        rationale: str,
        supporting: Optional[List[str]] = None,
        contradicting: Optional[List[str]] = None,
        human_review: bool = False,
    ) -> ClaimVerification:
        return ClaimVerification(
            claim_id=claim.claim_id,
            claim_text=claim.text,
            verdict=verdict,
            evidence_ids_considered=list(considered),
            supporting_refs=list(supporting or []),
            contradicting_refs=list(contradicting or []),
            findings=list(findings),
            rationale=rationale,
            method=self.method,
            method_version=self.version,
            support_score=None,
            errors=[],
            limitations=[BASELINE_LIMITATION],
            human_review_recommended=human_review,
        )


def _failure_verdict(
    claim: Claim,
    considered: List[str],
    error: str,
    method: str,
    version: str,
) -> ClaimVerification:
    """Record a verifier failure without inventing a verdict."""
    return ClaimVerification(
        claim_id=claim.claim_id,
        claim_text=claim.text,
        verdict=ClaimVerdict.UNVERIFIABLE,
        evidence_ids_considered=list(considered),
        supporting_refs=[],
        contradicting_refs=[],
        findings=[],
        rationale="The verifier failed on this claim; no verdict was produced.",
        method=method,
        method_version=version,
        support_score=None,
        errors=[error],
        limitations=[BASELINE_LIMITATION],
        human_review_recommended=True,
    )


def verify_claims(
    claims: List[Claim],
    evidence_by_id: Dict[str, EvidenceItem],
    associations: Dict[str, List[str]],
    verifier: ClaimVerifier,
    passes: int = 1,
) -> Tuple[List[ClaimVerification], int, bool, List[str]]:
    """Verify every claim; returns (verifications, calls, agree, errors).

    Verifier exceptions (timeout, transport, malformed output) are captured
    per claim as ``UNVERIFIABLE`` with a recorded error — never as silent
    successes and never as invented verdicts.
    """
    passes = max(1, int(passes or 1))
    verifications: List[ClaimVerification] = []
    calls = 0
    errors: List[str] = []
    agree = True
    for claim in claims:
        evidence = [
            evidence_by_id[eid]
            for eid in associations.get(claim.claim_id, [])
            if eid in evidence_by_id
        ]
        considered = [item.evidence_id for item in evidence]
        attempt: Optional[ClaimVerification] = None
        first_signature: Optional[tuple] = None
        for _ in range(passes):
            calls += 1
            try:
                result = verifier.verify(claim, evidence)
            except Exception as exc:  # never let a verifier fail silently
                result = _failure_verdict(
                    claim,
                    considered,
                    f"verifier_error:{exc.__class__.__name__}",
                    verifier.method,
                    verifier.version,
                )
            signature = (
                result.verdict.value,
                tuple(result.supporting_refs),
                tuple(result.contradicting_refs),
            )
            if first_signature is None:
                first_signature = signature
                attempt = result
            elif signature != first_signature:
                agree = False
                errors.append(f"pass_disagreement:{claim.claim_id}")
                attempt = (attempt or result).model_copy(
                    update={"human_review_recommended": True}
                )
        if attempt is None:  # pragma: no cover — defensive; loop always runs
            attempt = _failure_verdict(
                claim, considered, "verifier_error:NoResult",
                verifier.method, verifier.version,
            )
        verifications.append(attempt)
    return verifications, calls, agree, errors


def build_evidence_items(
    rag_results: List[EvidenceTechnique],
    detector: Optional[DetectorContext] = None,
    structured_facts: Optional[List[EvidenceItem]] = None,
) -> List[EvidenceItem]:
    """Convert endpoint inputs into provenance-preserving evidence items."""
    items: List[EvidenceItem] = []
    for rank, result in enumerate(rag_results or [], start=1):
        base_id = (result.technique_id or f"R{rank}").upper()
        items.append(
            EvidenceItem(
                evidence_id=f"E{len(items) + 1}",
                evidence_kind=EvidenceKind.RETRIEVED_TECHNIQUE,
                source_id=base_id,
                passage=(
                    f"{result.technique_id} {result.technique_name}: "
                    f"{result.description or ''} "
                    f"Tactics: {', '.join(result.tactics or [])}."
                ).strip(),
                retrieval_rank=rank,
                retrieval_score=float(result.score),
                provenance={
                    "technique_id": base_id,
                    "technique_name": result.technique_name,
                    "tactics": list(result.tactics or []),
                    "detection": result.detection,
                },
                directly_relevant=True,
            )
        )
        for mitigation in result.mitigations or []:
            text = (mitigation or "").strip()
            if not text:
                continue
            items.append(
                EvidenceItem(
                    evidence_id=f"E{len(items) + 1}",
                    evidence_kind=EvidenceKind.RETRIEVED_MITIGATION,
                    source_id=base_id,
                    passage=text,
                    retrieval_rank=rank,
                    retrieval_score=float(result.score),
                    provenance={
                        "technique_id": base_id,
                        "technique_name": result.technique_name,
                    },
                    directly_relevant=True,
                )
            )
    if detector is not None:
        items.append(
            EvidenceItem(
                evidence_id=f"E{len(items) + 1}",
                evidence_kind=EvidenceKind.DETECTOR_FACT,
                source_id="detector",
                passage=(
                    f"anomaly_score={detector.anomaly_score} "
                    f"threshold={detector.threshold} "
                    f"operating_point={detector.operating_point} "
                    f"experiment={detector.experiment_id} "
                    f"is_anomaly={detector.is_anomaly}"
                ),
                provenance={
                    "operating_point": detector.operating_point,
                    "experiment_id": detector.experiment_id,
                    "calibration_note": detector.calibration_note,
                },
                directly_relevant=True,
            )
        )
    for fact in structured_facts or []:
        items.append(fact)
    return items


def verify_explanation(
    explanation: LLMExplanationOutput,
    rag_results: Optional[List[EvidenceTechnique]] = None,
    detector: Optional[DetectorContext] = None,
    structured_facts: Optional[List[EvidenceItem]] = None,
    policy_id: str = "A1",
    verifier: Optional[ClaimVerifier] = None,
) -> Tuple[VerificationReport, object]:
    """Run Stages A–E for one explanation (pure function, no I/O, no LLM).

    The detector context is carried as opaque policy metadata and used at
    most for transcription checks of stated numbers; it never dictates a
    factual verdict and is never presented as a probability.
    """
    from app.services.verification_runs import (  # local import: no cycle
        build_run_record as _build_record,
    )

    started = time.perf_counter()
    policy = get_policy(policy_id)  # raises PolicyBlockedError when gated
    active_verifier = verifier or DeterministicLexicalVerifier()

    evidence = build_evidence_items(rag_results, detector, structured_facts)
    claims = extract_claims(explanation)
    associations, relevance = associate_evidence(claims, evidence)
    evidence_by_id = {item.evidence_id: item for item in evidence}
    for eid, resolved in relevance.items():
        evidence_by_id[eid] = resolved

    verifications, calls, agree, verify_errors = verify_claims(
        claims, evidence_by_id, associations, active_verifier,
        passes=policy.verification_passes,
    )
    failed_all = bool(claims) and all(v.errors for v in verifications)
    abstention, abstention_reason = decide_abstention(
        claims, verifications, len(evidence),
        verifier_failed_all=failed_all,
    )
    revised, changes = rewrite_explanation(explanation, claims, verifications)

    digest = explanation_digest(explanation)
    record = _build_record(
        policy_id=policy.policy_id,
        verifier_method=active_verifier.method,
        verifier_version=active_verifier.version,
        claim_ids=[c.claim_id for c in claims],
        verifications=verifications,
        abstention=abstention.value,
        latency_ms=(time.perf_counter() - started) * 1000.0,
        verifier_calls=calls,
        explanation_sha256=digest,
        evidence_ids=[item.evidence_id for item in evidence],
        errors=list(verify_errors),
        exclusions=[],
    )

    score_status = support_score_status()
    band_status = risk_band_status()
    band = assign_risk_band(
        detector.anomaly_score if detector is not None else None
    )
    report = VerificationReport(
        report_id=f"VR-{record.run_id}",
        policy_id=policy.policy_id,
        verifier_method=active_verifier.method,
        verifier_version=active_verifier.version,
        code_revision=record.code_revision,
        verification_passes=policy.verification_passes,
        passes_agree=agree,
        claims=claims,
        associations=associations,
        verifications=verifications,
        abstention=abstention,
        abstention_reason=abstention_reason,
        score_availability=ScoreAvailability(
            support_score="unavailable",
            risk_calibration="unavailable",
            detail=score_status["reason"],
        ),
        risk_band=band,
        revised_explanation=revised,
        rewrite_changes=[
            RewriteChange(
                claim_id=c.claim_id, action=c.action, detail=c.detail
            )
            for c in changes
        ],
        run_id=record.run_id,
        latency_ms=record.latency_ms,
        verifier_calls=calls,
        errors=list(verify_errors),
        limitations=[
            BASELINE_LIMITATION,
            band_status["reason"],
            "Detector context is an opaque policy input; it never "
            "establishes factual truth and is never a probability.",
        ],
    )
    return report, record
