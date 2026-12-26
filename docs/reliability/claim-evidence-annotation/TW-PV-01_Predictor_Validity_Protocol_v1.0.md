# TW-PV-01 — Predictor-Validity Protocol, Version 1.0

| Field | Value |
|---|---|
| Protocol ID | `TW-PV-01` |
| Version | **1.0** |
| Date | **10 November 2026** |
| Status | **PROPOSED — Researcher-APPROVED design; MENTOR REVIEW PENDING** |
| External registration | **NOT COMPLETED** |
| Activity authorization | **NONE** — this document authorizes no execution of any kind |
| Supersedes | nothing (first version) |
| Related decisions | `DECISIONS_AND_GATES.md` §10 (D-PV-01); `APPROVAL-REGISTER.md` "Dated decision notes — 10 November 2026" |

**Path note.** This protocol is stored under `docs/reliability/claim-evidence-annotation/`, the repository's
existing home for research-design protocols (`DRAFT-A`…`DRAFT-E`, `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md`,
`MODEL-ACQUISITION-CHECKLIST.md`). No `research/` directory exists in this repository; the preferred
`research/protocols/` path was therefore adapted to the existing structure rather than creating a parallel tree.

---

## 0. Status and provenance (read first)

- **Researcher decision: APPROVED, 10 November 2026** — adoption of the research design and methodology
  described below, as a **proposed protocol**.
- **Mentor review: PENDING.** No mentor has reviewed, commented on, or approved this protocol. No mentor
  name, response, or timestamp is recorded anywhere, because none was supplied. **This protocol must never be
  described as mentor-approved or mentor-reviewed.**
- **External registration: NOT COMPLETED.** `DRAFT-E-preregistration.md` is likewise "NOT REGISTERED
  externally"; TW-PV-01 adds no external registration.
- **Activity authorization: NONE.** Adoption of a design is not authorization to run it. Every activity gate
  that existed before this decision remains exactly as it was: annotation, sampling, model acquisition, smoke
  testing, implementation, calibration/threshold activation, confirmatory analysis, and policy evaluation are
  all **NOT GRANTED** (see §12).
- This file is **append-only in spirit**: future changes are recorded in §14 Change history, never by
  silently rewriting an earlier version.

---

## 1. Purpose and scope

### 1.1 Why this protocol exists

`DRAFT-E-preregistration.md` §E1 asks whether a **calibrated** ML detection-risk signal improves explanation
reliability, and freezes **Policy D** (detector-risk-conditioned policy) as **Blocked** — it "needs risk
calibration + validated support score" (§E2). Before any of that work can be considered, a prior, narrower
question must be settled honestly:

> Does the frozen detector's anomaly score carry **any** claim-level information about evidence-support
> difficulty at all?

If the answer is no, Policy D has no empirical premise and the entire risk-conditioned line should be
abandoned rather than engineered. TW-PV-01 is that premise check. It is a **predictor-validity study of an
existing frozen signal**, not a calibration study and not a policy evaluation.

### 1.2 In scope

- Association between the originating network window's frozen E2 anomaly score and adjudicated claim-level
  evidence-support outcomes (PV-RQ1).
- Incremental out-of-sample prediction contributed by that score beyond available non-detector signals
  (PV-RQ2).
- Documentation of the sampling, blinding, grouping, and estimation plan required to answer both (§9–§10).

### 1.3 Explicitly out of scope

- **No calibration.** The anomaly score is not converted to a probability of anything, malicious or
  otherwise, in this protocol or any derivative of it.
- **No threshold or risk-band work.** Frozen thresholds (E2 OP-A `0.5219193851693676`, OP-B
  `0.4878500998020172`) are untouched; the always-unavailable risk bands and the frozen-as-data
  0.70/0.80/0.90 values stay never-active. TW-PV-01 uses the **continuous raw score**, never a dichotomized
  or banded version of it.
- **No change to the frozen E2 detector** — model, features, preprocessing, thresholds, decision rule
  (`score >= threshold`), and score semantics (`-score_samples()`; higher = more anomalous) are unchanged.
- **No policy evaluation.** Policies A3, C, D and placebo remain blocked per `DRAFT-E` §E2. Nothing here
  unblocks them.
