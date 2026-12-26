# RESEARCH_AUDIT.md — Research Paper workflow record (plan vs evidence separated)

Research question (frozen, `DRAFT-E:7-12`): does a calibrated ML detection-risk signal in
evidence-acquisition/claim-verification policy improve incident-explanation reliability beyond
retrieval-quality/answer-uncertainty policies? Preregistration NOT externally registered. Labels below use
DONE only for executed, evidenced work; everything else is PLANNED / BLOCKED / ABSENT.

## 1. Literature review — ABSENT

No matrix, review file, `.bib`/`.tex`, PRISMA flow, or Scopus/WoS/eligibility record found (globs + greps
negative, verified). Eligibility "2024+/journal-only/Scopus-WoS" is HISTORICAL ONLY — defined nowhere observed.
Novelty/gap claims: UNVERIFIED (no prior-art record to compare against).

## 2. Methodology & design — PLANNED (approved on paper, unexecuted)

- Protocols: `docs/reliability/claim-evidence-annotation/DRAFT-A` (schema + A5 aggregation) · `DRAFT-B`
  (qualifications, blinding, kappa proposal) · `DRAFT-C` (40 calib/10 pilot + 80 test, fixed-seed, row-disjoint)
  · `DRAFT-D` (AUROC SUPPORTED-vs-NOT gate, UNVERIFIABLE excluded, cluster bootstrap, smoke protocol BLOCKED)
  · `DRAFT-E` (frozen policies A1/A2 open + A3/C/D/placebo blocked; E3 metric list; E4 stop rules; E5 8-cluster rule).
