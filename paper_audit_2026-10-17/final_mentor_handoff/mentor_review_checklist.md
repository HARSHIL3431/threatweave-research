# Mentor Review Checklist — ThreatWeave Mentor Draft v4 (2026-10-17)

Source: `ThreatWeave_Mentor_Draft_v4.tex`
SHA-256: `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234` (63,856 bytes)
Status of document: **UNCOMPILED — Overleaf compilation still required.**
Status of study: **NOT scientifically validated.**

> **Read this first:** every item below is *documentation status*, not experimental
> status. The manuscript is complete as a document; the research claim it frames is
> untested. The two must not be conflated.

---

## 1. Research question and claimed contribution

- [ ] **RQ framed as a question, not a result.** §4.2 restates: *"Does a calibrated
      detector-risk signal improve cybersecurity explanation reliability beyond
      retrieval-quality and answer-uncertainty policies?"* — marked `BLOCKED` for
      testing (§1, O4).
- [ ] **Contribution claims are bounded.** The paper claims: a frozen, audited
      detector baseline (VERIFIED as configuration, DESCRIPTIVE ONLY as metrics); a
      documented evidence-grounding and lexical-verification pipeline (VERIFIED as
      harnesses); reproducible offline evaluation harnesses (VERIFIED as harnesses).
      It does **not** claim the RQ has been answered.
- [ ] **No novelty / deployment-readiness / calibrated-probability claim appears
      anywhere.** Confirmed by review of all 9 evidence-label sites + §4.1/§13.
- [ ] Ask the mentor: *is the contribution framing (system + harnesses + blocked-RQ)
      acceptable for a milestone submission, or must the RQ itself remain
      unanswered until gates clear?*

## 2. Literature-gap limitations

- [ ] §4.1 gap statement is labelled `PRELIMINARY` and separates five propositions;
      states explicitly that evidence for propositions 1–4 does **not** establish 5.
- [ ] Limitations acknowledged in-text: no PRISMA flow, no database-search record,
      screening is a **convenience sample of 15 local PDFs** (October 2026), absence
      from that sample is not absence from the field.
- [ ] The two closest overlaps (federated-IDS confidence-gated LLM+RAG on CICIDS2017;
      CyberFluxAI policy-gated anomaly scoring) are cited *inside the gap statement*,
      not buried.
- [ ] Six screened PDFs are recorded in `refinement_round/local_pdf_literature_screening.md`
      but not cited — mentor decision needed on whether to add them.
- [ ] Ask the mentor: *does a non-systematic screening suffice for this stage, or is a
      documented search protocol required before submission?*

## 3. E1/E2 unmatched row-set caveat

- [ ] Table 3 caption states the columns are computed on **different row sets** and
      are **not a matched-pair comparison**.
- [ ] The paragraph after the table gives the cause (Destination Port removed before
      dedup: E1 2,233,420 vs E2 2,520,967 unique rows), the denominators (E1
      1,384,922 vs E2 1,596,226 pooled test rows), and two per-partition examples
      (Wednesday 573,272 vs 602,393; Friday–PortScan 105,728 vs 204,927).
- [ ] It states differences must **not** be attributed solely to the port feature.
- [ ] Labelled `DESCRIPTIVE ONLY`; numbers traced to `FINAL_ML_REPORT.md` §§4, 10.
- [ ] Ask the mentor: *should Table 3 be split into two tables (one per model) to
      remove the comparison risk entirely?*

## 4. Test-only detector metrics and the disclosed pooled-report defect

- [ ] All detector metrics in §10 come from the six **test partitions**; train and
      validation are excluded from test claims (except the Tuesday row, explicitly
      marked "validation, selection-touched — descriptive").
- [ ] §10.4 discloses the pooling conflict: `data/processed/analysis/detector_eval_p18/
      report.md` labels a **validation+test** pooled summary (2,017,986 rows) as
      "pooled test days" — arithmetic proof: ΔFN+ΔTP = 9,152 attacks and ΔFP+ΔTN =
      412,608 benign = 421,760 = the recorded validation size added to the 1,596,226
      test rows.
- [ ] **Open repository defect:** that artifact itself is still uncorrected (out of
      scope for this documentation round). Mentor should assign an owner.
- [ ] Tuesday validation row corrected in v4 to source-true 4-dp values: OP-B F1
      **0.1233** (`analysis_summary.json:542`), PR-AUC **0.0397**
      (`with_port/results.json:177`), ROC-AUC **0.7344**
      (`with_port/results.json:178`).
- [ ] Ask the mentor: *is disclosing the defect in §10.4 sufficient, or must the
      mislabelled artifact be fixed before any external sharing?*

## 5. Retrieval labels and claim annotations still pending

- [ ] Claim–evidence annotations: **0 of 42 adjudicated.** The manuscript states this
      (§9.3, §13) and does not describe any semantic validation as complete.