- **No new annotations, no sampling, no adjudication, no data collection** (§12).
- **No confirmatory analysis**, no bootstrap, no reliability statistics, no placebo runs.
- **No implementation.** No code, backend, frontend, model artifact, dataset, or experiment output is
  modified by this protocol's adoption.

---

## 2. Research questions

Both are **proposed** questions; neither has been investigated. No data have been assembled for either.

### PV-RQ1 — Association

> Is the originating network window's detector anomaly score associated with the probability that an
> explanation claim is not established by its available evidence?

### PV-RQ2 — Incremental predictive validity

> Does the anomaly score improve out-of-sample prediction beyond claim characteristics, retrieval relevance,
> evidence availability, and generator uncertainty?

**Naming note.** `PV-RQ1` / `PV-RQ2` are a **separate namespace** from the project's `RQ1` and `RQ2`
(`RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` §1: RQ1 = verifier-versus-human-label validation; RQ2 = policy
comparison / unsafe acceptance). Nothing in this protocol renumbers, redefines, or modifies RQ1 or RQ2. The
open divergence between the RQ1 protocol's RQ numbering and `ThreatWeave_Mentor_Draft_v4.tex` §4.2 is noted
in that protocol and remains **unchanged and visible** by this document.

---

## 3. Hypotheses

- **H1 (association):** Higher anomaly scores are associated with a higher probability of `CONTRADICTED` or
  `INSUFFICIENT` claims.
- **H2 (incremental validity):** Adding the anomaly score to a baseline model containing available
  non-detector signals improves out-of-sample predictive performance.

**These are hypotheses, not established findings.** No association has been estimated, no baseline model has
been fitted, no out-of-sample prediction has been made. Any future write-up must state them as hypotheses
until evidence exists, and must report null or adverse results with the same prominence as supportive ones.

---

## 4. Predictor definition

| Property | Definition |
|---|---|
| Symbol | `A_w` |
| Formula | `A_w = -score_samples(x_w)` for network window `w` |
| Source | the **frozen E2** Isolation Forest (`with_port`, 60 features, contamination 0.10, seed 42) |
| Semantics | anomaly score; **higher = more anomalous** |
| Type | continuous, uncalibrated |
| Thresholds | **none used** — no OP-A/OP-B dichotomization, no risk bands |

**Mandatory characterizations (all required, verbatim in intent):**

- This is **an anomaly score**. It is **not** a calibrated probability.
- It must **never** be called "probability of maliciousness", "risk probability", "attack probability", or
  any equivalent phrasing.
- It is an **uncalibrated rank-like quantity** produced by an unsupervised model trained on Monday benign
  traffic only; its numerical scale has no probabilistic interpretation.
- Using it as a **predictor** in a statistical model does not calibrate it, does not validate it, and does
  not activate it as a decision threshold.

**Reproducibility requirement:** every record must store the score value together with the detector artifact
identity (model SHA-256 `559fdb30…` per `DECISIONS_AND_GATES.md` §1 / corrected manifest), so that the score
is attributable to one frozen artifact and not to a future retrained one.

---

## 5. Outcome definition

