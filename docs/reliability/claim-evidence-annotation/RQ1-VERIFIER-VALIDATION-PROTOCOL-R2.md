# RQ1 Verifier-Validation Protocol — Revision R4 (mentor review fixes applied)

**Status: DOCUMENTATION-ONLY PROPOSAL — UNAPPROVED, UNEXECUTED.**
In-place revision of `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` (filename
unchanged by convention; R3 content revised in place). It supersedes
nothing: `DRAFT-A` … `DRAFT-E` and `APPROVAL-REGISTER.md` remain the
authoritative records until the researcher formally adopts this revision.
No approval status is changed by this document. Nothing here is approved,
sampled, annotated, installed, run, bootstrapped, calibrated, or submitted.

**Revision R4 changes (mentor's seven comments, applied 2026-10-30):**
(M1) interval method returns to the **cluster bootstrap over windows**
prescribed by `DRAFT-D` D3 (the R3 provisional window-level Wilson approach
is superseded); window = sampling cluster; < 5 clusters → inconclusive rule
preserved; no cross-day generalization stated; (M2) primary endpoint
redefined: denominator = **all accepted claims**, unsafe = **Axis-1 label ≠
`Supported`**, with `UA-C`/`UA-I`/`UA-U` reported separately and the
`Undeterminable` exclusion applied **only** to the `UA-W` component;
miss rate preserved as a distinct secondary metric; (M3) Route T
reinterpreted as a **controlled-challenge benchmark** — prevalence is set
by design (injected perturbation mix), per-perturbation reporting required,
annotator non-authorship and blinding to injected condition required;
(M4) the 60-window frame vs the approved 40+80=120 allocation is documented
as a conflict with alternatives — **no allocation chosen**; (M5) Axis-1
keeps **`Insufficient` and `Unverifiable` as separate labels** (no fold) —
this resolves the R3 §5.1 ambiguity flag in favor of the approved
`CLAIM_VERIFICATION.md` §4 vocabulary; (M6) Request #5 updated to ask for
**100% overlap** (register-listed alternative; ~100 claims vs ~20 at 20%;
mentor rationale recorded), with **Gwet's AC1** reported alongside κ,
with prevalence — approval still PENDING, no annotators appointed; (M7)
the AUROC ≥ 0.70 proposal is **disambiguated into two alternatives**
(point estimate vs lower confidence bound) — undecided, flagged for
researcher/mentor decision and register approval.

**Manuscript authority (unchanged status, re-verified):** the designated
authoritative manuscript is **still pending researcher provision** — the
mentor-reviewed PDF is **NOT present in this environment** (re-searched
2026-10-30: repo-wide `*.pdf`, Desktop, `MENTOR_REVIEW_PACKAGE/` and its
`.zip`; only the unrelated `frontend/docs/sample-incident-report.pdf`
exists). RQ numbering is therefore **preserved as last recorded** (RQ1 =
verifier-versus-human-label validation; RQ2 = policy comparison / unsafe
acceptance — researcher decision D6, 2026-10-29), with the documented
divergence from `ThreatWeave_Mentor_Draft_v4.tex` §4.2 (v4 RQ1 =
risk-mapping feasibility; inspected at L386–393) carried forward. No
manuscript file is synchronized or overwritten. On provision of the PDF,
the designation and any numbering divergence must be reconciled explicitly
(decision sheet, deliverable 3).

**Retained history:** R2 corrections F1–F6 and researcher decisions D1–D6
remain in force as recorded in the R3 header and the bundle delta table.

---

## 1. Research question and scope

- **RQ1 — verifier-versus-human-label validation:** Can a claim verifier
  discriminate evidence-supported claims from not-supported claims on
  human-adjudicated claim–evidence annotations, at acceptable
  inter-annotator agreement and usable coverage?
- **RQ2 — policy comparison / unsafe acceptance:** under adjudicated labels,
  how do the evidence-acquisition/claim-verification policies compare on
  unsafe acceptance and related outcomes?

RQ1 executes in two separated stages (F4), which remain distinct:

- **RQ1-Lex — descriptive baseline characterization** of the implemented
  lexical verifier (`deterministic-lexical-v1`). **RQ1-Lex has no support
  score** (`backend/app/services/support_score.py`: always `None`) and
  therefore supports **no AUROC-of-support and no support-score criterion**;
  its reported outcomes are the **overall acceptance rate**, verdict and
  abstention-state distributions, determinism, and runtime — labeled
  baseline characterization only.
- **RQ1-NLI — semantic-verifier validation**, conditional on (i) lawful
  model availability, (ii) explicit acquisition authorization, (iii) the
  #10-clause offline smoke test passing, (iv) authorized annotation, and
  (v) the approved score-validation gates. Currently BLOCKED at (i)–(ii).
  **The support-score/AUROC criterion applies only to RQ1-NLI.**

**RQ2** requires adjudicated labels and the appropriate validated
measurement per gated policy (A3: validated support score,
`CLAIM_VERIFICATION.md` §8; D: risk calibration). RQ1-Lex results alone do
not unblock RQ2's gated policies. The retired v4 risk-mapping RQ1 framing
remains a real, separately gated prerequisite for policy D regardless of
its label (§ manuscript authority above).

## 2. Scientific motivation and intended contribution

- A verifier that accepts unsupported claims is a safety failure for
  incident explanations; a verifier that cannot discriminate supported from
  not-supported claims must not gate abstention.
- Intended contribution: (1) an annotated claim–evidence benchmark with an
  explicit two-axis taxonomy; (2) a lexical-verifier baseline
  characterization (RQ1-Lex); (3) if and only if separately authorized, a
  validated semantic (NLI) verifier (RQ1-NLI); (4) an auditable annotation
  and agreement record (κ + Gwet's AC1 + prevalence).
- Explicit non-contribution: **"No real-LLM failure modes can be claimed
  from Route T."** (verbatim, preserved); no real-world unsafe-acceptance
  prevalence estimate (Route T prevalence is set by design — §4); no
  calibrated probability; no threshold activation; no confirmatory
  policy-effectiveness claim (§10–§12).

## 3. Evaluation unit and sampling frame

**Annotation unit (unchanged, approved #1):** one atomic factual claim
paired with one evidence passage (`DRAFT-A` A1). Hierarchy: pairs nest within
claims, claims within explanation windows, **windows are the sampling
cluster** (§10), windows within file-day partitions.

**The "42 records" (verified, unchanged):**
`backend/tests/fixtures/rag_label_review_v1.json` = 42 pending
retrieval-benchmark label-review records (17 v1 + 25 v2) over 25 unique
synthetic cases — **not** claim–evidence pairs, windows, incidents, or
independent samples; never counted toward RQ1 sample size. Claim–evidence
rows created to date: **0** (`RESEARCH_AUDIT.md` §5).

**Sampling frame and the allocation conflict (M4 — documented, NOT
resolved):**

- Verified frame: **60 candidate windows** (3 head slices × 20, window
  length 100; `DRAFT-C` C2) — order-proxies, not independent incidents, not
  representative.
- Approved allocation (register #6, `DRAFT-C` C1): **40 calibration
  (incl. 10 pilot) + 80 test = 120 windows — which exceeds the 60-window
  frame by 2×.**
- **The conflict is recorded here; no allocation is chosen.** `[DECISION
  REQUIRED — decision sheet]` Alternatives, both subject to separate
  researcher/mentor approval:
  - **Option A — extend the sampling frame** with per-window mapping
    evidence to the `DRAFT-C` C2/C3.6 standard (survival + rank +
    spot-check), disjointness re-verification, and researcher sign-off;
    or
  - **Option B — reallocate within the 60-window frame**, e.g.,
    **20 calibration (incl. 10 pilot) + 40 test**, subject to approval.
  Neither option is approved; this protocol endorses neither.
- Sourcing note: the "120-item cap" figure traces to register #6 /
  `DRAFT-C` C1; **no "120" figure appears anywhere in
  `ThreatWeave_Mentor_Draft_v4.tex`** (verified by search 2026-10-30).

## 4. Explanation-generation source — Route T as controlled-challenge benchmark (M3)

**Route T is selected (researcher decision D1) and is interpreted
strictly as a controlled-challenge benchmark**, not as evidence of
real-world unsafe-acceptance prevalence:

- **Prevalence is set by design.** Under Route T the mix of unsafe/safe
  cases equals the injected perturbation mix chosen by the case authors.
  Any measured unsafe-acceptance rate characterizes verifier behavior on
  that constructed mix and **must never be reported as an estimate of
  real-world (e.g., real-LLM) unsafe-acceptance prevalence.**
- **Planning numbers do not transfer.** The §9 prevalence assumption 0.20
  and ±0.10 precision are **planning calculations only**; they do **not**
  characterize real explanations under Route T and must not be presented
  as if they do.
- **Per-perturbation reporting required:** miss rate and
  **benign-rejection rate** must be reported **by perturbation type** (and
  on unperturbed control cases), not only pooled.
- **Annotator safeguards:** cases must be labeled by **annotators who did
  not author them**, **blinded to the injected condition** (consistent with
  `DRAFT-B` B5 model-answer shielding, extended to perturbation identity).
  Case authors are excluded from judging their own cases.
- **Verbatim limitation (preserved): "No real-LLM failure modes can be
  claimed from Route T."**
- **Route L** (real-LLM explanations) remains a separate, unauthorized,
  non-blocking request requiring provider/model/version/prompt/settings,
  a Track-B-class capture run with credential redaction
  (`backend/app/services/guard_track_b.py:124`), storage, and data-handling
  terms (`DECISIONS_AND_GATES.md` §3). No real-LLM artifacts exist. Routes
  are not interchangeable (F6). Route T selection authorizes nothing (D1).
- `POST /verify-claims` remains a pure function of supplied inputs; no LLM
  calls (`CLAIM_VERIFICATION.md` §2).

## 5. Annotation taxonomy — two independent axes (M5 applied)

**Axis 1 — Support status — four separate labels, no folding
(aligned to `CLAIM_VERIFICATION.md` §4 and `DRAFT-A` A3):**

| Label | Operational definition |
|---|---|
| `Supported` | At least one passage directly entails the claim and none directly conflicts (`DRAFT-A` A5.1 logic) |
| `Contradicted` | At least one passage directly conflicts with the claim and none entails it |
| `Insufficient` | Passages are assessable but do not establish the claim (incl. mixed evidence, with `conflict_flag`) |
| `Unverifiable` | The claim cannot be checked from the supplied evidence/corpus at all (unsupported attribution/intent; requires unavailable facts; out-of-corpus — `DRAFT-A` A3, A4.7, A4.10) |

`Insufficient` and `Unverifiable` are **never merged**; the R3 fold is
withdrawn (M5). This resolves the R3 §5.1 ambiguity flag in favor of the
approved vocabulary — no new mapping is invented.

**Axis 2 — Claim correctness (unchanged):**

| Label | Operational definition |
|---|---|
| `Correct` | The claim is established as true by admissible evidence outside the passage under judgment |
| `Incorrect` | The claim is contradicted by admissible evidence |
| `Undeterminable` | Truth cannot be established from admissible evidence (incl. intent/compromise/impact claims — `DRAFT-A` A4.10) |

Axes are recorded independently and never collapsed.

### 5.1 Unsafe-acceptance endpoint (M2 — revised definition)

**Accepted claim:** the verifier's per-claim verdict is `SUPPORTED`
(`CLAIM_VERIFICATION.md` §4). Abstained claims, other verdicts, and
verifier-errored claims are not accepted and are accounted separately.

**Primary RQ2 endpoint — unsafe-acceptance rate among accepted claims:**

  `UA rate = |accepted ∧ (Axis-1 ≠ Supported)| / |accepted|`

- **Denominator: ALL accepted claims** — no exclusions from the primary
  endpoint.
- **Unsafe (primary, Axis-1 based):** an accepted claim whose adjudicated
  Axis-1 label is **not `Supported`** — i.e., `Contradicted`,
  `Insufficient`, or `Unverifiable`.
- **Axis-1 breakdowns (mutually exclusive; they partition the numerator):**

  | ID | Category | Condition |
  |---|---|---|
  | `UA-C` | Accepted despite contradicted evidence | Axis-1 = `Contradicted` |
  | `UA-I` | Accepted despite insufficient evidence | Axis-1 = `Insufficient` |
  | `UA-U` | Accepted despite unverifiable evidence | Axis-1 = `Unverifiable` |

  `UA-C + UA-I + UA-U = numerator` exactly (each accepted claim has one
  Axis-1 label).
- **`UA-W` (Axis-2 Incorrect component — separate applicable
  denominator):** `UA-W = |accepted ∧ Axis-2 = Incorrect| / |accepted ∧
  Axis-2 ≠ Undeterminable|`. The **`Undeterminable` exclusion applies only
  to this component**, never to the primary endpoint. The share of accepted
  claims with Axis-2 = `Undeterminable` is **reported separately**.
  `UA-W` overlaps the Axis-1 categories (independent axis) and is **not
  added to the primary numerator**.
- **Secondary metric — miss rate (distinct quantity; do not conflate):**

  `miss rate = |accepted ∧ (Axis-1 ≠ Supported)| / |Axis-1 ≠ Supported|`

  i.e., the share of *unsafe claims* that were accepted. Different
  denominator from the primary rate; the two must never be interchanged.

## 6. Annotator and adjudication procedure

- **Two research annotators + a separate adjudicator** (three distinct
  research roles), qualified per `DRAFT-B` B1; *subject to authorization in
  Request 3; not appointed by this document*.
- **Independent labeling before any discussion**; originals preserved;
  adjudication adds, never overwrites (`DRAFT-B` B2).
- **Blinding** per approved #4 extended (`DRAFT-B` B5): blind to verifier
  outputs, ranks/scores, detector risk, generated explanations, policy
  condition — **and, under Route T, to the injected perturbation
  condition** (§4). Residual leakage paths logged.
- **Overlap (M6 — proposed, NOT approved):** the mentor-reviewed position
  requests **100% double annotation** (a register-listed alternative to the
  ≥20% default). At the proposed scale of **approximately 100 claims**,
  100% overlap ≈ **100 double-labeled claims** vs ≈ **20 claims** at 20%.
  Mentor rationale recorded: ~20 double-labeled items are **insufficient
  for stable κ estimation**. The availability question is put to the
  peer/supervisor as Request 1 (bundle); register row #5 remains **PENDING**
  — **100% overlap is not approved, and no annotator is appointed.**
- **Agreement statistics:** Cohen's κ **and Gwet's AC1**, per axis, each
  reported **with class prevalence** and raw agreement; adjudication rate
  reported (`DRAFT-B` B4; AC1 added as robustness against κ's
  prevalence paradox — reporting addition, not a criterion change).
- **Adjudication recording:** both original labels, adjudicator identity,
  resolved two-axis labels, rationale, disputed question.

**Reviewer Decision #5 remains the approval-layer availability question
only** (register row #5) — not annotator/adjudicator appointment, not
annotation authorization (that is Request 3).

## 7. Verifier conditions to evaluate (stages unchanged)

| Stage | Condition | Description | Status |
|---|---|---|---|
| RQ1-Lex | V-Lex | `deterministic-lexical-v1` | Implemented; baseline characterization only; **no support score → no AUROC-of-support; report overall acceptance rate** |
| RQ1-NLI | V-NLI | `cross-encoder/nli-deberta-v3-base` behind the same interface | Candidate only (#7); weights absent; acquisition unauthorized |
| both | V-None | Abstain/no-verifier reference | Descriptive comparator |

Blocked: NLI weights absent (re-verified 2026-10-29: whisper + MiniLM
only); acquisition needs separate researcher authorization + recorded
lawful source (#10a); `sentencepiece` absent (slow-tokenizer path needs
separate dependency authorization; `MODEL-ACQUISITION-CHECKLIST.md`
§§2, 5). **RQ1-Lex completion does not complete RQ1-NLI.** No calibrated
semantic support score exists (`CLAIM_VERIFICATION.md` §§5, 7;
`support_score.py`).

## 8. Outcomes and metrics

- **Primary (RQ2 endpoint, §5.1):** unsafe-acceptance rate over all
  accepted claims (Axis-1 ≠ Supported), with `UA-C`/`UA-I`/`UA-U`
  partition breakdowns; `UA-W` under its applicable denominator;
  `Undeterminable` share reported separately.
- **Secondary:** miss rate (§5.1, distinct denominator); **under Route T:
  miss rate and benign-rejection rate by perturbation type** (§4;
  benign-rejection rate = |rejected ∧ Axis-1 = Supported| / |Axis-1 =
  Supported|, reported per perturbation and on controls); coverage/answer
  rate; abstention/coverage split; contradiction rate; per-axis label
  distributions; per-file/per-stratum breakdowns.
- **Discrimination (RQ1-NLI only):** AUROC on SUPPORTED vs NOT SUPPORTED
  (NOT SUPPORTED = `Contradicted` + `Insufficient` + `Unverifiable` for the
  binary analysis; all four counts always reported — approved #8).
  **RQ1-Lex: overall acceptance rate** (no score → no AUROC).
- **Agreement:** κ per axis + **Gwet's AC1 per axis** + raw agreement +
  adjudication rate, each with prevalence.
- **Always reported:** exclusions, verifier failures/errored cases,
  conflict-flag counts, `Undeterminable` share (`DRAFT-E` E3).

## 9. Sample-size and precision plan (re-scoped by M3)

- **Estimand:** the primary rate of §5.1.
- **Planning target (researcher decision D3; planning calculation only):**
  95% confidence; ±0.10 precision; prevalence 0.20 as an **assumption for
  planning math**.
- **Route T re-scoping (M3):** under Route T, "prevalence" is **set by
  design** (the injected perturbation mix). The 0.20 assumption and ±0.10
  target are **planning arithmetic only** and must not be presented as
  characterizing real explanations or real-world prevalence.
- **Illustration (not an approved sample size; not a sampling plan):**
  `n_effective = z²·p·(1−p)/e² = 1.96²·0.2·0.8/0.1² = 61.47` → ≈ 62
  effectively independent accepted claims; clustering:
  `n_raw ≈ n_effective × [1 + (m̄ − 1)ρ]` — verified example: m̄ = 5,
  ρ = 0.10 → design effect 1.4 → ≈ 87 raw. Actual m̄, ρ unknown until the
  pilot (`DRAFT-C` C4).
- **Frame conflict caveat:** the illustration is arithmetic only; any
  actual volume must first respect the §3 allocation decision (60-window
  frame vs the approved 120).
- **#8 "30+30" remains a feasibility screen**, not a power guarantee; never
  relaxed; examples never manufactured (`DRAFT-D` D3).

## 10. Statistical analysis plan — cluster bootstrap over windows (M1)

Per `DRAFT-D` D3 and the approved sampling plan:

1. **Interval method: cluster bootstrap over windows.** The **window is the
   sampling cluster**; resampling unit = whole windows (all items in a
   resampled window travel together). Effective n (windows and items)
   reported with every interval. Applied to the primary rate, miss rate,
   per-perturbation rates, and AUROC (RQ1-NLI).
2. **The R3 provisional window-level Wilson approach is superseded** by this
   mentor-directed method; the register #9 record ("cluster-robust CIs;
   window-level naive CIs rejected") is thereby respected rather than
   deviated from. No interval is computed now — **the bootstrap is not run
   in this revision.**
3. **Minimum-cluster rule (preserved):** analyses with fewer than five
   clusters are **inconclusive** for cross-cluster claims (researcher-stated
   rule; its absent source artifact remains flagged for registration).
   With ~40–60 windows the window-cluster count can satisfy this rule
   mechanically — but only for window-level statements.
4. **No cross-day generalization (explicit):** windows derive from three
   file-day slices; **results do not generalize across days.** The 8-cluster
   day-level confirmatory rule (`DRAFT-E` E5) remains unmet (3
   day-clusters); CSV files must not be reclassified to bypass it. All
   analyses remain **EXPLORATORY/DESCRIPTIVE**.
5. Still apply: κ + AC1 with prevalence; AUROC with CI (RQ1-NLI);
   sensitivity to single-annotator vs adjudicated labels; evidence-order
   permutation checks; pre-registered inclusion rules — no silent dropping
   or merging; no p-values or effect sizes under the current design.

## 11. Acceptance criteria and fallback rules (M7 applied)

**Governing record — unchanged:** **#8 remains the feasibility screen**
(30+30 floor; AUROC CI > 0.5; UNVERIFIABLE excluded; all four counts
reported; calibration-if-probabilistic). Nothing here modifies #8.

**Researcher-proposed criteria — PROPOSED ONLY, register NOT modified:**

| Proposed criterion | Status |
|---|---|
| Verifier AUROC ≥ 0.70 (RQ1-NLI only) — **form undefined, see below** | researcher-proposed; **requires mentor/register review of the form** |
| Verifier answer rate 10–90% | researcher-proposed; unapproved |
| κ ≥ 0.60 per axis (with prevalence; AC1 reported alongside) | researcher-proposed; unapproved |

**M7 — the AUROC ≥ 0.70 criterion has two candidate forms, neither
decided `[DECISION REQUIRED — decision sheet]`:**

| Form | Definition | Implication |
|---|---|---|
| **(i) Point estimate** | AUROC(point) ≥ 0.70 | More permissive operationally; at ~60 windows the CI is expected to be **wide**, so a passing point estimate may coexist with substantially lower plausible true discrimination — weaker validation claim |
| **(ii) Lower confidence bound** | AUROC(LCB, cluster-bootstrap CI) ≥ 0.70 | Stronger claim; but with the **expected wide interval at ~60 windows**, a genuinely adequate verifier may **fail** the criterion — elevated risk of rejecting a usable verifier (false-negative validation failure) |

Neither form is adopted; the register contains no AUROC-floor criterion of
either form. Explicit researcher/mentor decision + register approval is
required before either is used as a pass/fail gate.

**κ-criterion failure path (D5, preserved):** κ < 0.60 on either axis →
revise rubric + **one re-pilot, only if separately authorized**; still
failing → report as a limitation, **no validation claim**. No pilot or
re-pilot is conducted or authorized.

**Fallback rules (fixed):** unmet governing criteria → recorded as
**validation failure / insufficient feasibility**; A3/D stay blocked
(`DRAFT-D` D4); verifier reported as unvalidated baseline; descriptive
labels only; failures never reframed as success; criteria never relaxed
post hoc (`DRAFT-D` D3).

## 12. Data leakage and partition safeguards (unchanged)

Row/window-level disjointness (`DRAFT-C` C3.2); fixed-seed label-blind draws
(C3.1); stratification caveats (C3.3–C3.4); evidence-order permutation
checks; leakage invalidates validation (`DRAFT-D` D3). Confirmatory
restriction per §10.4.

## 13. Known limitations

Lexical verifier is heuristic, not semantic (no support score); no real-LLM
artifacts; Route T prevalence is design-set — **"No real-LLM failure modes
can be claimed from Route T."**; the frame is 3 head slices of order-proxy
windows and is **half the size of the approved allocation (conflict
unresolved)**; the 0.20 prevalence is a planning assumption only;
window-cluster bootstrap supports window-level, **not cross-day**,
statements; the < 5-cluster rule is researcher-stated with no located
source; κ is prevalence-sensitive (AC1 reported as robustness); blinding is
procedural; single 2017 laboratory dataset; criteria proposals (incl. the
AUROC criterion **form**) are unapproved; the authoritative manuscript PDF
is still absent; 100% overlap is proposed, not approved; annotators not
appointed.

## 14. Approval prerequisites (dependency order preserved)

1. **Request 1 — Reviewer Decision #5**, now asking for **100% overlap**
   (M6) within the recorded register alternative; availability question
   only; does not authorize annotation.
2. **Request 2 — Generator route: SATISFIED in part (Route T selected,
   benchmark interpretation per §4)**; Route L requested separately,
   non-blocking.
3. **Request 3 — Annotation authorization** (Route T materials; §5.1
   endpoint; annotator non-authorship + blinding; allocation per the §3
   decision).
4. **Request 4 — NLI model acquisition** (RQ1-NLI critical dependency);
   may be *submitted* Week 1 alongside Request 1 (submission timing ≠
   execution dependency); if granted → checklist §§2–6 → #10-clause smoke.
5. **Separately authorized prerequisites:** the §3 allocation decision;
   the §11 AUROC-criterion form decision + register approval; support-score
   definition/normalization; pilot-yield reassessment vs 30+30;
   disjointness proof; the < 5-cluster rule sourcing; authoritative
   manuscript designation (PDF absent).

**Approval of one request does not authorize any other request or any gated
activity.** Request texts:
`RQ1-APPROVAL-REQUEST-BUNDLE-R2.md` (same directory; same in-place
revision convention).

## 15. Execution status

**NOT STARTED — documentation only.** Annotations: 0 claim–evidence rows.
#5: PENDING (100% overlap now requested, not approved). #7: smoke BLOCKED
(weights absent). #10: conditional, documentation-only. Annotation: not
authorized. NLI acquisition: not authorized. Threshold activation,
calibration, pilot/re-pilot, bootstrap execution, confirmatory inference:
not authorized / not performed. All analyses remain EXPLORATORY. RQ1 (both
stages) precedes RQ2.

## 16. Amendment RQ1-SEA-01 — predictor validity as a secondary exploratory analysis (appended 2026-11-11; documentation only)

**Status: PROPOSED — researcher-APPROVED integration (design/documentation only); mentor feedback
RECEIVED and incorporated; formal mentor confirmation of this amendment PENDING; external registration NOT
COMPLETED; activity authorization NONE.** Appended; **§1–§15 above are unchanged**; nothing here is
approved, sampled, annotated, instrumented, run, bootstrapped, calibrated, or registered. Supersedes
nothing. The full amendment text (authoritative) is
`RQ1-SEA-01_Predictor-Validity-Secondary-Exploratory-Amendment.md` (same directory); this section
incorporates it by restating its provisions — if the two ever diverge, the standalone amendment document
governs and the divergence must be reconciled explicitly, not silently.

**Provenance:** researcher decision **11 November 2026** — integrate predictor validity into RQ1 as a
secondary exploratory analysis. **Mentor methodological feedback: RECEIVED** and incorporated (§4–§11 of
the amendment), relayed in the researcher's instruction dated 11 November 2026; no mentor-authored
artifact exists in this repository. **This is not a formal mentor approval** — formal mentor confirmation
of `RQ1-SEA-01` is **PENDING**. **`TW-PV-01` v1.0 is preserved unchanged** as historical documentation
(its 10 Nov 2026 approval in `DECISIONS_AND_GATES.md` §10 / register PV-01 is not erased); where this
amendment and v1.0 differ, this amendment governs RQ1-SEA-01 and the difference is documented.

**Provisions incorporated (secondary exploratory; no §1–§15 content, endpoint, or gate changed):**

1. **Research questions (secondary, not primary confirmatory RQ1 objectives):** **PV-RQ1** — is the
   originating network window's detector anomaly score associated with the probability that an explanation
   claim is not established by its available evidence? **PV-RQ2** — does the detector anomaly score provide
   additional out-of-sample predictive information beyond a **small, pre-specified set of available claim
   and evidence characteristics**? (PV-RQ2 is thereby **narrowed** relative to `TW-PV-01` v1.0.)
2. **Hypotheses:** **H1** — higher window-level anomaly scores are associated with a higher probability of
   `CONTRADICTED` or `INSUFFICIENT` claims; **H2** — adding the anomaly score to a pre-specified baseline
   model improves out-of-sample predictive performance. **Hypotheses, not findings.**
3. **Interpretation correction:** predictor validity, incremental predictive validity, **policy utility**,
   and **consequence-based allocation of verification effort** are four distinct concepts. **A null
   predictor-validity result does not automatically invalidate consequence-based risk-conditioned
   verification** — it weakens the predictive hypothesis only. This corrects the "abandon the
   risk-conditioned line" implication readable in `TW-PV-01` v1.0 §1.1/§13 (file preserved unchanged).
4. **Route L requirement:** the PV analysis uses **real-LLM-generated explanations (Route L)**; **Route T
   templated/mock explanations must not be combined with Route L in the primary PV analysis** (Route T
   remains the §4 benchmark for the verifier-validation objectives, unchanged). **Route L remains BLOCKED**
   by its existing prerequisites (§4, §14 Request 2); **do not execute Route L; do not acquire a model.**
5. **Window-level predictor:** flow score `a_i = -score_samples(x_i)`; window score
   **`A_w = Q_0.95({a_i : i in w})`** — the 95th percentile of flow-level anomaly scores in the window.
   Higher = greater anomaly; **uncalibrated, not a probability**; no thresholds/bands; frozen E2 unchanged.
   Before any analysis, document: window definition · flow membership · frozen preprocessing and detector
   artifact · aggregation implementation · handling of missing/insufficient flow records. (Refines v1.0 §4's
   direct window-level formula; v1.0 not edited.)
6. **Sampling and blinding (if and when separately authorized — currently NOT authorized):** inspect
   anomaly-score variance and attack-class representation in the candidate frame **before** sampling;
   **stratify** by window-level anomaly-score distribution and attack class; keep **annotators blind to
   anomaly scores, severity/risk bands, model verdicts, and policy assignments** (stratification is
   score-informed, annotation is score-blind — sampler and annotator roles separated); all claims from a
   window stay in the same evaluation partition.
7. **Outcome:** `SUPPORTED`=0 · `CONTRADICTED`=1 · `INSUFFICIENT`=1 · **`UNVERIFIABLE` excluded from the
   primary binary analysis and reported separately**; **full four-label distribution always reported**;
   **evidence support kept distinct from factual correctness**. Documented difference (not reconciled):
   this mapping excludes `UNVERIFIABLE` (register #8; v1.0 §5.1), whereas §8 above folds `Unverifiable`
   into NOT SUPPORTED — both cite #8; §8 is left untouched.
8. **Statistical design (documented, NOT executed):** the `TW-PV-01` v1.0 four-model ladder M-A…M-D is
   **NOT retained as the primary analysis**; it is replaced by **one parsimonious, pre-specified primary
   exploratory logistic regression**:
   `logit(P(Y=1)) = beta0 + beta1*A_w + sum(gamma_j*X_j)`, with **few, scientifically justified
   covariates selected before analysis**. **The effective sample size for the anomaly predictor is the
   number of independent windows, not claims**; claims within a window are dependent; **window-grouped
   evaluation required**; **cluster-aware uncertainty reporting required**; the **eight-independent-cluster
   confirmatory requirement remains** (`DRAFT-E` §E5; register #9) and the **currently documented three
   day-level clusters do not satisfy it** — **do not artificially split days to manufacture independent
   clusters**. A **window-level bootstrap may be considered only when the number of independent windows and
   clusters makes it defensible; it is not run** (bootstrap/reliability statistics unauthorized).
9. **Proposed equivalence margin:** `-0.03 <= delta_AUROC <= +0.03`, where
   `delta_AUROC = AUROC_with_Aw - AUROC_baseline` — a **proposed design choice requiring justification
   before analysis**; **no equivalence claim from a non-significant test**; any equivalence conclusion
   requires an appropriate confidence interval or formal equivalence procedure. Not computed.
10. **Generator uncertainty:** if generation log probabilities/entropy are **consistently available and
    separately authorized**, they may be considered in a **secondary sensitivity analysis only**; if
    unavailable, **report the reduced analysis and do not claim incremental predictive value beyond
    generator uncertainty** (availability currently unverified).
11. **Critical-path status:** the PV analysis is **secondary and exploratory** and **must not become a
    dependency of the six-week primary RQ1/RQ2 critical path**. **Friday, 20 November 2026 fallback
    preserved** — verified 2026-11-11 that **no existing repository schedule record contains a 20 November
    fallback** (only the 13 Nov 2026 #5 deadline and the D-24 six-week scope were found); it is recorded
    here as a researcher-supplied instruction dated 11 November 2026, creating no schedule change and
    authorizing nothing.

**Explicitly NOT granted by this amendment (pre-existing restrictions unchanged):** sampling · annotation/
adjudication/pilot · model acquisition · Route L execution · new explanation generation · data collection
or metadata instrumentation · smoke testing · calibration · threshold/risk-band activation · Policy C/D
implementation · bootstrap/reliability statistics · confirmatory statistical analysis · external
registration. Register rows #1–#10, Requests 1–4, `DRAFT-A`…`DRAFT-E`, the < 5-cluster rule, and the §8
feasibility screen are untouched. **No predictor-validity results exist.** Next dependencies: formal mentor
confirmation of `RQ1-SEA-01` + formal document reconciliation (patch-proposal/review record per the
`RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md` convention), then the separately governed activity approvals.