- [ ] Retrieval relevance labels: **0 of 25 adjudicated**; retrieval benchmark scores
      in §10.6 are on **synthetic labels** and labelled `PRELIMINARY`.
- [ ] Approval #5 (peer/supervisor decision) remains **PENDING** — annotation cannot
      start until it is resolved.
- [ ] Ask the mentor: *this is decision #5 — the open peer question blocking all
      annotation. Can it be resolved at this meeting?*

## 6. Lexical verifier limitations

- [ ] The verifier is described in the manuscript exactly as the repository documents
      it: **a deterministic lexical heuristic — "a baseline heuristic, not semantic
      proof."**
- [ ] Semantic (NLI) verification is **specified but not implemented or validated**;
      the NLI verifier is explicitly not validated in the approval register.
- [ ] No passage describes lexical overlap as entailment/support.
- [ ] Ask the mentor: *should the paper drop the term "verification" for the lexical
      stage, or is the in-text caveat sufficient?*

## 7. Missing calibration and real-LLM Track B evidence

- [ ] **Support-score calibration: not established.** Anomaly scores are never
      described as calibrated probabilities (§10.1, §12 confirmed).
- [ ] **Real-LLM Track B: not executed.** All LLM-output results are Track A
      (offline/synthetic); the manuscript labels them as such.
- [ ] **8-cluster rule unmet** (only three day-clusters) → no confirmatory statistical
      inference is reported anywhere; §13 records this as `BLOCKED`.
- [ ] **OP-B provenance record: missing**; smoke gate #7 **BLOCKED** on absent
      weights; approval #10 is **conditional, documentation-only**.
- [ ] Ask the mentor: *sequence the unblocked path — resolve #5 → adjudicate 42 labels
      → versioned OP-B threshold record → reconcile detector_eval_p18 → calibrate
      support score → Track B?*

## 8. Compilation and layout status

- [ ] **UNCOMPILED — Overleaf compilation still required.** No local engine exists;
      no Overleaf access existed for this agent; no compile was claimed.
- [ ] Source-level static checks all pass (v4): environments 28/28, braces 487/487,
      28 citation keys ↔ 28 bibitems (0 unresolved/uncited), 18 labels (0 undefined),
      9 tables column-consistent, no unescaped specials, self-contained.
- [ ] Known layout risks to inspect on first compile: unbreakable `\\texttt` paths in
      the appendix provenance table (overfull boxes; documented fix
      `\\newcommand{\\pth}[1]{\\url{#1}}`), dense `p{}` tables in §3.6/§5/§9.
- [ ] Exact compile steps recorded in `final_mentor_handoff/final_compilation_report.md`
      §3 (pdfLaTeX, single file, Bibliography = None).
- [ ] Ask the mentor: *confirm who performs the compile and who records the page count
      and warning list back into this folder.*

## 9. Research approvals that remain pending or conditional

Source: `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md` (re-read
this round; **unchanged** — no status was altered by any documentation task).

| # | Status | Consequence if unresolved |
|---|---|---|
| 5 | **PENDING** (peer/supervisor question open) | No annotation may start |
| 7 | **BLOCKED** (candidate selected; smoke test blocked on missing weights) | No bounded smoke test |
| 10 | **CONDITIONAL**, documentation-only | No acquisition authorized; bounded offline smoke only |
| — | Pilot NOT started; NLI verifier NOT validated; no thresholds activated | — |
| — | 0/42 claim–evidence annotations; 0/25 retrieval labels | No validated reliability claim |
| — | 8-cluster rule unmet (3 day-clusters) | No confirmatory statistics |
| — | Support-score calibration not established; Track B not executed | RQ remains `BLOCKED` |

---

## Documentation completion vs. scientific validation

| Dimension | Status |
|---|---|
| Manuscript document (v4, evidence-labelled, source-traced) | **COMPLETE** (uncompiled) |
| Static LaTeX/citation/number consistency | **COMPLETE** (source-level only) |
| Literature screening (15/15 local PDFs) | **COMPLETE** (convenience sample, not systematic) |
| Approval compliance for this round | **COMPLIANT** (documentation only) |
| The central hypothesis | **BLOCKED — untested** |
| Claim–evidence annotation | **0/42 — not started** |
| Support-score calibration | **NOT ESTABLISHED** |
| Real-LLM Track B | **NOT EXECUTED** |
| Publication readiness | **NO** |
| Mentor-review readiness | **YES, with the caveats above** (after first compile or explicit UNCOMPILED flag) |

**Bottom line for the mentor:** the document is ready to be reviewed as a
documentation-stage draft. Nothing in it demonstrates that a calibrated
detector-risk signal improves explanation reliability — that question is recorded,
bounded, and gated, not answered.
