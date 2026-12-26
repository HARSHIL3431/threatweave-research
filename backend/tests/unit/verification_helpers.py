"""Shared builders for claim-verification tests (deterministic, offline)."""
from app.schemas.llm import (
    EvidenceTechnique,
    LLMExplanationOutput,
    PotentialAttackContext,
)
from app.schemas.verification import DetectorContext


def sample_explanation() -> LLMExplanationOutput:
    return LLMExplanationOutput(
        summary=(
            "The flow was flagged as anomalous with anomaly score 0.5402 "
            "against threshold 0.5219."
        ),
        anomaly_assessment="The anomaly is confirmed as attack T1011.",
        observed_indicators=[
            "Network flow targeting destination port 443."
        ],
        potential_attack_context=[
            PotentialAttackContext(
                technique_id="T1011",
                technique_name="Exfiltration Over Other Network Medium",
                confidence="medium",
                reason=(
                    "Retrieved candidate T1011 Exfiltration Over Other "
                    "Network Medium matched the flow."
                ),
            )
        ],
        recommended_actions=[
            "Mitigation (per T1011): Monitor network traffic for unusual "
            "outbound transfers."
        ],
        limitations=[
            "Retrieved techniques are candidates only and are not confirmed "
            "attacks."
        ],
    )


def sample_technique() -> EvidenceTechnique:
    return EvidenceTechnique(
        technique_id="T1011",
        technique_name="Exfiltration Over Other Network Medium",
        score=0.4559,
        description="Adversaries may steal data from compromised hosts.",
        tactics=["exfiltration"],
        detection="Monitor network traffic.",
        mitigations=["Monitor network traffic for unusual outbound transfers."],
    )


def sample_detector() -> DetectorContext:
    return DetectorContext(
        is_anomaly=True,
        anomaly_score=0.540229,
        threshold=0.521919,
        operating_point="OP-A",
        experiment_id="with_port",
    )
