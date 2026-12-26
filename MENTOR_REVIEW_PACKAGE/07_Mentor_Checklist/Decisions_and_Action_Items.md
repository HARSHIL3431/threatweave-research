# Decisions and Action Items — ThreatWeave

**This file is deliberately a blank form.** The mentor's rulings are recorded
here verbatim when given; the project does not fill them in in advance.
Sections A–B record the *known open decisions* (as filed, status only);
section C is the milestone shortlist awaiting your ranking; section D is the
blank ruling record.

---

## A. Open decisions already on record (status only — not decided here)

| ID | Decision needed | Current status | Filed where |
|---|---|---|---|
| D1 | Second-reviewer annotation arrangement | **PENDING** | approval register #5 |
| D2 | NLI-weight acquisition for the semantic verifier | **BLOCKED** (weights absent; no acquisition authorised) | approval register #7 |
| D3 | Scope of the conditional documentation-only approval | **CONDITIONAL** | approval register #10 |
| D4 | Versioned OP-B threshold provenance record | **MISSING** — needs owner authorisation | `DECISIONS_AND_GATES.md` §1; `Validation_Plan_and_Blockers.md` V4 |
| D5 | Reconciliation of `detector_eval_p18/report.md` (validation+test pooled but labelled "test days") | **UNCORRECTED** | manuscript §10.4; `Validation_Plan_and_Blockers.md` V5 |
| D6 | Path to 8 day-clusters (expansion vs design change vs descriptive-only) | **UNMET** (3 clusters) | `DRAFT-E:13-19`; `Approval_Status.md` §4 |
| D7 | Whether the 6 screened-but-uncited papers join the bibliography | **OPEN** | `Relevant_Papers_Index.md` §B |
| D8 | `.gitignore` hygiene + P0-snapshot handling decision | **RECORDED 2026-10-14, uncommitted** | `HANDOFF_LOG.md` 2026-10-14 |
| D9 | Whether `PROJECT_STATE.md:13`'s stale HEAD (`2dc68d1…` vs actual `e3f42256…`) is corrected | **OPEN** — requires authorising an edit to an authoritative file | observed during packaging |

## B. Actions the user can take immediately (no research gate involved)

| ID | Action | Where | Note |
|---|---|---|---|
| A1 | Compile `ThreatWeave_Mentor_Draft_v4.tex` on Overleaf and record the outcome | `02_Main_Paper/OVERLEAF_INSTRUCTIONS.md` | pdfLaTeX, Bibliography = None; record page count + warnings + PDF hash |
| A2 | Apply the `\pth`→`\url` fix if appendix overfull boxes appear | same | re-hash the `.tex` afterwards; keep local and Overleaf copies identical |
| A3 | Work through `Mentor_Review_Checklist.md` and record rulings below | this file | items 1–14 |

## C. Milestone shortlist for the next milestone (unranked — mentor ranks)

1. Compile the manuscript (A1) — enables all format review.
2. Resolve approval #5 — unblocks the annotation chain (V2→V3→V9).
3. OP-B provenance record (D4) — closes the only provenance gap in the
   frozen decisions.
4. `detector_eval_p18` reconciliation (D5) — removes the one contradictory
   artifact from circulation.
5. Retrieval-label adjudication (DI-001) — converts the retrieval benchmark
   from synthetic to human-labelled.
6. Support-score definition study (RQ1/V6) — the research-critical step, but
   depends on #5/#7 sequencing.
7. Dataset expansion toward 8 day-clusters (D6) — the confirmatory-statistics
   precondition.

## D. Ruling record (blank — mentor completes)

| Date | Item (Q#/D#/A#) | Ruling (verbatim) | Conditions / owner | Review-by date |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |

*End of form. Nothing in sections A–C constitutes a decision; statuses were
read from the register and audit files on 2026-10-17 and must be re-verified
before acting.*
