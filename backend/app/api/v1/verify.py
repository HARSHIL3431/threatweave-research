"""Isolated claim-verification endpoint (disabled by default).

``POST /api/v1/verify-claims`` accepts an already-generated explanation plus
explicitly supplied evidence and returns per-claim verdicts, abstention
state, and an evidence-grounded rewrite. It is a pure function of its
inputs: it never calls the detector, the retriever, or any LLM provider,
and it never modifies existing routes or response contracts.

When ``CLAIM_VERIFICATION_ENABLED=false`` (default) the endpoint returns
``503 VERIFICATION_UNAVAILABLE``. Blocked policies (A3/C/D/placebo) also
return ``503 VERIFICATION_UNAVAILABLE`` with the blocking reason.
"""
from typing import List, Optional

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field

from app.core.config import settings
from app.core.exceptions import VerificationUnavailableException
from app.core.logging import get_logger
from app.schemas.llm import EvidenceTechnique, LLMExplanationOutput
from app.schemas.verification import (
    DetectorContext,
    EvidenceItem,
    VerificationReport,
)
from app.services.claim_verification import verify_explanation
from app.services.verification_policy import PolicyBlockedError, describe_policy

logger = get_logger("verify_api")

router = APIRouter(tags=["Verification"])


class VerifyClaimsRequest(BaseModel):
    """Request body for the isolated verification endpoint."""

    model_config = ConfigDict(extra="forbid")

    explanation: LLMExplanationOutput
    rag_results: List[EvidenceTechnique] = Field(default_factory=list)
    detector: Optional[DetectorContext] = None
    structured_facts: List[EvidenceItem] = Field(default_factory=list)
    policy_id: str = "A1"


@router.post(
    "/verify-claims",
    response_model=VerificationReport,
    summary="Verify factual claims in an explanation against evidence",
    description=(
        "Isolated, additive claim-verification surface. Scores an "
        "already-generated explanation against explicitly supplied "
        "evidence; performs no detection, retrieval, or LLM calls. "
        "Disabled by default (503 VERIFICATION_UNAVAILABLE)."
    ),
)
def verify_claims(request: VerifyClaimsRequest) -> VerificationReport:
    """Verify the explanation's claims and return the verification report."""
    if not settings.CLAIM_VERIFICATION_ENABLED:
        raise VerificationUnavailableException(
            "Claim verification is disabled "
            "(CLAIM_VERIFICATION_ENABLED=false)."
        )
    try:
        policy = describe_policy(request.policy_id)
    except PolicyBlockedError as exc:
        raise VerificationUnavailableException(
            f"Unknown verification policy '{request.policy_id}'."
        ) from exc
    if not policy.enabled:
        raise VerificationUnavailableException(
            f"Verification policy '{policy.policy_id}' is blocked: "
            f"{policy.blocked_reason}"
        )
    try:
        report, _record = verify_explanation(
            explanation=request.explanation,
            rag_results=request.rag_results,
            detector=request.detector,
            structured_facts=request.structured_facts,
            policy_id=policy.policy_id,
        )
    except PolicyBlockedError as exc:
        raise VerificationUnavailableException(str(exc)) from exc
    logger.info(
        f"Verification completed: report_id={report.report_id} "
        f"policy_id={report.policy_id} abstention={report.abstention.value}"
    )
    return report
