"""Run-record construction (deterministic IDs, no secrets, no file writes).

Run records are returned in-memory. Persisting them is an explicit,
caller-controlled operation (:func:`write_run_record`) so tests and the
API never write files implicitly.
"""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import List

from app.schemas.verification import ClaimVerification, RunRecord


def code_revision() -> str:
    """Best-effort short git revision; never raises (read-only command)."""
    try:
        here = Path(__file__).resolve()
        for parent in [here.parent, *here.parents]:
            if (parent / ".git").exists():
                repo = parent
                break
        else:
            repo = here.parent
        out = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(repo),
            capture_output=True,
            text=True,
            timeout=10,
        )
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip()
    except Exception:
        pass
    return "unknown"


def canonical_run_id(payload: dict) -> str:
    """Deterministic run ID from the canonical run payload."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def build_run_record(
    policy_id: str,
    verifier_method: str,
    verifier_version: str,
    claim_ids: List[str],
    verifications: List[ClaimVerification],
    abstention: str,
    latency_ms: float,
    verifier_calls: int,
    explanation_sha256: str = "",
    evidence_ids: List[str] = None,  # type: ignore[assignment]
    errors: List[str] = None,  # type: ignore[assignment]
    exclusions: List[str] = None,  # type: ignore[assignment]
) -> RunRecord:
    """Build the machine-readable record for one verification run."""
    evidence_ids = list(evidence_ids or [])
    errors = list(errors or [])
    exclusions = list(exclusions or [])
    run_id = canonical_run_id(
        {
            "policy_id": policy_id,
            "verifier": f"{verifier_method}@{verifier_version}",
            "claims": claim_ids,
            "verdicts": {v.claim_id: v.verdict.value for v in verifications},
            "evidence": evidence_ids,
            "explanation": explanation_sha256,
            "revision": code_revision(),
        }
    )
    return RunRecord(
        run_id=run_id,
        timestamp=datetime.now(timezone.utc).isoformat(),
        code_revision=code_revision(),
        policy_id=policy_id,
        verifier_method=verifier_method,
        verifier_version=verifier_version,
        support_score_status="unavailable",
        risk_band_status="unavailable",
        claim_ids=list(claim_ids),
        verdicts={v.claim_id: v.verdict.value for v in verifications},
        abstention=abstention,
        latency_ms=round(latency_ms, 3),
        verifier_calls=verifier_calls,
        explanation_sha256=explanation_sha256,
        evidence_ids=evidence_ids,
        errors=errors,
        exclusions=exclusions,
    )


def explanation_digest(explanation: object) -> str:
    """Stable sha256 of the input explanation (traceability, no content log)."""
    try:
        if hasattr(explanation, "model_dump"):
            payload = explanation.model_dump(mode="json")  # type: ignore[union-attr]
        else:
            payload = explanation
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    except Exception:
        canonical = repr(explanation)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def write_run_record(record: RunRecord, directory: Path) -> Path:
    """Append one run record as JSONL. Explicit opt-in only (never implicit)."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "verification_runs.jsonl"
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(record.model_dump_json() + "\n")
    return path
