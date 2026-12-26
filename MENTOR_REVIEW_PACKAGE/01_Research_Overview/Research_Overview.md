# ThreatWeave — Research Overview for Mentor Review

**Package date:** 17 October 2026 · **Repository:** `C:\Users\Admin\Desktop\demo`
**Branch:** `feature/claim-verification` · **HEAD:** `e3f42256bb875e87be77b8064d6dc21a5a93b19e`
**Manuscript:** `ThreatWeave_Mentor_Draft_v4.tex` — SHA-256 `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234`
**Manuscript status:** NOT COMPILED (no local LaTeX engine; no Overleaf session used)
**Study status:** documentation stage — the central hypothesis is **BLOCKED and untested**

---

## Executive summary (≈2-minute read)

Security operations centres (SOCs) increasingly rely on machine-learning anomaly
detectors and on language models to explain alerts to human analysts. Both
components can fail in ways that are hard to notice: a detector can be
miscalibrated or rely on a spurious feature, and a language model can produce a
fluent explanation that is not supported by its evidence. ThreatWeave is a
research prototype that chains a **frozen** unsupervised intrusion detector
(Isolation Forest on CICIDS2017) → **retrieval** over MITRE ATT&CK documents →
**LLM incident explanations** → **grounding validation and a lexical claim
verifier** → guarded output with abstention states.

The project's scientific question is deliberately still **open**:

> *Does a calibrated detector-risk signal improve cybersecurity explanation
> reliability beyond retrieval-quality and answer-uncertainty policies?*

**What exists today (implemented, engineering evidence):** a working detector
pipeline with frozen thresholds, a retrieval corpus and benchmark harness, an
isolated claim-verification surface (default-off), guard harnesses, a full
audit trail, and a structurally complete mentor manuscript with every number
traced to a primary artifact.

**What does not exist yet (scientific evidence):** any calibrated risk signal
(0 support-score definition), any human adjudication (0 of 42 claim–evidence
labels; 0 of 25 retrieval labels), any real-LLM evaluation (Track B never
executed), and any confirmatory statistics (8-cluster rule unmet — only three
day-clusters). Approval decision **#5 is PENDING** and blocks all annotation;
approval **#7 is BLOCKED**; approval **#10 is conditional and
documentation-only**.

**What we ask of the mentor:** confirm the research question is narrow enough,
judge whether the contribution is defensible against the screened related work
(gap status: **PRELIMINARY**), decide which approvals to resolve next, and
approve the next milestone. This package documents; it does not prove.

---

## 1. The cybersecurity problem

Network intrusion detection produces large volumes of alerts, and analysts must
decide which alerts matter, why, and what to do next. Two automation layers
have become common:

1. **ML anomaly detectors** that score traffic and raise alerts — but their
   scores are operating-point dependent, often uncalibrated, and can hinge on
   spurious features (this project demonstrates exactly such a case, §5 below).
2. **LLM-generated explanations** that summarise alerts in prose — but fluent
   prose is not evidence of correctness; answers can look well-sourced without
   being correct.

The result: explanations that analysts cannot audit. An incident report that
cites retrieved evidence can still be *grounded-but-wrong* — a failure mode the
locally screened literature now documents empirically.

## 2. Why evidence-grounded incident explanations matter

- **Trust and accountability:** incident reports feed response decisions and
  post-incident review; an unsupported claim can propagate into action.
- **Auditability:** if every claim in a report is linked to retrieved evidence
  and checked, a reviewer can verify the report instead of trusting it.
- **Known failure modes:** grounding and factual correctness have been shown to
  *decouple* in cybersecurity QA (SENTINEL-QA screening result, §5 of the
  literature index) — so measuring "retrieval worked" is not enough; claims
  themselves must be checked against evidence.
- **Human workload:** verification and abstention are cheaper than correcting a
  confidently wrong report.

## 3. ThreatWeave's proposed approach

Pipeline (as implemented; architecture is `VERIFIED` as code structure):

```
Frozen Isolation Forest (E2, 60 features)
        │  anomaly score (score = -score_samples; higher = more anomalous)
        ▼
MITRE ATT&CK retrieval (697 docs, MiniLM-L6-v2, FAISS top-5)
        │  evidence for explanation
        ▼
LLM incident explanation (default-off; grounding validation, 11 rules)
        │
        ▼
Claim extraction → lexical claim verification (v1) → abstention states (6)
        │
        ▼
Guarded output (guard harness; support score: always unavailable by design)
```

The **proposed scientific contribution** is not the pipeline itself (each
component class exists in prior work) but the *experimental test* of whether
conditioning the explanation policy on a **calibrated detector-risk signal**
improves **claim-level explanation reliability** relative to two comparator
policy families: retrieval-quality policies and answer-uncertainty policies.

## 4. CICIDS2017 and the detector setup

- **Dataset:** CICIDS2017 combined artifact — 2,830,743 rows × 81 columns
  (78 features) from 8 raw CSVs; 15-stage preprocessing; **Monday train /
  Tuesday validation / Wednesday–Friday test**; global deduplication before
  split (stated caveat: idealised test set). `VERIFIED` (`data/combined/MANIFEST.json`).
- **Primary detector (E2 `with_port`):** Isolation Forest (100 estimators,
  max 256 samples, seed 42), 60 features, contamination 0.10.
  OP-A threshold `0.5219193851693676` (contamination quantile of training
  scores); OP-B threshold `0.4878500998020172` (max validation F1 on Tuesday,
  tie-break min FPR). `VERIFIED` across experiment records and decision table.
