# ThreatWeave RQ1 Implementation Handoff — 2026-11-07

**Type:** documentation-only handoff (cybersecurity implementation + gated RQ1 research workflow).
**Status:** records decisions (provenance corrected 2026-11-07) and open dependencies. **It grants nothing,
authorizes nothing, and changes no gate.** Source records remain authoritative: `APPROVAL-REGISTER.md` (rows
#1–#10 + dated 7 November 2026 notes), `DECISIONS_AND_GATES.md` (§1–§9), `DRAFT-A`–`DRAFT-E`, and the R4
protocol. **Provenance: the 7 November 2026 recordings followed an AI-assisted review, not mentor review.
The RQ1-NLI criteria (AUROC ≥ 0.70; lower 95% confidence bound > 0.50; Cohen's κ ≥ 0.60) and the claim-score
aggregation formula are Researcher-adopted after AI-assisted review; mentor confirmation pending — the real
mentor has approved neither.** **No methodological decision recorded here overrides separate
activity-authorization gates, and no mentor approval exists to override them.**

---

## 1. Research objective and scope

- **Frozen research question** (`DRAFT-E`): does a calibrated ML detection-risk signal in
  evidence-acquisition/claim-verification policy improve incident-explanation reliability beyond
  retrieval-quality/answer-uncertainty policies? Preregistration is **internally frozen, explicitly not
  externally registered**.
- **RQ1 (protocol D6):** verifier-versus-human-label validation on adjudicated claim–evidence labels
  (RQ1-NLI semantic verifier; RQ1-Lex lexical comparator). **RQ2:** policy comparison / unsafe acceptance.
- **Scope of this handoff:** what a future implementation team must build and record for the RQ1-NLI
  evaluation **after** each activity gate is separately opened. Nothing in this document is executable today.

## 2. Frozen detector context (unchanged; descriptive only)

| Item | Value |
|---|---|
| Dataset | CICIDS2017 combined 2.8M × 81 (`data/combined/MANIFEST.json` + 8 raw CSVs); 15-stage preprocessing; Monday-train / Tuesday-val / Wed–Fri-test splits |
| Primary model | **E2 `with_port` — 60 features** (Destination Port first), IF(100, 256, seed 42), contam 0.10; model hash `559fdb30…`, preprocessing hash `92cc4470…` |
| Reference model | **E1 `baseline_no_port` — 59 features**, contam 0.001 (ablation; runtime E2-only) |
| Frozen thresholds | E2 OP-A `0.5219193851693676` / OP-B `0.4878500998020172`; E1 OP-A `0.6576679754826764` / OP-B `0.48229628252383705` — **frozen as data, never activated** |
| Anomaly score | **`-score_samples()` — higher = more anomalous**; decision rule `score >= threshold` |
| Manuscript metrics | D013: corrected E2 metrics (`detector_eval_p18_corrected/`, script v1.1) approved for manuscript reporting 2026-10-26 — arithmetic pooling fix only |
| Boundary | `/detect` never calls an LLM; LLM only via `/explain` with grounding validation |

## 3. Proposed RQ1-NLI evaluation criteria — **criteria, NOT results**

Recorded in `APPROVAL-REGISTER.md` dated entry **D-13 (status: Researcher-adopted after AI-assisted review;
mentor confirmation pending — not mentor-approved)**. **Cohen's κ ≥ 0.60 is scoped to this proposed RQ1-NLI
acceptance criterion; the criterion values are unchanged:**

- **AUROC ≥ 0.70** (point estimate)
- **Lower 95% confidence bound > 0.50**
- **Cohen's κ ≥ 0.60**
- **Scope: RQ1-NLI only** (RQ1-Lex has no support score; it reports overall acceptance rate).

**No AUROC, confidence bound, or κ has been computed. Recording these criteria does not imply achieved
performance.** Register row #8 (30+30 per-class floor; AUROC CI > 0.5; calibration-if-probabilistic) remains
the feasibility screen, unchanged. Acceptance evaluation is impossible until annotation, adjudication,
reviewer overlap, and a validated NLI score all exist.

## 4. Candidate claim-score aggregation — unresolved implementation details

```
claim_score = max(entailment_probability across passages) - max(contradiction_probability across passages)
```

- **Proposed score aggregation — NOT the A5 label rule.** **Status: Researcher-adopted after AI-assisted
  review; mentor confirmation pending — not mentor-approved.** **A5 (register #2) remains the existing label
  rule** (≥1 `SUPPORTS` and no `CONTRADICTS` → `SUPPORTED`; mixed → `INSUFFICIENT_EVIDENCE` +
  `conflict_flag=true`); passage-level stances are preserved; contradictory passages are never silently
  discarded. The score rule does not replace, modify, or reinterpret A5.
- **Not implemented; not validated.** No NLI model is acquired; no scoring code exists.
- **Requires a precise implementation specification before any implementation:**
  1. **NLI output mapping** — raw logits vs probabilities; model-label → class mapping; score range.
  2. **Missing/invalid-output handling** — error / abstention / absent / non-finite outputs.
  3. **Evidence-set definition** — which passages enter the max (retrieval inputs, deduplication, ordering,
     top-k cutoffs).
  4. **Ties** — equal maxima; `claim_score = 0` boundary cases.
  5. **Mixed-evidence reporting** — how A5 conflict cases are surfaced alongside the score.
- **No threshold is approved by this decision.** Bands 0.70/0.80/0.90 stay frozen-as-data, never active.

## 5. Required four-population reporting and binary AUROC population (D-35, recorded 2026-11-07)

Always report **four adjudicated populations separately**: (1) full adjudicated (all four Axis-1 labels,
counts always reported); (2) policy-excluded `Unverifiable` (own count/denominator; excluded from AUROC
regardless of score availability; never counted as missing-score); (3) AUROC-eligible scored; (4) missing-score
(three-class claims lacking a valid score — error/abstention/absent/other; counts, denominators,
adjudicated-class breakdown).

- **Binary AUROC population retained per register #8 (researcher-approved):** `Supported` vs
  (`Contradicted` + `Insufficient`),
  **`Unverifiable` excluded** (register #8; `DRAFT-D` D3). Widening requires a register amendment (D-12).
- No arbitrary scores; no silent exclusion; policy exclusion never conflated with missing scores.
- Missing-score sensitivity analysis: **out of scope — proposed, unapproved, not run.**
- **Answer rate (RQ1-NLI)** = non-abstained, non-error verdicts / all claims submitted to the verifier —
  errors and abstentions reported separately and kept in the denominator; distinct from score availability.

## 6. Required reliability and bootstrap reporting specifications

**Reliability (D-34/D-14, recorded 2026-11-07; working specification; estimator recorded in
`DECISIONS_AND_GATES.md` §7 R-C):**
- **Cohen's κ primary, Gwet's AC1 prevalence-robust companion** (working specification, corrected
  2026-11-07 — earlier "AC1 as primary" wording superseded), nominal (unweighted), per axis, claim-level
  (A5 applied per reviewer); references: **Cohen (1960) *EPM* 20(1), 37–46; Gwet (2008) *BJMSP* 61(1), 29–48**.
- κ estimator: unweighted multi-category, `Pe = Σ p1k · p2k`; AC1 estimator:
  two-rater unweighted multi-category (q = 4 Axis-1, q = 3 Axis-2); κ undefined exactly when `1 − Pe = 0`
  (or n = 0 / <2 raters),
  checked on actual marginals — never from category counts; report "undefined", never 0/1, never imputed.
- **AC1 confidence-interval method: UNSPECIFIED — must be recorded before any computation (open).**
- **Cohen's κ ≥ 0.60 is a proposed RQ1-NLI acceptance criterion (§3; Researcher-adopted after AI-assisted
  review; mentor confirmation pending)**; AC1 has **no floor**. Prevalence and raw
  agreement accompany every value; neither statistic is interchangeable with the other.

**Bootstrap (D-02, recorded as reporting approach; parameters in `DECISIONS_AND_GATES.md` §7 R-B):**
- **B = 10,000** replicates of whole windows — **the protocol specifies window-level cluster bootstrap
  (resampling unit = the whole window, never claims/pairs); recorded, decision not reopened**;
  **recorded fixed
  seed** (value recorded at run time); **95% percentile interval**.
- **Always report `B`, `B_defined`, `B_undefined`** per statistic; any defined-replicates-only interval is
  **labelled explicitly conditional** with conditioning disclosed; the **5% undefined-replicate proportion is a
  reporting flag, not a suppression threshold**; undefined replicates **never silently discarded**.
- **No bootstrap has been run or authorized**; execution stays separately gated.

## 7. Expected provenance, reproducibility, and audit records

- **Provenance status (corrected 2026-11-07):** the RQ1-NLI criteria (AUROC ≥ 0.70; lower 95% confidence
  bound > 0.50; Cohen's κ ≥ 0.60) and the `max(entailment) − max(contradiction)` aggregation formula are
  **Researcher-adopted after AI-assisted review; mentor confirmation pending** — recorded as a working
  methodological specification, **not as mentor approval**; the AI-assisted review must never be described as
  mentor review. Other 2026-11-07 entries (D-15, D-05, D-18, D-02, D-14, D-34, D-35) carry an earlier
  mentor-approval attribution that is **unverified — flagged, not resolved**.
- **Approval register** with dated provenance (`APPROVAL-REGISTER.md` rows #1–#10 + 2026-11-07 notes).
- **Decision/gate records** (`DECISIONS_AND_GATES.md` §1–§9) and **append-only session history**
  (`HANDOFF_LOG.md`); state/audit files (`PROJECT_STATE.md`, `RESEARCH_AUDIT.md`, `IMPLEMENTATION_AUDIT.md`).
- **Model provenance before any NLI use:** unnamed lawful source → must be named; pinned Hub revision; per-file
  **sha256**; retained license record; `sentencepiece` dependency flag; `MODEL-ACQUISITION-CHECKLIST.md`
  **§§2–6** (mismatch aborts).
- **Annotation records** per `DRAFT-A` A6: claim text, passage text, provenance (source ID, corpus version,
  retrieval rank), stance, reviewer judgments, adjudicated label, conflict flags — originals preserved.
- **Reproducibility:** fixed seeds recorded; row-level disjointness proof; frozen-detector regression hashes;
  smoke artifacts (if ever authorized) outside the repo; every computed statistic reported with its
  population, n, denominators, and `B`/`B_defined`/`B_undefined` where bootstrapped.
- **Designated dated baseline:** `Harshil_Thakkar_24aiml068.pdf`, SHA-256
  `32489b5a5813ac4b1eb3720005856c8214f5ce24e731e073831e43460bf3d976` (8 pages, pdfTeX 2026-10-27 06:18 UTC) —
  designation only: **receipt unconfirmed (D-31), `.tex` unlocated (D-32), post-R4 manuscript not
  established (D-33)**.

## 8. Explicit engineering dependencies (ordered; all currently unmet)

1. **NLI model acquisition** — lawful source named, pinned revision, sha256, license, `sentencepiece`,
   checklist §§2–6 → **NOT AUTHORIZED** (Request 4; #10 (a)(d)).
2. **Score specification** — §4's five open details (output mapping, missing-output handling, evidence-set
   definition, ties, mixed-evidence reporting) + score definition/normalization recorded.
3. **Reliability CI method** — AC1 CI method (and κ CI method) recorded before any computation.
4. **Reviewer availability** — actual second reviewer identified and confirmed (arrangement recorded
   2026-11-07 — attribution unverified, flagged; identity/availability unresolved); scope question
   (sheet D4(b)) closed.
5. **Annotation + adjudication** — Request 3 NOT AUTHORIZED; 0 claim–evidence rows exist; DI-001 (0/42) open.
6. **Sampling** — 60-window frame allocation is planning only; disjointness proof; pilot yield determines the
   claim count (D-08); 30+30 per-class screen unproven at any allocation.
7. **Smoke test** — #10 conditions (a)–(g) before any pilot consideration; weights absent from local cache.
8. **Calibration / thresholds** — validated scores on separate calibration data (D4) before any activation.
9. **Confirmatory inference** — 8-day-cluster rule **unmet** (6 partitions / 3 day-clusters); registered
   prereg + E4 clear; until then all analyses are exploratory.

**Current runtime baseline:** the **lexical verifier (RQ1-Lex, default-off, `POST /verify-claims`) is the
current baseline. It is a heuristic comparator and is NOT a validated semantic entailment model** — it has no
support score, reports overall acceptance rate only, and makes no performance claim (register #7, #30 row,
`DRAFT-D` D1/D2/D3).

## 9. Non-goals and authorization gates

**Non-goals of this handoff:** no implementation, no code/tests/model files/experiment configs/datasets
touched; no model acquisition; no smoke tests or experiments; no window sampling or annotation; no bootstrap
or reliability calculations; no calibration or threshold activation; no verifier integration or deployment; no
confirmatory analysis; no commits or staging.

**Gates that remain closed regardless of recorded methodological decisions:** Requests 3 (annotation/pilot) and 4
(acquisition) NOT AUTHORIZED; #5 overlap arrangement recorded but reviewer availability unconfirmed;
#7 smoke BLOCKED (weights absent); #10 conditional documentation-only (a)–(g); thresholds/calibration gated;
8-cluster confirmatory rule unmet; DI-001 0/42; literature review ABSENT. **The 2026-11-07 recorded
decisions — D-02, D-05, D-13, D-14, D-15, D-18, D-34, D-35 — change no activity gate**: the D-13 criteria and
the aggregation formula are Researcher-adopted after AI-assisted review with mentor confirmation pending, the
remaining entries' mentor-approval attribution is unverified (flagged: `DECISIONS_AND_GATES.md` §9.4 flag 4),
and **no mentor approval exists** — each activity still requires its own
explicit authorization and prerequisites.

---

*Prepared 2026-11-07, documentation-only pass. Sources read for this handoff: `PROJECT_STATE.md`,
`RESEARCH_AUDIT.md`, `DECISIONS_AND_GATES.md`, `HANDOFF_LOG.md`, `IMPLEMENTATION_AUDIT.md`,
`APPROVAL-REGISTER.md`, `RQ1-MENTOR-DECISION-SHEET-PROPOSED-PICKS.md`, `RQ1-MENTOR-DECISION-SHEET.md`,
the R4 protocol, and `RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md` (read only — not modified). No code,
protocol, register history, DRAFT, manuscript, or experiment artifact was changed by the creation of this
document.*
