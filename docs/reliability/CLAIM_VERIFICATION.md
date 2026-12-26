# Claim Verification (isolated feature, disabled by default)

Strictly additive, independently testable claim-verification surface.
It does not modify `/explain`, any existing response contract, the frozen
E2 detector, thresholds, preprocessing, saved scores/labels, experiment
results, or frontend behavior.

## 1. Purpose

Evaluate individual factual claims in an LLM-generated cybersecurity
explanation against explicitly supplied retrieved evidence, distinguishing
supported, contradicted, insufficiently supported, and unverifiable claims,
with selective abstention when the evidence does not justify a reliable
explanation.

## 2. Endpoint

`POST /api/v1/verify-claims` accepts an already-generated explanation
(`LLMExplanationOutput` shape), explicit `rag_results`
(`EvidenceTechnique` list), an optional opaque `detector` context, optional
caller-supplied `structured_facts`, and a `policy_id` (default `A1`).

- Performs no detection, retrieval, or LLM calls (pure function of inputs).
- Disabled by default: `CLAIM_VERIFICATION_ENABLED=false` returns
  `503 VERIFICATION_UNAVAILABLE`. Unknown or gated policies return
  `503 VERIFICATION_UNAVAILABLE` with the blocking reason.
- Returns a `VerificationReport`: claims, claim→evidence associations,
  per-claim verdicts, abstention state, score/risk availability, the
  evidence-grounded rewrite, run ID, latency, and limitations.

## 3. Pipeline stages

- **A — Claim extraction** (`claim_extraction.py`): deterministic sentence
  splitting of every explanation field in fixed order; stable IDs `C1…`;
  nature (`factual`/`interpretive`/`predictive`/`recommendation`) and
  category (indicator, detector_observation, technique_attribution,
  attack_confirmation, remediation, impact, cve, limitation, other) with
  required evidence kinds. Compound statements split; speculation is
  labelled, never rewritten into fact.
- **B — Evidence association** (`claim_evidence.py`): technique-ID/type
  match wins; otherwise token-overlap association; `directly_relevant`
  flag resolved per pair; duplicates removed first; source boundaries
  preserved (no cross-source merging).
- **C — Claim verification** (`claim_verification.py`): pluggable
  `ClaimVerifier` interface. Default `deterministic-lexical-v1` is a
  **baseline heuristic, not semantic proof** (see §5).
- **D — Evidence-grounded rewrite** (`explanation_rewrite.py`):
  contradicted factual content removed; weak factual content qualified
  with "The available evidence is insufficient to establish this claim.";
  unsupported recommendations kept as explicitly unverified candidates;
  caveats preserved; original draft + every change recorded.
- **E — Selective abstention** (`abstention.py`): `none`,
  `abstained_insufficient_evidence`, `retrieval_failure`,
  `verifier_failure`, `model_failure`, `out_of_scope` — kept distinct.

## 4. Verdict definitions

| Verdict | Meaning |
|---|---|
| `SUPPORTED` | Sufficient evidence directly supports the claim. |
| `CONTRADICTED` | Reliable, directly relevant evidence conflicts with the claim. |
| `INSUFFICIENT_EVIDENCE` | Evidence exists but does not justify the claim. |
| `UNVERIFIABLE` | The claim cannot be assessed with the available evidence/method. |

Invariants: `SUPPORTED` is never inferred from absent contradiction;
`CONTRADICTED` is never inferred from absent support; mixed
support/contradiction is recorded as separate evidence-level findings;
verifier exceptions become `UNVERIFIABLE` with a recorded error, never
silent successes or invented verdicts.

## 5. Deterministic baseline limitations

`deterministic-lexical-v1` checks ID grounding, name consistency,
detector-number transcription, mitigation quoting, and evidence scope. It
does **not** perform semantic/NLI verification. Every verdict carries this
limitation. Do not claim regex-based checks provide general semantic
verification. Semantic verification requires an independently validated
verifier behind the same interface (not implemented).

## 6. Detector-risk handling

The detector context is an opaque experimental policy input, not proof.
Raw anomaly scores are uncalibrated ranks
(`INITIAL PLACEHOLDER CALIBRATION`); they are never labelled
probabilities and never dictate a factual verdict. At most, stated numbers
are transcription-checked against the supplied context. Risk bands always
report `unavailable` until defensible calibration exists.

## 7. Support-score validation requirements

No validated support score exists. `support_score` is always `None`;
thresholds 0.70/0.80/0.90 must not be applied. Before enabling
threshold-based abstention, record: mathematical definition, range and
interpretation, calculation, calibration procedure, validation data,
limitations, and version — on data separated from held-out evaluation.
`require_score()` raises until then.

## 8. Policy gates

| Policy | State | Gate |
|---|---|---|
| A1 (top-k=5) | Enabled | — |
| A2 (2 passes) | Enabled | — |
| A3 (threshold 0.80) | **Blocked** | validated support score |
| C (entropy-only) | **Blocked/undefined** | pre-registered trigger + log-probs (never invent entropy) |
| D (risk-adaptive) | **Blocked** | risk calibration + validated support score |
| placebo | **Blocked** | pre-registered shuffle + evaluation sample |

## 9. Run records

`verification_runs.py` builds deterministic run IDs (sha256 of policy,
verifier version, claims, verdicts, evidence IDs, explanation digest, code
revision). Records carry no secrets or raw prompts. File persistence is
explicit opt-in (`write_run_record(record, directory)`); the endpoint and
tests never write files implicitly.

## 10. Research blockers (unchanged by this feature)

Support-score validation, entropy/log-probability path, risk calibration,
pre-registration, claim–evidence annotations (0/42 decided), and the
held-out evaluation sample (6 day-clusters < 8, no timestamps) all remain
blocked. No held-out evaluation was run; no performance claims are made.
