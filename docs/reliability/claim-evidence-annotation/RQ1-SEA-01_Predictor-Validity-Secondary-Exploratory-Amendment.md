# RQ1-SEA-01 — Predictor-Validity Secondary Exploratory Analysis Amendment, Version 1.0

| Field | Value |
|---|---|
| Amendment ID | **`RQ1-SEA-01`** |
| Version | **1.0** |
| Date | **11 November 2026** |
| Status | **PROPOSED — Researcher-APPROVED integration (design/documentation only); MENTOR FEEDBACK RECEIVED; FORMAL MENTOR CONFIRMATION OF THIS AMENDMENT: PENDING** |
| Amends | `docs/reliability/claim-evidence-annotation/RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` (Revision R4) — incorporated as **§16** (appended; §1–§15 untouched) |
| Preserves unchanged | `docs/reliability/claim-evidence-annotation/TW-PV-01_Predictor_Validity_Protocol_v1.0.md` (historical; byte-for-byte untouched by this amendment) |
| External registration | **NOT COMPLETED** |
| Activity authorization | **NONE** — this document authorizes no execution of any kind |
| Supersedes | nothing — see §0.3 |

---

## 0. Status and provenance (read first)

### 0.1 Researcher decision (11 November 2026)

**RESEARCHER APPROVED — integrate predictor validity as a secondary exploratory analysis within RQ1**, by
appending this amendment (`RQ1-SEA-01`) to the authoritative RQ1 protocol. Scope: **research design and
documentation only.**

The decision does **not** authorize: sampling · annotation or adjudication · model acquisition · Route L
execution · smoke testing · data collection or metadata instrumentation · calibration · threshold or
risk-band activation · Policy C or Policy D implementation · bootstrap or reliability analysis ·
confirmatory statistical analysis · external registration. Each remains **NOT GRANTED** and separately
governed (§12).

### 0.2 Mentor feedback — RECEIVED, incorporated; NOT a formal mentor approval

- **Mentor methodological feedback: RECEIVED and incorporated** into this proposed amendment. Its contents
  are the methodological provisions recorded in §4–§11 (interpretation correction, Route L requirement,
  window-level 95th-percentile aggregation, pre-sampling frame inspection and stratification, parsimonious
  single-model analysis, proposed equivalence margin, generator-uncertainty sensitivity, secondary/critical-
  path status).
- **Provenance:** the feedback is relayed in the researcher's instruction dated **11 November 2026**. No
  mentor-authored feedback artifact exists in this repository (verified by search 2026-11-11); no mentor
  name, verbatim wording, or timestamp beyond that relay is recorded, because none was supplied.
- **This is not a formal mentor approval of the revised amendment.** **Formal mentor confirmation of
  `RQ1-SEA-01` is PENDING** and must be recorded as a separate dated event with its own provenance when it
  occurs. Nothing here may be described as "mentor-approved".

### 0.3 Relationship to prior records (nothing silently rewritten)

- **`TW-PV-01` v1.0 is preserved unchanged as historical documentation** — its researcher approval of
  10 November 2026 (`DECISIONS_AND_GATES.md` §10, D-PV-01; register entry PV-01) is not erased, diluted,
  or re-stated. This amendment **refines** elements of v1.0 prospectively (§5, §6, §9, §10) without editing
  that file; where this amendment and v1.0 differ, **this amendment governs the RQ1-SEA-01 analysis**, and
  the difference is documented rather than merged away.
- **The RQ1 protocol's §1–§15 are unchanged.** This amendment is appended as §16 and supersedes nothing in
  the protocol; Revision R4's own status (documentation-only proposal, UNAPPROVED) is untouched, and
  appending here does not adopt or approve R4.
- **No approval gate is relaxed.** Register rows #1–#10, Requests 1–4, `DRAFT-A`…`DRAFT-E` (including §E2
  policy blocks and §E5 eight-cluster rule), the < 5-cluster inconclusive rule, the #8 feasibility screen,
  and every activity gate remain exactly as recorded.
- **External registration:** none. Neither RQ1 nor `DRAFT-E` nor TW-PV-01 nor this amendment is externally
  registered (verified 2026-11-11); external registration itself requires separate authorization.

---

## 1. Scope — secondary and exploratory

`RQ1-SEA-01` adds a **secondary, exploratory** predictor-validity analysis to the RQ1 study. It is **not**
a primary confirmatory RQ1 objective, changes no primary RQ1/RQ2 endpoint, and (§11) must not become a
dependency of the six-week primary RQ1/RQ2 critical path. All analyses under this amendment remain
**EXPLORATORY/DESCRIPTIVE** under the existing rules (RQ1 protocol §10.4; `DRAFT-E` §E5).

