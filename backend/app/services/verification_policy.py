"""Experimental policy interface with explicit prerequisite gates.

Policies A1/A2 are executable now (fixed retrieval depth, fixed verification
depth, no score thresholds). Policies A3, C, D, and placebo are present as
configuration but stay **disabled** behind explicit gates until their
prerequisites exist:

- A3 (fixed support threshold 0.80): needs a validated support score.
- C (entropy-only adaptive): needs a pre-registered answer-uncertainty
  trigger with real log-probabilities; entropy must never be invented.
- D (detector-risk adaptive): needs defensible risk calibration plus a
  validated support score.
- placebo (shuffled detector risk): needs a pre-registered shuffle
  procedure and an evaluation sample.

Requesting a disabled policy raises :class:`PolicyBlockedError` with the
blocking reason instead of silently substituting raw scores.
"""
from typing import Any, Dict, Optional

from pydantic import BaseModel, ConfigDict, Field


class PolicyBlockedError(Exception):
    """Raised when a policy is requested while its gate is closed."""

    def __init__(self, policy_id: str, reason: str) -> None:
        self.policy_id = policy_id
        self.reason = reason
        super().__init__(f"Policy {policy_id} is blocked: {reason}")


class PolicyConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    policy_id: str
    description: str = ""
    retrieval_top_k: int = 5
    verification_passes: int = 1
    support_threshold: Optional[float] = None
    uses_entropy_trigger: bool = False
    uses_detector_risk: bool = False
    uses_shuffled_risk: bool = False
    enabled: bool = True
    blocked_reason: Optional[str] = None


POLICIES: Dict[str, Dict[str, Any]] = {
    "A1": {
        "description": "Fixed retrieval: top-k = 5.",
        "retrieval_top_k": 5,
        "verification_passes": 1,
        "support_threshold": None,
        "uses_entropy_trigger": False,
        "uses_detector_risk": False,
        "uses_shuffled_risk": False,
        "enabled": True,
        "blocked_reason": None,
    },
    "A2": {
        "description": "Fixed verification depth: two verification passes.",
        "retrieval_top_k": 5,
        "verification_passes": 2,
        "support_threshold": None,
        "uses_entropy_trigger": False,
        "uses_detector_risk": False,
        "uses_shuffled_risk": False,
        "enabled": True,
        "blocked_reason": None,
    },
    "A3": {
        "description": "Fixed support threshold 0.80 (requires validated score).",
        "retrieval_top_k": 5,
        "verification_passes": 2,
        "support_threshold": 0.80,
        "uses_entropy_trigger": False,
        "uses_detector_risk": False,
        "uses_shuffled_risk": False,
        "enabled": False,
        "blocked_reason": (
            "No validated support score exists; threshold 0.80 cannot be "
            "applied (see support_score module)."
        ),
    },
    "C": {
        "description": (
            "Entropy-only adaptive policy using the pre-registered "
            "answer-uncertainty trigger (no detector-risk signal)."
        ),
        "retrieval_top_k": 5,
        "verification_passes": 2,
        "support_threshold": None,
        "uses_entropy_trigger": True,
        "uses_detector_risk": False,
        "uses_shuffled_risk": False,
        "enabled": False,
        "blocked_reason": (
            "No pre-registered entropy trigger exists and the generation "
            "path provides no log-probabilities; entropy must not be "
            "estimated or invented."
        ),
    },
    "D": {
        "description": (
            "Detector-risk adaptive policy (frozen risk-band mappings; "
            "provisional inputs, not evidence of effectiveness)."
        ),
        "retrieval_top_k": 5,
        "verification_passes": 2,
        "support_threshold": None,
        "uses_entropy_trigger": False,
        "uses_detector_risk": True,
        "uses_shuffled_risk": False,
        "enabled": False,
        "blocked_reason": (
            "No defensible risk calibration and no validated support score "
            "exist; risk-band mappings stay disabled."
        ),
    },
    "placebo": {
        "description": (
            "Shuffled detector risk: preserve the risk-score distribution "
            "while shuffling scenario-to-risk assignments per procedure."
        ),
        "retrieval_top_k": 5,
        "verification_passes": 2,
        "support_threshold": None,
        "uses_entropy_trigger": False,
        "uses_detector_risk": False,
        "uses_shuffled_risk": True,
        "enabled": False,
        "blocked_reason": (
            "No pre-registered shuffle procedure and no evaluation sample "
            "exist; the placebo comparison cannot run."
        ),
    },
}


def get_policy(policy_id: str) -> PolicyConfig:
    """Return the policy config, raising when unknown or gated off."""
    key = (policy_id or "").strip()
    if key not in POLICIES:
        raise PolicyBlockedError(key or "<empty>", "Unknown policy id.")
    config = PolicyConfig(policy_id=key, **POLICIES[key])
    if not config.enabled:
        raise PolicyBlockedError(key, config.blocked_reason or "Disabled.")
    return config


def describe_policy(policy_id: str) -> PolicyConfig:
    """Return the policy config without enforcing the gate (introspection)."""
    key = (policy_id or "").strip()
    if key not in POLICIES:
        raise PolicyBlockedError(key or "<empty>", "Unknown policy id.")
    return PolicyConfig(policy_id=key, **POLICIES[key])


def enabled_policies() -> Dict[str, PolicyConfig]:
    """Return only the policies whose gates are currently open."""
    return {
        key: PolicyConfig(policy_id=key, **spec)
        for key, spec in POLICIES.items()
        if spec.get("enabled")
    }
