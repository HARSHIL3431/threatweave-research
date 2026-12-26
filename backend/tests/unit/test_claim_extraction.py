"""Req 1: atomic claim extraction from compound statements."""
from app.schemas.llm import LLMExplanationOutput
from app.schemas.verification import ClaimCategory, ClaimNature
from app.services.claim_extraction import extract_claims
from tests.unit.verification_helpers import sample_explanation


def _bare(**kwargs) -> LLMExplanationOutput:
    base = {
        "summary": "",
        "anomaly_assessment": "",
        "observed_indicators": [],
        "potential_attack_context": [],
        "recommended_actions": [],
        "limitations": [],
    }
    base.update(kwargs)
    return LLMExplanationOutput(**base)


def test_compound_summary_splits_into_atomic_claims():
    exp = _bare(
        summary="Score 0.54 exceeds threshold 0.52. The host will suffer data loss."
    )
    claims = extract_claims(exp)
    assert len(claims) == 2
    assert claims[0].claim_id == "C1"
    assert claims[1].claim_id == "C2"
    assert claims[0].category == ClaimCategory.DETECTOR_OBSERVATION
    assert claims[1].nature == ClaimNature.PREDICTIVE


def test_claim_ids_stable_and_ordered():
    first = extract_claims(sample_explanation())
    second = extract_claims(sample_explanation())
    assert [c.claim_id for c in first] == [c.claim_id for c in second]
    assert [c.text for c in first] == [c.text for c in second]
    assert first[0].source_field == "summary"


def test_technique_reason_carries_entities_and_needs():
    claims = extract_claims(sample_explanation())
    tech = [c for c in claims if "potential_attack_context" in c.source_field]
    assert tech
    assert tech[0].category == ClaimCategory.TECHNIQUE_ATTRIBUTION
    assert "T1011" in tech[0].entities.get("technique_ids", [])
    assert "retrieved_technique" in tech[0].required_evidence_kinds


def test_confirmatory_language_beats_id_mention():
    exp = _bare(anomaly_assessment="The anomaly is confirmed as attack T1011.")
    claims = extract_claims(exp)
    assert len(claims) == 1
    assert claims[0].category == ClaimCategory.ATTACK_CONFIRMATION
    assert claims[0].nature == ClaimNature.FACTUAL


def test_cve_claim_flagged_without_evidence_kind():
    exp = _bare(summary="The flow exploits CVE-2021-44228 for access.")
    claims = extract_claims(exp)
    assert claims[0].category == ClaimCategory.CVE
    assert claims[0].required_evidence_kinds == ["none_available"]


def test_speculation_stays_interpretive_not_factual():
    exp = _bare(limitations=["Retrieved techniques are candidates only."])
    claims = extract_claims(exp)
    assert claims[0].nature == ClaimNature.INTERPRETIVE
    assert claims[0].category == ClaimCategory.LIMITATION


def test_recommendation_classified():
    exp = _bare(recommended_actions=["Review the flagged flow before acting."])
    claims = extract_claims(exp)
    assert claims[0].nature == ClaimNature.RECOMMENDATION
    assert claims[0].category == ClaimCategory.REMEDIATION
