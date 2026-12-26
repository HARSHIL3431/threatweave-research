# Questions for the Mentor — ThreatWeave

Five headline questions, each with the sub-questions that make it decidable
and the evidence to consult. **Not pre-answered** — the project's constraints
are documented, the rulings are yours.

---

## Q1. Is the research question sufficiently narrow?

> *Does a calibrated detector-risk signal improve cybersecurity explanation
> reliability beyond retrieval-quality and answer-uncertainty policies?*

Sub-questions for the mentor:
- Is "explanation reliability" the right primary outcome, or should the first
  milestone be detector-side (a validated risk mapping alone)?
- Is one dataset (CICIDS2017) acceptable for a first test, or is
  cross-dataset validation a precondition?
- Should the 8-cluster confirmatory requirement (currently 3 day-clusters)
  trigger dataset expansion now rather than later?

Evidence: `01_Research_Overview/Proposed_Contribution_and_Research_Questions.md`;
manuscript §4.2.

## Q2. Is the contribution defensible after reviewing the related work?

- Closest precedents: detector-confidence-gated LLM triage on the same
  dataset (Fernandez Saura 2026, FGCS); anomaly-gated action selection with
  faithfulness-scored narratives (CyberFluxAI 2026); adjudicated SOC
  claim-verification with repair (EFIR 2026).
- Given these, is the differentiator (*calibrated* risk signal → *explanation
  policy* → *adjudicated reliability* outcome) defensible — and what
  systematic-search scope would you require before any novelty language?
- Should the six screened-but-uncited papers be added to the bibliography?

Evidence: `05_Literature_Review/Relevant_Papers_Index.md`,
`Research_Gap_and_Novelty_Status.md`.

## Q3. What methodology or baselines are missing?

Current design: policies A1/A2 vs A3/C/D/placebo; claim-support accuracy at
matched coverage; abstention/coverage split; cluster-robust CIs.

- Is a human-baseline (analyst without tool) condition needed?
- Is a "retrieval-only, no verification" arm already sufficient as the lower
  bound, or is a null/echo-policy control required?
- Are the proposed calibration requirements (§5 of the methodology) sufficient
  before any risk-signal work?

Evidence: `06_Methodology_and_Validation/Proposed_Methodology.md`.

## Q4. Which research approvals must be resolved next?

The register currently stands: #1–#4, #6, #8, #9 approved; **#5 pending**
(blocks all annotation); **#7 blocked** (weights absent); **#10 conditional**
(documentation-only).

- Priority order for resolving #5, #7, #10?
- Who is the second reviewer for #5, and what overlap budget is realistic?
- Is NLI-weight acquisition permitted (#7), and under whose authority?

Evidence: `06_Methodology_and_Validation/Approval_Status.md` (register
re-read 2026-10-17).

## Q5. What should be prioritized for the next milestone?

Candidates (unranked, for your ranking — see `Decisions_and_Action_Items.md`
§C): compile the manuscript · resolve #5 · OP-B provenance record ·
`detector_eval_p18` reconciliation · retrieval-label adjudication (DI-001) ·
support-score definition (RQ1) · dataset expansion toward 8 clusters.

- Which single milestone, with which owner, by when?
- What is explicitly *out* of scope for that milestone?

---

*Record your rulings verbatim in `Decisions_and_Action_Items.md`. If a
question cannot be decided yet, record what evidence would make it decidable.*
