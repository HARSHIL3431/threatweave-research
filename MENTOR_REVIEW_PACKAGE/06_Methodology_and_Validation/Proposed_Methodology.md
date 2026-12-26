# Proposed Methodology — ThreatWeave

**Status of every element below:** `PROPOSED`, `PLANNED`, or `BLOCKED` unless
explicitly marked as an executed, evidenced item. This document describes the
*designed* study; it does not convert any planned step into a completed one.
Sources: protocol stack `docs/reliability/claim-evidence-annotation/DRAFT-A…E`,
`DECISIONS_AND_GATES.md`, `RESEARCH_AUDIT.md` (all re-read during packaging).

---

## 1. Research questions and hypotheses

- **RQ (framing; `BLOCKED` for testing):** Does a calibrated detector-risk
  signal improve cybersecurity explanation reliability beyond
  retrieval-quality and answer-uncertainty policies?
- **H (directional, untested):** policies conditioned on a calibrated risk
  signal yield higher adjudicated claim-support rates at matched coverage than
  A1/A2 (open) and uncertainty-only policies.
- **RQ1 (feasibility):** anomaly-score→risk mapping definable, calibrated on
  separate data, validated? — `BLOCKED` (no definition exists).
- **RQ2 (measurement):** policy comparison under adjudicated labels —
  `BLOCKED` (0/42; gated policies).
- **RQ3 (descriptive):** frozen-detector/harness characteristics — answered
  `DESCRIPTIVE ONLY` in the manuscript.
- Preregistration: **not externally registered** (a requirement before any
  confirmatory claim).

## 2. Detector baselines and score semantics (`VERIFIED` configuration)

| Element | Specification (frozen) |
|---|---|
| Primary detector E2 | `with_port`, 60 features, IF(100, 256, seed 42), contamination 0.10 |
| Reference ablation E1 | `baseline_no_port`, 59 features, contamination 0.001 (E2-only at runtime) |
| OP-A thresholds | E2 `0.5219193851693676`; E1 `0.6576679754826764` — contamination quantile of training scores |
| OP-B thresholds | E2 `0.4878500998020172`; E1 `0.48229628252383705` — max validation F1, tie-break min FPR (Tuesday) |
| Score semantics | `score = -score_samples()`; higher = more anomalous; decision at `score >= threshold` |
| Score meaning | **Not a probability, not calibrated.** Any risk mapping built on it is `PROPOSED` (RQ1) |

## 3. Retrieval and explanation-policy baselines

| Policy ID | Description | Status |
|---|---|---|
| A1 | retrieval-only (current production path) | `OPEN` (implemented path; not compared) |
| A2 | retrieval + lexical claim verification | `OPEN` (implemented; not compared) |
| A3 | retrieval + semantic (NLI) claim verification | `BLOCKED` — NLI verifier not implemented/validated; approval #7 blocked on absent weights |
| C | placebo: equal-computation control (no risk signal) | `BLOCKED` (gated) |
| D | risk-conditioned policy (the proposal) | `BLOCKED` (gated; requires calibrated signal from RQ1) |
| placebos/uncertainty policies | answer-uncertainty-guided comparators (VICTOR-style generator-side signals) | `BLOCKED` (gated) |
| Retrieval index | 697 ATT&CK docs, MiniLM-L6-v2 384-d, FAISS top-5 | `VERIFIED` as components; benchmark `PRELIMINARY` (synthetic labels) |

## 4. Claim-level evidence annotation (`PLANNED`, gated by #5)

