"""Stage E — selective abstention (deterministic).

Abstention ("the available evidence does not justify a reliable
explanation") is kept distinct from:

- a confirmed contradiction (per-claim CONTRADICTED verdicts),
- a retrieval failure (no evidence where evidence was required),
- a verifier failure (the verifier itself errored),
- a model/API failure (no generation to verify),
- out-of-scope claims (required evidence kinds absent from the corpus).
"""
from typing import List, Optional

from app.schemas.verification import (
    AbstentionState,
    Claim,
    ClaimNature,
    ClaimVerification,
    ClaimVerdict,
)


def decide_abstention(
    claims: List[Claim],
    verifications: List[ClaimVerification],
    evidence_count: int,
    verifier_failed_all: bool = False,
    model_error: Optional[str] = None,
) -> tuple:
    """Decide the abstention state; returns (state, reason)."""
    by_id = {v.claim_id: v for v in verifications}
    factual = [c for c in claims if c.nature == ClaimNature.FACTUAL]

    if model_error:
        return (
            AbstentionState.MODEL_FAILURE,
            f"No generated explanation to verify: {model_error}.",
        )
    if claims and verifier_failed_all:
        return (
            AbstentionState.VERIFIER_FAILURE,
            "The verifier errored on every claim; no verdict is trustworthy.",
        )
    if not factual:
        return (
            AbstentionState.NONE,
            "No factual claims present; nothing requires abstention.",
        )
    needs_evidence = any(c.required_evidence_kinds for c in claims)
    if evidence_count == 0 and needs_evidence:
        return (
            AbstentionState.RETRIEVAL_FAILURE,
            "No evidence was supplied for claims that require evidence.",
        )
    factual_verdicts = [by_id[c.claim_id].verdict for c in factual if c.claim_id in by_id]
    if not factual_verdicts:
        return (
            AbstentionState.VERIFIER_FAILURE,
            "Factual claims have no verification results.",
        )
    if all(v == ClaimVerdict.UNVERIFIABLE for v in factual_verdicts):
        return (
            AbstentionState.OUT_OF_SCOPE,
            "Every factual claim is unverifiable with the available "
            "evidence kinds; the claims sit outside the dataset scope.",
        )
    supported = sum(1 for v in factual_verdicts if v == ClaimVerdict.SUPPORTED)
    weak = sum(
        1
        for v in factual_verdicts
        if v in (ClaimVerdict.INSUFFICIENT_EVIDENCE, ClaimVerdict.UNVERIFIABLE)
    )
    contradicted = sum(
        1 for v in factual_verdicts if v == ClaimVerdict.CONTRADICTED
    )
    if supported == 0 and weak > 0:
        return (
            AbstentionState.ABSTAINED_INSUFFICIENT_EVIDENCE,
            "The available evidence is insufficient to establish this claim.",
        )
    if supported == 0 and contradicted > 0:
        return (
            AbstentionState.NONE,
            "All factual claims were contradicted by evidence; no "
            "abstention applies — see the per-claim CONTRADICTED verdicts.",
        )
    return (
        AbstentionState.NONE,
        "At least one factual claim is supported; no abstention required.",
    )
