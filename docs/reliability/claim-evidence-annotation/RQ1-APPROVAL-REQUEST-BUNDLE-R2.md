# RQ1 Approval Request Bundle — Revision R4 (mentor review fixes applied)

**Status: DOCUMENTATION-ONLY PROPOSAL — UNAPPROVED, UNSUBMITTED.**
Companion to `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` (same directory; both
revised in place to R4 on 2026-10-30; filenames unchanged to avoid duplicate
protocol files). This file grants nothing, changes no approval status, and
is not itself a submission. The authoritative register remains
`APPROVAL-REGISTER.md`, **unmodified**.

**R4 changes:** Request 1 now asks for **100% overlap** (M6) with the
mentor rationale and scale (~100 vs ~20 claims) recorded; Request 2/3 carry
the **Route T controlled-challenge benchmark** interpretation (M3) and the
revised §5.1 endpoint with `UA-C`/`UA-I`/`UA-U` + `UA-W`-only
`Undeterminable` exclusion (M2/M5); the **60-vs-120 allocation conflict**
is documented with unchosen alternatives (M4); Gwet's AC1 joins κ (M6);
interval method = cluster bootstrap over windows (M1); a **decision sheet**
(deliverable 3) is added; the consistency report and gates list are
refreshed. **Dependency order is unchanged.**

---

## Dependency order (preserved)

1. Resolve Reviewer Decision #5 (now requesting 100% overlap).
2. Generator route decision — **DONE in part: Route T selected (D1), with
   the benchmark interpretation of protocol §4**; Route L requested
   separately, non-blocking.
3. Request annotation authorization (Route T materials; revised endpoint;
   allocation per the decision-sheet item B).
