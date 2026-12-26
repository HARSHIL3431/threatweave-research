"""Req 3-9 + 11: per-claim verdicts and verifier failure handling."""
from typing import List

from app.schemas.verification import (
    Claim,
    ClaimCategory,
    ClaimNature,
    ClaimVerdict,
    ClaimVerification,
    DetectorContext,
    EvidenceItem,
    EvidenceKind,
)
from app.services.claim_evidence import associate_evidence
from app.services.claim_extraction import extract_claims
from app.services.claim_verification import (
    ClaimVerifier,
    DeterministicLexicalVerifier,
    build_evidence_items,
    verify_claims,
    verify_explanation,
)
from tests.unit.verification_helpers import (
    sample_detector,
    sample_explanation,
    sample_technique,
)

VERIFIER = DeterministicLexicalVerifier()


def _tech_item(name: str = "Exfiltration Over Other Network Medium") -> EvidenceItem:
    return EvidenceItem(
        evidence_id="E1",
        evidence_kind=EvidenceKind.RETRIEVED_TECHNIQUE,
        source_id="T1011",
        passage=f"T1011 {name}: Adversaries may steal data.",
        retrieval_rank=1,
        retrieval_score=0.45,
        provenance={"technique_id": "T1011", "technique_name": name},
    )


def _claim(text: str, category: ClaimCategory, **kwargs) -> Claim:
    return Claim(
        claim_id="CX",
        source_field="summary",
        span_index=0,
        text=text,
        normalized_text=text.lower(),
        nature=kwargs.get("nature", ClaimNature.FACTUAL),
        category=category,
        entities=kwargs.get("entities", {}),
        required_evidence_kinds=kwargs.get("required", []),
    )


def test_supported_claim_with_direct_evidence():
    claim = _claim(
        "Retrieved candidate T1011 Exfiltration Over Other Network Medium matched.",
        ClaimCategory.TECHNIQUE_ATTRIBUTION,
        entities={"technique_ids": ["T1011"]},
        required=["retrieved_technique"],
    )
    result = VERIFIER.verify(claim, [_tech_item()])
    assert result.verdict == ClaimVerdict.SUPPORTED
    assert result.supporting_refs == ["E1"]
    assert result.contradicting_refs == []
    assert result.support_score is None
    assert not result.errors


def test_contradicted_claim_with_conflicting_evidence():
    claim = _claim(
        "Technique T1011 Data Destruction was used.",
        ClaimCategory.TECHNIQUE_ATTRIBUTION,
        entities={"technique_ids": ["T1011"]},
        required=["retrieved_technique"],
    )
    result = VERIFIER.verify(claim, [_tech_item()])
    assert result.verdict == ClaimVerdict.CONTRADICTED
    assert result.contradicting_refs == ["E1"]
    assert result.human_review_recommended is True


def test_insufficient_evidence_without_contradiction():
    claim = _claim(
        "The anomaly is confirmed as attack T1011.",
        ClaimCategory.ATTACK_CONFIRMATION,
        entities={"technique_ids": ["T1011"]},
        required=["retrieved_technique"],
    )
    result = VERIFIER.verify(claim, [_tech_item()])
    # Absence of confirmation-capable evidence must not become CONTRADICTED.
    assert result.verdict == ClaimVerdict.INSUFFICIENT_EVIDENCE
    assert result.contradicting_refs == []
    assert result.human_review_recommended is True


def test_unverifiable_cve_claim():
    claim = _claim(
        "The flow exploits CVE-2021-44228.",
        ClaimCategory.CVE,
        entities={"cve_mentions": ["CVE-2021-44228"]},
        required=["none_available"],
    )
    result = VERIFIER.verify(claim, [_tech_item()])
    assert result.verdict == ClaimVerdict.UNVERIFIABLE


def test_conflicting_evidence_records_both_findings():
    claim = _claim(
        "T1011 Exfiltration Over Other Network Medium observed.",
        ClaimCategory.TECHNIQUE_ATTRIBUTION,
        entities={"technique_ids": ["T1011"]},
        required=["retrieved_technique"],
    )
    rival = _tech_item(name="Data Destruction").model_copy(
        update={"evidence_id": "E2"}
    )
    result = VERIFIER.verify(claim, [_tech_item(), rival])
    assert result.verdict == ClaimVerdict.CONTRADICTED
    assert result.supporting_refs == ["E1"]
    assert result.contradicting_refs == ["E2"]
    assert len(result.findings) == 2