## 2. Research questions (secondary exploratory)

**PV-RQ1 — Association**

> Is the originating network window's detector anomaly score associated with the probability that an
> explanation claim is not established by its available evidence?

**PV-RQ2 — Incremental predictive validity**

> Does the detector anomaly score provide additional out-of-sample predictive information beyond a small,
> pre-specified set of available claim and evidence characteristics?

**Reconciliation with `TW-PV-01` v1.0:** PV-RQ1 is unchanged. **PV-RQ2 is narrowed** — v1.0 phrased it as
"beyond claim characteristics, retrieval relevance, evidence availability, and generator uncertainty" with a
four-model ladder (M-A…M-D); the integrated version asks for incremental information beyond a **small,
pre-specified** baseline (§9), with generator uncertainty demoted to an optional sensitivity analysis (§10).
Both questions are **secondary exploratory questions, not primary confirmatory RQ1 objectives.**

`PV-RQ1`/`PV-RQ2` remain a **separate namespace** from the project's RQ1 and RQ2 as defined in the RQ1
protocol §1; nothing here renumbers or modifies RQ1/RQ2 themselves.

## 3. Hypotheses

- **H1:** Higher window-level anomaly scores are associated with a higher probability of `CONTRADICTED` or
  `INSUFFICIENT` claims.
- **H2:** Adding the anomaly score to a pre-specified baseline model improves out-of-sample predictive
  performance.

**These are hypotheses, not findings. No results exist yet** (§13).

## 4. Interpretation correction (mandatory)

Four distinct concepts must never be conflated:

| Concept | Question | Status |
|---|---|---|
| **Predictor validity** | Is `A_w` associated with evidence-support outcomes? (PV-RQ1) | untested — this amendment |
| **Incremental predictive validity** | Does `A_w` add out-of-sample prediction beyond a pre-specified baseline? (PV-RQ2) | untested — this amendment |
| **Policy utility** | Does using the score inside a policy improve explanation reliability? (RQ2 / `DRAFT-E` §E1, Policy D) | separate, later, separately gated question |
| **Consequence-based allocation of verification effort** | Should verification effort be spent where the consequences of an erroneous acceptance are larger? | a **decision-theoretic rationale** that does not depend on the score's predictive validity at all |

**Correction:** any implication that a **null predictor-validity result automatically requires abandoning
consequence-based risk-conditioned verification is removed.** A null association weakens **the predictive
hypothesis only** — not every possible decision-theoretic rationale for allocating verification effort, and
not Policy Utility as such. This corrects the "abandon the risk-conditioned line" implication readable in
`TW-PV-01` v1.0 §1.1 and §13; **v1.0 is preserved unchanged as history**, and this section governs
interpretation prospectively for RQ1-SEA-01 and any write-up deriving from it.

## 5. Route L requirement

- The predictor-validity analysis uses **real-LLM-generated explanations (Route L)**.
- **Route T templated/mock explanations must not be combined with Route L in the primary analysis** of this
  amendment. Route T remains the RQ1 controlled-challenge benchmark for the verifier-validation objectives
  (RQ1 protocol §4, unchanged); this restriction concerns the **PV analysis inputs only**.
- **Route L remains BLOCKED** by its existing implementation and approval prerequisites: it is a separate,
  unauthorized, non-blocking request requiring provider/model/version/prompt/settings, a Track-B-class
  capture run with credential redaction, storage, and data-handling terms (`DECISIONS_AND_GATES.md` §3;
  RQ1 protocol §4, §14 Request 2). **No real-LLM artifacts exist.**
- **Do not execute Route L and do not acquire a model.** Route L execution and model acquisition remain
  separately unauthorized (§12).

## 6. Window-level predictor

**Flow-level score** (frozen E2 detector, per-flow):

```
a_i = -score_samples(x_i)
```

**Proposed window-level score** — the 95th percentile of flow-level anomaly scores in the originating
network window `w`:

```
A_w = Q_0.95({a_i : i in w})
```

- **Higher values mean greater anomaly. This is an uncalibrated anomaly score, not a calibrated
  probability** — never "probability of maliciousness" or any equivalent phrasing; no threshold or risk
  band is derived from it; the frozen E2 detector (`with_port`, 60 features, IF(100, 256, seed 42),
  contam 0.10; OP-A/OP-B thresholds) is unchanged, as are its score semantics.
