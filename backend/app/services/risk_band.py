"""Detector-risk band mapping behind an explicit calibration gate.

The research protocol proposes risk-band mappings (Low/Medium/High with
retrieval top-k 3/5/8, verification passes 1/2/3, thresholds 0.70/0.80/0.90).
Those mappings are provisional implementation inputs, not evidence of
effectiveness, and they require a defensible risk calibration that does not
exist: the detector emits uncalibrated anomaly ranks
(``-score_samples()``) under an ``INITIAL PLACEHOLDER CALIBRATION`` note.

This module therefore records the frozen mapping table as data, always
reports the band as ``unavailable``, and never labels a raw anomaly score
as a probability.
"""

from enum import Enum
from typing import Any, Dict, Optional


class RiskBand(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    UNAVAILABLE = "unavailable"


# Provisional protocol inputs (frozen mapping table, NOT enabled policy).
# Kept as data so the experiment can reference them once calibration exists.
FROZEN_RISK_BAND_TABLE: Dict[str, Dict[str, Any]] = {
    "low": {"retrieval_top_k": 3, "verification_passes": 1, "min_support": 0.70},
    "medium": {"retrieval_top_k": 5, "verification_passes": 2, "min_support": 0.80},
    "high": {"retrieval_top_k": 8, "verification_passes": 3, "min_support": 0.90},
}

RISK_UNAVAILABLE_REASON = (
    "No defensible risk calibration exists: detector anomaly scores are "
    "uncalibrated ranks (INITIAL PLACEHOLDER CALIBRATION). Risk bands are "
    "unavailable and the adaptive policy D path stays disabled."
)


def risk_band_status() -> dict:
    """Return the machine-readable risk-band availability status."""
    return {
        "band": RiskBand.UNAVAILABLE.value,
        "reason": RISK_UNAVAILABLE_REASON,
    }


def assign_risk_band(
    anomaly_score: Optional[float] = None,
    calibration: Optional[Any] = None,
) -> str:
    """Return the risk band, or ``unavailable`` without valid calibration.

    The raw score is accepted only as an opaque policy input for future
    use; it is never interpreted as a probability here.
    """
    _ = (anomaly_score, calibration)
    return RiskBand.UNAVAILABLE.value