- **Schema (DRAFT-A, approved #1):** sentence-atomic claims; pair stances
  (SUPPORTS / CONTRADICTS / NOT_ENOUGH / INSUFFICIENT-CONTEXT style set as
  drafted) + 4 claim verdicts matching the implemented vocabulary.
- **Aggregation (DRAFT-A5, approved #2):** SUPPORTS-only → SUPPORTED;
  CONTRADICTS-only → CONTRADICTED; mixed → INSUFFICIENT_EVIDENCE +
  conflict_flag=true; neither → per-stance distinction.
- **Annotators/overlap (DRAFT-B, approved #3/#4):** qualifications, blinding,
  second-reviewer overlap with kappa — **decision #5 PENDING is exactly this
  question and blocks all annotation**.
- **Volumes:** 42 claim–evidence pairs and 25 retrieval labels currently
  unadjudicated; DRAFT-C plans 40 calibration (incl. 10 pilot) + 80 test,
  fixed-seed, row-level disjoint (planning-approved #6).
- **Zero labels exist today** — no reliability metric of any kind is
  computable.

## 5. Support-score calibration requirements (`BLOCKED`, RQ1)

Required before any policy D run:
1. A written **definition** of the support/risk score (currently the score is
   always `None` by design).
2. **Calibration on data separate from held-out evaluation** (DRAFT-C split),
   with the calibration method and band cut-points fixed in advance.
3. **Validity evidence** (e.g., reliability diagram/ECE on calibration data),
   with the 30+30 floor and AUROC-screen gate of DRAFT-D respected.
4. Explicit **activation approval** — thresholds 0.70/0.80/0.90 remain
   frozen-as-data and never active until then.
5. A **versioned OP-B provenance record** (currently missing: values live in
   sweep CSVs + code + frozen decision table only).

## 6. Abstention and risk-conditioned comparisons (`PROPOSED`)

- Abstention behaviour exists (6 states) but is **unevaluated**; coverage
  (answered vs abstained) must be reported separately from correctness.
- Comparison design: policies A1/A2 vs A3/C/D/placebo on the same adjudicated
  claim set; primary outcome = claim-support rate at matched coverage;
  secondary = abstention/coverage split, verified-actionability-style
  measures.
- Guard evidence carries over only as Track A synthetic (n=55, unsafe-accept
  0.0, Wilson [0, 0.0989]); **Track B (real-LLM) must be executed and
  recorded before any real-LLM statement**.

## 7. Evaluation metrics (planned set)

| Metric | Use | Status |
|---|---|---|
| Claim-support accuracy (4-verdict) | primary reliability outcome | `PLANNED` (needs labels) |
| Abstention/coverage split | honesty of the policy | `PLANNED` |
| Detector AUROC screen (SUPPORTED-vs-NOT) | gate for signal validity | `PLANNED` (gate: CI > 0.5) |
| Retrieval P@5 / R@5 / MRR@5 under human labels | retrieval-quality comparator | `PLANNED` (current values synthetic-only) |
| Unsafe-acceptance + benign-rejection with Wilson CIs | guard behaviour | Track A only (`DESCRIPTIVE ONLY`) |
| LLM-as-judge agreement stats | judge-panel sanity | `PLANNED` (precedent: κ=0.692 in EFIR) |

## 8. Statistical analysis (planned, gated)

- **Unit of inference = day-cluster** (cluster-robust CIs), because rows within
  a day are dependent; the confirmatory rule requires **8 day-clusters** —
  currently only 3 exist → **UNMET**, so no confirmatory inference is
  executable today.
- Kappa for inter-annotator agreement; AUROC with CI for the detector screen;
  Wilson intervals for proportions (the method used for Track A).
- **No p-values, effect sizes, or CIs for detector metrics may be reported**
  until the above gates are satisfied; power analysis planned after pilot
  yield (DRAFT-E).
- Any future confirmatory claim requires **preregistration** first.

## 9. Reproducibility and artifact provenance (`VERIFIED` as practice)

- P0 preservation snapshot with 46-file SHA-512/SHA-256 manifest (0
  mismatches, 2026-10-13) + frozen-detector regression tests; saved-score vs
  live-inference equivalence recorded (12/12).
- Every number in this package is traced to a primary artifact
  (`08_Audit_and_Provenance/Source_Artifact_Manifest.md`); the approval
  register is re-read before any gated activity; the five authoritative files
  are never modified by documentation work.

## 10. Limitations and competing explanations (must be ruled out by design)

Gains must not be attributable to (DRAFT-E:37-39): extra computation/retrieval
(placebo C controls this); answer-uncertainty alone (uncertainty policies are
comparators); spurious detector features (the port-shortcut finding, L11);
annotation artefacts (single-reviewer labels, #5 pending, κ unmeasured);
synthetic-input guard evidence (Track B required).
