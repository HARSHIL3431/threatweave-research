# Numerical Results Summary — ThreatWeave (mentor package, 2026-10-17)

**Scope:** the numbers exactly as they appear in the authoritative manuscript
(`ThreatWeave_Mentor_Draft_v4.tex`), each traced to a primary artifact as
audited 2026-10-17. No value here was recomputed, recalculated, or newly
analysed for this package. Status vocabulary: **CHECKED-PRIMARY** (read from
the original result file), **CHECKED-CROSS** (corroborated in a second
artifact), **RECORD-ONLY** (present only as a recorded execution/claim in
project logs), **CONFLICT** (artifacts disagree), **NOT-VERIFIABLE** (source
absent).

---

## 1. Manuscript-number verification (values as printed in v4)

| Manuscript location | Value as printed | Primary source (exact value) | Status |
|---|---|---|---|
| Table 1, dataset | 2,830,743 × 81; 78 features; 8 raw CSVs | `data/combined/MANIFEST.json` | CHECKED-PRIMARY + CROSS |
| Table 1, E2 config | 60 features, contamination 0.10, OP-A 0.521919…, OP-B 0.487850… | `with_port/results.json`, `DECISIONS_AND_GATES.md` §1 | CHECKED-PRIMARY + CROSS |
| Table 1, E1 config | 59 features, contamination 0.001, OP-A 0.657668…, OP-B 0.482296… | `baseline_no_port/results.json`, decision table | CHECKED-PRIMARY + CROSS |
| Table 3 pooled, E2 OP-A | F1 0.6264 (P 0.6265, R 0.6262), FPR 0.1316 | `FINAL_ML_REPORT.md` §9 (`0.626395…`, `0.131602…`) | CHECKED-PRIMARY + CROSS |
| Table 3 pooled, E2 OP-B | F1 0.5858, FPR 0.2565 | `FINAL_ML_REPORT.md` §9 | CHECKED-PRIMARY + CROSS |
| Table 3 pooled, E1 OP-B | F1 0.6123, FPR 0.3179 | `FINAL_ML_REPORT.md` §9 | CHECKED-PRIMARY + CROSS |
| Table 3 pooled, E1 OP-A | F1 0.0005 | `FINAL_ML_REPORT.md` §9 (`0.000501…`) | CHECKED-PRIMARY + CROSS |
| Table 4, PortScan PR-AUC | 0.0324 (E1) vs 0.5075 (E2) | `baseline_no_port/results.json` (`0.03239951715552811`); `with_port/results.json` (`0.5074917439259481`) | CHECKED-PRIMARY |
| Table 5, Tuesday (E2 OP-B) | F1 **0.1233**, PR-AUC **0.0397**, ROC-AUC **0.7344** | F1: `analysis_summary.json` (`0.12333957346183819`); PR-AUC/ROC-AUC: `with_port/results.json:177-178` (`0.0396908…`, `0.7343633…`) | CHECKED-PRIMARY + CROSS |
| Table 6 retrieval | v1 P@5 0.2533 / R@5 0.6000 / MRR@5 0.5356; v2 0.2625 / 0.6250 / 0.5177 | `backend/tests/fixtures/rag_baseline_v1.json`, `rag_baseline_v2.json` | CHECKED-PRIMARY (synthetic labels) |
| Table 7 guard Track A | n=55 scored (57 cases); unsafe-acceptance 0.0, Wilson CI [0, 0.0989]; benign-rejection 0.05 [0.0089, 0.2361] | `guard_eval_report_v1.json`; CI method `LLM_GUARD_EVALUATION_PROTOCOL.md` §4 (not printed in JSON) | CHECKED-PRIMARY + CROSS |

## 2. Per-day test metrics (manuscript Table 5 sources)

Six chronological test partitions, transcribed exactly from
`FINAL_ML_REPORT.md` §10 (per-day confusion matrices in
`analysis_summary.json`). **E2 (with port):**

| Partition | Total | Attack | OP-A F1 | OP-B F1 | OP-B Prec | OP-B Rec | OP-B FPR | PR-AUC | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Wednesday | 602,393 | 193,628 | 0.8355 | 0.7488 | 0.6347 | 0.9130 | 0.24889 | 0.8605 | 0.9493 |
| Thursday-Morning | 156,251 | 2,143 | 0.0117 | 0.0985 | 0.0521 | 0.8978 | 0.22711 | 0.0338 | 0.7677 |
| Thursday-Afternoon | 241,859 | **36** | 0.0029 | 0.0013 | 0.0006 | 0.9167 | 0.21546 | 0.0034 | 0.9300 |
| Friday-Morning | 173,035 | 1,953 | 0.0385 | 0.0259 | 0.0135 | 0.2878 | 0.23944 | 0.0183 | 0.6479 |
| Friday-PortScan | 204,927 | 90,255 | 0.0145 | 0.1445 | 0.2487 | 0.1019 | 0.24220 | **0.5075** | 0.6945 |
| Friday-DDoS | 217,761 | 128,013 | 0.6808 | 0.7738 | 0.7077 | 0.8535 | 0.50294 | 0.6541 | 0.6970 |
| Pooled (Table 3 row) | 1,596,226 | 416,028 | 0.6264 | 0.5858 | 0.4959 | 0.7157 | 0.25646 | — | — |

**E1 (no port):**

