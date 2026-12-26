# PROJECT_STATE.md — ThreatWeave canonical quick-start (local audit record)

Scope: Cybersecurity implementation + Research Paper workflows sharing `C:\Users\Admin\Desktop\demo`.
Status below verified against Git metadata, source files, and recorded runs — see linked audit files for evidence.
Do not treat this file as a substitute for the authoritative approval register.

> **Standalone Repository Note:** References below to `C:\Users\Admin\Desktop\demo`, branch `feature/claim-verification`, and commit hashes (`2625aaf2e8065798cc83f408344180b26689ea4e`, `2dc68d1`) record historical checkpoints from the previous workspace. This folder (`ThreatWeave Research Work`) is now initialized as a standalone Git repository on `main`; live test runs and runtime status in this standalone copy require re-verification unless explicitly noted.

## Identity

- Purpose: frozen-Isolation-Forest intrusion detection (CICIDS2017) → MITRE RAG retrieval → grounded LLM
  explanations → incident reports, plus an isolated claim-verification surface and a gated research protocol.
- Architecture (actual): Next.js UI (`/api/*` → :8001) → FastAPI `/api/v1` (9 routes) → E2 detector (default-off
  RAG/LLM/verify flags) → session-only frontend state (no server DB). Details: `IMPLEMENTATION_AUDIT.md`.
- Branch: `feature/claim-verification` | HEAD: `2625aaf2e8065798cc83f408344180b26689ea4e`
  (re-verified 2026-11-07; previous snapshot recorded `2dc68d1` — superseded by the later D013 commit).
- Last verified checkpoint: post-commit integrity audit (3-commit chain `0deb402` → `69c1b36` → `2dc68d1`).
  Last verified snapshot of the working tree: no modified tracked files, empty staging area, five newly created
  audit files untracked (`PROJECT_STATE.md`, `IMPLEMENTATION_AUDIT.md`, `RESEARCH_AUDIT.md`,
  `DECISIONS_AND_GATES.md`, `HANDOFF_LOG.md`), plus the two intentionally excluded asset directories
  (`frontend/public/Video/`, `frontend/test-results/`) still untracked. Re-check live `git status` before
  future work — this snapshot may be stale.
