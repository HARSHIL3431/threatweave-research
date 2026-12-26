# Mentor Review Checklist — ThreatWeave

For the mentor. Each item states what to examine, where the evidence lives,
and the specific question to answer. Statuses are pre-filled from the current
record so the checklist can be worked top-to-bottom. Items marked **[DECISION]**
need your ruling; none is pre-answered.

Companion files: `Questions_for_Mentor.md` (the five headline questions),
`Decisions_and_Action_Items.md` (where your rulings get recorded verbatim).

---

## A. Scientific framing

- [ ] **1. Research question clarity** — Is the RQ (calibrated detector-risk
  signal → explanation reliability, beyond retrieval/uncertainty policies)
  sufficiently narrow and testable as framed? Evidence:
  `01_Research_Overview/Proposed_Contribution_and_Research_Questions.md`;
  manuscript §4.2. **[DECISION]**
- [ ] **2. Literature-gap defensibility** — The gap rests on a 15-paper
  convenience screening (pages 1–3 + last 2) and is labelled PRELIMINARY. Is
  that acceptable for a mentor draft, and what systematic-search scope do you
  require? Evidence: `05_Literature_Review/`. **[DECISION]**
- [ ] **3. Novelty claims** — No novelty claim is made anywhere (recorded as
  UNVERIFIED). Confirm you agree with this posture, or specify what
  prior-art work would be needed. Evidence:
  `05_Literature_Review/Research_Gap_and_Novelty_Status.md`. **[DECISION]**

## B. Measurement validity

- [ ] **4. Detector comparison validity** — E1/E2 columns use different row
  sets (port removed before dedup: 1,384,922 vs 1,596,226 pooled rows) and
  are disclosed as not matched. Is that caveat sufficient, or must the
  ablation be re-run on a matched row set? Evidence:
  `04_Evidence_and_Results/Numerical_Results_Summary.md` §3.
  **[DECISION]**
- [ ] **5. Metric provenance** — Spot-check any number in
  `04_Evidence_and_Results/` against its primary source path (each row names
  one). Report any mismatch immediately; the package's credibility depends on
  this. **[VERIFY]**
- [ ] **6. Retrieval benchmark limitations** — Current P@5/R@5/MRR values use
  synthetic labels (regression-tripwire status, 0/25 adjudicated). Confirm
  they may remain in the manuscript only as regression controls.
  **[DECISION]**
- [ ] **7. Lexical verifier limitations** — The verifier is deterministic
  lexical ("a baseline heuristic, not semantic proof"); NLI is blocked (#7).
  Decide whether the manuscript's claim-verification section may stay at this
  fidelity or must be trimmed. **[DECISION]**

## C. Annotation, calibration, statistics

- [ ] **8. Annotation requirements** — 0/42 claim–evidence labels; schema and
  blinding approved (#1–#4); **#5 pending**. Decide the second-reviewer
  arrangement (this gates everything downstream). Evidence:
  `06_Methodology_and_Validation/Approval_Status.md`. **[DECISION — highest
  leverage]**
- [ ] **9. Calibration and abstention methodology** — No support-score
  definition exists; bands frozen-as-data. Approve (or amend) the RQ1
  calibration requirements in `Proposed_Methodology.md` §5 before any signal
  work begins. **[DECISION]**
- [ ] **10. Statistical validity and cluster requirements** — The confirmatory
  rule needs 8 day-clusters; only 3 exist. Choose: dataset expansion, design
  change, or descriptive-only outcome for now. **[DECISION]**
- [ ] **11. Real-LLM evaluation** — Track B never executed; #7 blocked on
  absent weights. Decide whether weight acquisition is permitted and under
  what conditions. **[DECISION]**

## D. Manuscript and package quality

- [ ] **12. Compilation and manuscript quality** — The manuscript is
  **NOT COMPILED** (no engine locally; no Overleaf session used). Compile per
  `02_Main_Paper/OVERLEAF_INSTRUCTIONS.md`, then review the rendered PDF
  (Tuesday row must read `0.0000 | 0.1233 | 0.0397 | 0.7344`; 9 tables inside
  margins; 28 references). **[ACTION — user/mentor]**
- [ ] **13. Approval decisions** — Work through the five decisions listed in
  `Approval_Status.md` §4 and record each ruling verbatim in
  `Decisions_and_Action_Items.md`. **[DECISION]**
- [ ] **14. Next authorized milestone** — After items 1–13, specify the single
  next milestone and its owner. The candidate list is in
  `Decisions_and_Action_Items.md` §C (unranked, for your ranking).
  **[DECISION]**

---

**Integrity reminders while reviewing** (so the review itself stays honest):

- Nothing in this package was compiled, executed, annotated, or calibrated to
  produce it; it is a documentation package over existing artifacts.
- The five authoritative audit files and the approval register were not
  modified; the git tree is clean and nothing was committed or staged.
- "Verified" in this package means *traced to a primary artifact on
  2026-10-17* — never "scientifically validated".