The existing evidence-support ontology is **preserved unchanged** (register #1 schema; `DRAFT-A`;
register #2 aggregation rule A5).

### 5.1 Primary binary mapping

| Adjudicated support label | Primary binary mapping |
|---|---:|
| `SUPPORTED` | 0 |
| `CONTRADICTED` | 1 |
| `INSUFFICIENT` | 1 |
| `UNVERIFIABLE` | **Excluded from the primary binary analysis; reported separately** |

This mapping matches the already-approved binary AUROC population (register #8; `DRAFT-D` D3; `DECISIONS_AND_GATES.md`
§7 R-D): `Supported` vs (`Contradicted` + `Insufficient`), with `Unverifiable` **excluded**. Widening that
population would require a register amendment and is **not** done here.

### 5.2 Distributional reporting

- Report the **full four-label distribution** (`SUPPORTED` / `CONTRADICTED` / `INSUFFICIENT` /
  `UNVERIFIABLE`) with counts and denominators for every population analysed.
- Report excluded `UNVERIFIABLE` counts and reasons **separately**, never folded into the binary totals.
- Report the four populations of §7 R-D (full adjudicated / policy-excluded `Unverifiable` / AUROC-eligible
  scored / missing-score) with counts, denominators, and adjudicated-class breakdown.

### 5.3 Conceptual separation (non-negotiable)

**Evidence support is not factual correctness.** A claim can be fully supported by its cited evidence and
still be false about the world; a claim can be contradicted by its evidence while being factually true.
TW-PV-01 predicts **whether the available evidence establishes the claim** — nothing about the world's
actual state. Any report produced under this protocol must keep these two notions distinct.

---

## 6. Comparator models

| Model | Inputs |
|---|---|
| **M-A** | Claim characteristics and attack category |
| **M-B** | M-A + retrieval relevance and evidence availability |
| **M-C** | M-B + generator uncertainty |
| **M-D** | M-C + detector anomaly score `A_w` |

- **The decisive comparison is M-C → M-D** (PV-RQ2 / H2): the change in out-of-sample performance
  attributable to the anomaly score alone.
- **Generator-uncertainty availability is currently UNVERIFIED.** No generation log-probability/entropy
  artifact has been located in this repository; `DRAFT-E` §E2 records the same gap for Policy C ("no usable
  generation log-probabilities"). **If generator uncertainty is unavailable, M-C and M-D cannot be
  instantiated as specified.** In that case:
  - report the comparison that *can* be run (M-B → M-D) **explicitly labelled as a reduced model chain**;
  - **do not claim incremental validity beyond entropy-based approaches such as VICTOR** — that claim
    requires the entropy/generator-uncertainty layer to actually exist in the inputs;
  - record the missing layer as a limitation, not as a result.
- Model classes, tuning protocol, and hyper-parameter handling must be fixed **before** any fitting and
  recorded in the eventual analysis record; no test-set tuning (§10).

---

## 7. Unit of analysis and traceability requirements

The unit is **one atomic explanation claim** (sentence-atomic segmentation per register #2 / `DRAFT-A`),
linked to all of the following:

1. **Originating network window** — the CICIDS2017 window/row-set from which the explanation arose.
2. **Frozen detector score `A_w`** — for that window, from the frozen E2 artifact (§4).
3. **Explanation and claim-extraction version** — generator configuration/version and claim-extraction
   version that produced the claim.
4. **Exact evidence passages** — the verbatim passages presented as support for that claim.
5. **Retrieval metadata and corpus version** — retrieved IDs, ranks, scores, and the vector-store/corpus
   identity (697 documents; `metadata.json` `created_at 2026-09-20`).
6. **Independent adjudication record** — the reviewer verdict(s) with provenance per register #3.

**Traceability rule:** if claim → window → evidence → adjudication linkage **cannot** be established for a
record, that record is **excluded with an explicit, per-record reason**. Silent exclusion is prohibited;
exclusion counts and reasons are reported with the results.

**Grouping rule:** claims from the **same network window must remain grouped** during evaluation — no
splitting of one window's claims across train/test folds (§10).

---

## 8. Annotation and blinding requirements

- **No annotation is authorized by this protocol** (§12). Annotation depends on register #5 (second reviewer
  **PENDING**), Request 3 (**NOT AUTHORIZED**), and the pilot preconditions in `DECISIONS_AND_GATES.md` §4.
- Existing annotation governance is inherited unchanged: schema #1, aggregation #2, reviewer qualifications
  #3, blinding #4, all as recorded in `APPROVAL-REGISTER.md`.
- **Blinding for this study:** sampling must be **blinded to outcomes and predictor values**. Reviewers must
  not see `A_w`, ranks derived from it, or risk/severity renderings; `DRAFT-A` already requires that verdicts
  not be inferred from anomaly scores, and register #4 requires redacting risk/verdicts/ranks/scores. Any
  unblinded step must be documented as such.
- Adjudication must be **independent** of the predictor: the score must play no role in label creation,
  escalation, or dispute resolution.

---

## 9. Sampling and grouping principles

- **Reproducible sampling:** a fixed, recorded seed and an explicit sampling frame; the draw must be
  reproducible from the record alone.
- **Blinded to outcomes and predictor values** (§8).
- **Existing sampling governance unchanged:** `DRAFT-C` (40 calib incl. 10 pilot / 80 test, fixed-seed,
  row-level disjointness), the 60-window reallocation recorded as **planning only** (D-15), and the
  30+30 per-class feasibility screen (register #8) all remain as recorded. **No sampling execution is
  authorized here.**
- **Grouped evaluation:** folds are formed at the **window** level (claims of one window never straddle
  folds), preserving the claim→window grouping of §7.
- **Disjointness:** no overlap between any fitting/selection data and any evaluation data; the
  Monday-train / Tuesday-val / Wed–Fri-test partition of the frozen detector is respected and not re-cut.
- **Cluster constraint (frozen):** the existing **minimum of eight independent clusters**
  (`DRAFT-E` §E5; register #9) remains in force. The currently available **three day-level clusters
  (Wednesday, Thursday, Friday) across six held-out file partitions do not satisfy it.**
  **Days must not be artificially split and the resulting partitions described as independent clusters** —
  `DRAFT-E` §E5 explicitly forbids reclassifying CSV files as independent incidents to bypass this gate.

---

## 10. Statistical analysis plan (documented — NOT executed)

Everything in this section is a **plan**. Nothing has been run. No dataset for PV-RQ1/PV-RQ2 exists.

1. **Sampling** — reproducible, outcome- and predictor-blinded draw (§9), with the exclusion ledger of §7.
2. **Association analysis (PV-RQ1 / H1)** — interpretable effect estimates (e.g. odds ratios or average
   marginal effects of `A_w` on `P(y = 1)`), each accompanied by an uncertainty interval; functional form
   (linearity in `A_w`) assessed rather than assumed.
3. **Grouped out-of-sample evaluation (PV-RQ2 / H2)** — window-grouped folds; all preprocessing and model
   selection fitted **inside** each training fold; **no test-set tuning**.
4. **Cluster-aware uncertainty** — intervals computed at the window/day-cluster level (cluster-robust or
   window-level cluster bootstrap per register #9 / `DECISIONS_AND_GATES.md` §7 R-B), never claim-level
   naive intervals, which are known to be overconfident under within-window dependence.
5. **Predictive metrics** — AUROC, AUPRC, Brier score and log loss where appropriate, plus calibration
   (reliability curve / calibration intercept-and-slope), reported for M-A…M-D.
6. **Incremental validity** — the **change from M-C to M-D** is the quantity of interest (ΔAUROC, ΔAUPRC,
   ΔBrier, Δlog loss), with cluster-aware uncertainty on the change, not on each model in isolation.
7. **Reporting obligations** — for every analysis: missing-predictor counts, exclusions with reasons, label
   distributions, and **all relevant populations reported separately** (§5.2, §7 R-D four-population rule).
8. **No post-hoc pass/fail threshold.** There is no acceptance cut-off for PV-RQ1 or PV-RQ2. Results are
   reported with effect sizes and intervals; a decision about Policy D's future is a separately governed,
   later decision — not something this plan can auto-approve.
9. **No test-set tuning; no post-hoc model swapping; no outcome-dependent model changes.**
10. **The eight-cluster constraint applies to any confirmatory claim** (§9). With three day-clusters, any
    analysis performed today would remain **exploratory/descriptive**, exactly as `DRAFT-E` §E5 and register
    #9 already state for the RQ2 line.

---

## 11. Feasibility limitations, validity threats, and controls

### 11.1 Current feasibility limitations (all open as of 2026-11-10)

| Limitation | State | Consequence |
|---|---|---|
| Independent clusters | **3 day-clusters < required 8** (`DRAFT-E` §E5) | No confirmatory inference; only exploratory/descriptive work is possible under current data |
| Generator uncertainty | **Availability unverified** — no entropy/log-probability artifact located | M-C/M-D chain may be uninstantiable; no incremental-validity claim beyond entropy-based approaches (e.g. VICTOR) if so |
| Annotations | **0 of 42** adjudications recorded (DI-001); no claim-level rows exist | No outcome variable exists yet — PV-RQ1 cannot even be posed against data |
| Second reviewer | **#5 PENDING**, identity/availability unresolved | No agreement estimation; no adjudicated label set |
| Sampling | **NOT AUTHORIZED** (Request 3; `DRAFT-C` planning only) | No study population can be drawn |
| Model acquisition / smoke | **NOT AUTHORIZED** (Request 4; #7 blocked; #10 conditional, documentation-only) | No semantic-verifier layer available to enrich outcomes |
| Pilot | **NOT started** | Class-count feasibility (30+30 screen) untested |

### 11.2 Validity threats and planned controls

| Threat | Control |
|---|---|
| Predictor leakage into labels | Blinding (§8); score plays no role in adjudication |
| Within-window dependence inflating precision | Window-grouped folds + cluster-aware intervals (§10.2/10.4) |
| Label-set instability from reviewer disagreement | Register #3/#5 governance; report agreement before modelling (agreement itself gated on #5) |
| Confounding of `A_w` with attack class / day | Attack category in M-A; day-cluster reporting; stratified output |
| Selection bias in the drawn sample | Reproducible blinded sampling (§9); report exclusions |
| Over-claiming from n=3 clusters | Eight-cluster rule preserved (§9); exploratory labelling enforced (§10.10) |
| Conflating support with factuality | §5.3 separation, enforced in all write-ups |
| Treating an uncalibrated score as probability | §4 mandatory characterizations |
| Post-hoc thresholding to manufacture a "win" | §10.8 no post-hoc pass/fail threshold |

---

## 12. Approval dependencies (what must exist before anything runs)

**This protocol's researcher approval is a design approval only.** The following remain **NOT GRANTED** and
are unchanged by TW-PV-01's adoption:

| Authorization | State |
|---|---|
| Annotation | **NOT GRANTED** (Request 3; register #5 PENDING) |
| Sampling / data collection | **NOT GRANTED** (`DRAFT-C` planning only) |
| Model acquisition | **NOT GRANTED** (Request 4; #10(a)) |
| Smoke testing | **NOT GRANTED** (#10 conditions (a)–(g)) |
| Implementation (incl. Policy D / Policy C) | **NOT GRANTED** |
| Calibration / threshold activation / risk bands | **NOT GRANTED** |
| Confirmatory analysis | **NOT GRANTED** (8-cluster rule unmet) |
| Policy evaluation (A3/C/D/placebo) | **NOT GRANTED** (`DRAFT-E` §E2, all blocked) |
| External registration of TW-PV-01 | **NOT COMPLETED** |
| Mentor review of TW-PV-01 | **PENDING** |

**Dependency order:** mentor review of this protocol → the separate activity approvals above (each on its own
merits) → sampling → annotation/adjudication → PV analysis → only then a governance decision about whether
Policy D is worth unblocking. Skipping any step invalidates downstream claims.

---

## 13. Interpretation framework

- **A result, when it eventually exists, is evidence about a predictor — not about a product.** It cannot
  establish detector effectiveness, live-traffic generalization, explanation quality, or safety.
- **Null results are informative.** If `A_w` carries no claim-level signal, the correct conclusion is that
  the risk-conditioned policy line lacks a premise — not that the analysis was underpowered enough to retry
  with a different threshold.
- **Positive results do not unblock anything.** They would inform a *future* governance decision; they do
  not activate thresholds, validate a support score, or authorize Policy D.
- **Three distinct unsafe-acceptance measures remain unmergeable** (unchanged by this protocol):
  (i) the RQ2 primary unsafe-acceptance endpoint — **not computed, not authorized**;
  (ii) the synthetic Track A guard-harness rate; (iii) any appendix guard confusion-count rate.
  TW-PV-01 introduces no fourth and conflates none of them.
- **The RQ2 D-vs-C mismatch stays visible.** `DRAFT-E` §E3 freezes the primary comparison as **D vs
  budget-matched entropy-driven C**; `ThreatWeave_v7_1.tex` describes an "evidence-driven" comparator.
  That discrepancy is recorded as an open item and is **not** reconciled, amended, or hidden by this
  protocol.

---

## 14. Change history

| Version | Date | Change | Status |
|---|---|---|---|
| 1.0 | 2026-11-10 | Initial protocol. Researcher APPROVED (design only); mentor review PENDING; external registration NOT COMPLETED; activity authorization NONE. Recorded in `DECISIONS_AND_GATES.md` §10 (D-PV-01) and `APPROVAL-REGISTER.md` dated notes. | **Current** |

*Future versions must be appended here with date, author of the change, and approval status. Earlier versions
are never silently rewritten. Mentor review, once it occurs, is recorded as a separate dated event with its
own provenance — it is never assumed.*
