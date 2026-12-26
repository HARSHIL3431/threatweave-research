# Validation Plan and Blockers — ThreatWeave (mentor package, 2026-10-17)

The study's validation is a **gated pipeline**: each step lists what it
requires, its current state, and the exact blocker. Nothing may be executed
out of order; nothing below is authorized by this document.

---

## 1. The gated pipeline (dependency order)

| # | Step | Requires | Current state | Blocker (exact) |
|---|---|---|---|---|
| V1 | Compile the manuscript (Overleaf, pdfLaTeX) | user/agent with Overleaf access | **NOT COMPILED** | no engine locally; no session accessible to the packaging agent |
| V2 | Second-reviewer annotation decision | mentor decision | **PENDING** | approval register **#5 PENDING** — blocks *all* annotation |
| V3 | Adjudicate 42 claim–evidence + 25 retrieval labels | V2 + annotator capacity | **0/42 and 0/25** | V2; DI-001 retrieval-label adjudication open |
| V4 | Versioned OP-B threshold provenance record | owner authorisation (documentation) | **MISSING** | no versioned record exists; values live in sweep CSVs + code + frozen decision table |
| V5 | Reconcile `detector_eval_p18` pooling artifact | owner correction (documentation) | **UNCORRECTED** | artifact silently pools validation+test (2,017,986 rows) while labelled "test days" |
| V6 | Define the support/risk score (RQ1) | V4 + design decision | **NO DEFINITION** | support score is `None` by design; risk bands frozen-as-data |
| V7 | Calibrate the score on separate data | V6 + DRAFT-C split (40 calib incl. 10 pilot / 80 test, fixed-seed, row-disjoint) | **NOT ESTABLISHED** | calibration gated; 30+30 floor unmet; no support-score definition |
| V8 | Validate NLI/semantic verifier (Track B readiness) | model weights | **BLOCKED** | approval **#7**: candidate selected, smoke test blocked on absent weights; acquisition unauthorised |
| V9 | Execute policy comparison (A1/A2 vs A3, C, D, placebo) | V3 + V7 + V8 | **NOT EXECUTED** | gated policies A3/C/D/placebo; no adjudicated labels |
| V10 | Real-LLM Track B guard/explanation evaluation | V8 + readiness decision | **NOT EXECUTED** | `LLM_GUARD_TRACK_B_EVALUATION_P1_25.md`: readiness BLOCKED |
| V11 | Confirmatory statistics (cluster-robust; 8-cluster rule) | V9 + 8 day-clusters + preregistration | **UNMET** | only 3 day-clusters exist; no external preregistration |
| V12 | Publication-readiness review | all of the above + compiled PDF | **NOT REACHED** | every upstream gate |

## 2. Current blocker summary (mentor-facing)

**Hard blockers (need a decision from you):**
1. **#5 PENDING** — second-reviewer annotation question. This single
   decision gates V2→V3→V9 (the entire reliability-measurement chain).
2. **#7 BLOCKED** — NLI weights absent; no acquisition authorised. Gates
   V8→V9→V10.
3. **#10 CONDITIONAL** — documentation-only; no smoke-test execution
   authorised despite the candidate being selected.
4. **Overleaf compilation** — the only non-research blocker; a user action
   (`02_Main_Paper/OVERLEAF_INSTRUCTIONS.md`).

**Structural blockers (need resources, not just permission):**
- 8-cluster confirmatory rule unmet (3 day-clusters) → dataset expansion or a
  design change, decided by the mentor;
- no calibrated signal exists (RQ1 is a research task, not a checkbox);
- 0/42 and 0/25 annotations require human hours after #5 resolves.

## 3. What is explicitly NOT blocked (may proceed under existing approvals)

- Documentation, packaging, manuscript revision, and static verification of
  numbers (approval #10's documentation-only scope) — **this package**.
- Recording the OP-B provenance narrative *if* the owner authorises it (V4 is
  documentation, but it changes a research-record artifact → owner decision).
- Mentor review, checklist completion, and decision recording
  (`07_Mentor_Checklist/`).

## 4. Re-verification rule

Any statement of the form "X is still blocked/approved" in this package was
true **as of 2026-10-17 against the register on disk**. Before acting on it,
re-read `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md` —
statuses may only change through an explicit recorded decision, never by
inference from this document.
