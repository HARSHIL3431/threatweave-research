# Approval Status — ThreatWeave (exact register state, re-read 2026-10-17)

**Source of truth:** `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md`
— re-read in full during packaging; **unchanged** from the state recorded in
the audit files (verified: the file is tracked in git and the working tree is
clean). This document reproduces that state for the mentor; it grants nothing.

Register header, verbatim in substance: decisions **#1–#4, #6, #8, #9
APPROVED** by the researcher; **#5 PENDING** (peer/supervisor question open);
**#7** candidate selected, smoke test **BLOCKED** on missing weights;
**#10 CONDITIONAL** approval for a bounded offline smoke test (documentation
edit only — no acquisition authorised). Pilot **NOT started**; NLI verifier
**NOT validated**; **no thresholds activated**.

---

## 1. Decision table (as recorded)

| # | Decision | Status | What it means operationally |
|---|---|---|---|
| 1 | Annotation schema + label definitions (Draft A) | **APPROVED** | Pair stances + 4 claim verdicts as drafted; without it no annotation may start |
| 2 | Claim segmentation + aggregation rules (Draft A5) | **APPROVED** | Sentence-atomic; SUPPORTS-only→SUPPORTED, CONTRADICTS-only→CONTRADICTED, mixed→INSUFFICIENT_EVIDENCE + conflict flag |
| 3 | Annotator qualifications (Draft B) | **APPROVED** | Qualification requirements as drafted |
| 4 | Blinding + kappa proposal (Draft B) | **APPROVED** | Blinding scheme and agreement statistic as drafted |
| 5 | Second-reviewer overlap / annotation execution | **PENDING** | **Blocks all annotation** (42 claim–evidence pairs + 25 retrieval labels); a peer/supervisor question is open |
| 6 | Sampling plan (Draft C: 40 calibration incl. 10 pilot / 80 test, fixed seed, row-disjoint) | **APPROVED (planning only)** | Plan may be used; it does not authorise execution of calibration |
| 7 | NLI/semantic verifier smoke test | **BLOCKED** | Candidate verifier selected; smoke test blocked on absent model weights; no acquisition authorised |
| 8 | Detector AUROC screen gate (Draft D: CI > 0.5) | **APPROVED** | Gate definition only; the screen itself is not executed |
| 9 | Track A guard evaluation record | **APPROVED** | Synthetic-input Track A (n=55, unsafe-accept 0.0, Wilson [0, 0.0989]) recorded |
| 10 | Bounded offline smoke test | **CONDITIONAL** | Documentation-edit scope only (this package's scope); no test execution, no acquisition |

## 2. Pipeline state tied to the register

| Item | State (2026-10-17) |
|---|---|
| Human claim–evidence annotations | **0 of 42** adjudicated |
| Retrieval labels | **0 of 25** adjudicated (42 candidate records pending) |
| Eight-cluster confirmatory requirement | **Unmet** — 3 day-clusters recorded |
| Support-score calibration | **Not established** (no score definition exists) |
| Real-LLM Track B | **Not executed** (readiness decision: BLOCKED) |
| OP-B threshold provenance record | **Missing** (no versioned record) |
| Pilot annotation | **Not started** |
| NLI verifier | **Not validated** (weights absent) |
| Thresholds / risk bands | **Frozen as data; never activated** |
| Central research hypothesis | **BLOCKED and untested** |

## 3. Authorised vs unauthorised activities (current)

**Authorised (existing approvals only):** documentation and packaging work
within #10's conditional scope; use of approved protocols for planning;
recording and auditing.

**NOT authorised (each requires its own explicit decision):** annotating
claims or adjudicating evidence (#5 pending); acquiring NLI weights or running
the #7 smoke test; activating any threshold or risk band; executing Track B;
running calibration; executing policy comparisons (A3/C/D/placebo); any
confirmatory statistics; any experiment, benchmark, or test run; any change to
the five authoritative audit files or the register itself.

## 4. What the mentor is asked to decide

1. **#5** — resolve the second-reviewer annotation question (the single
   highest-leverage decision; gates the whole measurement chain).
2. **#7** — decide whether NLI-weight acquisition may proceed (and how), or
   keep the semantic-verifier arm closed.
3. **#10** — confirm the conditional scope remains documentation-only, or
   extend it (each extension needs its own record).
4. **8-cluster rule** — decide between dataset expansion, a design change, or
   accepting descriptive-only outcomes for the current data volume.
5. **V4/V5 owner actions** — authorise the OP-B provenance record and the
   `detector_eval_p18` reconciliation.

Decisions are to be recorded verbatim in
`07_Mentor_Checklist/Decisions_and_Action_Items.md` (deliberately left blank).
