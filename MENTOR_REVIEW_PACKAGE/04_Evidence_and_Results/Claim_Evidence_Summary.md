# Claim–Evidence Summary — ThreatWeave (mentor package, 2026-10-17)

**Method:** every figure below was read from a **primary artifact** during the
2026-10-17 audits (read-only; no experiments, tests, or reruns were executed to
produce it) and re-consulted while assembling this package. Classification
system: **VERIFIED** (documented fact, cross-checked) · **DESCRIPTIVE ONLY**
(measured value, no inference) · **PRELIMINARY** (synthetic/recorded inputs) ·
**UNSUPPORTED** (not established; must not be claimed) · **BLOCKED** (gated).

Companion detail files (in the repository, not duplicated here):
`paper_audit_2026-10-17/claim_evidence_traceability_matrix.md` (29 claims,
C01–C29) and `paper_audit_2026-10-17/numerical_results_audit.md` (28 values,
N01–N28).

---

## 1. Verified implementation facts (`VERIFIED`)

| Fact | Value | Primary source | Interpretation | Limitation |
|---|---|---|---|---|
| Combined dataset | 2,830,743 rows × 81 cols (78 features), 8 raw CSVs, 403,550 duplicates | `data/combined/MANIFEST.json` | Describes the combined artifact | Not raw-dataset integrity |
| Split design | Monday train / Tuesday validation / Wed–Fri test; global dedup before split | `reports/FINAL_ML_REPORT.md`, `docs/reliability/DETECTOR_EVALUATION_REPORT.md` §1–§2 | Standard chronological split | Dedup-before-split idealises the test set (stated caveat) |
| E2 detector config | `with_port`, 60 feats, IF(100, 256, seed 42), contamination 0.10 | `data/processed/experiments/with_port/results.json` | Frozen primary detector | Single dataset |
| E2 thresholds | OP-A `0.5219193851693676` (contamination quantile); OP-B `0.4878500998020172` (max val F1, tie-break min FPR) | `results.json`, `DECISIONS_AND_GATES.md` §1 | Exact, frozen values | **OP-B provenance record missing** (values live in sweep CSVs + code only) |
| E1 reference config | `baseline_no_port`, 59 feats, contamination 0.001; OP-A `0.6576679754826764`, OP-B `0.48229628252383705` | `baseline_no_port/results.json`, decision record | Ablation reference; runtime serves E2 only | Same single dataset |
| Score semantics | `score = -score_samples()`; higher = more anomalous; decision `score >= threshold` | `ml_service.py:280-314`, `DETECTOR_EVALUATION_REPORT.md` §1 | Deterministic serving semantics | **Not a probability; not calibrated** |
| Retrieval corpus | 697 docs (222 techniques + 475 sub-techniques), MiniLM-L6-v2, 384-d, FAISS `IndexFlatIP` top-5 | `data/mitre/vectorstore/metadata.json` | Fixed evidence supply | Index provenance/freshness (DI-004) open |
| Verifier | deterministic-lexical v1, isolated `POST /verify-claims`, default-off (503) | `CLAIM_VERIFICATION.md` §3, §5 | Implemented behaviour | **"A baseline heuristic, not semantic proof"**; NLI not implemented/validated |
| Support score / risk bands | always `None`/`unavailable` by design; thresholds 0.70/0.80/0.90 frozen-as-data, never active | `CLAIM_VERIFICATION.md` §6–§7 | Correct gating | No calibrated signal exists |
| Approval register | #1–#4, #6, #8, #9 APPROVED; #5 PENDING; #7 candidate-selected/smoke BLOCKED; #10 CONDITIONAL documentation-only | `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md` (re-read during packaging — unchanged) | Current governance state | Must be re-checked before any gated activity |
| Repository state | branch `feature/claim-verification`, HEAD `e3f42256bb875e87be77b8064d6dc21a5a93b19e`, clean tracked tree | live `git rev-parse` / `git status` (read-only) | Matches reported hash | Remote freshness not checked (no push/fetch) |

## 2. Descriptive experiment results (`DESCRIPTIVE ONLY`)

