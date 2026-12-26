# DECISIONS_AND_GATES.md — Frozen decisions + approval authority (record only; grants nothing)

The approval register (`docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md`) and original decision
records remain authoritative. This file summarizes them for session preflight. Statuses below verified at HEAD;
any change requires its own authorized decision — never inferred from this summary.

## 1. Frozen technical decisions

| ID / area | Decision | Source | Date |
|---|---|---|---|
| Detector primary | E2 `with_port`, 60 feats (Destination Port first), IF(100, 256, seed 42), contam 0.10 | `results.json:9-11`, `FINAL_ML_REPORT.md`, P0 manifest hashes | 2026-08-22 |
| Detector reference | E1 `baseline_no_port`, 59 feats, contam 0.001 (ablation; runtime E2-only) | same + `ml_service.py:203-206` | 2026-08-22 |
| Thresholds | E2 OP-A `0.5219193851693676` / OP-B `0.4878500998020172`; E1 OP-A `0.6576679754826764` / OP-B `0.48229628252383705` | `results.json`, sweep CSVs, `ml_service.py:35-38` | 2026-08-22 |
| **D013 — Corrected detector metrics approved for manuscript** | Researcher approved `detector_eval_p18_corrected/` (script v1.1 pooling correction, generated 2026-10-26T11:33:38Z) for manuscript reporting. Scope: arithmetic pooling fix only — Tuesday validation excluded from pooled test totals via `should_pool_split("val")`. OP-A frozen threshold `0.5219193851693676`; OP-B frozen threshold `0.4878500998020172` (criterion: max Tuesday validation F1, tie-break min FPR — confirmed in `results.json config.contamination_selection` and `FINAL_ML_REPORT.md §8`). Model hash `559fdb30…`; preprocessing hash `92cc4470…` (both verified). All other gates (model acquisition, annotation, calibration, threshold activation, confirmatory analysis, #5, #7, #10) remain unchanged. | Researcher explicit authorization 2026-10-26; `OP_B_THRESHOLD_PROVENANCE_AUDIT.md`; `FINAL_DETECTOR_METRIC_PROVENANCE_AUDIT.md` | **2026-10-26** |
| Score semantics | `-score_samples()`; higher = more anomalous; `score >= threshold` | `ml_service.py:280-314` | — |
| Detector↔LLM boundary | `/detect` never calls LLM; LLM only via `/explain` with grounding validation | `detection_service.py:71-77`, `llm_validation.py` | — |
| Severity | Placeholder bands (0.80/0.65/thr/thr×0.90) + `INITIAL PLACEHOLDER CALIBRATION` note | `severity_service.py:22-50` | — |
| Retrieval | 697 docs / MiniLM-L6-v2 / 384-d / FAISS `IndexFlatIP` top-k cosine; candidate-only IDs | `metadata.json:1-7`, `vector_store.py:57-97` | 2026-09-20 |
| Verify surface | Isolated `POST /verify-claims`, default-off 503, lexical v1 only, A1/A2 open | Commits `0deb402`/`69c1b36`, `CLAIM_VERIFICATION.md` | 2026-10-13/14 |
| Score/risk gates | Always-unavailable by design; 0.70/0.80/0.90 frozen-as-data, never active | `support_score.py:18-23`, `risk_band.py:28-38`, policy table | — |

## 2. Research approvals (register #1–#10 + D013, verified)

APPROVED: #1 schema, #2 aggregation (mixed→INSUFFICIENT+conflict_flag), #3 qualifications, #4 blinding,
#6 sampling (planning only), #8 (30+30 screen, AUROC CI>0.5), #9 (cluster-robust CIs, 8-cluster rule).
**D013 APPROVED 2026-10-26**: corrected E2 detector metrics (`detector_eval_p18_corrected/`, script v1.1) for manuscript reporting — arithmetic pooling fix only; thresholds and all other gates unchanged.
**PENDING: #5** second reviewer (fallback NOT activated). **#7**: candidate selected, smoke BLOCKED (weights absent).
**#10: CONDITIONAL documentation-only** — clauses: (a) no acquisition authorized (needs separate explicit
authorization + lawful source); (b) isolated offline smoke only; (c) no dependency/code/detector/threshold/pilot
changes; (d) revision-pin + sha256 gates; (e) fail→BLOCKED; (f) success→feasibility only; (g) score/agreement/pilot/
calibration/confirmatory remain gated.

## 3. Explicitly prohibited (unless separately authorized per above)

Retraining; threshold/artifact/feature changes; DeBERTa download or install; threshold activation; pilot start;
annotation exercises; external preregistration filing; real-LLM evaluation runs; production-flag enablement;
pushing; rewriting history; committing secrets; reorganizing the tree.

