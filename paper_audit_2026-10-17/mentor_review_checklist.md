# Mentor-Review Checklist — ThreatWeave mentor draft v2 (2026-10-17)

Purpose: what the mentor should look at, in priority order. The draft is
documentation-stage: it reports an implemented system and frozen measurements,
and it must not be read as a completed or validated study.

## A. Scientific framing (highest priority)

- [ ] **Research question (§2.2):** Is "Does a calibrated detector-risk
      signal improve the reliability of cybersecurity incident explanations
      beyond retrieval-quality and answer-uncertainty policies?" the right
      question for a first paper, given that no calibrated signal exists yet?
- [ ] **Gap statement (§4.1):** It is labelled PRELIMINARY because no
      systematic search exists. Accept the hedged wording, or commission a
      documented literature search before any novelty claim?
- [ ] **Objectives (§2.3):** Are O1–O4 scoped realistically for the
      available approvals and time? Should O4 (the hypothesis test) be moved
      entirely to a second paper?
- [ ] **Contribution framing:** the draft offers four auditable artifacts
      (frozen baseline, retrieval harness, guard harness, traceability
      protocol) and explicitly avoids a "novel combination" claim. Agree or
      revise?

## B. Evidence quality and results (§10)

- [ ] **Pooling conflict (§10.4):** test-only pooled F1 0.6264 vs.
      validation-inclusive artifact F1 0.5866. Confirm the draft's choice to
      use test-only figures and to disclose the defect.
- [ ] **Label discipline:** every result carries DESCRIPTIVE ONLY /
      PRELIMINARY labels. Any sentence the mentor reads as an effectiveness
      claim should be flagged for removal, not softened.
- [ ] **Per-day table (§10.2):** tiny-n partitions (infiltration n=36, SQLi
      n=21) and ROC-AUC/PR-AUC divergence are disclosed — is the level of
      detail appropriate for a mentor draft?
- [ ] **PortScan result (§10.3):** PR-AUC 0.03 → 0.51 wording — confirm the
      "port-feature dependence" framing is neutral enough and does not read
      as a generalization.
- [ ] **Guard numbers (§10.7):** 0.0 unsafe acceptance with Wilson upper
      bound 0.0989 on 55 synthetic cases — confirm the presentation prevents
      a "safety-proven" reading.

## C. Blocked and gated work (must not be violated)

- [ ] Approval **#5 (second reviewer) is PENDING** — no agreement statistics
      may be planned as imminent.
- [ ] Approval **#10 is CONDITIONAL, documentation-only** — no acquisition,
      installation, code change, threshold activation, pilot, calibration, or
      confirmatory analysis is authorized by this manuscript work.
- [ ] Approval **#7 smoke test is BLOCKED** (weights absent; acquisition not
      authorized).
- [ ] **0/42 claim–evidence adjudications; 0/25 retrieval label reviews** —
      no human-validated reliability claim anywhere.
- [ ] **8-cluster rule unmet** (3 day-clusters) — no confirmatory inference.
- [ ] **Real-LLM Track B not executed** — no real-model results claimed.
- [ ] Confirm the mentor agrees on the dependency-ordered roadmap in §14
      (fix documentation defects → adjudicate labels → define/calibrate score
      → authorize NLI verifier → real-LLM track → preregistered policy
      comparison).

## D. Methodology description (§5–§9)

- [ ] Detector freezing description (thresholds, score semantics, decision
      rule) matches the serving contract — confirm no wording implies a
      tunable or optimized threshold.
- [ ] Retrieval methodology (697-doc fixed index, top-5, no score threshold)
      is described accurately enough for reproduction from the text.
- [ ] Claim-verification section cleanly separates implemented behavior
      (lexical verifier, abstention states, default-off) from proposed
      mechanisms (NLI, support score, risk bands, policies A3/C/D/placebo).

## E. Citations and references

- [ ] All 19 references were verified against primary records on 2026-10-17
      (see `literature_verification_table.md`). Mentor should confirm the
      selection matches the intended venue and depth.
- [ ] Six entries are preprint-only; venue claims must be re-checked at
      submission time.
- [ ] ATT&CK version is not pinned in the corpus metadata — decide the
      citation/version policy.
- [ ] No source PDFs and no screening matrix exist locally; if the mentor has
      the screening matrix, it should be supplied for reconciliation.

## F. Manuscript-level quality

- [ ] Abstract, introduction, results, and conclusion are consistent in their
      claim strength (no upgrade of evidence labels in the abstract).
- [ ] Terminology consistency: "frozen detector", "recorded run",
      "synthetic fixture", "descriptive measurement".
- [ ] Placeholder fields to fill before any circulation beyond the mentor:
      author names, affiliations, corresponding email, ATT&CK version,
      dataset citation context as required by the venue.
- [ ] Appendix A metric definitions and Appendix C open checks reviewed for
      correctness.

## G. Deliberately absent (flag if the mentor expected them)

- [ ] No figures (no source diagram was available or verified; inventing one
      risked implying unimplemented behavior).
- [ ] No confidence intervals, p-values, effect sizes, or power analysis
      (none exist in the record; manufacturing them is prohibited).
- [ ] No BibTeX file (self-contained `thebibliography` used so that every
      citation resolves in Overleaf without auxiliary files).
- [ ] No deployment-readiness, production-accuracy, or safety-guarantee
      statements.
