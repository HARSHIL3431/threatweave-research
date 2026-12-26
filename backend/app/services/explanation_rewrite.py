"""Stage D — evidence-grounded output (deterministic, stateless).

Rebuilds the final explanation from verified claims instead of returning
the original LLM draft blindly:

- ``SUPPORTED`` content is preserved verbatim.
- ``CONTRADICTED`` factual sentences/items are removed.
- ``INSUFFICIENT_EVIDENCE`` / ``UNVERIFIABLE`` factual content is kept
  but explicitly qualified with an insufficient-evidence statement.
- Recommendations without support are kept as explicitly unverified
  candidate suggestions (never silently upgraded to verified advice).
- Limitations/caveats are always preserved.

The original draft, per-claim verdicts, and every change are recorded so
the rewrite is auditable. No module-level mutable state is used.
"""
from typing import Any, Dict, List, Tuple

from app.schemas.llm import LLMExplanationOutput
from app.schemas.verification import (
    Claim,
    ClaimNature,
    ClaimVerification,
    ClaimVerdict,
    RewriteChange,
)
from app.services.claim_extraction import split_sentences

INSUFFICIENT_QUALIFIER = "The available evidence is insufficient to establish this claim."
UNVERIFIED_SUGGESTION_PREFIX = (
    "Unverified suggestion (candidate, not evidence-established): "
)
_WEAK_VERDICTS = frozenset(
    {ClaimVerdict.INSUFFICIENT_EVIDENCE, ClaimVerdict.UNVERIFIABLE}
)


def _qualify_sentence(sentence: str) -> str:
    text = (sentence or "").rstrip()
    if not text:
        return text
    if INSUFFICIENT_QUALIFIER in text:
        return text
    return f"{text} {INSUFFICIENT_QUALIFIER}"