- **Reconciliation with `TW-PV-01` v1.0 §4:** v1.0 wrote `A_w = -score_samples(x_w)` directly at window
  level; this amendment specifies the **95th-percentile aggregation of flow-level scores** as the operative
  definition for RQ1-SEA-01. v1.0 is not edited; the difference is documented here.
- **Required documentation before any analysis (all must exist, nothing here creates them):**
  1. **Window definition** — how a network window is delimited;
  2. **Flow membership** — which flow records belong to which window;
  3. **Frozen preprocessing and detector artifact** — preprocessing identity and the detector artifact
     hash the scores come from;
  4. **Aggregation implementation** — how `Q_0.95` is computed (method, ties, edge cases);
  5. **Handling of missing or insufficient flow records** — explicit exclusion reasons and counts.
- **No detector artifact, threshold, feature, or score-semantics change** is made or implied.

## 7. Sampling and blinding (if and when separately authorized — currently NOT authorized)

- **Before sampling:** inspect **anomaly-score variance and attack-class representation in the candidate
  frame** and document it (a frame-characterization step, not a draw).
- **Stratified sampling:** stratify by **window-level anomaly-score distribution** and **attack class**.
- **Annotator blinding (distinct from stratification):** annotators stay blind to **anomaly scores,
  severity/risk bands, model verdicts, and policy assignments** (consistent with `DRAFT-A` — reviewers must
  not infer verdicts from anomaly scores — and register #4 redaction). The **sampling design is
  score-informed; the annotation is score-blind**; the sampler and the annotator roles are separated so the
  strata information never reaches the labeling desk.
- **Grouping:** all claims from a window stay in the **same evaluation partition**.
- **Sampling and annotation remain separately unauthorized** (Request 3 NOT AUTHORIZED; register #5
  PENDING; `DRAFT-C` planning only). Nothing in this section is executed or authorized.

## 8. Outcome

Preserve the existing evidence-support ontology (register #1/#2; `DRAFT-A`):

| Label | Binary exploratory mapping |
|---|---:|
| `SUPPORTED` | 0 |
| `CONTRADICTED` | 1 |
| `INSUFFICIENT` | 1 |
| `UNVERIFIABLE` | **Exclude from primary binary analysis; report separately** |

- **Always report the full four-label distribution** (counts and denominators) for every population.
- **Evidence support is not factual correctness** — the two are kept distinct in every write-up.
- **Documented difference (not reconciled):** this mapping **excludes** `UNVERIFIABLE` from the primary
  binary analysis, per register #8 ("UNVERIFIABLE excluded; all four counts reported") and `TW-PV-01` v1.0
  §5.1. The RQ1 protocol §8 binary-AUROC population folds `Unverifiable` into NOT SUPPORTED. Both cite #8;
  **the difference is recorded here for the PV analysis and the RQ1 §8 text is left untouched.**

## 9. Statistical design (documented — NOT executed)

**The `TW-PV-01` v1.0 four-model ladder (M-A…M-D) is NOT retained as the primary analysis.** It is replaced
by **one parsimonious, pre-specified primary exploratory logistic regression:**

```
logit(P(Y=1)) = beta0 + beta1*A_w + sum(gamma_j*X_j)
```

- The covariates `X_j` must be **few, scientifically justified, and selected before analysis** (pre-
  specified in the eventual analysis record; no data-driven covariate selection, no test-set tuning).
- **The effective sample size for the anomaly predictor (`beta1`) is the number of independent windows, not
  claims.** Claims from a window are **dependent** — treating claims as independent would overstate
  precision.
- **Window-grouped evaluation is required** (all claims of a window travel together across partitions).
- **Cluster-aware uncertainty reporting is required** (window/day-cluster level; naive claim-level intervals
  are not acceptable).
- **The existing eight-independent-cluster confirmatory requirement remains** (`DRAFT-E` §E5; register #9).
  **The currently documented three day-level clusters (Wednesday, Thursday, Friday, across six held-out file
  partitions) do not satisfy it.** **Do not artificially split days to manufacture independent clusters**
  (`DRAFT-E` §E5 forbids reclassifying CSV files as independent incidents).
- **A window-level bootstrap may be considered only when the number of independent windows and clusters
  makes it defensible. It is not run now** — bootstrap and reliability statistics remain unauthorized
  (§12).

## 10. Proposed equivalence margin

```
-0.03 <= delta_AUROC <= +0.03
delta_AUROC = AUROC_with_Aw - AUROC_baseline
```

- This margin is a **proposed design choice requiring justification before analysis** (and separate
  approval); it is not in force.
- **Do not claim equivalence from a non-significant test.** Any equivalence conclusion requires an
  appropriate **confidence interval or formal equivalence procedure**.
- Nothing under this heading is computed now.

## 11. Generator uncertainty

- If **generation log probabilities or entropy are consistently available and separately authorized**, they
  may be considered in a **secondary sensitivity analysis** only.
- **If unavailable, report the reduced analysis.** **Do not claim incremental predictive value beyond
  generator uncertainty.** Availability is currently **unverified** (no entropy/log-probability artifact
  located; `DRAFT-E` §E2 records the same gap for Policy C).

## 12. Approval dependencies and status

**This amendment is a design/documentation approval only.** The following remain **NOT GRANTED**,
unchanged by `RQ1-SEA-01`:

| Authorization | State |
|---|---|
| Sampling / data collection | **NOT GRANTED** (Request 3; `DRAFT-C` planning only) |
| Annotation / adjudication / pilot | **NOT GRANTED** (Request 3; register #5 PENDING) |
| Model acquisition | **NOT GRANTED** (Request 4; #7 BLOCKED; #10 conditional, documentation-only) |
| Route L execution / new explanation generation | **NOT GRANTED** (separate request; §5) |
| Metadata instrumentation / code changes | **NOT GRANTED** |
| Smoke testing | **NOT GRANTED** (#10 conditions (a)–(g)) |
| Calibration / threshold or risk-band activation | **NOT GRANTED** |
| Policy C / Policy D implementation | **NOT GRANTED** (`DRAFT-E` §E2, blocked) |
| Bootstrap / reliability statistics | **NOT GRANTED** |
| Confirmatory statistical analysis | **NOT GRANTED** (8-cluster rule unmet) |
| External registration | **NOT COMPLETED** |
| **Formal mentor confirmation of `RQ1-SEA-01`** | **PENDING** (§0.2) |

**Next dependencies, in order:** formal mentor confirmation of `RQ1-SEA-01` + formal document
reconciliation of the revised RQ1 amendment (a patch-proposal/review record per the
`RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md` convention) → the separately governed activity approvals, each
on its own merits → sampling → annotation/adjudication → PV analysis → only afterwards any governance
decision about consequence-based verification or Policy D.

## 13. Current feasibility limitations and blockers

- **No predictor-validity results exist.** Nothing has been sampled, annotated, adjudicated, instrumented,
  fitted, or computed under `TW-PV-01` or `RQ1-SEA-01`.
- **Route L blocked** (§5) — no real-LLM explanations exist; the PV analysis cannot even be defined against
  data yet.
- **Window-level aggregation undefined in practice** (§6) — the required window/flow/aggregation
  documentation does not exist yet.
- **Three day-clusters < required eight** (§9) — confirmatory inference impossible; exploratory only.
- **Generator-uncertainty availability unverified** (§11).
- **Annotation 0 of 42 labels** (DI-001); second reviewer #5 PENDING; sampling not authorized.

## 14. Critical-path status

- The predictor-validity analysis is **secondary and exploratory**. **It must not be made a dependency of
  the six-week primary RQ1/RQ2 critical path** (bundle "six-week scope"; `DRAFT-E` decision-register item
  D-24).
- **Friday, 20 November 2026 fallback:** recorded so it remains visible wherever the existing schedule
  records it. **Verified 2026-11-11: no existing repository schedule record contains a 20 November
  fallback** (repo-wide search of `*.md`/`*.tex`/`*.txt`; the only schedule artifacts found are the **13
  November 2026** #5 response deadline — researcher-supplied instruction dated 6 November 2026 — and the
  six-week workstream scope, D-24, with no defining artifact located). The fallback is therefore recorded
  here as a **researcher-supplied instruction dated 11 November 2026**: it creates no schedule change,
  authorizes nothing, and does not alter any deadline.

## 15. Change history

| Version | Date | Change | Status |
|---|---|---|---|
| 1.0 | 2026-11-11 | Initial amendment. Researcher APPROVED integration into RQ1 as secondary exploratory analysis (design/documentation only); mentor feedback RECEIVED and incorporated (researcher-relayed); formal mentor confirmation PENDING; external registration NOT COMPLETED; activity authorization NONE. Incorporated into the RQ1 protocol as §16. | **Current** |

*Future versions must be appended here with date and approval status; earlier versions are never silently
rewritten. Formal mentor confirmation, when it occurs, is recorded as a separate dated event with its own
provenance — it is never assumed.*