- P0 backup: `C:\Users\Admin\Desktop\threatweave-p0-20261013-235717\` (+ manifest + robocopy log).

## Component status (evidence-backed)

| Component | Status |
|---|---|
| E2 detector serving (60 feats, OP-A `0.521919…`) | DONE, frozen, hash-verified (`559FDB30…`) |
| Backend 9 routes + contracts | DONE (verify route runtime unclaimed) |
| Frontend + server PDFs (session-only history by design) | DONE (recorded build/manual runs) |
| Retrieval + benchmark gate (P@5 .253/R@5 .60/MRR@5 .536 v1) | DONE as regression control; NOT validated (0/42 labels) |
| Lexical verifier (default-off) + guards + 92-test batch | DONE as behavior; NO performance claim |
| Guard Track A (n=55, unsafe-accept 0.0) | DONE as description; NOT safety evidence |
| NLI verifier / support score / thresholds / annotations / stats / manuscript | NOT STARTED (correctly gated) or ABSENT (literature, paper) |

## Tests actually executed (recorded, not re-run here)

- 44-test verifier batch (offline, `HF_HUB_OFFLINE=1`): 44 passed — session 2026-10-13.
- 92-test Commit-2 batch (11 files incl. helpers): 92 passed, exit 0 — session 2026-10-13/14.
- 15-test verify/policy batch: 15 passed (×3 runs incl. post-correction) — same session.
- Guard Track A + RAG benchmark reruns to `%TEMP%`: byte-identical to committed reports.
- Full backend suite / automated browser E2E: NOT run (integration env-block recorded; E2E specs unexecuted).

## Blockers / known defects

- Annotations 0/42; reviewer decision #5 PENDING (register text; see decision-recording note below); NLI smoke BLOCKED (weights absent, acquisition unauthorized).
- **Decision recording 2026-11-07 (documentation only; provenance corrected 2026-11-07):** recorded after an
  **AI-assisted review** (not mentor review) of the one-page sheet
  (`RQ1-MENTOR-DECISION-SHEET-PROPOSED-PICKS.md`) — RQ1-NLI acceptance criteria **AUROC ≥ 0.70, lower 95%
  confidence bound > 0.50, Cohen's κ ≥ 0.60** (κ scoped to the proposed RQ1-NLI criterion; values unchanged;
  criteria, not results), 60-window reallocation (~20 calib incl. 10 pilot + 40 test), the #5 second-reviewer
  arrangement (100% overlap, non-author), the dated manuscript baseline (`Harshil_Thakkar_24aiml068.pdf`,
  SHA-256 `32489b5a…d976` — re-verified 2026-11-07), plus D-02/D-14/D-34/D-35 picks;
  **status of the criteria and of the score aggregation `max(ent) − max(contra)`: Researcher-adopted after
  AI-assisted review; mentor confirmation pending** (the real mentor approved neither); researcher
  methodological selections (score aggregation, bootstrap parameters **including the protocol-specified
  window-level cluster bootstrap**, **Cohen's κ-primary / Gwet's AC1-companion reliability reporting**,
  four-population reporting) recorded separately in `DECISIONS_AND_GATES.md` §6–§7. The other recorded
  entries (D-15, D-05, D-18, D-02, D-14, D-34, D-35) carry an earlier mentor-approval attribution not
  re-verified by this correction (flagged: `DECISIONS_AND_GATES.md` §9.4 flag 4).
  **Register rows #1–#10 unchanged by this pass (owner action pending); no gate overridden; no activity
  executed.** Mentor name/response wording/timestamp not supplied and not invented.
  *Phase 2 update (same date): the register now carries appended dated decision notes
  (rows #1–#10 preserved verbatim) — see `APPROVAL-REGISTER.md` "Dated decision notes — 7 November 2026" and
  `DECISIONS_AND_GATES.md` §9; reviewer identity/availability still unresolved; no activity authorized.*
- OP-B thresholds live only in sweep CSVs + code (needs versioned record; values frozen).
- `ARCHITECTURE.md` omits verify surface; `FRONTEND_VERIFICATION.md` + `MEMORY.md` describe a superseded stack — do not cite.
- No Docker/CI/CD; no automated E2E evidence; real-LLM run never done.

## Next steps (proposals — not authorized work)

No next task is currently authorized; the next task requires owner selection or explicit authorization. The
following are unresolved owner decisions, not approvals: `.gitignore` additions (`frontend/test-results/`,
`frontend/public/Video/`) — no `.gitignore` change without separate authorization; a versioned OP-B threshold
record — values stay frozen, with no threshold change or activation; annotation preconditions (#5 reviewer,
score definition). Boundaries preserved: no model acquisition, gated smoke tests, calibration, annotation, or
confirmatory analysis without the required explicit authorization and prerequisites; reviewer decision #5
remains `PENDING`; approval #10 remains conditional and documentation-only per the authoritative register.
Decisions recorded 2026-11-07 after AI-assisted review (researcher-adopted; mentor confirmation pending;
§ above; `DECISIONS_AND_GATES.md` §6) do **not** change this:
the next task still requires owner selection or explicit authorization, and the immediate owner actions are the
**register entries** for the recorded decisions (rows #5, #6, and new criteria entries) — none made by that pass.

## Research design state — TW-PV-01 (appended 2026-11-10)

`TW-PV-01 v1.0 — Researcher-approved design; mentor review pending; execution blocked by separate activity approvals.`

Protocol: `docs/reliability/claim-evidence-annotation/TW-PV-01_Predictor_Validity_Protocol_v1.0.md` ·
decision record: `DECISIONS_AND_GATES.md` §10 (D-PV-01) · register entry: `APPROVAL-REGISTER.md`,
"Researcher decision — 10 November 2026".

These are **five separate states** and must not be conflated:

| State | TW-PV-01 v1.0 |
|---|---|
| Research design adopted | **YES — researcher approved 2026-11-10 (design only)** |
| Mentor review completed | **NO — PENDING** (no mentor name, response, or timestamp exists) |
| External registration completed | **NO — NOT COMPLETED** |
| Experimental activity authorized | **NO — NONE**: annotation, sampling, model acquisition, smoke testing, implementation, calibration/threshold activation, confirmatory analysis and policy evaluation are all **NOT GRANTED** |
| Experimental activity executed | **NO — nothing executed; no predictor-validity results exist** |

This section changes no existing status, gate, or approval: register rows #1–#10, Requests 3 and 4, all
blockers, and `DRAFT-E` §E2/§E5 remain exactly as recorded elsewhere in this file and in
`DECISIONS_AND_GATES.md`.

## Research design state — RQ1-SEA-01 (appended 2026-11-11)

`RQ1-SEA-01 v1.0 — Researcher-approved integration of predictor validity into RQ1 as a secondary exploratory analysis; mentor feedback received; formal mentor confirmation pending; execution blocked by separate activity approvals.`

Amendment: `docs/reliability/claim-evidence-annotation/RQ1-SEA-01_Predictor-Validity-Secondary-Exploratory-Amendment.md`
· incorporated into `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` (Revision R4) as **§16** (appended) ·
decision record: `DECISIONS_AND_GATES.md` §11 (D-RQ1-SEA-01) · register entry: `APPROVAL-REGISTER.md`,
"Researcher decision — 11 November 2026" (PV-02).

These are **five separate states** and must not be conflated:

| State | `RQ1-SEA-01` v1.0 |
|---|---|
| Research design adopted | **YES — researcher approved 2026-11-11 (design/documentation only, secondary exploratory)** |
| Mentor feedback status | **RECEIVED and incorporated** — methodological feedback relayed in the researcher instruction dated 2026-11-11 (no mentor-authored artifact in the repository) |
| Formal mentor confirmation of the amendment | **NO — PENDING** (never described as mentor-approved) |
| External registration completed | **NO — NOT COMPLETED** |
| Experimental activity authorized | **NO — NONE**: sampling, annotation, model acquisition, Route L execution, smoke testing, data collection/instrumentation, calibration, threshold activation, Policy C/D, bootstrap/reliability statistics, confirmatory analysis are all **NOT GRANTED** |
| Experimental activity executed | **NO — nothing executed; no predictor-validity results exist** |

**Historical vs current:** the **`TW-PV-01` v1.0** design (10 Nov 2026) remains preserved unchanged as a
historical proposal — see the section above; **`RQ1-SEA-01`** is the current integration direction and
refines v1.0 prospectively (95th-percentile window aggregation, single parsimonious logistic model in
place of the M-A…M-D ladder, ±0.03 proposed equivalence margin, Route L requirement, interpretation
correction), documenting each difference rather than rewriting history. The amendment is **proposed and
documented, not settled**: it still requires **formal document reconciliation** plus formal mentor
confirmation. The **six-week primary RQ1/RQ2 critical path is unchanged** and must not acquire a
dependency on this secondary analysis; the Friday 20 November 2026 fallback is recorded in the amendment
(researcher-supplied 2026-11-11; verified absent from all existing schedule records).

This section changes no existing status, gate, or approval: register rows #1–#10, Requests 1–4, all
blockers, `DRAFT-A`…`DRAFT-E`, and the TW-PV-01 section above remain exactly as recorded.

## Links

- `IMPLEMENTATION_AUDIT.md` · `RESEARCH_AUDIT.md` · `DECISIONS_AND_GATES.md` · `HANDOFF_LOG.md`
- Authoritative gates: `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md`
- Contract: `API_CONTRACT.md` · Preservation: P0 backup dir + `P0-SHA256-MANIFEST.csv`

*Last verified update: 2026-10-14 (memory-system setup; source state unchanged).*
*Decision-recording update: 2026-11-07 (decision recording via AI-assisted review — provenance corrected 2026-11-07; documentation only; audit files touched only; no code, protocol, register-history, DRAFT, manuscript, or experiment artifact changed; no activity executed; no commit).*
