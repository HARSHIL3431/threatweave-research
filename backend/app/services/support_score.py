"""Validated support score gate (research protocol requirement).

No validated support score exists in this repository: there is no score
definition, calibration procedure, or validation dataset on file. This
module therefore exposes an explicit "unavailable" status and refuses to
manufacture a score from LLM confidence, cosine similarity, retrieval
scores, or raw anomaly scores.

Threshold-dependent policies (A3, D) must call :func:`require_score`
before applying any threshold; it raises while no validation exists.
"""


class ScoreNotValidatedError(Exception):
    """Raised when score-dependent logic is requested without validation."""


SCORE_UNAVAILABLE_REASON = (
    "No validated support score exists: no score definition, calibration "
    "procedure, or validation dataset has been recorded. Thresholds such as "
    "0.70/0.80/0.90 must not be applied until score validation is completed "
    "on data separated from the held-out evaluation set."
)


def support_score_status() -> dict:
    """Return the machine-readable availability status (always unavailable)."""
    return {
        "available": False,
        "score": None,
        "reason": SCORE_UNAVAILABLE_REASON,
        "version": None,
    }


def get_support_score(*args, **kwargs) -> None:
    """Placeholder scorer interface. Always returns None (no fabrication)."""
    _ = (args, kwargs)
    return None


def require_score(threshold: float) -> float:
    """Return the threshold only when a validated score exists.

    Raises:
        ScoreNotValidatedError: always, until validation is recorded.
    """
    raise ScoreNotValidatedError(
        f"Support threshold {threshold} cannot be applied: "
        + SCORE_UNAVAILABLE_REASON
    )
