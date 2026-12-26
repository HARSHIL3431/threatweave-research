# IMPLEMENTATION_AUDIT.md — ThreatWeave build record (evidence-linked, no readiness claims)

Covers backend, frontend, APIs, detector integration, architecture. For research protocol see `RESEARCH_AUDIT.md`;
for gates see `DECISIONS_AND_GATES.md`. Production readiness is NOT established (see §5).

## 1. Committed implementation (branch `feature/claim-verification`)

| Commit | Message | Scope | Diff |
|---|---|---|---|
| `0deb4022a3d0e7…` | `feat(verify): add isolated claim-verification surface` | 15 files: contract + router + config flag + 503 exception + endpoint/schemas/9 services | +2231/−1 (the −1 is the authorized `8→9 routes` header token) |
| `69c1b36525f9f7b…` | `test(verify): add verification and frozen-detector regression tests` | 11 files: 10 test files + `test_vectorstore_integrity.py` (+112, tests 14–20) | +948/−0 (incl. authorized 1-char whitespace fix) |
| `2dc68d1de068f98…` | `docs(reliability): add claim-verification protocols` | 9 reliability docs | +669/−0 |

Parent of `0deb402` is `d0162ee`. No push recorded. Full per-file scopes: session commit reports (see `HANDOFF_LOG.md`).

## 2. System map (observed, with paths)

- Entry: `frontend/src/app/(app)/` (dashboard, analytics, detections/[id], mitre, reports, explorer, settings);
  proxy `frontend/next.config.ts:3-7` (`/api/*` → `:8001`); client `frontend/src/lib/api/backend.ts` (health,
  detect×2, rag×2, explain, reports×2 — **no verify-claims caller**); state `frontend/src/lib/session-store.ts`
  (localStorage `threatweave.session.detections.v1`, cap 100).
- Backend: `backend/app/main.py` (lifespan ML load + best-effort RAG preload; CORS; ErrorResponse handlers);
  `backend/app/api/v1/router.py` wires 6 sub-routers → 9 routes; services `ml_service` (E2-only, `-score_samples`,
  OP-A/OP-B), `detection_service` (LLM hook intentional no-op), `severity_service` (placeholder bands),
  `rag_service`/`vector_store`/`embedding_service` (FAISS `IndexFlatIP`, top-k cosine, 503/empty degrades),
  `llm_service`/`llm_providers`/`llm_prompts`/`llm_validation` (11 grounding rules), `analysis_evidence`
  (shared explain/report builder), `report_service` (reportlab PDF, UUID, 32-hex confined download).
- Verify leaf: `backend/app/api/v1/verify.py` (`POST /verify-claims`, pure inputs→report, default 503);
  `schemas/verification.py` (frozen verdict vocab); services `claim_extraction` → `claim_evidence` →
  `claim_verification` (`DeterministicLexicalVerifier` v1) → `explanation_rewrite` + `abstention` (6 states);
  `support_score`/`risk_band` always-unavailable; `verification_policy` (A1/A2 open; A3/C/D/placebo blocked).
- Flags (names only): `MITRE/RAG/LLM/CLAIM_VERIFICATION_ENABLED` (all default false), `ACTIVE_OPERATING_POINT`
  (OP-A|OP-B), model/config paths, RAG/LLM/report settings — see `backend/.env.example` (values never recorded here).

## 3. Tests: commands, results, gaps (recorded runs; not re-executed here)

- `cd backend; $env:HF_HUB_OFFLINE='1'; python -m pytest <11-file Commit-2 batch> -q` → **92 passed**, exit 0
  (per-file: vectorstore 32, verify_api 6, abstention 8, evidence 4, extraction 7, verification 11, frozen 3,
  rewrite 5, guard 7, policy 9, helpers 0). Session 2026-10-13/14. Warnings: 2 pre-existing deprecations.
