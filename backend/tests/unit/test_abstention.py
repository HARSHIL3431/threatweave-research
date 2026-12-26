"""Req 13: abstention behavior and its distinctions."""
from app.schemas.verification import (
    AbstentionState,
    Claim,
    ClaimCategory,
    ClaimNature,
    ClaimVerdict,
    ClaimVerification,
)
from app.services.abstention import decide_abstention


def _claim(cid: str, nature: ClaimNature = ClaimNature.FACTUAL) -> Claim:
    return Claim(
        claim_id=cid,
        source_field="summary",
        span_index=0,
        text=f"Claim {cid}.",
        normalized_text=f"claim {cid}",
        nature=nature,
        category=ClaimCategory.OTHER,
        required_evidence_kinds=["retrieved_technique"],
    )


def _verification(cid: str, verdict: ClaimVerdict, errors=None) -> ClaimVerification:
    return ClaimVerification(
        claim_id=cid,
        claim_text=f"Claim {cid}.",
        verdict=verdict,
        evidence_ids_considered=[],
        rationale="test",
        method="deterministic-lexical",
        method_version="deterministic-lexical-v1",
        errors=list(errors or []),
    )


def test_abstains_when_nothing_supported():
    claims = [_claim("C1"), _claim("C2")]
    verdicts = [
        _verification("C1", ClaimVerdict.INSUFFICIENT_EVIDENCE),
        _verification("C2", ClaimVerdict.UNVERIFIABLE),
    ]
    state, reason = decide_abstention(claims, verdicts, evidence_count=2)
    assert state == AbstentionState.ABSTAINED_INSUFFICIENT_EVIDENCE
    assert reason == "The available evidence is insufficient to establish this claim."


def test_abstention_distinct_from_contradiction():
    claims = [_claim("C1")]
    verdicts = [_verification("C1", ClaimVerdict.CONTRADICTED)]
    state, reason = decide_abstention(claims, verdicts, evidence_count=1)
    assert state == AbstentionState.NONE
    assert "contradicted" in reason.lower()


def test_retrieval_failure_distinct():
    claims = [_claim("C1")]
    verdicts = [_verification("C1", ClaimVerdict.UNVERIFIABLE)]
    state, _ = decide_abstention(claims, verdicts, evidence_count=0)
    assert state == AbstentionState.RETRIEVAL_FAILURE


def test_verifier_failure_distinct():
    claims = [_claim("C1")]
    verdicts = [_verification("C1", ClaimVerdict.UNVERIFIABLE, errors=["x"])]
    state, _ = decide_abstention(
        claims, verdicts, evidence_count=1, verifier_failed_all=True
    )
    assert state == AbstentionState.VERIFIER_FAILURE


def test_model_failure_distinct():
    state, _ = decide_abstention([], [], evidence_count=0, model_error="boom")
    assert state == AbstentionState.MODEL_FAILURE


def test_out_of_scope_when_all_unverifiable():
    claims = [_claim("C1"), _claim("C2")]
    verdicts = [
        _verification("C1", ClaimVerdict.UNVERIFIABLE),
        _verification("C2", ClaimVerdict.UNVERIFIABLE),
    ]
    state, _ = decide_abstention(claims, verdicts, evidence_count=1)
    assert state == AbstentionState.OUT_OF_SCOPE


def test_no_abstention_when_supported():
    claims = [_claim("C1"), _claim("C2")]
    verdicts = [
        _verification("C1", ClaimVerdict.SUPPORTED),
        _verification("C2", ClaimVerdict.INSUFFICIENT_EVIDENCE),
    ]
    state, _ = decide_abstention(claims, verdicts, evidence_count=2)
    assert state == AbstentionState.NONE


def test_no_factual_claims_needs_no_abstention():
    claims = [_claim("C1", nature=ClaimNature.RECOMMENDATION)]
    verdicts = [_verification("C1", ClaimVerdict.INSUFFICIENT_EVIDENCE)]
    state, _ = decide_abstention(claims, verdicts, evidence_count=0)
    assert state == AbstentionState.NONE
