"""Policy gates: A1/A2 open; A3/C/D/placebo blocked with reasons."""
import pytest

from app.services.verification_policy import (
    POLICIES,
    PolicyBlockedError,
    describe_policy,
    enabled_policies,
    get_policy,
)


def test_a1_fixed_retrieval_open():
    policy = get_policy("A1")
    assert policy.enabled is True
    assert policy.retrieval_top_k == 5
    assert policy.support_threshold is None
    assert policy.uses_detector_risk is False


def test_a2_fixed_depth_open():
    policy = get_policy("A2")
    assert policy.enabled is True
    assert policy.verification_passes == 2


@pytest.mark.parametrize("policy_id", ["A3", "C", "D", "placebo"])
def test_gated_policies_blocked_with_reasons(policy_id: str):
    with pytest.raises(PolicyBlockedError) as exc_info:
        get_policy(policy_id)
    assert exc_info.value.policy_id == policy_id
    assert exc_info.value.reason
    described = describe_policy(policy_id)
    assert described.enabled is False
    assert described.blocked_reason


def test_unknown_policy_rejected():
    with pytest.raises(PolicyBlockedError):
        get_policy("Z9")


def test_only_a1_a2_enabled():
    assert set(enabled_policies()) == {"A1", "A2"}
    assert set(POLICIES) == {"A1", "A2", "A3", "C", "D", "placebo"}


def test_gated_policies_never_carry_score_thresholds_into_runs():
    for policy_id in ("A3", "C", "D", "placebo"):
        described = describe_policy(policy_id)
        assert described.support_threshold is None or described.enabled is False
