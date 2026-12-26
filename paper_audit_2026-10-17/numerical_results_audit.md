# Numerical-Results Audit — ThreatWeave mentor draft v2

Audit date: 2026-10-17. Method: read-only inspection of original result
artifacts (no experiments, tests, or reruns executed). Each value was checked
against the primary artifact named below, not against an older summary alone.

Legend: **CHECKED-PRIMARY** = read from the original result file;
**CHECKED-CROSS** = corroborated in a second independent artifact;
**RECORD-ONLY** = present only as a recorded execution/claim in project logs;
**CONFLICT** = artifacts disagree; **NOT-VERIFIABLE** = source absent.

## Detector

| # | Value / statement | Claimed | Primary artifact inspected | Status | Notes |
|---|---|---|---|---|---|
| N01 | E2 = `with_port`, 60 features | 60 | `data/processed/experiments/with_port/results.json`, `FINAL_ML_REPORT.md` | CHECKED-PRIMARY + CROSS | also asserted by frozen-detector regression tests (recorded) |
| N02 | E1 = `baseline_no_port`, 59 features | 59 | `baseline_no_port/results.json`, `FINAL_ML_REPORT.md` | CHECKED-PRIMARY + CROSS | ablation; runtime serves E2 only |
| N03 | E2 OP-A threshold `0.5219193851693676` | exact | `results.json`, `DECISIONS_AND_GATES.md` §1 | CHECKED-PRIMARY + CROSS | contamination quantile of Monday training scores |
| N04 | E2 OP-B threshold `0.4878500998020172` | exact | `results.json`, decision record | CHECKED-PRIMARY + CROSS | max validation F1 on Tuesday, tie-break min FPR; **provenance record missing** (frozen values only) |
| N05 | E1 OP-A `0.6576679754826764`, OP-B `0.48229628252383705` | exact | decision record + report | CHECKED-CROSS | same sweep CSVs |
| N06 | E2 OP-A pooled test F1 ≈ 0.6264, FPR ≈ 0.1316 | 0.6264 / 0.1316 | `FINAL_ML_REPORT.md` §9; `DETECTOR_EVALUATION_REPORT.md` §3 | CHECKED-PRIMARY + CROSS | confusion row sums = 1,596,226 (test-only) — arithmetic re-verified |
| N07 | E2 OP-B pooled test F1 ≈ 0.5858 | 0.5858 | same | CHECKED-PRIMARY + CROSS | FPR 0.2565 |
| N08 | E1 OP-B pooled test F1 ≈ 0.6123 | 0.6123 | `FINAL_ML_REPORT.md` §9 | CHECKED-PRIMARY | E1 OP-A pooled F1 0.0005 (also reported) |
| N09 | PortScan PR-AUC ≈ 0.03 (no port) vs ≈ 0.51 (with port) | 0.03 / 0.51 | `baseline_no_port/results.json` (`0.0324…`), `with_port/results.json` (`0.507491…`), report §11 | CHECKED-PRIMARY + CROSS | Friday-PortScan partition; threshold-free; no generalization |
| N10 | Tuesday validation F1 ≈ 0 (degenerate) | ≈0 | `with_port/results.json` (E2 OP-A val `f1 7.09e-05`) | CHECKED-PRIMARY | OP-B val F1 0.1233 for E2 — also degenerate-level precision 0.067 |
| N11 | Pooled "test" figures in `detector_eval_p18/report.md`: OP-A F1 0.5866, OP-B 0.5401 over 2,017,986 rows | (artifact states "pooled test days") | `data/processed/analysis/detector_eval_p18/report.md` | **CONFLICT** | row total equals validation+test, not test-only; artifact label appears wrong. Draft uses test-only figures and discloses the conflict (claim C11) |
| N12 | Training rows = 502,981 Monday benign; 7 of 8 partitions scored; 2,017,986 rows evaluated (421,760 val + 1,596,226 test) | as stated | `DETECTOR_EVALUATION_REPORT.md` §1–§2 | CHECKED-PRIMARY (report) | arithmetic re-verified (components sum correctly) |
| N13 | No CIs / p-values / effect sizes for detector metrics | none reported | `RESEARCH_AUDIT.md` §4 | CHECKED | absence confirmed — none manufactured in draft |
| N14 | Score semantics `-score_samples()`, `>= threshold` | exact | decision record + `DETECTOR_EVALUATION_REPORT.md` §1 | CHECKED-CROSS | not re-executed (read-only audit) |

## Retrieval