- 44-test verifier batch → 44 passed; 15-test verify/policy batch → 15 passed (×3, incl. post-correction).
- Guard Track A + RAG benchmark reruns → byte-identical to committed reports (outputs in `%TEMP%` only).
- Backend suite "132 passed" (87 unit + 45 integration) is a **recorded 2026-10-09 claim** (`API_CONTRACT.md:3`,
  Phase-6 audit); integration subset env-blocked (httpx/starlette) per same record. Full suite NOT re-run here.
- Frontend `tsc`/`lint`/`build` PASS and manual browser E2E are **recorded** (Phase-6 T01–T21), not re-verified.
- Untested: automated browser E2E (`frontend/tests/` + playwright config exist, unexecuted); real-LLM paths;
  verify endpoint at live runtime; Docker/CI (absent).

## 4. Security / reliability / regression notes

- No secrets in committed paths (credential-pattern scans clean); `.env` files ignored + excluded from backup.
- Error contract: 13 codes incl. `VERIFICATION_UNAVAILABLE` 503; frontend `friendlyError` lacks verify/LLM/report
  strings (raw `CODE: msg` fallback). Timeouts: LLM 60 s backend / 30 s frontend (90 s explain/report).
- No server DB (verified zero hits for sqlite/postgres/mongo/prisma/drizzle/alembic); history = browser session.
- Regression nets: frozen-detector tests (identity/thresholds/60 feats), RAG baseline gate (tolerance 1e-6),
  guard harness determinism. `.pytest_cache` refreshes are the only test side effects (gitignored).

## 5. Implemented but not validated end-to-end

Verify-claims backend (no UI caller, no runtime claim); abstention display (no UI); server history (absent by
design); production config (no Docker/CI); cursor-reactive network canvas (absent — only static + drag globes);
automated E2E; real-LLM grounding. **Do not claim production readiness**: engineering-exit record gates
DI-001/004/005/006/010/007/008/009/013/014/015/016/002/012/017 all BLOCKED (see `DECISIONS_AND_GATES.md`).

## 6. Recorded implementation requirements (2026-11-07 — documentation only; no code written or changed)

Requirements recorded so a future (separately authorized) implementation cannot silently diverge from the
recorded decisions. **Nothing here is implemented; no code, config, or dependency was touched.**

- **NLI claim scoring (gated — acquisition unauthorized, #10(a); Request 4 NOT AUTHORIZED):** claim score =
  **`max(entailment probability) − max(contradiction probability)` across passages** (researcher selection
  `DECISIONS_AND_GATES.md` §7 R-A / §9.2 — **status: Researcher-adopted after AI-assisted review; mentor
  confirmation pending — not mentor-approved**; **distinct from the A5 label rule**, register #2; A5 remains the
  label rule). Required record fields: exact model output (per passage and per claim), passage-selection
  inputs, aggregation implementation (code path + version), missing/invalid-output handling. The 1,208-line
  proposal's plain max-entailment wording is superseded by this selection and was deliberately not edited
  (flagged). **Not implemented; not validated; no threshold approved by this decision.** Open details needing
  a precise specification first: **NLI output mapping, missing-output handling, evidence-set definition, ties,
  mixed-evidence reporting** (`DECISIONS_AND_GATES.md` §9.2) — none decided here.
- **Cluster bootstrap reporting (gated — no bootstrap authorized or run):** B = 10,000, recorded fixed seed
  (value not yet recorded — no run exists), 95% percentile interval; per statistic report `B`, `B_defined`,
  `B_undefined`; defined-replicates-only intervals labelled conditional with conditioning disclosed; undefined
  replicates never silently discarded (§7 R-B + §6 D-02). **Resampling unit: the protocol specifies
  window-level cluster bootstrap — the whole window is the resampling unit, never claims or claim–passage
  pairs; recorded here, decision not reopened.**
- **Reliability reporting (gated — 0 double-annotated claims):** nominal (unweighted) **Cohen's κ primary per
  axis, Gwet's AC1 prevalence-robust companion** (working specification — corrected 2026-11-07; earlier
  "AC1 primary" wording superseded), claim-level (A5 per reviewer); references Cohen (1960) *EPM* 20(1), 37–46 and
  Gwet (2008) *BJMSP* 61(1), 29–48; estimator recorded (§7 R-C). **CI method not specified in any record —
  must be recorded before implementation/computation (open requirement, not invented).** **AC1 has no floor**;
  **Cohen's κ ≥ 0.60 exists only as the proposed RQ1-NLI acceptance criterion (Researcher-adopted after
  AI-assisted review; mentor confirmation pending)** — criteria, not results.