- **Reference ablation (E1 `baseline_no_port`):** 59 features (destination
  port removed), contamination 0.001.
- **Score semantics:** `score >= threshold` ⇒ alert; the score is **not** a
  probability and is **not** calibrated. `VERIFIED`.
- **Known detector findings (descriptive only):** pooled test F1 0.6264 (OP-A)
  / 0.5858 (OP-B) for E2; E1 OP-B F1 0.6123; PortScan PR-AUC rises from 0.0324
  (no port) to 0.5075 (with port) — a documented **port shortcut**; Tuesday
  validation is degenerate at OP-A (F1 ≈ 0).

## 5. Role of retrieval, claim verification, and abstention

- **Retrieval** supplies ATT&CK-grounded evidence (697 documents: 222
  techniques + 475 sub-techniques). Its benchmark (P@5 0.253/0.263, R@5
  0.600/0.625, MRR@5 0.536/0.518 for v1/v2) runs on **synthetic labels** and is
  a **regression control only** — `PRELIMINARY`, not a quality claim.
- **Claim verification** decomposes generated text into claims and checks them
  against evidence. The implemented verifier is **deterministic-lexical v1** —
  documented as *"a baseline heuristic, not semantic proof."* Semantic (NLI)
  verification is specified but **not implemented or validated**.
- **Abstention** (6 states) lets the system refuse to answer when evidence is
  insufficient — implemented as behaviour, **not evaluated for quality**.
- **Support score / risk bands:** always unavailable by design; thresholds
  0.70/0.80/0.90 are frozen-as-data and **never active**.

## 6. The central research question (open, not a result)

> **Does a calibrated detector-risk signal improve cybersecurity explanation
> reliability beyond retrieval-quality and answer-uncertainty policies?**
> *(frozen at DRAFT-E:7–12; presented as a question; `BLOCKED` for testing)*

Sub-questions (as in the manuscript):
- **RQ1 (feasibility):** can an anomaly-score-to-risk mapping be defined,
  calibrated on separate data, and validated? — `BLOCKED` (no score definition;
  calibration gated).
- **RQ2 (measurement):** under human-adjudicated claim–evidence labels, how
  reliable are explanations under different evidence-acquisition policies
  (A1, A2, A3, C, D, placebo)? — `BLOCKED` (0/42 adjudications; A3/C/D/placebo
  gated).
- **RQ3 (descriptive):** measured characteristics of the frozen detector and
  offline harnesses? — `DESCRIPTIVE ONLY` (answered in the manuscript's results
  section).

## 7. What has actually been implemented or evaluated

**Implemented (engineering evidence, `VERIFIED` as code/records):**
- Detector serving (E2, frozen, hash-verified), 9 backend routes, frontend,
  session-only history, isolated `POST /verify-claims` (default 503), lexical
  verifier, abstention states, guard harness, retrieval index.
- Test batches recorded as passed: 92-test batch, 44-test verifier batch,
  15-test batch — **recorded/self-reported** sessions of 2026-10-13/14, not
  re-executed during documentation work.
- Reproducibility: saved scores == live inference (12/12, recorded).

**Evaluated descriptively (`DESCRIPTIVE ONLY` / `PRELIMINARY`):**
- Detector pooled and per-day metrics on the six test partitions (see §4).
- Retrieval benchmark on synthetic labels (regression-tripwire status).
- Guard Track A: n=55, unsafe-acceptance 0.0 (Wilson 95 % CI [0, 0.0989]) —
  **synthetic inputs only**.

**Not evaluated / not validated (correctly gated):**
- Real-LLM behaviour anywhere (Track B: **not executed, BLOCKED**).
- Explanation reliability with human labels (0/42).
- Support-score calibration; threshold activation; confirmatory statistics.

## 8. What remains unvalidated

| Item | Status |
|---|---|
| Central hypothesis (risk signal → explanation reliability) | `BLOCKED`, untested |
| Human claim–evidence annotation | 0/42 adjudicated |
| Retrieval label adjudication | 0/25 (42 pending records) |
| Support-score calibration | not established (no definition) |
| Real-LLM Track B evaluation | not executed |
| 8-cluster confirmatory rule | unmet (3 day-clusters) |
| Approval #5 (second reviewer) | `PENDING` |
| Approval #7 (NLI smoke) | `BLOCKED` (weights absent) |
| Approval #10 | `CONDITIONAL`, documentation-only |
| Semantic (NLI) verifier | not implemented/validated |
| Literature gap | `PRELIMINARY` (15-PDF convenience screening, not systematic) |
| Manuscript compilation | **NOT COMPILED** |

## 9. Why the contribution matters if the hypothesis is eventually supported

If a calibrated detector-risk signal were shown (under adjudicated labels and
pre-registered analysis) to improve claim-level explanation reliability beyond
retrieval-quality and uncertainty policies, it would give SOC tooling a
principled way to decide *when to explain, when to retrieve more, and when to
abstain* — using signals detectors already produce, rather than trusting either
the retriever or the model's self-confidence alone. **This package documents
the protocol and the bounded evidence that make that future test possible; it
does not claim the result.** All comparisons, calibration, and statistics
remain `PROPOSED`/`PLANNED`/`BLOCKED` per §6 of the methodology documents.

---

*Every numeric claim in this overview is traced to a primary artifact in
`08_Audit_and_Provenance/Source_Artifact_Manifest.md`. No experiment, test,
annotation, calibration, or statistical analysis was run to produce this
package.*
