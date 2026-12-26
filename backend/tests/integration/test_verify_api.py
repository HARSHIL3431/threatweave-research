"""Endpoint isolation: default-off 503, gates, determinism, no leakage."""
from app.core.config import settings
from tests.unit.verification_helpers import (
    sample_detector,
    sample_explanation,
    sample_technique,
)


def _payload(policy_id: str = "A1") -> dict:
    return {
        "explanation": sample_explanation().model_dump(mode="json"),
        "rag_results": [sample_technique().model_dump(mode="json")],
        "detector": sample_detector().model_dump(mode="json"),
        "structured_facts": [],
        "policy_id": policy_id,
    }


def test_disabled_by_default_returns_503(client):
    assert settings.CLAIM_VERIFICATION_ENABLED is False
    response = client.post("/api/v1/verify-claims", json=_payload())
    assert response.status_code == 503
    body = response.json()
    assert body["error_code"] == "VERIFICATION_UNAVAILABLE"


def test_enabled_endpoint_returns_report(client, monkeypatch):
    monkeypatch.setattr(settings, "CLAIM_VERIFICATION_ENABLED", True)
    response = client.post("/api/v1/verify-claims", json=_payload())
    assert response.status_code == 200
    body = response.json()
    assert body["policy_id"] == "A1"
    assert len(body["claims"]) == len(body["verifications"])
    assert body["score_availability"]["support_score"] == "unavailable"
    assert body["risk_band"] == "unavailable"
    assert body["abstention"] in (
        "none",
        "abstained_insufficient_evidence",
        "retrieval_failure",
        "verifier_failure",
        "model_failure",
        "out_of_scope",
    )


def test_blocked_policy_returns_503_with_reason(client, monkeypatch):
    monkeypatch.setattr(settings, "CLAIM_VERIFICATION_ENABLED", True)
    response = client.post("/api/v1/verify-claims", json=_payload("D"))
    assert response.status_code == 503
    assert "blocked" in response.json()["message"].lower()


def test_deterministic_repeat_runs(client, monkeypatch):
    monkeypatch.setattr(settings, "CLAIM_VERIFICATION_ENABLED", True)
    first = client.post("/api/v1/verify-claims", json=_payload()).json()
    second = client.post("/api/v1/verify-claims", json=_payload()).json()
    assert first["run_id"] == second["run_id"]
    assert [v["verdict"] for v in first["verifications"]] == [
        v["verdict"] for v in second["verifications"]
    ]


def test_request_rejects_raw_flow_payload(client, monkeypatch):
    """No flow ingestion surface: extra fields (e.g. raw flows) are 422."""
    monkeypatch.setattr(settings, "CLAIM_VERIFICATION_ENABLED", True)
    payload = _payload()
    payload["flow"] = {"Destination Port": 443}
    response = client.post("/api/v1/verify-claims", json=payload)
    assert response.status_code == 422


def test_existing_routes_unchanged(client):
    spec = client.get("/openapi.json").json()
    paths = spec["paths"]
    assert "/api/v1/verify-claims" in paths
    assert "/api/v1/explain" in paths
    assert "/api/v1/detect" in paths
    explain_ref = paths["/api/v1/explain"]["post"]["responses"]["200"][
        "content"
    ]["application/json"]["schema"]
    assert explain_ref == {"$ref": "#/components/schemas/ExplainResponse"}