Each row: metric → value → split → source → interpretation → limitation.

| Metric | Value | Experiment / split | Primary source | Interpretation | Limitation |
|---|---|---|---|---|---|
| E2 OP-A pooled F1 | 0.6264 (P 0.6265, R 0.6262) | E2 `with_port`, six test days pooled (1,596,226 rows) | `FINAL_ML_REPORT.md` §9; `DETECTOR_EVALUATION_REPORT.md` §3 | Contamination-frozen operating point | DoS-dominated; no CI; single dataset |
| E2 OP-A pooled FPR | 0.1316 | same | same | ~13 % of benign test traffic flagged | — |
| E2 OP-B pooled F1 / FPR | 0.5858 / 0.2565 | E2, pooled test | same | Validation-selected thresholds | 23–32 % of traffic flagged; recall partly indiscriminate |
| E1 OP-B pooled F1 / FPR | 0.6123 / 0.3179 | E1 `baseline_no_port`, pooled test | `FINAL_ML_REPORT.md` §9 | Ablation reference | **Different row set than E2** — not a matched comparison |
| E1 OP-A pooled F1 | 0.0005 | E1, pooled test | same | Contamination 0.001 collapses OP-A | Degenerate operating point |
| PortScan PR-AUC | 0.0324 (E1) vs 0.5075 (E2) | Friday-PortScan partition | `baseline_no_port/results.json` (`0.03239951715552811`), `with_port/results.json` (`0.5074917439259481`) | Separability depends critically on the destination-port feature ("port shortcut") | One partition; threshold-free only; at the frozen operating points E2 PortScan recall is 0.1019 at OP-B (precision 0.2487) and OP-A F1 is 0.0145 — the feature mainly improves ranking, not the frozen points |
| Tuesday validation F1 (OP-A) | 7.09e-05 (≈0) | E2, Tuesday validation (421,760 rows) | `with_port/results.json` validation block | Explains why OP-B exists | Degenerate; Patator nearly invisible |
| Tuesday validation OP-B F1 | 0.1233 (`0.12333957346183819`) | E2, Tuesday validation (selection-touched) | `data/processed/analysis/analysis_summary.json` (`opB.val.f1`) | Still degenerate-level precision (0.067) | Selection-touched: descriptive only |
| Tuesday validation PR-AUC / ROC-AUC | 0.0397 / 0.7344 | E2, Tuesday validation | `with_port/results.json:177,178` | ROC-AUC misleading under 2 % base rate | Same |
| Per-day E2 table | Wed/Thu×2/Fri×3 metrics | Six test partitions | `FINAL_ML_REPORT.md` §10 (cross-checked vs `DETECTOR_EVALUATION_REPORT.md` §4) | Values agree across reports | Thursday-afternoon n=36 (tiny-n); ROC-AUC 0.93 with PR-AUC 0.003 |
| Guard Track A unsafe-acceptance | 0.0, Wilson 95 % CI [0, 0.0989] | 55 scored synthetic cases (of 57) | `reports/llm_guard_eval/guard_eval_report_v1.json` | No unsafe acceptances observed | Synthetic only; **Track B never executed**; CI method from `LLM_GUARD_EVALUATION_PROTOCOL.md` (not printed in JSON) |
| Guard Track A benign-rejection | 0.05 [0.0089, 0.2361] | 20 benign scored | same | 1 false rejection | Small n |

## 3. Preliminary results (`PRELIMINARY` — synthetic or recorded inputs)

| Metric | Value | Source | Why preliminary |
|---|---|---|---|
| Retrieval v1 | P@5 0.2533 / R@5 0.6000 / MRR@5 0.5356 (17 cases, 15 evaluable) | `backend/tests/fixtures/rag_baseline_v1.json` | **Synthetic, non-adjudicated labels**; regression-tripwire status |
| Retrieval v2 | P@5 0.2625 / R@5 0.6250 / MRR@5 0.5177 (25 cases, 16 evaluable) | `rag_baseline_v2.json` | Same |
| 92/44/15-test batches | passed, exit 0 (sessions 2026-10-13/14) | `IMPLEMENTATION_AUDIT.md` §3, `HANDOFF_LOG.md` | **Recorded/self-reported** — not re-executed; full backend suite not run; browser E2E unexecuted |
| Saved-score reproducibility | 12/12 float32-exact; API == pipeline | `DETECTOR_EVALUATION_REPORT.md` §1/§7 | Recorded execution, not re-run |
| Literature gap | narrower after 15-PDF screening, still preliminary | `refinement_round/local_pdf_literature_screening.md` | Convenience sample; pages 1–3 + last 2 only; not systematic |