def test_missing_citation_is_insufficient_not_supported():
    claim = _claim(
        "Technique T9999 was observed.",
        ClaimCategory.TECHNIQUE_ATTRIBUTION,
        entities={"technique_ids": ["T9999"]},
        required=["retrieved_technique"],
    )
    mapping, _ = associate_evidence([claim], [_tech_item()])
    assert mapping["CX"] == []
    # The caller passes only associated evidence; an unassociated record of
    # the required kind still cannot establish the claim.
    result = VERIFIER.verify(claim, [_tech_item()])
    assert result.verdict == ClaimVerdict.INSUFFICIENT_EVIDENCE
    assert result.supporting_refs == []


def test_empty_retrieval_never_supports():
    claim = _claim(
        "Technique T1011 was observed.",
        ClaimCategory.TECHNIQUE_ATTRIBUTION,
        entities={"technique_ids": ["T1011"]},
        required=["retrieved_technique"],
    )
    result = VERIFIER.verify(claim, [])
    assert result.verdict in (
        ClaimVerdict.INSUFFICIENT_EVIDENCE,
        ClaimVerdict.UNVERIFIABLE,
    )
    assert result.supporting_refs == []


def test_detector_numbers_supported_and_contradicted():
    detector = sample_detector()
    items = build_evidence_items([], detector)
    ok_claim = _claim(
        "Anomaly score 0.5402 against threshold 0.5219.",
        ClaimCategory.DETECTOR_OBSERVATION,
        required=["detector_fact"],
    )
    ok_result = VERIFIER.verify(ok_claim, items)
    assert ok_result.verdict == ClaimVerdict.SUPPORTED
    bad_claim = _claim(
        "Anomaly score 0.9999 against threshold 0.5219.",
        ClaimCategory.DETECTOR_OBSERVATION,
        required=["detector_fact"],
    )
    bad_result = VERIFIER.verify(bad_claim, items)
    assert bad_result.verdict == ClaimVerdict.CONTRADICTED


class _TimeoutVerifier(ClaimVerifier):
    method = "timeout-stub"
    version = "v0"

    def verify(
        self, claim: Claim, evidence: List[EvidenceItem]
    ) -> ClaimVerification:
        raise TimeoutError("simulated verifier timeout")


class _MalformedVerifier(ClaimVerifier):
    method = "malformed-stub"
    version = "v0"

    def verify(
        self, claim: Claim, evidence: List[EvidenceItem]
    ) -> ClaimVerification:
        raise ValueError("malformed verifier output")


def test_verifier_timeout_becomes_unverifiable_with_error():
    claim = _claim("Any claim.", ClaimCategory.OTHER)
    results, calls, agree, errors = verify_claims(
        [claim], {}, {"CX": []}, _TimeoutVerifier(), passes=1
    )
    assert results[0].verdict == ClaimVerdict.UNVERIFIABLE
    assert results[0].errors == ["verifier_error:TimeoutError"]
    assert results[0].supporting_refs == []
    assert calls == 1


def test_verifier_malformed_output_becomes_unverifiable_with_error():
    claim = _claim("Any claim.", ClaimCategory.OTHER)
    results, _, _, _ = verify_claims(
        [claim], {}, {"CX": []}, _MalformedVerifier(), passes=1
    )
    assert results[0].verdict == ClaimVerdict.UNVERIFIABLE
    assert results[0].errors == ["verifier_error:ValueError"]


def test_end_to_end_sample_report_shape():
    report, record = verify_explanation(
        sample_explanation(),
        [sample_technique()],
        sample_detector(),
        policy_id="A1",
    )
    assert report.policy_id == "A1"
    assert len(report.claims) == len(report.verifications)
    assert report.verifier_method == "deterministic-lexical"
    assert all(v.support_score is None for v in report.verifications)
    assert all(
        "lexical baseline" in " ".join(v.limitations).lower()
        for v in report.verifications
    )
    assert record.run_id == report.run_id
    assert isinstance(record.verdicts, dict) and record.verdicts