| Partition | Total | Attack | OP-A F1 | OP-B F1 | PR-AUC | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Wednesday | 573,272 | 193,622 | 0.0008 | 0.7419 | 0.8494 | 0.9467 |
| Thursday-Morning | 143,093 | 2,143 | 0.0000 | 0.0085 | 0.0225 | 0.6697 |
| Thursday-Afternoon | 190,835 | **36** | 0.0250 | 0.0012 | 0.0056 | 0.9347 |
| Friday-Morning | 158,851 | 1,416 | 0.0000 | 0.0240 | 0.0147 | 0.6891 |
| Friday-PortScan | 105,728 | 1,851 | 0.0000 | 0.0442 | 0.0324 | 0.7328 |
| Friday-DDoS | 213,143 | 128,013 | 0.0000 | 0.7693 | 0.6786 | 0.6954 |

Notes preserved with these numbers:
- Thursday-Afternoon contains only **36 attack rows** of 241,859 (E2) —
  OP-B recall 0.9167 with precision 0.0006 (F1 0.0013); ROC-AUC 0.9300 with
  PR-AUC 0.0034 is a base-rate artefact. The manuscript flags this tiny-n
  partition.
- PortScan separability: PR-AUC 0.0324 (E1) → 0.5075 (E2) shows the port
  shortcut in the *ranking* metric, while at the frozen operating points E2
  PortScan recall is only 0.1019 at OP-B (precision 0.2487) and OP-A F1 is
  0.0145.
- Row totals sum exactly to the pooled denominators: E1 1,384,922; E2
  1,596,226 (arithmetic re-checked during packaging).
- These are the same numbers printed in `DETECTOR_EVALUATION_REPORT.md` §4 —
  the manuscript table is consistent with both primary reports (the pooling
  conflict in §3 concerns a *different*, defective artifact).

## 3. Denominators and the preserved pooling conflict

**E1 vs E2 pooled denominators are different row sets** — the destination-port
column is removed **before** de-duplication, which merges more duplicate
vectors in E1:

| Partition | E1 rows (`baseline_no_port`) | E2 rows (`with_port`) |
|---|---|---|
| Wednesday | 573,272 | 602,393 |
| Thursday (morning + afternoon) | 333,928 | 398,110 |
| Friday (morning + PortScan + DDoS) | 477,722 | 595,723 |
| — of which Friday–PortScan | 105,728 | 204,927 |
| **Pooled test** | **1,384,922** | **1,596,226** |

Source: `FINAL_ML_REPORT.md` §4 + §10 (`E1 unique total 2,233,420; E2 unique
total 2,520,967`). Consequence, stated in the manuscript (Table 3 caption and
following paragraph): E1 and E2 columns are **not a matched-pair comparison**,
and differences must not be attributed solely to the port feature.

**Pooling conflict (CONFLICT, disclosed):**
`data/processed/analysis/detector_eval_p18/report.md` reports pooled OP-A F1
0.5866 / OP-B 0.5401 over 2,017,986 rows labelled "pooled test days" — but
2,017,986 = validation (421,760) + test (1,596,226), so validation rows are
silently included. The manuscript uses test-only figures and discloses the
arithmetic (§10.4). The defective artifact **remains uncorrected** in the
recorded state — owner action item in
`07_Mentor_Checklist/Decisions_and_Action_Items.md`.

## 4. Recorded-but-not-re-executed executions (`RECORD-ONLY`)

| Item | Recorded value | Where recorded | Caveat |
|---|---|---|---|
| Test batch 2026-10-13 | 92 passed, exit 0 | session handoff notes | Not re-executed during documentation work |
| Verifier batch 2026-10-14 | 44 passed (3 skipped: 1 FAISS index rebuild, 2 ML-service, optional env) | session handoff notes | Same |
| Late test batch 2026-10-14 | 15 passed | session handoff notes | Full backend suite not run |
| Saved-score reproducibility | 12/12 float32-exact; API == pipeline | `DETECTOR_EVALUATION_REPORT.md` §1/§7 | Recorded execution |
| Test-suite census (138 collectable) | 83 recorded pass / 4 skip / 3 recorded fail (116 total executed) | `IMPLEMENTATION_AUDIT.md` §3 | Counts derive from an earlier report; no suite run during documentation |

## 5. Correction history of manuscript numbers (provenance discipline)

Each correction was made against the **primary** artifact, never against a
summary:

1. E1 pooled OP-A F1: `0.0017` → **`0.0005`** (v2) — older
   `DETECTOR_EVALUATION_REPORT.md` rounding artefact; `FINAL_ML_REPORT.md`
   gives `0.000501…`.
2. Tuesday validation E2 OP-B F1: `0.1230` → **`0.1233`** (v4) — value in
   `DETECTOR_EVALUATION_REPORT.md:67` is zero-padded from a 3-dp table; the
   true value is `0.12333957346183819` (`analysis_summary.json`).
3. Tuesday validation PR-AUC: `0.0400` → **`0.0397`** (v3) — true value
   `0.0396908…` (`with_port/results.json:177`).
4. Tuesday validation ROC-AUC: `0.7340` → **`0.7344`** (v4) — true value
   `0.7343633…` (`with_port/results.json:178`), same 3-dp padding cause.

Diff evidence for the v3→v4 change (comment-stripped): exactly two cells differ
(`manuscript_diff_summary.md`, refinement round).

## 6. Values deliberately NOT reported (as printed nowhere in the package)

Confidence intervals for detector metrics · p-values / significance tests ·
effect sizes · power analysis · calibration metrics (ECE, Brier) ·
human-validated reliability / kappa / AUROC screen · any real-LLM (Track B)
number · any "optimal threshold" claim. Reasons: not computed, gated, or
unauthorized — see `Claim_Evidence_Summary.md` §7 and
`06_Methodology_and_Validation/Validation_Plan_and_Blockers.md`.