## 7. Research dependency — Policy D gated on predictor validity (appended 2026-11-10; documentation only)

**Nothing in this section is implemented.** No code, configuration, dependency, model artifact, dataset, or
experiment output was touched by the TW-PV-01 adoption; §1–§6 above are unchanged.

- **Dependency recorded:** **Policy D (detector-risk-conditioned policy) implementation must not proceed**
  until (i) predictor validity has been evaluated under `TW-PV-01` v1.0
  (`docs/reliability/claim-evidence-annotation/TW-PV-01_Predictor_Validity_Protocol_v1.0.md`), and (ii) the
  **separate** activity approvals required for that evaluation (sampling, annotation/adjudication, and any
  model acquisition or smoke testing) have each been granted on their own merits. Adoption of TW-PV-01 is a
  **design approval only** — `DECISIONS_AND_GATES.md` §10 (D-PV-01) grants **no activity authorization**;
  mentor review remains **PENDING** and external registration **NOT COMPLETED**.
- **Related existing blocks, unchanged:** Policy D remains **Blocked** in `DRAFT-E` §E2 (needs risk
  calibration + validated support score); Policy C remains blocked (no usable generation
  log-probabilities); the 8-cluster confirmatory rule (`DRAFT-E` §E5) is unmet; register rows #5/#7/#10 and
  Requests 3/4 keep their statuses.
- **Do not read this note as planned architecture becoming implemented functionality.** Policy D, Policy C,
  the NLI/support-score layer, calibration, and threshold activation all remain unimplemented and gated
  exactly as §2, §5 and §6 record.

## 8. Research dependency — RQ1-SEA-01 secondary analysis needs Route L and window-level aggregation (appended 2026-11-11; documentation only)

**Nothing in this section is implemented.** No code, configuration, dependency, model artifact, dataset, or
experiment output was touched by the `RQ1-SEA-01` adoption; §1–§7 above are unchanged.

- **Dependency recorded:** the predictor-validity analysis approved as `RQ1-SEA-01` (researcher decision
  11 Nov 2026; `DECISIONS_AND_GATES.md` §11; amendment
  `docs/reliability/claim-evidence-annotation/RQ1-SEA-01_Predictor-Validity-Secondary-Exploratory-Amendment.md`,
  incorporated into the RQ1 protocol as §16) requires three things that **do not exist in the codebase
  today** and whose creation is separately gated:
  1. **Route L real-LLM explanation generation** — not implemented as an executable, authorized path (§4;
     separate request; no real-LLM artifacts exist); Route T is the only recorded generator route and is
     not a substitute for this analysis;
  2. **Window-level score aggregation `A_w = Q_0.95({a_i : i in w})`** — no window-definition, flow-
     membership, or aggregation implementation/metadata exists; scores today are per-evaluation only
     (`-score_samples()` semantics unchanged);
  3. **Metadata instrumentation** linking claim → window → flow scores → frozen detector artifact — not
     implemented; any such capture requires its own authorization (currently NOT GRANTED).
- **Do not read this note as planned architecture becoming implemented functionality.** Route L, the
  aggregation, the metadata capture, Policy D, and the NLI/support-score layer all remain unimplemented
  and gated exactly as §2, §5, §6 and §7 record. Adoption of `RQ1-SEA-01` is a **design/documentation
  approval only** with **activity authorization NONE**; formal mentor confirmation of the amendment is
  PENDING.