## 4. Prerequisites for gated activities

- Smoke execution: (a)-authorization + checklist §6 (files + hashes + offline load + label mapping).
- Pilot: smoke pass + score definition/normalization + #5 resolved + 10-window yield vs 30+30 + disjointness proof.
- Thresholds: approved + validated score on separate calibration data (D4).
- Confirmatory D-vs-C: 8-cluster rule (currently 6 partitions / 3 day-clusters — unmet) + registered prereg + E4 clear.
- RAG validity: DI-001 adjudication (0/42) + owner items (reviewer count, held-out size, acceptance criteria, schema).

## 5. Reconsideration conditions

A frozen decision reopens only on: new contradicting evidence recorded with source, or explicit owner/researcher
authorization noting rationale — recorded as a new register entry, never by editing history. Stale-wording fixes
(route counts, doc staleness notes) are editorial, not decisions, and need only owner review.

## 6. Decisions recorded 2026-11-07 (provenance corrected 2026-11-07 — AI-assisted review, NOT mentor review; documentation only; grants no execution authority)

**Provenance (corrected 2026-11-07):** the 2026-11-07 recording followed an **AI-assisted review** of the
one-page sheet `docs/reliability/claim-evidence-annotation/RQ1-MENTOR-DECISION-SHEET-PROPOSED-PICKS.md`
and the R4 proposal — **this AI-assisted review is NOT mentor review, and it must never be described as
mentor review.** **The RQ1-NLI criteria (AUROC ≥ 0.70; lower 95% confidence bound > 0.50; Cohen's κ ≥ 0.60)
and the claim-aggregation formula `max(entailment probability) − max(contradiction probability)` have the
status: Researcher-adopted after AI-assisted review; mentor confirmation pending.** The real mentor has
**not** approved these criteria or this formula — do not state or imply otherwise. The remaining entries in
the table (D-15, D-05, D-18, D-02, D-14, D-34, D-35) were recorded under the same 2026-11-07 event with an
earlier "mentor approval" attribution that this correction does not re-verify — **discrepancy reported, not
silently resolved (§9.4 flag 4).** **Mentor name, exact response wording, and approval timestamp are NOT
recorded — none was supplied and none is invented.** Recording is documentation only: `APPROVAL-REGISTER.md`
rows #1–#10 remain untouched (approval statuses and experimental gates unchanged), and nothing below
authorizes execution.

| Item | Decision recorded 2026-11-07 | Conditions preserved with the record | Source |
|---|---|---|---|
| **D-13** | **Status: Researcher-adopted after AI-assisted review; mentor confirmation pending.** **Proposed RQ1-NLI acceptance criteria:** **AUROC ≥ 0.70 (point estimate); lower 95% confidence bound > 0.50; Cohen's κ ≥ 0.60** — two-layer AUROC plus the κ layer, **κ scoped to this proposed RQ1-NLI acceptance criterion; criterion values unchanged** | RQ1-NLI only (RQ1-Lex has no support score); register row #8 stays the feasibility screen (30+30, AUROC CI > 0.5); **criteria ≠ results — no AUROC, bound, or κ has been computed; nothing implies achieved performance** | two AUROC layers: sheet pick D-13 (proposal P1 area/D-13, sheet §C); κ layer: proposal §11 (researcher-proposed there) + 2026-11-07 bounded instruction — **not on the sheet** |
| **D-15** | **Proposed reallocation within the 60-window frame: ~20 calibration windows (incl. the 10-window pilot) + 40 test windows** | **Requires a register row #6 amendment (owner action) — register still reads 40+80=120 "APPROVED FOR PLANNING"**; the ~300-claim figure is a **planning estimate only** — not a guaranteed yield and not evidence the 30+30 screen is met; **no windows allocated or sampled; no annotation authorized**; claim count fixed only after pilot yield (D-08 RES) | sheet pick D-15 + yield caveat; sheet §B |
| **D-05 / reviewer #5 arrangement** | **Qualified second reviewer may double-annotate 100% of labeled claims** (instead of the ≥20% minimum); **second reviewer must not be an author of the controlled cases** | **Register row #5 still reads PENDING — updated only by the owner's authorized process (not edited here)**; fallback (20% re-label after ≥7 days) not activated; 13 Nov 2026 deadline remains a researcher-supplied instruction dated 6 Nov 2026; the scope question (whether "100%" covers all Route T benchmark items + subsequent real-data annotation, sheet D4(b)) is **still open** | sheet "Additional mentor decisions" D-05; sheet §D row D4 |
| **D-18** | **Designated dated manuscript baseline: `Harshil_Thakkar_24aiml068.pdf`, SHA-256 `32489b5a5813ac4b1eb3720005856c8214f5ce24e731e073831e43460bf3d976`** (8 pages; pdfTeX build 2026-10-27 06:18 UTC) | Designation resolves **which file only**: **distinct from the current manuscript and from any mentor-reviewed version**; mentor **receipt unconfirmed (D-31)**; **`.tex` source unlocated (D-32)**; post-R4 manuscript **not established (D-33)**; v4 `.tex` RQ1 divergence (sheet §A) unchanged; file located at `C:\Users\Admin\Downloads\Harshil Thakkar_24aiml068.pdf` (name variant), hash **re-verified by this pass 2026-11-07 — identical** | sheet D-18; proposal §0/D-18 |
| **D-34** | **References adopted: Cohen (1960) *EPM* 20(1), 37–46 for κ; Gwet (2008) *BJMSP* 61(1), 29–48 for AC1** (calculation method / authoritative reference) | Per-axis, unweighted (nominal), claim-level, A5 applied per reviewer; **neither statistic is an acceptance criterion** *(superseded in part — Cohen's κ ≥ 0.60 is now the proposed RQ1-NLI acceptance criterion under D-13, Researcher-adopted after AI-assisted review, mentor confirmation pending; AC1 stays criterion-free — §9.4 flag 1)*; estimator + CI method recorded in §7 below (CI method still unspecified — see flags) | sheet pick D-34 |
| **D-14** | **Per-axis κ primary; binary κ reported alongside** (side by side) | Resolves the `DRAFT-B` B4 vs protocol §6/§8 conflict as recorded; reporting statistic only — no pass/fail | sheet pick D-14 |
| **D-02** | **Bootstrap reporting approach:** always report `B`, `B_defined`, `B_undefined`; any defined-replicates-only interval labelled **explicitly conditional** with conditioning disclosed; **5% undefined-replicate proportion = reporting flag, not a suppression threshold**; undefined replicates never silently discarded | A **reporting approach**, not authorization to run bootstrap — **execution remains separately gated**; no bootstrap has been run in any pass; parameters recorded in §7 | sheet pick D-02; proposal P1 |
| **D-35** | **Four-population reporting accepted** (full adjudicated / policy-excluded `Unverifiable` / AUROC-eligible scored / missing-score, with counts, denominators, adjudicated-class breakdown) | **Approved binary AUROC population retained — `Unverifiable` excluded (register #8, `DRAFT-D` D3); widening it requires a register amendment (D-12 unchanged)**; **missing-score sensitivity analysis remains out of scope — proposed, unapproved, not run** | sheet pick D-35; proposal P5/§5 |

**Conflicts flagged, not resolved (see report):** (i) the sheet's own D-05 text says "#5 status remains
PENDING" while the recorded 2026-11-07 decision covers the 100%-overlap arrangement — recorded as
*arrangement recorded, register row #5 status unchanged pending owner action*; (ii) register row #6 (120
windows) and row #5 (PENDING) still carry pre-decision text; (iii) the 1,208-line proposal still describes
plain max-entailment aggregation, which the researcher selection in §7 supersedes — **the proposal was
deliberately not edited**.
*2026-11-07, Phase 2 update:* flags (i) and (ii) are now addressed by an **appended dated section in
`APPROVAL-REGISTER.md`** (rows #1–#10 preserved verbatim; arrangement recorded with identity/availability
still unresolved; planning allocation recorded as 60-frame). Flag (iii) stands — the proposal remains unedited.
*2026-11-07, provenance-correction update:* the entries in the table above other than D-13 (D-15, D-05,
D-18, D-02, D-14, D-34, D-35) carry an earlier "mentor approval" attribution recorded under the same
2026-11-07 event; this correction **does not re-verify those attributions** — reported as a discrepancy,
not silently resolved or silently left (§9.4 flag 4).

## 7. Researcher-selected methodological decisions (selected 2026-11-07 — working methodological specification; distinct from any mentor approval)

These are **researcher methodological selections — working specification status, not mentor-approved** —
recorded explicitly and separately from §6. **No mentor approval exists for any item in this section.**
They change no approval gate and authorize no activity.

| ID | Researcher selection | Distinctions / conditions |
|---|---|---|
| **R-A — claim score aggregation** | **`score = max(entailment probability) − max(contradiction probability)` across the claim's passages** — **Status: Researcher-adopted after AI-assisted review; mentor confirmation pending** (not mentor-approved; not implemented; not validated) | **Distinct from A5** (register #2, approved): A5 remains the deterministic **label** rule (≥1 `SUPPORTS` and no `CONTRADICTS` → `SUPPORTED`; mixed → `INSUFFICIENT_EVIDENCE` + `conflict_flag`) — this is a **score-space** rule only and does not replace, modify, or reinterpret A5; contradictory-passage **label** handling stays exactly as A5 states; any change to A5 still needs its own approval. Supersedes the plain max-entailment wording proposed in `RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md` — **that proposal was not edited** (flagged, not silently reconciled) |
| **R-B — bootstrap parameters** | **B = 10,000 replicates; recorded fixed seed (value recorded at run time); 95% percentile interval; report `B`, `B_defined`, `B_undefined` per statistic; conditional intervals labelled with conditioning disclosed; undefined replicates never silently discarded; 5% = reporting flag (per §6 D-02)**. **The protocol specifies window-level cluster bootstrap: the resampling unit is the whole window — never claims or claim–passage pairs** (protocol `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` resampling section; proposal resampling section). **Recorded, not reopened — this pass does not reconsider the resampling unit and does not introduce claim-level resampling** | Satisfies the "decision recorded before execution" precondition **as documentation only** — bootstrap **execution remains separately authorized-gated** (no bootstrap run has occurred; none is started here); seed value is **not yet recorded** because no run exists |
| **R-C — reliability statistics** | **Working specification (2026-11-07 provenance correction): Cohen's κ primary, Gwet's AC1 prevalence-robust companion** — nominal (unweighted), per axis, claim-level (A5 applied per reviewer); references per §6 D-34: **Cohen (1960) *EPM* 20(1), 37–46 (κ); Gwet (2008) *BJMSP* 61(1), 29–48 (AC1)**. **Estimator recorded:** κ = Cohen (1960) unweighted multi-category, `Pe = Σ p1k · p2k`; AC1 = Gwet (2008) two-rater unweighted multi-category (q = 4 Axis-1, q = 3 Axis-2). **This supersedes the earlier "Gwet's AC1 as primary, Cohen's κ alongside" wording — that wording was wrong and is corrected here** (earlier text stands as history, marked superseded) | **CI method: NOT SPECIFIED in any current record — must be recorded before any computation (flagged, not invented).** 0 double-annotated claims; neither computed; computation gated on annotation + confirmed reviewer availability. **AC1 has no floor** (none proposed anywhere). *Phase 2 (2026-11-07): the blanket "neither statistic is an acceptance criterion" wording below/in §6 is **superseded in part** — **Cohen's κ ≥ 0.60 is a proposed RQ1-NLI acceptance criterion under D-13 (Researcher-adopted after AI-assisted review; mentor confirmation pending; κ scoped to that proposed criterion)** — see §9.* |
| **R-D — reporting structure** | **Four adjudicated populations reported** (full adjudicated / policy-excluded `Unverifiable` / AUROC-eligible scored / missing-score) with explicit **exclusion and missing-score reporting** (counts, denominators, adjudicated-class breakdown) | **Retains the approved binary AUROC population** (`Supported` vs `Contradicted` + `Insufficient`, `Unverifiable` excluded — register #8, `DRAFT-D` D3); no arbitrary scores; no silent exclusion; policy exclusion never conflated with missing scores (consistent with §6 D-35) |

## 8. Still pending after the 2026-11-07 decision recording (AI-assisted review — nothing below is resolved by it)

- **Owner register actions:** new/updated register entries for D-13 (two-layer criterion), D-15 (#6
  amendment), D-05 (#5 status), D-34/D-14/D-02/D-35 — **register text unchanged by this pass**.
  *2026-11-07 Phase 2: performed — appended dated decision notes to `APPROVAL-REGISTER.md` (rows #1–#10
  preserved verbatim); reviewer identity/availability still unresolved; no activity authorized (§9).*
- **Still PENDING / unresolved:** reviewer decision #5 register status + scope question (sheet D4(b));
  DI-001 (0/42 labels); AC1/κ **CI method unspecified**; D-31 mentor receipt, D-32 `.tex` source, D-33
  post-R4 manuscript; D-08 claim count (fixed after pilot yield); literature review ABSENT; 8-cluster
  confirmatory rule unmet (3 day-clusters).
- **Still requiring separate authorization:** model acquisition (Request 4 / #10(a)(d) — lawful source,
  pinned revision, sha256, license, `sentencepiece`, checklist §§2–6); smoke test (#10 conditions a–g);
  annotation + pilot (Request 3); window sampling/allocation execution; bootstrap execution; calibration;
  threshold activation; verifier integration; confirmatory analysis; commits/staging. The 2026-11-07
  recorded decisions (researcher-adopted after AI-assisted review; **mentor confirmation pending — no
  mentor approval exists**) **override none of these gates**.

## 9. Phase 2 register reconciliation + implementation specification (2026-11-07 — documentation only)

### 9.1 Register reconciliation (administrative)

`APPROVAL-REGISTER.md` now carries an **appended dated section** ("Dated decision notes — 7 November 2026")
recording: **D-13** RQ1-NLI acceptance criteria (AUROC ≥ 0.70; lower 95% bound > 0.50; Cohen's κ ≥ 0.60;
RQ1-NLI only; criteria ≠ results) — **status: Researcher-adopted after AI-assisted review; mentor
confirmation pending**; **D-15** planning allocation (60 verified windows max; ~20 calibration
incl. 10 pilot; 40 test; planning only); **D-05** 100%-overlap arrangement recorded (non-author second
reviewer; **identity/availability unresolved**; annotation NOT authorized); **D-18** dated baseline + SHA-256
(designation ≠ receipt, ≠ current-manuscript identification); **D-02/D-14/D-34/D-35**. Rows
#1–#10 are **preserved verbatim**; the four categories (decision approved / register updated / availability
confirmed / activity authorized) are stated explicitly in that section and must not be conflated.
**Attribution note:** the non-D-13 entries were recorded under an earlier "mentor approval" framing that this
correction does not re-verify — flagged, not silently resolved (§9.4 flag 4).

### 9.2 Claim-score aggregation — researcher-selected candidate (implementation specification pending)

**Status: Researcher-adopted after AI-assisted review; mentor confirmation pending.** The formula below is
**not mentor-approved** and must not be described as such.

```
claim_score = max(entailment_probability across passages) - max(contradiction_probability across passages)
```

- This is a **proposed score aggregation — not the A5 label rule.** **A5 (register #2) remains the existing
  label rule** (≥1 `SUPPORTS` and no `CONTRADICTS` → `SUPPORTED`; mixed → `INSUFFICIENT_EVIDENCE` +
  `conflict_flag`) and is unchanged.
- **The formula is not yet implemented and not validated.** No code exists; no NLI model is acquired.
- **Open implementation details that require a precise specification before any implementation:** the **NLI
  output mapping** (raw logits vs probabilities; label-to-class mapping), **missing/invalid-output handling**
  (error / abstention / absent / non-finite), the **evidence-set definition** (which passages are included —
  retrieval inputs, deduplication, ordering), **ties** (equal maxima; `claim_score = 0` cases), and
  **mixed-evidence reporting** (how conflict cases flagged by A5 are surfaced alongside the score).
  **None of these is decided here — flagged, not silently filled.**
- **No threshold is approved by this decision.** Score/risk bands (0.70/0.80/0.90) remain frozen-as-data,
  never active; calibration and threshold activation remain separately gated.

### 9.3 Remaining methodological dependencies (unresolved — not silently filled)

- **AC1 confidence-interval method: UNSPECIFIED** in every current record — must be recorded before any
  AC1 computation (estimator itself recorded, §7 R-C).
- **Eight-day-cluster confirmatory requirement: UNMET** (6 partitions / 3 day-clusters < 8) — confirmatory
  inference not executable; all analyses stay exploratory (register #9, `DRAFT-E` E5).
- **The 60-window allocation does not prove the required class counts can be achieved** — 30+30 per-class
  screen (register #8) remains unmet and untested; ~300-claim figure is a planning estimate only; claim count
  fixed only after pilot yield (D-08).
- **The actual second reviewer is not yet identified** — arrangement approved; availability/identity
  unresolved; scope question (sheet D4(b)) open.
- **Mentor receipt of the dated manuscript baseline remains unconfirmed (D-31).**
- **D-32 (`.tex` source unlocated) and D-33 (post-R4 manuscript not established) remain open** — no current
  evidence resolves them; v4 `.tex` RQ1 divergence (sheet §A) unchanged.

### 9.4 Contradictions flagged (recorded, not silently resolved)

1. **κ ≥ 0.60 vs "κ never an acceptance criterion":** the R4 proposal (P4/§7, final correction 1) and this
   file's §6 D-34 / §7 R-C previously stated that **neither κ nor AC1 becomes an acceptance criterion**;
   the 7 November 2026 bounded instruction added **Cohen's κ ≥ 0.60 to D-13 as a proposed RQ1-NLI
   acceptance criterion**, recorded here with the status **Researcher-adopted after AI-assisted review;
   mentor confirmation pending** — **not mentor-approved**. Recorded in the register with provenance
   (researcher-proposed floor in proposal §11 → adopted by the 7 November bounded instruction); **the
   proposal was not edited**; κ stays scoped to the proposed RQ1-NLI criterion with values unchanged; AC1
   remains criterion-free. The earlier wording stands as history, marked superseded-in-part above.
2. **Sheet D-13 listed only the two AUROC layers** — the κ layer's provenance is the Phase 2 instruction +
   proposal §11, not the sheet (recorded, not attributed to the sheet).
3. **Plain max-entailment wording in the proposal** vs the `max − max` selection here — proposal untouched
   (restriction); this section governs the recorded selection.
4. **Seven non-enumerated entries carry an unverified mentor-approval attribution:** D-15, D-05, D-18,
   D-02, D-14, D-34 and D-35 were recorded under the same 2026-11-07 event with "(approved 2026-11-07)" /
   "mentor-approved" wording, but the provenance correction for this pass explicitly enumerates only the
   three criteria and the aggregation formula. **This correction neither reclassifies nor endorses those
   seven attributions — the discrepancy is reported for owner resolution.** Their substantive content
   (planning allocation, overlap arrangement, baseline designation, reporting approaches) is unaffected;
   only the *attribution* is unverified.

## 10. D-PV-01 — Predictor-validity protocol adoption (2026-11-10 — documentation only; grants no execution authority)

| Field | Record |
|---|---|
| **Decision ID** | **D-PV-01** |
| **Date** | **10 November 2026** |
| **Decision** | **Researcher APPROVED — `TW-PV-01` Version 1.0 (Predictor-Validity Protocol)** |
| **Protocol file** | `docs/reliability/claim-evidence-annotation/TW-PV-01_Predictor_Validity_Protocol_v1.0.md` |
| **Approval scope** | **Research design and methodology adoption only** — the research questions, hypotheses, predictor/outcome definitions, comparator models, unit of analysis, and the planned statistical analysis plan as written in that file |
| **Mentor review** | **PENDING** — no mentor has reviewed or approved this protocol; no mentor name, response, or timestamp is recorded, because none was supplied. **Do not describe TW-PV-01 as mentor-reviewed or mentor-approved** |
| **External registration** | **NOT COMPLETED** (consistent with `DRAFT-E-preregistration.md`, itself not externally registered) |
| **Activity authorization** | **NONE** — this decision authorizes no experimental or operational activity of any kind |
| **Next dependency** | Mentor review of TW-PV-01 v1.0, then **separately governed** activity approvals (each on its own merits), in the order: sampling → annotation/adjudication → PV analysis → only afterwards a governance decision on whether Policy D may be considered for unblocking |

**What the researcher approved (scope, in full):**

- **PV-RQ1 (association):** whether the originating network window's detector anomaly score is associated
  with the probability that an explanation claim is not established by its available evidence.
- **PV-RQ2 (incremental predictive validity):** whether the anomaly score improves out-of-sample prediction
  beyond claim characteristics, retrieval relevance, evidence availability, and generator uncertainty.
- **H1:** higher anomaly scores are associated with a higher probability of `CONTRADICTED` or `INSUFFICIENT`
  claims. **H2:** adding the anomaly score to a baseline model of available non-detector signals improves
  out-of-sample predictive performance. **Both are hypotheses, not findings.**
- **Predictor:** the frozen E2 score `A_w = -score_samples(x_w)` — an **uncalibrated anomaly score**, not a
  probability of maliciousness; used continuously; no thresholds or risk bands activated; frozen E2 detector
  unchanged.
- **Outcome:** the existing evidence-support ontology, mapped `SUPPORTED`=0 / `CONTRADICTED`=1 /
  `INSUFFICIENT`=1 / `UNVERIFIABLE` **excluded from the primary binary analysis and reported separately**;
  full four-label distribution reported; **evidence support kept distinct from factual correctness**.
- **Comparators:** M-A (claim characteristics + attack category) → M-B (+ retrieval relevance, evidence
  availability) → M-C (+ generator uncertainty) → M-D (+ anomaly score); **generator-uncertainty
  availability is unverified**, so no incremental-validity claim beyond entropy-based approaches (e.g.
  VICTOR) may be made if that layer is absent.
- **Unit of analysis:** an atomic claim linked to its network window, detector score, explanation/claim-
  extraction version, exact evidence passages, retrieval metadata/corpus version, and independent
  adjudication record; untraceable records excluded with explicit reasons; same-window claims stay grouped.
- **Planned methods (documented, not executed):** reproducible outcome- and predictor-blinded sampling;
  grouped out-of-sample evaluation; cluster-aware uncertainty; association estimates with intervals;
  AUROC/AUPRC/Brier/log-loss/calibration and the M-C→M-D change; full reporting of missing predictors,
  exclusions, and label distributions; **no test-set tuning; no post-hoc pass/fail threshold**.
- **Cluster constraint preserved:** the existing **minimum of eight independent clusters** remains in force;
  the available **three day-level clusters do not satisfy it**, and days must not be artificially split and
  described as independent clusters.

**Explicitly NOT granted by D-PV-01 (all pre-existing restrictions remain in force, unchanged):**
annotation · sampling/data collection · model acquisition · smoke testing · implementation (including Policy D
and Policy C) · calibration/threshold activation/risk bands · confirmatory analysis · policy evaluation
(A3/C/D/placebo) · external registration · verifier integration · any change to the frozen E2 detector,
thresholds, artifacts, datasets, or experiment outputs.

**Unchanged by this decision:** §1–§9 above; register rows #1–#10 and their statuses; Requests 3 and 4
(**NOT AUTHORIZED**); `DRAFT-A`…`DRAFT-E` (including §E2 policy blocks and §E5 cluster rule); the RQ1/RQ2
protocol definitions; all previously flagged discrepancies (§9.4) including the unverified mentor
attributions and the `DRAFT-E` "D vs budget-matched entropy-driven C" vs manuscript "evidence-driven"
wording — **reported, not reconciled**.

**No predictor-validity results exist.** No data have been sampled, no claims adjudicated, no model fitted,
no statistic computed under TW-PV-01.

## 11. D-RQ1-SEA-01 — Predictor validity integrated into RQ1 as a secondary exploratory analysis (2026-11-11 — documentation only; grants no execution authority)

| Field | Record |
|---|---|
| **Decision ID** | **D-RQ1-SEA-01** (amendment: **`RQ1-SEA-01` v1.0**) |
| **Date** | **11 November 2026** |
| **Decision** | **Researcher APPROVED — integrate predictor validity into RQ1 as a secondary exploratory analysis**, by appending the formal amendment to the authoritative RQ1 protocol |
| **Amendment file** | `docs/reliability/claim-evidence-annotation/RQ1-SEA-01_Predictor-Validity-Secondary-Exploratory-Amendment.md`; incorporated into `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` (Revision R4) as **§16** (appended; §1–§15 untouched) |
| **Approval scope** | **Research design and documentation only** — the secondary exploratory research questions, hypotheses, interpretation correction, Route L requirement, window-level `Q_0.95` predictor definition, sampling/blinding design, outcome mapping, parsimonious statistical design, proposed equivalence margin, and critical-path status as written in the amendment |
| **Mentor feedback** | **RECEIVED and incorporated** — methodological feedback relayed in the researcher's instruction dated 11 November 2026 (interpretation correction, Route L requirement, 95th-percentile aggregation, pre-sampling frame inspection/stratification, single parsimonious model, ±0.03 margin, sensitivity/secondary scope). No mentor-authored artifact exists in this repository. **This is NOT a formal mentor approval of the amendment — formal mentor confirmation of `RQ1-SEA-01`: PENDING** |
| **TW-PV-01 v1.0** | **Retained historically, unchanged** — the 10 Nov 2026 approval (§10 D-PV-01; register PV-01) and the v1.0 file are preserved byte-for-byte; this decision refines v1.0 prospectively and documents every difference instead of rewriting it |
| **Document reconciliation** | **The revised RQ1 amendment requires formal document reconciliation** — a patch-proposal/review record per the `RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md` convention, plus formal mentor confirmation, before the amendment is treated as settled |
| **External registration** | **NOT COMPLETED** (RQ1, `DRAFT-E`, TW-PV-01, and `RQ1-SEA-01` are all unregistered; registration itself requires separate authorization) |
| **Activity authorization** | **NONE** — this decision authorizes no experimental or operational activity of any kind |
| **Next dependency** | Formal mentor confirmation of `RQ1-SEA-01` + formal document reconciliation, then **separately governed** activity approvals (each on its own merits): sampling → annotation/adjudication → PV analysis; Route L execution and model acquisition remain their own separate requests |

**What the researcher approved (scope, in full):**

- **Secondary exploratory questions:** **PV-RQ1** — association between the originating network window's
  detector anomaly score and the probability that an explanation claim is not established by its available
  evidence; **PV-RQ2** — whether the anomaly score provides additional out-of-sample predictive information
  beyond a **small, pre-specified set of available claim and evidence characteristics** (narrowed relative
  to TW-PV-01 v1.0).
- **H1:** higher window-level anomaly scores → higher probability of `CONTRADICTED` or `INSUFFICIENT`
  claims. **H2:** adding the anomaly score to a pre-specified baseline model improves out-of-sample
  predictive performance. **Both are hypotheses, not findings.**
- **Interpretation correction:** predictor validity, incremental predictive validity, policy utility, and
  consequence-based allocation of verification effort are distinguished; **a null predictor-validity result
  does not automatically invalidate consequence-based risk-conditioned verification** (weakens the
  predictive hypothesis only). This corrects the implication readable in TW-PV-01 v1.0 §1.1/§13 without
  editing that file.
- **Route L requirement:** the PV analysis uses real-LLM explanations (**Route L**); **Route T is not
  pooled into the primary PV analysis**; **Route L remains BLOCKED** by its existing prerequisites and is
  not executed or funded here.
- **Window-level predictor:** `a_i = -score_samples(x_i)`; **`A_w = Q_0.95({a_i : i in w})`** (95th
  percentile of flow-level scores in the window) — **uncalibrated anomaly score, not a probability**; no
  thresholds/bands; frozen E2 unchanged; window/flow/aggregation/missing-record documentation required
  before any analysis.
- **Sampling design (when separately authorized):** frame inspection of anomaly-score variance and
  attack-class representation before sampling; stratification by window-level anomaly-score distribution
  and attack class; **annotators blind** to anomaly scores, severity/risk bands, model verdicts, and policy
  assignments; same-window claims kept in one evaluation partition. **Sampling and annotation remain NOT
  authorized.**
- **Outcome:** `SUPPORTED`=0 / `CONTRADICTED`=1 / `INSUFFICIENT`=1 / **`UNVERIFIABLE` excluded from the
  primary binary analysis and reported separately**; full four-label distribution always; **evidence
  support ≠ factual correctness**.
- **Statistical design (documented, not executed):** the four-model ladder M-A…M-D is **replaced** by one
  parsimonious pre-specified primary exploratory logistic regression
  `logit(P(Y=1)) = beta0 + beta1*A_w + sum(gamma_j*X_j)` with few pre-selected covariates; **effective n =
  independent windows, not claims**; window-grouped evaluation; cluster-aware uncertainty; the
  **eight-cluster confirmatory rule preserved** (three day-clusters do not satisfy it; no artificial day
  splitting); window-level bootstrap only if the window/cluster count makes it defensible — **not run**.
- **Proposed equivalence margin:** `-0.03 <= delta_AUROC <= +0.03` (`delta_AUROC = AUROC_with_Aw −
  AUROC_baseline`) — **proposed design choice requiring justification before analysis**; no equivalence
  claim from a non-significant test.
- **Generator uncertainty:** optional **secondary sensitivity analysis only if consistently available and
  separately authorized**; otherwise reduced analysis reported and **no incremental-value claim beyond
  generator uncertainty**.
- **Critical path:** the analysis is **secondary and exploratory and must not become a dependency of the
  six-week primary RQ1/RQ2 critical path**; the **Friday, 20 November 2026 fallback remains visible**
  (recorded as researcher-supplied 11 Nov 2026; verified 2026-11-11 that no existing schedule record
  contains it — only the 13 Nov #5 deadline and the D-24 six-week scope were found).

**Explicitly NOT granted by D-RQ1-SEA-01 (all pre-existing restrictions remain in force, unchanged):**
sampling · annotation/adjudication/pilot · model acquisition · Route L execution · new explanation
generation · data collection or metadata instrumentation · smoke testing · calibration · threshold or
risk-band activation · Policy C/D implementation · bootstrap/reliability statistics · confirmatory
statistical analysis · external registration · any change to code, datasets, detector artifacts,
thresholds, or experiment outputs.

**Unchanged by this decision:** §1–§10 above (including D-PV-01); register rows #1–#10 and their statuses;
Requests 1–4 (**Request 3 and Request 4 NOT AUTHORIZED**); `DRAFT-A`…`DRAFT-E` (§E2 policy blocks, §E5
cluster rule); the RQ1/RQ2 protocol definitions and Revision R4's own UNAPPROVED status; the RQ1 protocol
§1–§15; `TW-PV-01` v1.0 in full; all previously flagged discrepancies (§9.4), including the unverified
mentor attributions and the `DRAFT-E` D-vs-C wording — **reported, not reconciled**.

**No predictor-validity results exist.** Nothing has been sampled, annotated, adjudicated, instrumented,
fitted, or computed under TW-PV-01 or RQ1-SEA-01.
