"""Req 14 + 15: no fabricated support scores; raw scores never probabilities."""
import pytest

from app.services.claim_verification import verify_explanation
from app.services.risk_band import (
    FROZEN_RISK_BAND_TABLE,
    assign_risk_band,
    risk_band_status,
)
from app.services.support_score import (
    ScoreNotValidatedError,
    get_support_score,
    require_score,
    support_score_status,
)
from tests.unit.verification_helpers import (
    sample_detector,
    sample_explanation,
    sample_technique,
)


@pytest.mark.parametrize("threshold", [0.70, 0.80, 0.90])
def test_thresholds_rejected_without_validation(threshold: float):
    with pytest.raises(ScoreNotValidatedError):
        require_score(threshold)


def test_support_score_always_none():
    assert support_score_status()["available"] is False
    assert support_score_status()["score"] is None
    assert get_support_score(0.9, method="anything") is None


def test_risk_band_unavailable_and_not_a_probability():
    assert assign_risk_band(0.99) == "unavailable"
    assert assign_risk_band(None) == "unavailable"
    status = risk_band_status()
    assert status["band"] == "unavailable"
    assert "probab" not in status["reason"].lower()
    # The frozen table is recorded as data but never applied.
    assert FROZEN_RISK_BAND_TABLE["high"]["retrieval_top_k"] == 8


def test_report_carries_no_probability_claims():
    report, _ = verify_explanation(
        sample_explanation(),
        [sample_technique()],
        sample_detector(),
        policy_id="A1",
    )
    assert all(v.support_score is None for v in report.verifications)
    assert report.risk_band == "unavailable"
    assert report.score_availability.support_score == "unavailable"
    assert report.score_availability.risk_calibration == "unavailable"
    # Placeholder calibration is preserved verbatim, never upgraded.
    assert sample_detector().calibration_note == "INITIAL PLACEHOLDER CALIBRATION"


def test_detector_context_never_changes_non_transcription_verdicts():
    base, _ = verify_explanation(
        sample_explanation(), [sample_technique()], sample_detector()
    )
    shifted = sample_detector().model_copy(update={"anomaly_score": 0.10})
    other, _ = verify_explanation(
        sample_explanation(), [sample_technique()], shifted
    )
    # Detector context may only affect transcription checks of stated
    # numbers; every other verdict must be identical, and no risk band
    # may appear.
    for claim, before, after in zip(
        base.claims, base.verifications, other.verifications
    ):
        if claim.category != "detector_observation":
            assert before.verdict == after.verdict
    assert other.risk_band == "unavailable"
