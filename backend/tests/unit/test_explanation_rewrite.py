"""Req 12: unsupported claims are qualified or omitted in the rewrite."""
from app.services.claim_extraction import extract_claims
from app.services.claim_verification import build_evidence_items, verify_explanation
from app.services.explanation_rewrite import (
    INSUFFICIENT_QUALIFIER,
    UNVERIFIED_SUGGESTION_PREFIX,
    rewrite_explanation,
)
from tests.unit.verification_helpers import (
    sample_detector,
    sample_explanation,
    sample_technique,
)


def _verified():
    explanation = sample_explanation()
    claims = extract_claims(explanation)
    report, _ = verify_explanation(
        explanation, [sample_technique()], sample_detector(), policy_id="A1"
    )
    return explanation, claims, report.verifications


def test_supported_content_preserved_verbatim():
    explanation, claims, verifications = _verified()
    revised, _ = rewrite_explanation(explanation, claims, verifications)
    assert revised["summary"] == explanation.summary


def test_weak_factual_claims_qualified_not_silent():
    explanation, claims, verifications = _verified()
    revised, changes = rewrite_explanation(explanation, claims, verifications)
    assert INSUFFICIENT_QUALIFIER in revised["anomaly_assessment"]
    assert any(c.action == "qualified" for c in changes)


def test_contradicted_content_removed():
    explanation = sample_explanation()
    explanation.anomaly_assessment = (
        "Technique T1011 Data Destruction was used. Score 0.54 is high."
    )
    claims = extract_claims(explanation)
    report, _ = verify_explanation(
        explanation, [sample_technique()], sample_detector(), policy_id="A1"
    )
    revised, changes = rewrite_explanation(explanation, claims, report.verifications)
    assert "Data Destruction" not in revised["anomaly_assessment"]
    assert any(c.action == "removed" for c in changes)


def test_recommendations_marked_unverified_not_upgraded():
    explanation = sample_explanation()
    explanation.recommended_actions = ["Isolate the host immediately."]
    claims = extract_claims(explanation)
    report, _ = verify_explanation(
        explanation, [sample_technique()], sample_detector(), policy_id="A1"
    )
    revised, _ = rewrite_explanation(explanation, claims, report.verifications)
    assert revised["recommended_actions"][0].startswith(
        UNVERIFIED_SUGGESTION_PREFIX
    )
    assert "verified" not in revised["recommended_actions"][0].lower().replace(
        "unverified", ""
    )


def test_original_draft_never_mutated():
    explanation = sample_explanation()
    before = explanation.model_dump()
    claims = extract_claims(explanation)
    report, _ = verify_explanation(
        explanation, [sample_technique()], sample_detector(), policy_id="A1"
    )
    rewrite_explanation(explanation, claims, report.verifications)
    assert explanation.model_dump() == before