- RAG-side: threshold-derivation + intent-relevance protocols (design-only); human-adjudication guide/pack/handoff.
- AUROC gate is **CI > 0.5** (register #8) — a "0.70 floor" appears nowhere as an AUROC criterion; thresholds
  0.70/0.80/0.90 are proposed experimental conditions, explicitly not optima, never active.
  *2026-11-07 update (provenance corrected 2026-11-07 — AI-assisted review, not mentor review,
  documentation only):* the **RQ1-NLI criteria — AUROC ≥ 0.70 (point estimate), lower 95% bound > 0.50, and
  Cohen's κ ≥ 0.60 — have the status: Researcher-adopted after AI-assisted review; mentor confirmation
  pending** (recorded in `DECISIONS_AND_GATES.md` §6, D-13; **not mentor-approved — do not state or imply
  otherwise**). Register row #8 remains the feasibility screen **until an owner-amended register entry exists**
  (register text unchanged by that pass); no AUROC, bound, or κ has been computed — **criteria, not results**;
  thresholds 0.70/0.80/0.90 remain never-active experimental conditions.

## 3. Dataset & frozen model — DONE (descriptive, fragile)

- CICIDS2017 combined 2.8M×81 (`data/combined/MANIFEST.json` + 8 raw CSVs); 15-stage preprocessing; Monday-train /
  Tuesday-val / Wed–Fri-test splits. E2 `with_port` 60 feats (contam 0.10, OP-A `0.521919…`, OP-B `0.487850…`);
  E1 `baseline_no_port` 59 feats (contam 0.001, OP-A `0.657667…`, OP-B `0.482296…`); score `-score_samples`, `>=`.
- OP-B values live only in sweep CSVs + code constant — content frozen, provenance needs a versioned record.

## 4. Baselines, metrics, controls — DESCRIPTIVE RESULTS ONLY (no confirmatory evidence)

- Detector pooled: E2 OP-A F1 0.6264/FPR 0.1316; OP-B F1 0.5858; E1 OP-B F1 0.6123; PortScan PR-AUC 0.03→0.51
  (port shortcut); validation F1 ≈ 0 (degenerate Tuesday); no CIs; severity uncalibrated.
  Source: `reports/FINAL_ML_REPORT.md`, `results.json`, `analysis_summary.json`, `DETECTOR_EVALUATION_REPORT.md`.
- Retrieval: P@5 0.253/R@5 0.60/MRR@5 0.536 (v1); 0.263/0.625/0.518 (v2) — synthetic labels, regression-tripwire
  status; nDCG + RAGAS family absent (no grades, no generation layer).
- Guard Track A: n=55 unsafe-accept 0.0 [0,0.0989], benign-reject 0.05 — synthetic, Track B unexecuted.
- Controls: A1/A2 baselines defined but unevaluated; placebo defined, not run; C/D policies blocked.
- Planned stats (cluster bootstrap, kappa, AUROC CI, power-after-pilot): none computed. No p-values anywhere.
  *2026-11-07:* bootstrap parameters selected by the researcher (B = 10,000; recorded fixed seed at run time;
  95% percentile; `B`/`B_defined`/`B_undefined` reported; conditional intervals labelled; **resampling unit =
  window-level cluster bootstrap per the RQ1 protocol — the whole window is resampled, never claims;
  recorded, decision not reopened**) and reliability reporting selected (**working specification: Cohen's κ
  primary per axis, Gwet's AC1 prevalence-robust companion; CI method not yet specified**) —
  **recorded only; nothing run, nothing computed** (`DECISIONS_AND_GATES.md` §7).

## 5. Annotations & approvals — BLOCKED at 0

- Claim-evidence rows: 0 created; RAG queue `rag_label_review_v1.json`: 42 pending / 0 decided (DI-001 open).
- Register: #1–#4, #6, #8, #9 approved; **#5 PENDING** (no second reviewer); #7 candidate-selected/smoke-BLOCKED;
  **#10 conditional documentation-only** (no acquisition authorized). Weights absent (cache: whisper + MiniLM only).
  *2026-11-07 (provenance corrected 2026-11-07 — AI-assisted review, not mentor review, documentation
  only):* the sheet's picks were **recorded after an AI-assisted review** — including
  the **#5 arrangement (100% double-annotation by a qualified second reviewer who is not an author of the
  controlled cases)**, the 60-window reallocation, the RQ1-NLI criteria, and the D-02/D-14/D-34/D-35
  picks — recorded in `DECISIONS_AND_GATES.md` §6. **Status of the D-13 criteria (AUROC ≥ 0.70; lower 95%
  bound > 0.50; Cohen's κ ≥ 0.60) and the `max(entailment) − max(contradiction)` aggregation formula:
  Researcher-adopted after AI-assisted review; mentor confirmation pending — the real mentor has approved
  neither.** The other entries (D-15, D-05, D-18, D-02, D-14, D-34, D-35) carry an earlier mentor-approval
  attribution that this correction does not re-verify (flagged: `DECISIONS_AND_GATES.md` §9.4 flag 4).
  **The register itself is unchanged: row #5 still reads
  PENDING, row #6 still reads 40+80=120 planning — both need owner register entries.** Acquisition (Request 4)
  and annotation (Request 3) remain **NOT AUTHORIZED**; the recorded decisions override neither of these
  gates. Mentor name,
  response wording, and approval timestamp were not supplied and are not recorded.
  *Phase 2 update (same date):* the register now carries **appended dated decision notes** (rows #1–#10
  preserved verbatim) — #5's 100%-overlap arrangement recorded with **reviewer identity/availability still
  unresolved**, #6's planning allocation recorded as the 60-window reallocation (planning only), and the
  D-13 RQ1-NLI criteria (AUROC ≥ 0.70, LCB > 0.50, κ ≥ 0.60 — **proposed criteria, not results;
  Researcher-adopted after AI-assisted review; mentor confirmation pending**) recorded; all
  activity gates remain closed (`APPROVAL-REGISTER.md` dated notes; `DECISIONS_AND_GATES.md` §9).
- 30+30 floor unmet; 6 partitions / 3 day-clusters < 8-cluster rule → confirmatory inference not executable;
  E4 stop conditions already prospectively tripped (no scores, no entropy signal).

## 6. Manuscript — 0% (no outline, draft, .tex/.docx, or Overleaf observed)

*2026-11-07 note:* a **dated baseline PDF** is designated (recorded 2026-11-07; earlier "mentor-approved"
attribution **unverified — flagged**) — `Harshil_Thakkar_24aiml068.pdf`,
SHA-256 `32489b5a5813ac4b1eb3720005856c8214f5ce24e731e073831e43460bf3d976` (8 pages, pdfTeX 2026-10-27
06:18 UTC; file at `C:\Users\Admin\Downloads\Harshil Thakkar_24aiml068.pdf`, hash re-verified 2026-11-07) —
**the designation resolves which file only**: it is distinct from the current manuscript and from any
mentor-reviewed version; mentor **receipt unconfirmed (D-31)**, **`.tex` source unlocated (D-32)**, post-R4
manuscript **not established (D-33)**. The heading above predates this designation and is left as recorded
history (untracked `ThreatWeave_Mentor_Draft_v2/v3/v4.tex` files exist in the working tree — pre-existing
observation, not changed by this pass).

Reproducibility package present (42 scripts, 10 fixtures, frozen artifacts, sha manifests, figures/notebooks).
A manuscript today may report only: protocol + blockers + descriptive detector/guard-fixture tables with
non-generalization caveats. Effectiveness, score validity, threshold optima, real-LLM grounding, confirmatory
D-vs-C, and readiness findings **cannot be claimed** (each blocked per §4–5).

## 7. Predictor validity (TW-PV-01) — ADOPTED DESIGN, NO RESULTS (2026-11-10)

**Status: `TW-PV-01` v1.0 researcher-approved design (10 Nov 2026); mentor review PENDING; external
registration NOT COMPLETED; activity authorization NONE.** Protocol:
`docs/reliability/claim-evidence-annotation/TW-PV-01_Predictor_Validity_Protocol_v1.0.md`;
decision: `DECISIONS_AND_GATES.md` §10; register entry: `APPROVAL-REGISTER.md` 10 Nov 2026.

**No predictor-validity results exist.** Nothing under TW-PV-01 has been sampled, annotated, adjudicated,
fitted, or computed. PV-RQ1 and PV-RQ2 are unanswered questions; H1 and H2 are hypotheses, not findings.

### 7.1 Why predictor validity must precede Policy D

`DRAFT-E` §E1 frames the whole research question around a **calibrated** detection-risk signal, and §E2
blocks **Policy D** ("needs risk calibration + validated support score"). Policy D conditions evidence
acquisition on detector risk; if the detector score carries no claim-level information about whether claims
are supported by their evidence, the conditioned policy has no premise and engineering it would only add a
noise-driven branch. TW-PV-01 is the premise check that must be answered **before** any Policy D work:
it asks about the score's relationship to evidence-support outcomes, without calibrating, activating, or
changing the detector.

### 7.2 Research questions and hypotheses (proposed)

- **PV-RQ1 (association):** is the originating network window's detector anomaly score associated with the
  probability that an explanation claim is not established by its available evidence?
- **PV-RQ2 (incremental predictive validity):** does the anomaly score improve out-of-sample prediction
  beyond claim characteristics, retrieval relevance, evidence availability, and generator uncertainty?
- **H1:** higher anomaly scores → higher probability of `CONTRADICTED` or `INSUFFICIENT` claims.
- **H2:** adding the anomaly score to a baseline of available non-detector signals improves out-of-sample
  predictive performance.

`PV-RQ1`/`PV-RQ2` are a separate namespace from the project's **RQ1** (verifier-versus-human-label
validation) and **RQ2** (policy comparison / unsafe acceptance) as defined in
`RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` §1; that protocol and `DRAFT-E` are **not modified** by TW-PV-01.

### 7.3 Predictor and outcome definitions

- **Predictor:** `A_w = -score_samples(x_w)` — the **frozen E2 anomaly score** for the originating network
  window. **Uncalibrated; not a probability of maliciousness**; used continuously; no thresholds or risk
  bands; frozen E2 detector unchanged.
- **Outcome:** the existing evidence-support ontology, binary-mapped `SUPPORTED`=0, `CONTRADICTED`=1,
  `INSUFFICIENT`=1, **`UNVERIFIABLE` excluded from the primary binary analysis and reported separately**;
  the full four-label distribution is always reported. This matches the approved binary population
  (register #8, `DRAFT-D` D3, §7 R-D). **Evidence support is not factual correctness** and must not be
  conflated with it in any write-up.

### 7.4 Comparator models

M-A (claim characteristics + attack category) → M-B (+ retrieval relevance, evidence availability) →
M-C (+ generator uncertainty) → M-D (+ anomaly score). The decisive contrast is **M-C → M-D**.

### 7.5 Current feasibility limitations

- **Three-independent-cluster limitation (binding):** `DRAFT-E` §E5 and register #9 require **≥ 8
  independent clusters** for confirmatory inference; the repository exposes **6 held-out file partitions
  across 3 day-level clusters** (Wed/Thu/Fri). **The rule is unmet; days must not be artificially split and
  described as independent clusters.** Any PV analysis under current data would remain exploratory.
- **Missing generator-uncertainty metadata:** no entropy/log-probability artifact has been located
  (`DRAFT-E` §E2 records the same gap for Policy C). If that layer is unavailable, M-C/M-D cannot be
  instantiated as specified and **no incremental-validity claim beyond entropy-based approaches such as
  VICTOR may be made**.
- **Annotation and sampling restrictions:** annotation **NOT GRANTED** (Request 3; register #5 PENDING;
  0 of 42 labels adjudicated, DI-001) and sampling **NOT GRANTED** (`DRAFT-C` planning only; D-15 planning
  allocation). Model acquisition, smoke testing, implementation, calibration/threshold activation,
  confirmatory analysis and policy evaluation are likewise **NOT GRANTED** by TW-PV-01's adoption.

### 7.6 Evidence required before any conclusion

A defensible PV conclusion would need, at minimum: a reproducible, outcome- and predictor-blinded sample
with a full exclusion ledger; an adjudicated four-label outcome set with reported agreement; complete
claim→window→score→evidence→adjudication traceability; window-grouped out-of-sample evaluation with
cluster-aware uncertainty; the M-C→M-D change (or the explicitly labelled reduced chain if generator
uncertainty is absent); full reporting of missing predictors, exclusions, and all four populations; and
either ≥ 8 independent clusters or an explicit statement that the result is exploratory. **None of these
exists today.**

## 8. Predictor validity integrated into RQ1 — `RQ1-SEA-01` SECONDARY EXPLORATORY DESIGN, NO RESULTS (2026-11-11)

**Status: `RQ1-SEA-01` v1.0 researcher-approved integration (11 Nov 2026, design/documentation only);
mentor feedback RECEIVED and incorporated (researcher-relayed); formal mentor confirmation PENDING;
external registration NOT COMPLETED; activity authorization NONE.** Amendment:
`docs/reliability/claim-evidence-annotation/RQ1-SEA-01_Predictor-Validity-Secondary-Exploratory-Amendment.md`;
incorporated into `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` as §16; decision: `DECISIONS_AND_GATES.md` §11;
register entry: PV-02.

**No predictor-validity results exist.** Nothing has been sampled, annotated, adjudicated, instrumented,
fitted, or computed under `TW-PV-01` or `RQ1-SEA-01`.

### 8.1 Rationale and relationship to TW-PV-01 v1.0

`TW-PV-01` v1.0 (10 Nov 2026) posed predictor validity as a standalone protocol. The researcher's 11 Nov
2026 decision **integrates it into RQ1 as a secondary exploratory analysis** — one annotation campaign,
one sampling frame, one governance path — while **preserving v1.0 unchanged as history**. Where the
amendment and v1.0 differ, the amendment governs RQ1-SEA-01 and the difference is documented, not merged:
PV-RQ2 **narrowed** to a small pre-specified baseline; the **M-A…M-D four-model ladder replaced** by a
single parsimonious logistic model; the predictor refined to the **95th-percentile window aggregation**;
generator uncertainty **demoted to an optional secondary sensitivity**; and an **interpretation
correction** recorded (§8.4).

### 8.2 Revised research design (documented, not executed)

- **Secondary exploratory questions:** **PV-RQ1** — is the originating network window's detector anomaly
  score associated with the probability that an explanation claim is not established by its available
  evidence? **PV-RQ2** — does the anomaly score provide additional out-of-sample predictive information
  beyond a small, pre-specified set of available claim and evidence characteristics? **H1** and **H2** as
  recorded in the amendment — **hypotheses, not findings**; neither is a primary confirmatory RQ1
  objective.
- **Predictor:** `a_i = -score_samples(x_i)`; **`A_w = Q_0.95({a_i : i in w})`** — the 95th percentile of
  flow-level anomaly scores in the originating window. **Uncalibrated anomaly score, not a probability**;
  no thresholds or risk bands; frozen E2 detector unchanged. Before any analysis, five things must be
  documented: window definition, flow membership, frozen preprocessing + detector artifact, aggregation
  implementation, and handling of missing/insufficient flow records — **none exists yet**.
- **Outcome:** `SUPPORTED`=0 / `CONTRADICTED`=1 / `INSUFFICIENT`=1 / **`UNVERIFIABLE` excluded from the
  primary binary analysis and reported separately**; full four-label distribution always; **evidence
  support ≠ factual correctness**. (Documented difference: the RQ1 protocol §8 binary-AUROC population
  folds `Unverifiable` into NOT SUPPORTED; §8 of that protocol is left untouched.)
- **Statistical design:** one **parsimonious, pre-specified primary exploratory logistic regression**
  `logit(P(Y=1)) = beta0 + beta1*A_w + sum(gamma_j*X_j)` with few, scientifically justified covariates
  selected before analysis. **Effective sample size for the anomaly predictor = number of independent
  windows, not claims**; within-window claims are dependent; **window-grouped evaluation** and
  **cluster-aware uncertainty** required; **window-level bootstrap only if the window/cluster count makes
  it defensible — not run**.
- **Proposed equivalence margin:** `-0.03 <= delta_AUROC <= +0.03` (`delta_AUROC = AUROC_with_Aw −
  AUROC_baseline`) — a **proposed design choice requiring justification before analysis**; no equivalence
  from a non-significant test; needs a proper CI or formal equivalence procedure.

### 8.3 Changed sampling strategy (design only — NOT authorized)

If and when separately authorized: **inspect anomaly-score variance and attack-class representation in the
candidate frame before sampling**; **stratify by window-level anomaly-score distribution and attack
class**; keep **annotators blind to anomaly scores, severity/risk bands, model verdicts, and policy
assignments** (stratification is score-informed; annotation is score-blind; sampler and annotator roles
separated); keep **all claims of a window in the same evaluation partition**. **Sampling and annotation
remain NOT GRANTED** (Request 3; register #5 PENDING; `DRAFT-C` planning only).

### 8.4 Route L dependency and interpretation correction

- **Route L (real-LLM explanations) is required for this analysis** and **Route T templated/mock
  explanations must not be pooled into the primary PV analysis**. **Route L remains BLOCKED** by its
  existing prerequisites (separate unauthorized request; provider/model/version/prompt/settings,
  credential-redacted capture run, storage and data-handling terms; no real-LLM artifacts exist). **Not
  executed; no model acquired.** Route T remains the RQ1 benchmark for the verifier-validation
  objectives (unchanged).
- **Interpretation correction:** predictor validity · incremental predictive validity · policy utility ·
  consequence-based allocation of verification effort are four distinct concepts. **A null
  predictor-validity result does not automatically invalidate consequence-based risk-conditioned
  verification** — it weakens the predictive hypothesis only. This corrects the "abandon the
  risk-conditioned line" implication readable in `TW-PV-01` v1.0 §1.1/§13 (file preserved unchanged).

### 8.5 Limitations and current blockers (unchanged or added by this design)

**Three day-level clusters < required eight** (`DRAFT-E` §E5; register #9) — confirmatory inference
impossible; **no artificial day splitting**; all analyses remain exploratory/descriptive · **Route L
blocked** (no real-LLM explanations exist) · **window/flow/aggregation documentation absent** ·
**generator-uncertainty availability unverified** (sensitivity analysis only if available and separately
authorized; otherwise reduced analysis and **no incremental-value claim beyond generator uncertainty**) ·
**0 of 42 labels adjudicated** (DI-001); #5 PENDING · **annotation, sampling, acquisition, smoke testing,
calibration, implementation, bootstrap, confirmatory analysis all NOT GRANTED** · **formal mentor
confirmation of `RQ1-SEA-01` PENDING; formal document reconciliation required** · external registration
NOT COMPLETED.

### 8.6 Critical path

The secondary analysis **must not become a dependency of the six-week primary RQ1/RQ2 critical path**. The
**Friday, 20 November 2026 fallback remains visible** in the amendment — recorded as researcher-supplied
(11 Nov 2026); **verified 2026-11-11 that no existing repository schedule record contains it** (only the
13 Nov 2026 #5 deadline and the D-24 six-week scope, which has no defining artifact, were found).

### 8.7 Evidence required before any conclusion

The evidence list of §7.6 above applies in full, with the additions specific to this design: Route L
artifacts actually existing; the §6 window/flow/aggregation documentation; a pre-specified covariate set;
independent-window effective-n reporting; and either ≥ 8 independent clusters or an explicit exploratory
label. **None of these exists today.**
