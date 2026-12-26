# Results and Limitations — ThreatWeave (mentor package, 2026-10-17)

Every limitation below is preserved deliberately: each one changes how a result
may be interpreted, and none may be edited away without an authorised change
record. Numbers are as verified in
`04_Evidence_and_Results/Numerical_Results_Summary.md`.

---

## 1. Dataset and split limitations

| # | Limitation | Evidence | Consequence for interpretation |
|---|---|---|---|
| L1 | **Single dataset** — all detector numbers come from CICIDS2017 (2,830,743 rows × 81 cols, 8 raw CSVs) | `data/combined/MANIFEST.json` | No cross-dataset or cross-year generalisation claim is possible; the manuscript states this (`DETECTOR_EVALUATION_REPORT.md` §8, D002) |
| L2 | **Global de-duplication before splitting** — 403,550 duplicate rows removed before the train/val/test split | `FINAL_ML_REPORT.md` §4 | The test set is idealised (near-duplicate flows cannot appear on both sides); stated as a caveat in the manuscript |
| L3 | **Chronological split** Monday-train / Tuesday-validation / Wednesday–Friday-test | `DETECTOR_EVALUATION_REPORT.md` §2 | Operationally realistic, but leaves a single validation day (see L7) |

## 2. Metric limitations

| # | Limitation | Evidence | Consequence |
|---|---|---|---|
| L4 | **Pooled metrics are DoS-dominated** — pooled E2 OP-A F1 0.6264 is driven by volumetric Hulk+DDoS days (~300K of ~416K attack flows); Wednesday and Friday-Morning OP-A F1 are 0.8355 and 0.0385 | `FINAL_ML_REPORT.md` §9–§10 | Pooled figures must never be quoted without per-day context; the manuscript prints both |
| L5 | **No confidence intervals, p-values, or effect sizes** anywhere in the detector evaluation | absence verified across `results.json`, `FINAL_ML_REPORT.md`, `analysis_summary.json` (N01–N28 audit) | All detector numbers are `DESCRIPTIVE ONLY`; no comparative or optimality inference is licensed |
| L6 | **Tiny-n partitions** — Thursday-Afternoon contains 36 attack rows of 241,859 (E2); OP-B recall 0.9167 with precision 0.0006 (F1 0.0013), ROC-AUC 0.9300 with PR-AUC 0.0034 | `FINAL_ML_REPORT.md` §10 | AUC values on this partition are base-rate artefacts; the manuscript flags them |

## 3. Validation and threshold limitations

| # | Limitation | Evidence | Consequence |
|---|---|---|---|
| L7 | **Degenerate Tuesday validation** — E2 OP-A F1 ≈ 0.000071 on the validation day; OP-B F1 0.1233 (precision 0.067) | `with_port/results.json` validation block; `analysis_summary.json` | OP-B thresholds rest on one near-degenerate day; the manuscript states this explicitly |
| L8 | **Thresholds are protocol-defined, not optimal** — OP-A is the contamination quantile of training scores; OP-B is max validation F1 with tie-break min FPR | `DECISIONS_AND_GATES.md` §1 | "Optimal" claims are prohibited; thresholds were selected before test inspection by design |
| L9 | **No calibrated signal exists** — the anomaly score is not a probability; support score is always `None`; risk bands 0.70/0.80/0.90 are frozen-as-data, never active | `CLAIM_VERIFICATION.md` §6–§7; `ml_service.py` | The central hypothesis cannot be tested until RQ1 produces a calibrated mapping |

## 4. Comparison-structure limitations

| # | Limitation | Evidence | Consequence |
|---|---|---|---|
| L10 | **E1 vs E2 is not a matched comparison** — port column removed before dedup changes the row sets (E1 pools 1,384,922 test rows, E2 1,596,226; unique totals 2,233,420 vs 2,520,967) | `FINAL_ML_REPORT.md` §4, §10 | Differences between E1/E2 columns must not be attributed solely to the port feature; the manuscript states this (Table 3 caption + following paragraph) |
| L11 | **Port shortcut** — PortScan PR-AUC 0.0324 (E1) → 0.5075 (E2), while at frozen operating points E2 PortScan recall is 0.1019 at OP-B (precision 0.2487) | `baseline_no_port/results.json`; `with_port/results.json` | E2's separability advantage on PortScan may reflect spurious feature reliance rather than better anomaly modelling — a core motivation for the risk-signal question |
| L12 | **Pooling conflict artifact uncorrected** — `detector_eval_p18/report.md` pools validation+test (2,017,986 rows) but labels it "pooled test days" (test-only F1 0.6264 vs pooled 0.5866) | `data/processed/analysis/detector_eval_p18/report.md`; arithmetic 421,760+1,596,226 | The manuscript uses test-only figures and discloses the conflict (§10.4); the artifact itself still needs an owner correction |

## 5. Evidence-scope limitations (research pipeline)

| # | Limitation | Evidence | Consequence |
|---|---|---|---|
| L13 | **Zero human annotation** — 0/42 claim–evidence labels, 0/25 retrieval labels adjudicated; approval #5 pending | `APPROVAL-REGISTER.md`; `CLAIM_VERIFICATION_AUDIT.md` | No reliability metric of any kind exists yet; RQ2 is blocked |
| L14 | **Retrieval benchmark uses synthetic labels** — v1/v2 fixtures (`rag_baseline_v1/v2.json`) are regression tripwires | fixture provenance (C16) | P@5/R@5/MRR values are `PRELIMINARY`, never quality claims |
| L15 | **Guard evidence is Track A synthetic only** — n=55 scored (57 cases), unsafe-acceptance 0.0, Wilson CI [0, 0.0989]; Track B (real-LLM) never executed | `guard_eval_report_v1.json`; `LLM_GUARD_TRACK_B_EVALUATION_P1_25.md` ("BLOCKED") | No statement about real-LLM behaviour is licensed |
| L16 | **Verifier is lexical, not semantic** — deterministic-lexical v1; repository documents it as "a baseline heuristic, not semantic proof"; NLI verifier not implemented/validated (#7 blocked on absent weights) | `CLAIM_VERIFICATION.md` §3, §5 | Claim-verdict evidence is structural, not entailment |
| L17 | **Confirmatory statistics not executable** — 8-cluster rule unmet (3 day-clusters); no preregistration | `DRAFT-E:13-19`; `DECISIONS_AND_GATES.md` §4 | Only descriptive analysis and (future) cluster-robust CIs are permitted; "significant" is prohibited |
| L18 | **Test executions are recorded, not re-verified** — 92/44/15-test batches and 12/12 score reproducibility are self-reported session records | `IMPLEMENTATION_AUDIT.md` §3; `HANDOFF_LOG.md` | Labeled `RECORD-ONLY` throughout this package |

## 6. Documentation limitations

- **The manuscript has not been compiled** — no engine exists locally, no
  Overleaf session was used; page count, log, and PDF inspection do not exist
  yet (`02_Main_Paper/OVERLEAF_INSTRUCTIONS.md`).
- **The literature gap is `PRELIMINARY`** — 15-paper convenience screening,
  pages 1–3 + last 2 inspected; not a systematic search
  (`05_Literature_Review/`).
- **Stale HEAD recorded in `PROJECT_STATE.md:13`** — the file cites
  `2dc68d1…`, the live verified HEAD is `e3f42256…`; the authoritative files
  were not modified during packaging, so this discrepancy remains visible on
  purpose.

*Nothing in this file weakens any measured number; it constrains what the
numbers mean. Removing any item above requires an authorised, recorded change.*
