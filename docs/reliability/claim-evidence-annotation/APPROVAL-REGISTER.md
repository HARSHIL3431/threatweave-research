# Approval Register — Claim–Evidence Annotation & Validation

**Decisions #1–#4, #6, #8, #9 APPROVED by researcher (this session).
Decision #5 PENDING (peer/supervisor question open). Decision #7:
candidate selected, smoke test BLOCKED on missing weights. Decision #10:
CONDITIONAL APPROVAL recorded for a bounded offline smoke test (this
documentation edit only — no acquisition authorized). Pilot NOT
started; NLI verifier NOT validated; no thresholds activated.**

| # | Decision | Proposed default | Rationale | Alternatives | If unresolved | Status |
|---|---|---|---|---|---|---|
| 1 | Annotation schema + label definitions (Draft A) | Pair stances + 4 claim verdicts as drafted | Matches implemented verdict vocabulary; separates stance from verdict | Binary support only; extra `AMBIGUOUS` verdict | No annotation may start | APPROVED |
| 2 | Claim segmentation + aggregation rules | Sentence-atomic; approved hierarchy: SUPPORTS-only→SUPPORTED, CONTRADICTS-only→CONTRADICTED, mixed→INSUFFICIENT_EVIDENCE + conflict_flag=true, neither→distinguish per #1 | Deterministic, conflict-preserving; mixed cases stay analyzable | Support-priority aggregation (rejected — hides conflicts) | Verdicts incomparable across reviewers | APPROVED (supersedes draft contradiction-wins rule) |
| 3 | Reviewer qualifications + adjudication | Analyst + ATT&CK escalation; preserve originals | Prevents guessing on taxonomy disputes | Single reviewer; owner-as-reviewer | Disputes unresolvable; DI-001 precedent violated | APPROVED (no identities invented) |
| 4 | Blinding procedure | Redact risk/verdicts/ranks/scores; keep text+provenance | Prevents model-answer influence | Full-context review (documented as unblinded) | Leakage into judgments | APPROVED |
| 5 | Second-reviewer availability | ≥20% double-annotation if qualified reviewer available | Agreement estimation needs overlap | 10% or 100% overlap; single reviewer + audit | No kappa; weaker validity | PENDING — ask peer/supervisor first; fallback (20% re-label after ≥7 days, intra-annotator only) pre-specified but NOT activated |
| 6 | Budget + sampling design | 40 calib (incl. 10 pilot) / 80 test; fixed-seed; row-level disjointness | Bounded effort; leakage control | Larger pilot; file-level split | Sampling ad hoc; leakage risk | APPROVED FOR PLANNING (no sampling/annotation started) |
| 7 | Verifier candidate + score interpretation | cross-encoder/nli-deberta-v3-base as candidate; lexical = comparator only | Only documented offline-capable NLI candidate class | Approve NLI candidate + mapping | Score validation cannot start | CANDIDATE SELECTED — SMOKE TEST BLOCKED (weights absent from local cache, verified this session; no download attempted; see MODEL-ACQUISITION-CHECKLIST.md §6 for acceptance to proceed) |
| 8 | Class-count + suitability criteria | 30+30 floor; AUROC CI > 0.5; calibration-if-probabilistic | Feasibility screen before thresholds | Higher floors; power analysis after pilot yield | Thresholds unjustifiable | APPROVED (UNVERIFIABLE excluded; all four counts reported; 30/class is a screen, not power) |
| 9 | Analysis plan + inference limits | Cluster-robust CIs; abstention/coverage split; 8-cluster confirmatory rule | Correct uncertainty under clustering | Window-level naive CIs (rejected — overconfident) | Invalid inference | APPROVED |
| 10 | Bounded offline DeBERTa NLI smoke test (outcome B, design review 2026-10-13) | ~20 hand-written claim–passage cases; explicit local path; `HF_HUB_OFFLINE=1` + `TRANSFORMERS_OFFLINE=1` + `local_files_only=True`; artifacts outside repo (`%TEMP%\opencode\nli_smoke\`) + `SMOKE-RESULTS.md` after execution | Feasibility only (offline load, label mapping, 512-token behavior) before any pilot consideration | Defer NLI entirely (A); revise protocol first (C) | Semantic-verifier path stays blocked | CONDITIONAL APPROVAL — documentation only: (a) no model download or acquisition authorized by this edit; acquisition needs separate explicit researcher authorization + recorded lawful source; (b) smoke stays isolated, offline at inference, outside production wiring; (c) no dependency installation, application-code changes, detector/threshold/feature changes, threshold activation, or pilot start authorized; (d) files revision-pinned with sha256 recorded + re-verified per MODEL-ACQUISITION-CHECKLIST.md §§2–6 before any execution (mismatch aborts); (e) failed/unresolvable smoke leaves the semantic path BLOCKED; (f) success establishes feasibility ONLY, not calibration/validity/effectiveness; (g) support-score definition + normalization, reviewer agreement (#5 — still PENDING), pilot eligibility, calibration, and confirmatory inference (8-cluster rule unmet) remain gated |

---

## Dated decision notes — 7 November 2026 (provenance corrected 2026-11-07 — AI-assisted review, NOT mentor approval; **appended — rows #1–#10 above preserved verbatim**)

**Provenance (corrected 2026-11-07):** the entries below were recorded per the Phase 2
register-reconciliation instruction dated 7 November 2026, following an **AI-assisted review** of the one-page
sheet `RQ1-MENTOR-DECISION-SHEET-PROPOSED-PICKS.md` and the R4 proposal. **This AI-assisted review is NOT
mentor review and must never be described as mentor review.** The RQ1-NLI criteria (AUROC ≥ 0.70; lower 95%
confidence bound > 0.50; Cohen's κ ≥ 0.60) and the claim-aggregation formula
`max(entailment_probability) − max(contradiction_probability)` have the status:
**Researcher-adopted after AI-assisted review; mentor confirmation pending.** The real mentor has **not**
approved these criteria or this formula. **Mentor name, exact response wording, and approval timestamp were
not supplied and are not invented.** This section is an **administrative register update only**;
it grants no activity authority. Historical rows above are untouched.

**Attribution flag (reported, not silently resolved):** entries D-15, D-05, D-18, D-02, D-14, D-34 and
D-35 below were recorded under the same 2026-11-07 event with earlier "(approved 2026-11-07)" /
"mentor-approved" wording. This pass **neither verifies nor reclassifies those attributions** — their
substantive content stands as recorded, but the *attribution* is unverified pending owner resolution
(`DECISIONS_AND_GATES.md` §9.4 flag 4).

### Distinctions (explicit — these four must not be conflated)

| Category | Status after this update |
|---|---|
| **Decision approved** | **PARTIAL / corrected** — the D-13 criteria and the aggregation formula: **NO mentor approval — Researcher-adopted after AI-assisted review; mentor confirmation pending**; the remaining entries' mentor-approval attribution is **unverified** (flagged above). Register rows #1–#10 keep their original researcher-approval statuses (unchanged) |
| **Administrative register updated** | **YES** — this dated section appended; rows #1–#10 preserved verbatim |
| **Reviewer availability confirmed** | **NO** — the second reviewer's identity and availability are **not yet confirmed** (still unresolved) |
| **Activity separately authorized** | **NO** — acquisition, annotation, sampling, bootstrap, calibration, threshold activation, verifier integration, and confirmatory analysis **remain gated** (rows #7, #10 (a)–(g); Requests 3 and 4 NOT AUTHORIZED) |

### Entry D-13 — RQ1-NLI acceptance criteria (**proposed — Researcher-adopted after AI-assisted review; mentor confirmation pending**; complements — does not replace — row #8)

- **Status: Researcher-adopted after AI-assisted review; mentor confirmation pending** (not mentor-approved).
- **AUROC ≥ 0.70** (point estimate)
- **Lower 95% confidence bound > 0.50**
- **Cohen's κ ≥ 0.60**
- **Scope: RQ1-NLI only** (RQ1-Lex has no support score and reports its overall acceptance rate). These are
  **proposed acceptance criteria, not results**: no AUROC, no confidence bound, and no κ has been computed —
  recording these criteria **does not imply achieved performance**.
- Provenance detail: the two AUROC layers match sheet pick D-13; the **κ ≥ 0.60 layer was researcher-proposed
  in the R4 proposal §11 (explicitly unapproved there) and is recorded here as part of the proposed criteria
  per the 7 November bounded instruction — it does not appear on the one-page sheet** (flagged, not
  silently reconciled). **Cohen's κ ≥ 0.60 stays scoped to this proposed RQ1-NLI acceptance criterion; the
  criterion values are unchanged.**
- Row #8 remains the **feasibility screen** (30+30 per-class floor; AUROC CI > 0.5; calibration-if-
  probabilistic) — **unchanged**; the LCB > 0.50 layer above is consistent with it.

### Entry D-15 — approved planning allocation (**approved 2026-11-07 — attribution unverified, flagged above**; supersedes row #6's 40+80 = 120 planning figure — original text above preserved)

- **60 verified candidate windows maximum** (the verified frame; `DRAFT-C` C2).
- Approximately **20 calibration windows, including the 10-window pilot**, and **40 test windows**.
- **Planning only — no sampling or annotation authorization is implied.** No windows have been allocated or
  sampled; the ~300-claim figure remains a **planning estimate only**, not a guaranteed yield and **not
  evidence that the 30+30 per-class screen (row #8) is met**; the exact claim count is fixed only after pilot
  yield (D-08).

### Entry D-05 / row #5 — second-reviewer overlap arrangement (**approved 2026-11-07 — attribution unverified, flagged above**)

- The **100% overlap arrangement is approved**: a qualified second reviewer may double-annotate **100% of
  labeled claims** (instead of the ≥20% minimum); the second reviewer **must not be an author of the
  controlled cases**.
- **Reviewer identity and availability remain UNRESOLVED until confirmed** — row #5's original PENDING text
  above is preserved as history; **availability confirmation is a separate, still-open fact** and is **not**
  established by this entry.
- Fallback (20% re-label after ≥7 days, intra-annotator only) **not activated**. The 13 Nov 2026 deadline
  remains a **researcher-supplied instruction dated 6 Nov 2026** (not missing evidence).
- **Annotation is NOT authorized by this entry** (Request 3 remains NOT AUTHORIZED).

### Entry D-18 — dated manuscript baseline (designated 2026-11-06; recorded 2026-11-07 — earlier "mentor-approved" attribution **unverified, flagged above**)

- `Harshil_Thakkar_24aiml068.pdf` — **SHA-256 `32489b5a5813ac4b1eb3720005856c8214f5ce24e731e073831e43460bf3d976`**
  (8 pages; pdfTeX build 2026-10-27 06:18 UTC; hash re-verified 2026-11-07, identical; file located at
  `C:\Users\Admin\Downloads\Harshil Thakkar_24aiml068.pdf`, name variant).
- The designation **does not establish mentor receipt** (D-31 remains **unconfirmed**) and **does not identify
  the current manuscript source** (D-32 `.tex` source **unlocated**; D-33 post-R4 manuscript **not
  established**).

### Entries D-02, D-14, D-34, D-35 (**approved 2026-11-07 — attribution unverified, flagged above**; consistent with the sheet and `DECISIONS_AND_GATES.md` §6–§7)

- **D-02 — bootstrap reporting approach:** always report `B`, `B_defined`, `B_undefined`; any
  defined-replicates-only interval **labelled explicitly conditional** with conditioning disclosed; the **5%
  undefined-replicate proportion is a reporting flag, not a suppression threshold**; undefined replicates never
  silently discarded. **Reporting approach only — no bootstrap is authorized or has been run**; parameters
  (B = 10,000; recorded fixed seed at run time; 95% percentile interval; **resampling unit = window-level
  cluster bootstrap — the whole window is the resampling unit, never claims or claim–passage pairs, per the
  RQ1 protocol; recorded here, decision not reopened**) are recorded in
  `DECISIONS_AND_GATES.md` §7 R-B.
- **D-14 — κ reporting structure:** per-axis κ **primary**, binary κ reported **alongside** (side by side);
  at this entry κ/AC1 are **reporting statistics with no pass/fail of their own** — the separately recorded
  **proposed** κ ≥ 0.60 **RQ1-NLI acceptance criterion** (**Researcher-adopted after AI-assisted review;
  mentor confirmation pending**) lives in entry D-13 above.
- **D-34 — references adopted:** Cohen, J. (1960), *EPM* 20(1), 37–46 (κ); Gwet, K. L. (2008), *BJMSP* 61(1),
  29–48 (AC1); per-axis, unweighted (nominal), claim-level (A5 applied per reviewer); **working
  specification: Cohen's κ primary, Gwet's AC1 prevalence-robust companion** (`DECISIONS_AND_GATES.md` §7 R-C).
  **AC1 confidence-interval method remains unspecified** (open requirement — not invented); **AC1 has no
  approved floor** (none proposed anywhere).
- **D-35 — four-population reporting accepted:** full adjudicated / policy-excluded `Unverifiable` /
  AUROC-eligible scored / missing-score, with counts, denominators, and adjudicated-class breakdown. **The
  approved binary AUROC population is retained** (`Supported` vs `Contradicted` + `Insufficient`;
  **`Unverifiable` excluded** per row #8 and `DRAFT-D` D3 — widening it still requires a register amendment).
  The **missing-score sensitivity analysis remains out of scope — proposed, unapproved, not run**.

**Not changed by this reconciliation:** rows #1–#10 above (verbatim history); row #7 (candidate selected,
smoke BLOCKED) and row #10 conditions (a)–(g); all activity gates; open statuses D-31, D-32, D-33; DI-001
(0/42 labels); the 8-day-cluster confirmatory rule (currently unmet).

---

## Researcher decision — 10 November 2026 (appended; rows #1–#10 above preserved verbatim)

**Entry PV-01 — `TW-PV-01` Version 1.0, Predictor-Validity Protocol**

| Field | Record |
|---|---|
| Protocol | **`TW-PV-01` v1.0** — `docs/reliability/claim-evidence-annotation/TW-PV-01_Predictor_Validity_Protocol_v1.0.md` |
| **Researcher decision** | **APPROVED** |
| **Decision date** | **10 November 2026** |
| **Mentor review** | **PENDING** — no mentor has reviewed or approved this protocol; no mentor name, response wording, or timestamp was supplied and none is invented |
| **External registration** | **NOT COMPLETED** |
| **Annotation authorization** | **NOT GRANTED** |
| **Sampling authorization** | **NOT GRANTED** |
| **Model acquisition authorization** | **NOT GRANTED** |
| **Smoke testing authorization** | **NOT GRANTED** |
| **Implementation authorization** | **NOT GRANTED** |
| **Calibration / threshold authorization** | **NOT GRANTED** |
| **Confirmatory analysis authorization** | **NOT GRANTED** |
| **Policy evaluation authorization** | **NOT GRANTED** |

- **Scope of this approval: research design and methodology only** — the PV-RQ1/PV-RQ2 questions, H1/H2
  hypotheses, predictor and outcome definitions, comparator models M-A…M-D, unit of analysis and
  traceability requirements, blinding/sampling/grouping principles, and the statistical analysis plan, all
  as written in the protocol file. **It is a design approval, not an execution approval.**
- **This entry converts no pending approval into an approval.** Rows #1–#10 are untouched; **row #5 remains
  PENDING**, **row #7 remains BLOCKED**, **row #10 remains conditional/documentation-only**; **Requests 3
  (annotation) and 4 (model acquisition) remain NOT AUTHORIZED** and are not amended, restated, or
  superseded by this entry.
- **Nothing has been executed under TW-PV-01:** no sampling, no annotation, no adjudication, no model
  fitting, no statistic computed. **No predictor-validity results exist.**
- The protocol's hypotheses (H1, H2) are **hypotheses, not findings**; the anomaly score
  `A_w = -score_samples(x_w)` is an **uncalibrated anomaly score, not a probability of maliciousness**; no
  threshold or risk band is activated by this decision.
- The eight-independent-cluster constraint (`DRAFT-E` §E5; row #9) is **preserved** — the available three
  day-level clusters do not satisfy it, and days must not be artificially split to bypass it.
- **Next dependency:** mentor review of TW-PV-01 v1.0, then separately governed activity approvals in the
  order sampling → annotation → analysis. Recorded in `DECISIONS_AND_GATES.md` §10 (D-PV-01).

**Not changed by this entry:** rows #1–#10 (verbatim history); the 7 November 2026 dated decision notes and
their attribution flag; Requests 3 and 4; all activity gates; open statuses D-31, D-32, D-33; DI-001 (0/42
labels); the 8-day-cluster confirmatory rule; `DRAFT-A`…`DRAFT-E`; the RQ1 and RQ2 protocols.

---

## Researcher decision — 11 November 2026 (appended; all prior entries preserved verbatim)

**Entry PV-02 — `RQ1-SEA-01` v1.0, predictor validity integrated into RQ1 as a secondary exploratory analysis**

| Field | Record |
|---|---|
| Amendment | **`RQ1-SEA-01` v1.0** — `docs/reliability/claim-evidence-annotation/RQ1-SEA-01_Predictor-Validity-Secondary-Exploratory-Amendment.md`, incorporated into `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` (Revision R4) as §16 (appended) |
| **Researcher decision** | **APPROVED — integration into RQ1 as a secondary exploratory analysis (research design and documentation only)** |
| **Decision date** | **11 November 2026** |
| **Mentor feedback** | **RECEIVED and incorporated** — methodological feedback relayed in the researcher's instruction dated 11 November 2026; no mentor-authored artifact exists in this repository; **this is NOT a formal mentor approval of the amendment** |
| **Formal mentor confirmation of `RQ1-SEA-01`** | **PENDING** |
| **External registration** | **NOT COMPLETED** |
| **Annotation authorization** | **NOT GRANTED** |
| **Sampling authorization** | **NOT GRANTED** |
| **Model acquisition authorization** | **NOT GRANTED** |
| **Route L execution authorization** | **NOT GRANTED** |
| **Smoke testing authorization** | **NOT GRANTED** |
| **Implementation authorization** | **NOT GRANTED** |
| **Calibration / threshold authorization** | **NOT GRANTED** |
| **Confirmatory analysis authorization** | **NOT GRANTED** |
| **Policy evaluation authorization** | **NOT GRANTED** |

- **Scope of this approval: research design and documentation only** — the secondary exploratory
  PV-RQ1/PV-RQ2 questions, H1/H2 hypotheses, interpretation correction, Route L requirement, the
  window-level `A_w = Q_0.95({a_i : i in w})` predictor definition, sampling/blinding design, the support
  outcome mapping, the single parsimonious pre-specified logistic model (replacing the four-model ladder),
  the proposed ±0.03 equivalence margin, and the secondary/critical-path status. **It is a design
  approval, not an execution approval.**
- **This entry converts no pending approval into an approval.** Rows #1–#10 are untouched; **row #5
  remains PENDING**, **row #7 remains BLOCKED**, **row #10 remains conditional/documentation-only**;
  **Requests 3 (annotation) and 4 (model acquisition) remain NOT AUTHORIZED**; Route L remains a separate
  unauthorized request. None are amended, restated, or superseded here.
- **`TW-PV-01` v1.0 retained historically:** its 10 November 2026 approval (entry PV-01 above) and file
  are preserved unchanged; `RQ1-SEA-01` refines elements prospectively and documents each difference.
- **Mentor status:** feedback **RECEIVED** (researcher-relayed, 11 Nov 2026); **formal mentor confirmation
  of the revised amendment PENDING** — the amendment must not be described as mentor-approved.
- **Document reconciliation required:** the revised RQ1 amendment still requires formal document
  reconciliation (patch-proposal/review record per repository convention) before it is settled.
- The eight-independent-cluster constraint (`DRAFT-E` §E5; row #9) is **preserved** — three day-level
  clusters do not satisfy it; days must not be artificially split to bypass it. The anomaly score is an
  **uncalibrated anomaly score, not a probability**; no threshold or risk band is activated.
- **Nothing has been executed under `RQ1-SEA-01`:** no sampling, annotation, adjudication, Route L run,
  instrumentation, model fitting, or statistic computed. **No predictor-validity results exist.**
- **Next dependency:** formal mentor confirmation of `RQ1-SEA-01` + formal document reconciliation, then
  separately governed activity approvals (sampling → annotation → analysis). Recorded in
  `DECISIONS_AND_GATES.md` §11 (D-RQ1-SEA-01).

**Not changed by this entry:** rows #1–#10; the 7 November 2026 and 10 November 2026 dated decision notes
and their provenance/attribution flags; Requests 3 and 4; all activity gates; open statuses D-31, D-32,
D-33; DI-001 (0/42 labels); the 8-day-cluster confirmatory rule; `DRAFT-A`…`DRAFT-E`; the RQ1 and RQ2
protocols.