def rewrite_explanation(
    original: LLMExplanationOutput,
    claims: List[Claim],
    verifications: List[ClaimVerification],
) -> Tuple[Dict[str, Any], List[RewriteChange]]:
    """Rewrite the explanation from verified claims.

    Returns (revised_explanation_dict, changes). The revised dict mirrors
    the ``LLMExplanationOutput`` shape so it stays API-compatible.
    """
    by_id = {v.claim_id: v for v in verifications}
    by_field: Dict[str, List[Claim]] = {}
    for claim in claims:
        by_field.setdefault(claim.source_field, []).append(claim)

    def _field_verdicts(field: str) -> List[ClaimVerification]:
        return [
            by_id[c.claim_id]
            for c in by_field.get(field, [])
            if c.claim_id in by_id
        ]

    def _is_factual(claim_id: str) -> bool:
        for claim in claims:
            if claim.claim_id == claim_id:
                return claim.nature == ClaimNature.FACTUAL
        return False

    changes: List[RewriteChange] = []

    def _rewrite_sentences(field: str, text: str) -> str:
        sentences = split_sentences(text)
        if not sentences:
            return text
        kept: List[str] = []
        span_claims = [c for c in by_field.get(field, [])]
        for span, sentence in enumerate(sentences):
            verdicts = [
                by_id[c.claim_id]
                for c in span_claims
                if c.span_index == span and c.claim_id in by_id
            ]
            if not verdicts:
                kept.append(sentence)
                continue
            if any(v.verdict == ClaimVerdict.CONTRADICTED for v in verdicts):
                for v in verdicts:
                    changes.append(
                        RewriteChange(
                            claim_id=v.claim_id,
                            action="removed",
                            detail=f"Contradicted sentence removed from {field}.",
                        )
                    )
                continue
            weak = [v for v in verdicts if v.verdict in _WEAK_VERDICTS]
            if weak and any(_is_factual(v.claim_id) for v in weak):
                kept.append(_qualify_sentence(sentence))
                for v in weak:
                    changes.append(
                        RewriteChange(
                            claim_id=v.claim_id,
                            action="qualified",
                            detail="Qualified with insufficient-evidence statement.",
                        )
                    )
                for v in verdicts:
                    if v not in weak:
                        changes.append(
                            RewriteChange(
                                claim_id=v.claim_id, action="kept", detail=""
                            )
                        )
            else:
                kept.append(sentence)
                for v in verdicts:
                    changes.append(
                        RewriteChange(claim_id=v.claim_id, action="kept", detail="")
                    )
        return " ".join(kept)

    def _rewrite_item(field: str, item: str) -> str:
        verdicts = _field_verdicts(field)
        if not verdicts:
            return item
        if any(v.verdict == ClaimVerdict.CONTRADICTED for v in verdicts):
            for v in verdicts:
                changes.append(
                    RewriteChange(
                        claim_id=v.claim_id,
                        action="removed",
                        detail=f"Contradicted item removed from {field}.",
                    )
                )
            return ""
        weak = [v for v in verdicts if v.verdict in _WEAK_VERDICTS]
        if weak and any(_is_factual(v.claim_id) for v in weak):
            parts = split_sentences(item) or [item]
            for v in weak:
                changes.append(
                    RewriteChange(
                        claim_id=v.claim_id,
                        action="qualified",
                        detail="Qualified with insufficient-evidence statement.",
                    )
                )
            return " ".join(_qualify_sentence(p) for p in parts)
        for v in verdicts:
            changes.append(
                RewriteChange(claim_id=v.claim_id, action="kept", detail="")
            )
        return item

    observed: List[str] = []
    for idx, item in enumerate(original.observed_indicators):
        revised_item = _rewrite_item(f"observed_indicators[{idx}]", item)
        if revised_item:
            observed.append(revised_item)

    attack_context: List[Dict[str, Any]] = []
    for idx, entry in enumerate(original.potential_attack_context):
        field = f"potential_attack_context[{idx}].reason"
        verdicts = _field_verdicts(field)
        if any(v.verdict == ClaimVerdict.CONTRADICTED for v in verdicts):
            for v in verdicts:
                changes.append(
                    RewriteChange(
                        claim_id=v.claim_id,
                        action="removed",
                        detail="Contradicted technique reference removed.",
                    )
                )
            continue
        reason = entry.reason
        weak = [v for v in verdicts if v.verdict in _WEAK_VERDICTS]
        if weak:
            reason = _qualify_sentence(reason)
            for v in weak:
                changes.append(
                    RewriteChange(
                        claim_id=v.claim_id,
                        action="qualified",
                        detail="Technique reason qualified as candidate-only.",
                    )
                )
        else:
            for v in verdicts:
                changes.append(
                    RewriteChange(claim_id=v.claim_id, action="kept", detail="")
                )
        attack_context.append(
            {
                "technique_id": entry.technique_id,
                "technique_name": entry.technique_name,
                "confidence": entry.confidence,
                "reason": reason,
            }
        )

    actions: List[str] = []
    for idx, action in enumerate(original.recommended_actions):
        verdicts = _field_verdicts(f"recommended_actions[{idx}]")
        if any(v.verdict == ClaimVerdict.CONTRADICTED for v in verdicts):
            for v in verdicts:
                changes.append(
                    RewriteChange(
                        claim_id=v.claim_id,
                        action="removed",
                        detail="Contradicted recommendation removed.",
                    )
                )
            continue
        weak = [v for v in verdicts if v.verdict != ClaimVerdict.SUPPORTED]
        if weak:
            if not action.startswith(UNVERIFIED_SUGGESTION_PREFIX):
                actions.append(UNVERIFIED_SUGGESTION_PREFIX + action)
            else:
                actions.append(action)
            for v in weak:
                changes.append(
                    RewriteChange(
                        claim_id=v.claim_id,
                        action="qualified",
                        detail="Recommendation kept as explicitly unverified candidate.",
                    )
                )
        else:
            actions.append(action)
            for v in verdicts:
                changes.append(
                    RewriteChange(claim_id=v.claim_id, action="kept", detail="")
                )

    for claim in claims:
        if claim.category.value == "limitation" and not any(
            c.claim_id == claim.claim_id for c in changes
        ):
            changes.append(
                RewriteChange(
                    claim_id=claim.claim_id,
                    action="kept",
                    detail="Limitation/caveat preserved.",
                )
            )

    revised = {
        "summary": _rewrite_sentences("summary", original.summary),
        "anomaly_assessment": _rewrite_sentences(
            "anomaly_assessment", original.anomaly_assessment
        ),
        "observed_indicators": observed,
        "potential_attack_context": attack_context,
        "recommended_actions": actions,
        "limitations": list(original.limitations),
    }
    return revised, changes