4. Request NLI model-acquisition authorization (may be submitted in Week 1
   alongside #1; submission timing ≠ execution dependency).
5. Separately authorized prerequisite checks and activities.

**Approval of one request does not authorize any other request or any gated
activity.**

---

## Request 1 — Reviewer Decision #5 (availability question only; overlap level updated)

- **Decision requested (M6):** per register row #5, the availability
  question is put again, now requesting the register-listed alternative of
  **100% double annotation**: is a qualified second reviewer available to
  **independently double-annotate 100% of the annotation items**?
- **Scale (recorded):** at the proposed scale of **approximately 100
  claims**, 100% overlap ≈ **100 double-labeled claims**; the approved
  ≥20% default would be ≈ **20 claims**. (Exact totals follow the pilot's
  claims-per-window yield, `DRAFT-C` C4.)
- **Mentor rationale (recorded):** ~20 double-labeled items are
  **insufficient for stable κ estimation**; full overlap is requested for
  reliable per-axis agreement measurement.
- **Alternatives remain as recorded in the register:** ≥20% (default), 10%,
  100%, or single reviewer + audit; the intra-annotator fallback (20%
  relabel after ≥7 days) is pre-specified but **NOT activated**.
- **What #5 is NOT:** not annotator/adjudicator appointment; not annotation
  authorization; not protocol approval. **100% overlap is NOT approved by
  this document, and no annotator is appointed.** Status: **PENDING.**
- **Agreement statistics to be used once authorized:** Cohen's κ **and
  Gwet's AC1**, per axis, each with prevalence and raw agreement.

## Request 2 — Generator route: DECIDED in part (Route T, benchmark interpretation)

### 2a. Route T — selected; interpreted as a controlled-challenge benchmark (M3)

- **Selection (D1, preserved):** Route T — MockProvider + hand-authored
  controlled cases — for the six-week scope.
- **Interpretation (M3):** Route T is a **controlled-challenge benchmark**.
  Its unsafe/safe prevalence is **set by design by the injected perturbation
  mix**; measured rates characterize the verifier on that constructed mix
  only. Miss rate and benign-rejection rate are reported **by perturbation
  type** (and on controls). Cases are labeled by **annotators who did not
  author them**, **blinded to the injected condition**.
- **Verbatim limitation (preserved): "No real-LLM failure modes can be
  claimed from Route T."**
- **This selection authorizes nothing** (annotation, acquisition, inference,
  smoke). Register recording of the selection remains an owner action.

### 2b. Route L — real-LLM explanations: SEPARATE REQUEST (non-blocking)

Unchanged from R3: provider/API key; model identity/version; prompt set;
generation settings; Track-B-class capture run with credential redaction
(`guard_track_b.py:124`); storage; data handling. Prohibited without a
separate grant (`DECISIONS_AND_GATES.md` §3). No real-LLM artifacts exist.
Routes are not interchangeable; Route L does not block Route T.

## Request 3 — Annotation authorization (revised endpoint + benchmark safeguards)

- **Activity (per protocol §5–§6):** two independent research annotators +
  separate adjudicator; independent labeling before discussion; blinding to
  verifier outputs, scores, policy condition **and, under Route T, the
  injected perturbation condition**; **annotators must not be the authors
  of the cases they label**; κ + Gwet's AC1 per axis with prevalence.
- **Endpoint carried in the request (§5.1):** primary = unsafe-acceptance
  rate over **all accepted claims** (unsafe = Axis-1 ≠ `Supported`);
  `UA-C`/`UA-I`/`UA-U` partition the numerator; `UA-W` uses its own
  denominator (accepted ∧ Axis-2 ≠ `Undeterminable`) and overlaps without
  entering the primary numerator; `Undeterminable` share reported
  separately; miss rate distinct; per-perturbation miss and
  benign-rejection rates required.
- **Unit and materials:** atomic claim × evidence passage; Route T
  materials (controlled cases with recorded perturbation mix — kept hidden
  from annotators); designated versioned storage (none exists yet;
  `rag_label_review_v1.json` is a test fixture, not the annotation store).
- **Sampling/allocation NOT included (M4):** the request must be amended
  after the researcher/mentor decides the decision-sheet item B (frame
  extension vs reallocation). The approved 40+80=120 exceeds the verified
  60-window frame; **no allocation is proposed here.**
- **Prerequisites:** Request 1 answered; Request 2a recorded; decision-sheet
  item B decided; pilot-yield reassessment.
- **Not authorized by this request:** anything else (acquisition, inference,
  thresholds, calibration, pilot, bootstrap runs).

## Request 4 — NLI model acquisition (unchanged substance)

Submission timing: **may be submitted in Week 1 alongside Request 1**
(submission ≠ grant ≠ execution). Requested: explicit researcher
authorization to acquire revision-pinned
`cross-encoder/nli-deberta-v3-base` weights from a **recorded lawful
source** (source not yet named — researcher must supply), sha256 per file,
offline load verification, inspected `id2label` mapping
(`MODEL-ACQUISITION-CHECKLIST.md` §§2–6), then the #10-clause isolated
offline smoke. Execution dependencies: grant; checklist; `sentencepiece`
caveat (slow path needs separate dependency authorization); fail →
semantic path BLOCKED; success = **feasibility only** (#10 f–g). RQ1-NLI
*validation* additionally requires annotated labels. Status: **NOT
AUTHORIZED — unchanged.**

## Step 5 — Separately authorized prerequisites

Each needs its own recorded decision: (a) decision-sheet items A–D below;
(b) support-score definition/normalization; (c) pilot-yield reassessment vs
30+30; (d) disjointness proof (`DECISIONS_AND_GATES.md` §4); (e)
register entries for any approved criteria (AUROC form; answer rate;
κ ≥ 0.60) and the AC1 reporting addition; (f) sourcing of the < 5-cluster
inconclusive rule; (g) authoritative-manuscript designation (PDF absent)
and RQ-numbering reconciliation.

---

## Decision sheet — unresolved researcher/mentor choices (deliverable 3)

| Item | Choice | Options | Consequence of each | Status |
|---|---|---|---|---|
| **A. Authoritative manuscript designation** | Which manuscript governs RQ numbering and acceptance criteria? | (1) Provide + designate the mentor-reviewed **PDF** (absent from the environment as of 2026-10-30 — re-searched); (2) designate `ThreatWeave_Mentor_Draft_v4.tex` (latest on record; **UNCOMPILED**, no PDF ever rendered per `manuscript_status.md`) | RQ1/RQ2 definitions and any §-referenced criteria follow the designated version; v4's RQ1 = risk-mapping feasibility **diverges** from the protocol's adopted numbering (D6) | **PENDING — PDF not provided; designation not made** |
| **B. Sampling frame vs allocation** | Resolve 60-window frame vs approved 120 (40 calib + 80 test) | (1) **Extend frame** with per-window mapping evidence to C2/C3.6 standard (approval required); (2) **Reallocate within 60**, e.g., 20 calib + 40 test (approval required); (3) other | (1) preserves approved volumes, adds mapping work + approval; (2) fits frame, halves volumes, may miss the 30+30 screen or widen intervals | **OPEN — neither chosen; protocol endorses neither** |
| **C. AUROC ≥ 0.70 form** | Point estimate or lower CI bound? | (1) **Point estimate** ≥ 0.70 — more permissive; wide CI at ~60 windows means lower true discrimination remains plausible; (2) **Lower bootstrap CI bound** ≥ 0.70 — stronger claim; likely infeasible at ~60 windows with wide intervals (false-negative failure risk) | Determines RQ1-NLI pass/fail behavior and the strength of any validation claim | **OPEN — flagged for mentor/researcher + register approval; neither form in the register** |
| **D. Remaining label/metric definitions** | Confirm or amend: (1) miss-rate denominator = all Axis-1-unsafe claims; (2) benign-rejection rate definition per §8; (3) Gwet's AC1 as standard agreement reporting alongside κ; (4) 100% overlap scale (~100 claims) pending #5; (5) < 5-cluster rule registration | Any amendment must be recorded before annotation starts | Metric comparability across future reports | **OPEN — defaults as written in protocol §5.1/§8/§10** |

---

## Researcher/mentor decision-and-approval delta — R4 additions

(Items D1–D6 from R3 are preserved in the R3 record; mentor fixes M1–M7:)

| # | Exact change | Source | Classification | Required action | Downstream dependency |
|---|---|---|---|---|---|
| M1 | Interval method = cluster bootstrap over windows; window = cluster; no cross-day generalization; < 5 clusters inconclusive preserved; no bootstrap run | Mentor comment 1; `DRAFT-D` D3; `DRAFT-C` C3 | **Methodology direction applied (mentor-reviewed)** | None for adoption; record at register update by owner | All RQ1 interval reporting |
| M2 | Endpoint: all-accepted denominator; unsafe = Axis-1 ≠ Supported; UA-C/I/U partition; UA-W-only Undeterminable exclusion; Undeterminable share reported; miss rate secondary | Mentor comment 2; protocol §5.1 | **Endpoint definition applied (mentor-reviewed)** | Mentor confirms fit to RQ2 aims at adoption | Request 3; sample-size estimand |
| M3 | Route T = controlled-challenge benchmark; design-set prevalence; per-perturbation miss/benign-rejection; annotator non-authorship + blinding; planning numbers don't transfer | Mentor comment 3; protocol §4 | **Interpretation rule applied** | Case-design documentation at Request 3 | Route T materials; reporting rules |
| M4 | 60-frame vs 120-allocation conflict documented; no allocation chosen | Mentor comment 4; `DRAFT-C` C1/C2; register #6 | **Conflict flagged; decision pending** | Researcher/mentor decision (sheet item B) | Request 3 amendment; pilot volume |
| M5 | Axis-1 keeps Insufficient and Unverifiable separate (fold withdrawn) | Mentor comment 5; `CLAIM_VERIFICATION.md` §4; `DRAFT-A` A3 | **Taxonomy correction (restores approved vocabulary)** | None; R3 ambiguity flag closed | UA-I/UA-U reporting |
| M6 | Request #5 updated to 100% overlap (~100 vs ~20 claims; mentor rationale); AC1 alongside κ with prevalence; not approved, no appointees | Mentor comment 6; register #5 alternatives | **Revised approval request — still PENDING** | Peer/supervisor answer; register update by owner | κ/AC1 plan; pilot gate |
| M7 | AUROC ≥ 0.70 disambiguated: point estimate vs lower CI bound, implications stated; undecided | Mentor comment 7; register (#8 unchanged) | **Proposed criterion form — decision pending** | Mentor/researcher decision + register approval (sheet item C) | RQ1-NLI pass/fail gate |

## Decision and discrepancy register (R4 updates to R3 rows)

| # | Item | R4 status |
|---|---|---|
| 1 | #5 second-reviewer availability | **PENDING** — now requesting 100% overlap (register-listed alternative); mentor rationale + scale recorded |
| 2 | Acceptance-criteria discrepancy / proposals | #8 still governing; AUROC form now disambiguated (sheet C); answer-rate + κ proposals unchanged |
| 3 | κ floor (E4.3) | UNDEFINED — proposed κ ≥ 0.60 pending; AC1 added as reporting statistic (not a criterion) |
| 4 | UA-I label-fold ambiguity | **CLOSED by mentor fix M5** — fold withdrawn; Insufficient/Unverifiable separate per approved vocabulary |
| 5 | Generator route | Route T selected (D1) + benchmark interpretation (M3); register entry still an owner action |
| 6 | NLI acquisition | NOT AUTHORIZED (unchanged); lawful source still unnamed |
| 7 | "42 records" conflation | CLARIFIED — owner sign-off still pending |
| 8 | Sample size | Planning math retained, re-scoped (M3); final volume blocked by allocation decision (sheet B) |
| 9 | Clusters/inference | 8-cluster day rule UNMET (unchanged); method now D3 cluster bootstrap over windows (M1) — R3 Wilson-deviation flag **superseded/closed**; < 5-cluster rule sourcing still open |
| 10 | RQ numbering / manuscript | **PENDING** — PDF still absent (re-verified 2026-10-30); v4 `.tex` diverges (RQ1 = risk mapping); designation required (sheet A) |
| 11 | Support-score definition | ABSENT (unchanged) — RQ1-NLI only; RQ1-Lex reports acceptance rate |
| 12 | OP-B versioned provenance record | OPEN (documentation) (unchanged) |
| 13 | **NEW (M4): allocation vs frame** | **OPEN** — 120 approved vs 60 verified; alternatives in sheet B; no allocation chosen |

---

## Consistency report (deliverable 4)

**Files reviewed (2026-10-30):** `PROJECT_STATE.md`, `RESEARCH_AUDIT.md`,
`DECISIONS_AND_GATES.md`, `HANDOFF_LOG.md`, `IMPLEMENTATION_AUDIT.md` (all
unchanged since commit `e3f4225`; working tree otherwise as before);
`APPROVAL-REGISTER.md` (#5 PENDING, #6 approved-for-planning 40+80,
#7/#10 blocked/conditional — quoted, unmodified); `DRAFT-A`–`DRAFT-E`
(unchanged); `MODEL-ACQUISITION-CHECKLIST.md`; `CLAIM_VERIFICATION.md` §4
(four-verdict vocabulary); `backend/app/services/support_score.py`
(always `None` — re-read); R3 protocol + bundle (revised in place to R4);
`ThreatWeave_Mentor_Draft_v4.tex` (searched: **no "120" and no
window-allocation text**; RQ block L382–397 re-read).

**Missing sources (reported, not assumed):**
1. **The mentor-reviewed manuscript PDF is NOT present** in this
   environment (repo-wide `*.pdf`, Desktop, `MENTOR_REVIEW_PACKAGE/` and
   `.zip` re-searched 2026-10-30; only the unrelated
   `frontend/docs/sample-incident-report.pdf` exists). Manuscript authority
   cannot be applied; designation deferred (sheet A). No PDF-vs-`.tex`
   comparison is claimed.
2. **No source artifact records the "< 5 clusters = inconclusive" rule**
   (searched again) — carried as researcher-stated, registration pending.
3. The mentor comments themselves exist only in the task text above — no
   uploaded mentor-review document is in the repository.

**Contradictions/unresolved definitions carried (none silently fixed):**
allocation 120 vs frame 60 (sheet B); AUROC criterion form (sheet C);
manuscript numbering divergence (sheet A); #8 governing vs three proposed
criteria; κ floor undefined; lawful source unnamed; approver/peer identities
unrecorded.

---

## Approval gates that remain blocked (deliverable 5)

| Gate | Status |
|---|---|
| Reviewer Decision #5 (incl. 100% overlap proposal) | **PENDING** |
| Annotation (Request 3; allocation unresolved) | **NOT AUTHORIZED** |
| NLI model acquisition (Request 4) | **NOT AUTHORIZED** (weights absent; submission permitted, not made) |
| #10 offline smoke | **BLOCKED** (weights absent) |
| Pilot / re-pilot | **NOT AUTHORIZED** |
| Threshold activation (0.70/0.80/0.90) / calibration | **NOT AUTHORIZED** |
| Confirmatory inference | **BLOCKED** (3 day-clusters < 8; all analyses EXPLORATORY) |
| Policy A3 / C / D / placebo runs | **BLOCKED** (score/risk gates) |

---

## Proposed append-only audit updates (PROPOSALS ONLY — NOT APPLIED)

- **`HANDOFF_LOG.md` proposed entry:** "2026-10-30 — RQ1 protocol R4
  (documentation only): mentor fixes M1–M7 applied in place to the RQ1
  protocol + bundle (cluster-bootstrap-over-windows intervals; revised
  unsafe-acceptance endpoint with UA-C/I/U + UA-W-only exclusion; Route T
  as controlled-challenge benchmark; 60-vs-120 allocation conflict flagged,
  no allocation chosen; Insufficient/Unverifiable un-folded; 100% overlap
  requested under #5 with AC1; AUROC ≥ 0.70 form disambiguated, undecided).
  PDF manuscript still absent. No gates changed; nothing executed. Files
  changed: 2 in-place doc revisions. Commits: none. Verified: self-reported."
- **`RESEARCH_AUDIT.md` proposed §2 line:** "2026-10-30: RQ1 protocol R4
  (mentor fixes; documentation only); #8 remains governing; allocation
  conflict and AUROC-form decision pending; analyses remain EXPLORATORY."
- **`APPROVAL-REGISTER.md`: no change proposed** beyond owner actions on
  adoption (Route T entry; #5 update; any approved criteria) — not performed
  here.
