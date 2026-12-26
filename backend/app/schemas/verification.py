"""Schemas for the isolated claim-verification feature (disabled by default).

These models are additive: they do not modify ``LLMExplanationOutput`` or any
existing response contract. They describe atomic claims extracted from a
generated explanation, the evidence associated with each claim, per-claim
verdicts, abstention state, and machine-readable run records.

Verdict vocabulary (frozen for this feature):

- ``SUPPORTED`` — sufficient evidence directly supports the claim.
- ``CONTRADICTED`` — reliable evidence directly conflicts with the claim.
- ``INSUFFICIENT_EVIDENCE`` — evidence exists but does not justify the claim.
- ``UNVERIFIABLE`` — the claim cannot be reliably assessed with the
  available evidence or supported verification method.

Abstention states distinguish "the evidence does not justify a reliable
explanation" from contradiction, retrieval failure, verifier failure,
model/API failure, and out-of-scope claims.
"""
from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field


class ClaimVerdict(str, Enum):
    SUPPORTED = "SUPPORTED"
    CONTRADICTED = "CONTRADICTED"
    INSUFFICIENT_EVIDENCE = "INSUFFICIENT_EVIDENCE"
    UNVERIFIABLE = "UNVERIFIABLE"


class ClaimNature(str, Enum):
    FACTUAL = "factual"
    INTERPRETIVE = "interpretive"
    PREDICTIVE = "predictive"
    RECOMMENDATION = "recommendation"


class ClaimCategory(str, Enum):
    INDICATOR = "indicator"
    DETECTOR_OBSERVATION = "detector_observation"
    TECHNIQUE_ATTRIBUTION = "technique_attribution"
    ATTACK_CONFIRMATION = "attack_confirmation"
    REMEDIATION = "remediation"
    IMPACT = "impact"
    CVE = "cve"
    LIMITATION = "limitation"
    OTHER = "other"


class EvidenceKind(str, Enum):
    RETRIEVED_TECHNIQUE = "retrieved_technique"
    RETRIEVED_MITIGATION = "retrieved_mitigation"
    DETECTOR_FACT = "detector_fact"
    STRUCTURED_FACT = "structured_fact"
    PROVENANCE = "provenance"


class EvidenceStance(str, Enum):
    SUPPORTS = "supports"
    CONTRADICTS = "contradicts"
    IRRELEVANT = "irrelevant"


class AbstentionState(str, Enum):
    NONE = "none"
    ABSTAINED_INSUFFICIENT_EVIDENCE = "abstained_insufficient_evidence"
    RETRIEVAL_FAILURE = "retrieval_failure"
    VERIFIER_FAILURE = "verifier_failure"
    MODEL_FAILURE = "model_failure"
    OUT_OF_SCOPE = "out_of_scope"


class Claim(BaseModel):
    """One atomic, independently verifiable factual claim."""

    model_config = ConfigDict(extra="forbid")

    claim_id: str
    source_field: str
    span_index: int = 0
    text: str
    normalized_text: str = ""
    nature: ClaimNature = ClaimNature.FACTUAL
    category: ClaimCategory = ClaimCategory.OTHER
    entities: Dict[str, Any] = Field(default_factory=dict)
    required_evidence_kinds: List[str] = Field(default_factory=list)
    status: str = "pending"


class EvidenceItem(BaseModel):
    """One retrievable evidence unit with preserved provenance."""

    model_config = ConfigDict(extra="forbid")

    evidence_id: str
    evidence_kind: EvidenceKind
    source_id: str = ""
    passage: str = ""
    retrieval_rank: Optional[int] = None
    retrieval_score: Optional[float] = None
    provenance: Dict[str, Any] = Field(default_factory=dict)
    directly_relevant: bool = True


class EvidenceFinding(BaseModel):
    """One evidence-level stance finding (mixed support stays explicit)."""

    model_config = ConfigDict(extra="forbid")

    evidence_id: str
    stance: EvidenceStance
    note: str = ""


class ClaimVerification(BaseModel):
    """Per-claim verdict with full traceability."""

    model_config = ConfigDict(extra="forbid")

    claim_id: str
    claim_text: str
    verdict: ClaimVerdict
    evidence_ids_considered: List[str] = Field(default_factory=list)
    supporting_refs: List[str] = Field(default_factory=list)
    contradicting_refs: List[str] = Field(default_factory=list)
    findings: List[EvidenceFinding] = Field(default_factory=list)
    rationale: str
    method: str
    method_version: str
    support_score: Optional[float] = None
    errors: List[str] = Field(default_factory=list)
    limitations: List[str] = Field(default_factory=list)
    human_review_recommended: bool = False


class DetectorContext(BaseModel):
    """Opaque detector facts supplied by the caller (policy input only).

    These values may inform experiment/policy fields and transcription
    checks, but they are never treated as proof that a claim is true and
    never as calibrated probabilities.
    """

    model_config = ConfigDict(extra="forbid")

    is_anomaly: bool = False
    anomaly_score: float = 0.0
    threshold: float = 0.0
    operating_point: str = "OP-A"
    experiment_id: str = "with_port"
    calibration_note: str = "INITIAL PLACEHOLDER CALIBRATION"


class RewriteChange(BaseModel):
    model_config = ConfigDict(extra="forbid")

    claim_id: str
    action: str  # "kept" | "qualified" | "removed"
    detail: str = ""


class ScoreAvailability(BaseModel):
    model_config = ConfigDict(extra="forbid")

    support_score: str = "unavailable"
    risk_calibration: str = "unavailable"
    detail: str = ""


class VerificationReport(BaseModel):
    model_config = ConfigDict(extra="forbid")

    report_id: str
    policy_id: str
    verifier_method: str = ""
    verifier_version: str = ""
    code_revision: str = "unknown"
    verification_passes: int = 1
    passes_agree: bool = True
    claims: List[Claim] = Field(default_factory=list)
    associations: Dict[str, List[str]] = Field(default_factory=dict)
    verifications: List[ClaimVerification] = Field(default_factory=list)
    abstention: AbstentionState = AbstentionState.NONE
    abstention_reason: str = ""
    score_availability: ScoreAvailability = Field(default_factory=ScoreAvailability)
    risk_band: str = "unavailable"
    revised_explanation: Optional[Dict[str, Any]] = None
    rewrite_changes: List[RewriteChange] = Field(default_factory=list)
    run_id: str = ""
    latency_ms: float = 0.0
    verifier_calls: int = 0
    errors: List[str] = Field(default_factory=list)
    limitations: List[str] = Field(default_factory=list)


class RunRecord(BaseModel):
    """Machine-readable record of one verification run (no secrets)."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    timestamp: str
    code_revision: str = "unknown"
    policy_id: str
    verifier_method: str
    verifier_version: str
    support_score_status: str = "unavailable"
    risk_band_status: str = "unavailable"
    claim_ids: List[str] = Field(default_factory=list)
    verdicts: Dict[str, str] = Field(default_factory=dict)
    abstention: str = "none"
    latency_ms: float = 0.0
    verifier_calls: int = 0
    explanation_sha256: str = ""
    evidence_ids: List[str] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)
    exclusions: List[str] = Field(default_factory=list)