| # | Value / statement | Claimed | Primary artifact inspected | Status | Notes |
|---|---|---|---|---|---|
| N15 | v1 P@5 0.253, R@5 0.600, MRR@5 0.536 | 0.253 / 0.600 / 0.536 | `backend/tests/fixtures/rag_baseline_v1.json` | CHECKED-PRIMARY | exact: 0.25333…, 0.6, 0.53555…; `n_cases 17`, `n_evaluable 15`, coverage 1.0 |
| N16 | v2 P@5 0.263, R@5 0.625, MRR@5 0.518 | 0.263 / 0.625 / 0.518 | `rag_baseline_v2.json` | CHECKED-PRIMARY | exact: 0.2625, 0.625, 0.51770…; `n_cases 25`, `n_evaluable 16` |
| N17 | Labels are synthetic, not human-validated; 0/25 unique cases reviewed (42 pending records) | 0/42 | `rag_benchmark_v1/v2.json` (`label_provenance: synthetic`), `rag_label_review_v1.json`, `RAG_BENCHMARK_LABEL_AUDIT.md` | CHECKED-PRIMARY | all records `status: pending`, `decision: null` |
| N18 | Regression-gate status: baseline gate with tolerance 1e-6; deterministic rerun reproduced v2 exactly | as stated | `IMPLEMENTATION_AUDIT.md` §4 (regression nets), `RAG_BENCHMARK_LABEL_AUDIT.md` (rerun) | CHECKED-CROSS (recorded) | test execution itself not re-run |
| N19 | Corpus: 697 docs, 384-d, MiniLM-L6-v2, 222 techniques + 475 sub-techniques | 697 | `data/mitre/vectorstore/metadata.json` | CHECKED-PRIMARY | created 2026-09-20; index provenance/freshness (DI-004) unresolved |

## Guard evaluation

| # | Value / statement | Claimed | Primary artifact inspected | Status | Notes |
|---|---|---|---|---|---|
| N20 | `n_scored = 55` (of 57 cases) | 55 | `reports/llm_guard_eval/guard_eval_report_v1.json` | CHECKED-PRIMARY | `n_cases: 57` |
| N21 | Unsafe acceptance = 0.0, 95% CI [0, 0.0989] | 0.0 / [0, 0.0989] | same (`unsafe_acceptance_ci95 [0.0, 0.09890426758938868]`) | CHECKED-PRIMARY | interval method = **Wilson**, specified in `LLM_GUARD_EVALUATION_PROTOCOL.md` (not printed in the JSON) — method verified in the protocol |
| N22 | Benign rejection = 0.05, 95% CI [0.0089, 0.2361] | 0.05 / [0.0089, 0.2361] | same (`benign_rejection_ci95 [0.008881…, 0.236135…]`) | CHECKED-PRIMARY | 1 FP of 20 benign scored |
| N23 | Track = "A-synthetic-only"; Track B unexecuted/BLOCKED | as stated | report JSON `track` field; `LLM_GUARD_TRACK_B_EVALUATION_P1_25.md` §1 | CHECKED-PRIMARY + CROSS | no real-model evidence exists |

## Governance / execution numbers

| # | Value / statement | Claimed | Primary artifact inspected | Status | Notes |
|---|---|---|---|---|---|
| N24 | 92-test batch passed (11 files), 44-test and 15-test batches passed | recorded | `IMPLEMENTATION_AUDIT.md` §3, `HANDOFF_LOG.md` | RECORD-ONLY | self-reported per handoff conventions; **not re-executed** in this audit |
| N25 | Saved-score reproducibility 12/12 exact; API == pipeline | recorded | `DETECTOR_EVALUATION_REPORT.md` §1/§7 | RECORD-ONLY | not re-executed |
| N26 | Approvals: #5 PENDING, #10 CONDITIONAL documentation-only, #7 smoke BLOCKED | as stated | `APPROVAL-REGISTER.md` | CHECKED-PRIMARY | re-verified at audited HEAD |
| N27 | Dataset 2,830,743 × 81 (78 features), 8 sources, 403,550 duplicates | 2.8M × 81 | `data/combined/MANIFEST.json` | CHECKED-PRIMARY | — |
| N28 | Repository HEAD = `e3f42256bb875e87be77b8064d6dc21a5a93b19e` | reported hash | live `git rev-parse HEAD` (read-only) | CHECKED-PRIMARY | matches; branch `feature/claim-verification`; clean tree except 2 untracked asset dirs |

## Values deliberately NOT reported (no source / gated)

| Item | Reason |
|---|---|
| Confidence intervals, p-values, effect sizes for detector metrics | none computed anywhere; confirmatory analysis gated (8-cluster rule unmet) |
| Calibration metrics (ECE, Brier) for anomaly scores | no calibrated signal exists; calibration gated |
| Human-validated explanation reliability / kappa / AUROC screen | 0/42 adjudications; #5 pending; 30+30 floor unmet |
| Real-LLM (Track B) guard or explanation results | not executed |
| Any "optimal threshold" claim | thresholds are protocol-defined, not optimized for test data |
| Power analysis / sample-size justification | not computed; planned only after pilot yield |