## 4. Unsupported claims (`UNSUPPORTED` — prohibited anywhere in the package)

- Novelty ("combining IF + RAG + LLM is novel") — no prior-art record exists to
  compare against (`RESEARCH_AUDIT.md` §1).
- Calibrated severity bands — documented **placeholders** only
  (`severity_service.py` note).
- Deployment/production readiness — explicitly prohibited
  (`IMPLEMENTATION_AUDIT.md` §5).
- Any claim that lexical verification constitutes semantic verification.

## 5. Blocked or untested hypotheses (`BLOCKED`)

| Item | Status | Gate |
|---|---|---|
| Central hypothesis (calibrated risk signal → explanation reliability) | Untested | No calibrated signal; no labels; policies gated |
| RQ1 (score-to-risk mapping validity) | Untested | Score definition + calibration gated |
| RQ2 (policy comparison under adjudicated labels) | Untested | 0/42 adjudications; A3/C/D/placebo gated |
| Real-LLM Track B guard/explanation evaluation | Not executed | `LLM_GUARD_TRACK_B_EVALUATION_P1_25.md`: "Readiness decision and evidence: BLOCKED" |
| Confirmatory inference (D vs C) | Not executable | 8-cluster rule unmet (3 day-clusters); preregistration absent |
| Runtime explanation grounding under a real LLM | Untested | `IMPLEMENTATION_AUDIT.md` §3/§5 (real-LLM paths untested) |

## 6. Preserved known defects (do not lose these)

### 6.1 Pooled-report conflict (C11 / N11)

`data/processed/analysis/detector_eval_p18/report.md` reports pooled OP-A F1
0.5866 / OP-B 0.5401 over **2,017,986 rows** labelled *"pooled test days"*.
Arithmetic proof: that total equals validation (421,760) **+** test
(1,596,226) — the artifact silently includes validation. The manuscript uses
the **test-only** figures (F1 0.6264) and discloses the conflict in §10.4.
**The defective artifact itself is still uncorrected** — an owner action item
(`07_Mentor_Checklist/Decisions_and_Action_Items.md`).

### 6.2 E1/E2 row-set caveat (C07)

E1 removes Destination Port **before** de-duplication, which merges more
duplicate vectors: E1 has 2,233,420 unique rows, E2 has 2,520,967. Therefore
pooled denominators differ — E1 pools **1,384,922** test rows, E2 pools
**1,596,226** (per-partition: Wednesday 573,272 vs 602,393; Friday–PortScan
105,728 vs 204,927; source `FINAL_ML_REPORT.md` §4, §10). E1 and E2 columns
are **not a matched-pair comparison**, and differences must **not** be
attributed solely to the port feature. The manuscript states this in the
Table 3 caption and the paragraph following it.

## 7. Values deliberately NOT reported (no source / gated)

| Item | Reason |
|---|---|
| Confidence intervals, p-values, effect sizes for detector metrics | None computed anywhere; confirmatory analysis gated (8-cluster rule unmet) |
| Calibration metrics (ECE, Brier) | No calibrated signal exists |
| Human-validated reliability, kappa, AUROC screen | 0/42 adjudications; #5 pending; 30+30 floor unmet |
| Real-LLM (Track B) results | Not executed |
| "Optimal threshold" claims | Thresholds are protocol-defined, not optimised on test data |
| Power analysis / sample-size justification | Planned only after pilot yield |

*Nothing in this file was recalculated or generated by new analysis; every
value is transcribed from the named primary artifact as audited on 2026-10-17.*
