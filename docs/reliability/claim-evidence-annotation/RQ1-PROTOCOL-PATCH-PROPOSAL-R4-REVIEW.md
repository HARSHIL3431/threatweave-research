# RQ1 Protocol Patch Proposal — R4 Review (documentation-only)

**Status: PROPOSAL FOR REVIEW — NOT APPLIED.** This file proposes changes to the
current R4 protocol. It applies nothing, approves nothing, and changes no status.

**Prepared:** 2026-11-06, from the 6 November 2026 inspection report.

**Revised:** 2026-11-06 (review pass) — the ten review corrections applied to this
proposal file only (change log: §12).

**Revised:** 2026-11-07 (final methodological correction pass) — three corrections
applied to this proposal file only (change log: §12): agreement-statistic validity
conditions (P4, §7), AUROC population and missing-score handling (P5, §5, §8), and
bootstrap undefined-replicate handling (P1, D-02). **No bootstrap, annotation,
acquisition, or analysis of any kind was run by this pass.**

**Revised:** 2026-11-07 (proposal-only refinement) — two refinements applied to this
proposal file only (change log: §12): AUROC policy exclusions separated from
missing-score cases (P5, §5, D-35), and the precise Cohen's κ single-category
clarification (P4, §7). **No bootstrap, annotation, acquisition, smoke test,
calibration, threshold activation, verifier integration, or confirmatory analysis of
any kind was run.**

**Revised:** 2026-11-07 (final proposal edit) — three clarifications applied to this
proposal file only (change log: §12): bootstrap interval reporting approach (P1,
D-02), NLI score-orientation/aggregation requirements for the eventual
implementation record (P1 area, D-13), and the answer-rate denominator definition
(P5, D-35). **No bootstrap, annotation, acquisition, smoke test, calibration,
threshold activation, verifier integration, or confirmatory analysis of any kind was
run.** A separate one-page mentor decision sheet was **created** by this pass
(`RQ1-MENTOR-DECISION-SHEET-PROPOSED-PICKS.md`); no other file was modified.

Numbering note: `(correction N)` tags in §0–§9 refer to the ten corrections of the
pass that created this file; corrections from the 6 November review pass are tagged
`(review correction N)`; corrections from the 2026-11-07 final pass are tagged
`(final correction N)`; refinements from the 2026-11-07 proposal-only refinement pass
are tagged `(refinement N)`; clarifications from the 2026-11-07 final proposal edit
pass are tagged `(proposal edit N)`.

**Artifacts of this pass:** this file (modified in place — not renamed) and one new
file, `docs/reliability/claim-evidence-annotation/RQ1-MENTOR-DECISION-SHEET-PROPOSED-PICKS.md`
(a one-page mentor decision sheet; every item in it is **PROPOSED — NOT APPROVED**).
**Only file modified by this pass:** this same proposal file. No other file was
modified — protocol (`RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md`),
`APPROVAL-REGISTER.md`, `DRAFT-A`–`DRAFT-E`,
`MODEL-ACQUISITION-CHECKLIST.md`, `CLAIM_VERIFICATION.md`, the manuscript `.tex`, and
the five audit files (`PROJECT_STATE.md`, `RESEARCH_AUDIT.md`, `DECISIONS_AND_GATES.md`,
`HANDOFF_LOG.md`, `IMPLEMENTATION_AUDIT.md`) are all untouched. No commit was made; no
branch was created; `git status` shows no modified tracked file.

**Restrictions observed:** no model acquisition, no smoke test, no detector/RAG/verifier/
confirmatory experiment, no annotation or adjudication, no threshold activation, no score
calibration, no verifier integration, no claim of confirmatory findings, no change to any
approval or reviewer decision, and no prerequisite marked complete without source evidence.

---

## 0. Target identification, version mismatch, and the frozen RQ2 artifact

**Target of this patch (correction 9):**

| Aspect | Value |
|---|---|
| File on disk | `docs/reliability/claim-evidence-annotation/RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` |
| Filename says | **R2** |
| Content header says | **"Revision R4 (mentor review fixes applied)"** — in-place revision of the R3 content, dated 2026-10-30 |
| Task label used | "R4 protocol" (this pass) / "R3 protocol" (previous pass) |
| Companion files, same convention | `RQ1-APPROVAL-REQUEST-BUNDLE-R2.md` (content R4), `RQ1-MENTOR-DECISION-SHEET.md` (created from R4) |
| Git state of the three R4 files | **untracked** (never committed); `DRAFT-A`–`E`, `APPROVAL-REGISTER.md`, `MODEL-ACQUISITION-CHECKLIST.md`, `CLAIM_VERIFICATION.md` are tracked at `2dc68d1` / `e3f4225` |

**Mismatch recorded, not fixed.** Filename (R2) ≠ content (R4) ≠ the R3 wording used in
the prior task. The R3 text no longer exists on disk; it survives only as references
inside the R4 header and the bundle delta table. **No rename and no overwrite of any
historical artifact is proposed here** — reconciling the version label is an owner action
(decision register item D-16).

**Intended frozen RQ2 artifact (correction 9; review correction 6):** no file is named
"RQ2 registered-protocol appendix" anywhere in the environment (searched 2026-11-06).
The RQ2 preregistration artifact is, in substance:

- **`docs/reliability/claim-evidence-annotation/DRAFT-E-preregistration.md`** — the
  **internally frozen RQ2 preregistration artifact, explicitly NOT externally
  registered**: status "DECISION #9 APPROVED … Stop rules and cluster rule **frozen as
  written**. NOT REGISTERED externally"; §E2 frozen policies (A1/A2 open;
  A3/C/D/placebo blocked); §E4 stop conditions; §E5 cluster rule; and
- the frozen policy gate table in **`docs/reliability/CLAIM_VERIFICATION.md` §8**.

**Freeze scope (explicit):** the freeze is **internal only** — fixed as written for
internal use under register row #9 and changeable only by an authorized amendment.
There is **no external registry entry, no external timestamp, and no public deposit**;
external preregistration would itself require separate authorization (and is currently
prohibited without it — `DECISIONS_AND_GATES.md` §3). "Frozen" here must never be read
as "externally registered."

This proposal **preserves `DRAFT-E` as internally frozen and does not reactivate the
six-week experimental workstream**: Route T selection (D1) is recorded "for the six-week
scope" (bundle Request 2a) but authorizes nothing, and no artifact in the repository
defines a six-week workstream (decision register item D-24). Confirmation that `DRAFT-E`
is the intended artifact is requested (item D-17); no file is renamed either way.

**Designated manuscript baseline (review correction 5 — recorded 2026-11-06):**

| Aspect | Value |
|---|---|
| Designation | **User-designated manuscript baseline**, instruction dated **2026-11-06** |
| File name (as designated) | `Harshil_Thakkar_24aiml068.pdf` |
| SHA-256 | `32489b5a5813ac4b1eb3720005856c8214f5ce24e731e073831e43460bf3d976` |
| Extent | 8 pages (as designated) |
| Build | pdfTeX — **2026-10-27 06:18 UTC** |
| Verification in this pass | A file matching the designation was located at `C:\Users\Admin\Downloads\Harshil Thakkar_24aiml068.pdf` (space/underscore name variant): SHA-256 **identical** to the designated hash; embedded `CreationDate D:20261027061830Z`; `Producer pdfTeX-1.40.25` (re-hashed read-only, 2026-11-06). Page count recorded from the designation, not independently recounted. |
| Mentor receipt | **UNCONFIRMED** — no record that the mentor received or accepted this baseline (D-31) |
| `.tex` source | **NOT LOCATED** — no LaTeX source for this baseline found (searched 2026-10-30 and 2026-11-06) (D-32) |
| Post-R4 manuscript | **NOT ESTABLISHED** — no manuscript reflecting the R4 protocol exists as a designated artifact (D-33) |

The designation resolves **only which file** is the baseline (D-18 → resolved from
existing evidence). It does not approve manuscript content, confirm mentor receipt,
locate a `.tex` source, establish a post-R4 manuscript, or change any gate; the three
open sub-items are tracked separately (D-31/D-32/D-33).

---

## 1. Cluster-rule provenance — five-cluster vs eight-cluster (correction 1)

The two rules are **not competing statements about the same quantity**. They count
**different units**, for **different purposes**, and sit at **different authority
levels**: the eight-day-cluster rule is approved and (internally) frozen, while the
five-window minimum is a **provisional researcher-stated rule whose source provenance
is missing** — it is **not approved, not registered, and not unconditionally in force**
(review correction 1). Both are recorded below; the confirmatory blocker is unchanged.

### 1.1 Unit glossary (must be used consistently)

| Unit | Definition | Authoritative count today |
|---|---|---|
| **Claim–evidence pair** | one atomic factual claim × one evidence passage (`DRAFT-A` A1) | 0 rows created (`RESEARCH_AUDIT.md` §5) |
| **Claim** | aggregated pair judgments → gold verdict via `DRAFT-A` A5 | 0 |
| **Window** | explanation window = **the sampling/annotation cluster** (protocol §3, §10) | **60 verified candidate windows** (3 head slices × 20, length 100; `DRAFT-C` C2); approved planning allocation 120 (§4 below) |
| **File partition** | one held-out CSV file partition | **6** (`DRAFT-E` E5) |
| **Day-cluster** | one held-out calendar day | **3** — Wednesday, Thursday, Friday (`DRAFT-E` E5; `DECISIONS_AND_GATES.md` §4) |

### 1.2 The two rules traced to their records

| Rule | Counts | Threshold | Authoritative record | Status / effect |
|---|---|---|---|---|
| **Minimum-cluster rule** (five-window minimum) | **windows** | **< 5 clusters → inconclusive** for cross-cluster claims | Researcher-stated in protocol §10.3; **no source artifact records it** (bundle "Missing sources" #2; decision sheet D5; re-searched 2026-10-30 and again 2026-11-06) | **Provisional researcher-stated rule — NOT approved, NOT registered, NOT unconditionally in force** (review correction 1). Source provenance missing; intended (if applied at all) for **exploratory window-level** interval statements only. With ~40–60 windows the count could satisfy it mechanically — **but only for window-level statements, and only as a flagged provisional rule**. Registration pending → **Blocked by missing evidence** |
| **Confirmatory cluster rule** | **calendar-day clusters** | **≥ 8 clusters required** for confirmatory inference | `DRAFT-E` §E5 (**internally frozen**, #9 APPROVED, **not externally registered**); `APPROVAL-REGISTER.md` row #9 ("8-cluster confirmatory rule"); `DECISIONS_AND_GATES.md` §4; `RESEARCH_AUDIT.md` §5 | **UNMET** — 6 partitions across **3 day-clusters**. CSV files must not be reclassified as independent incidents to bypass it. Confirmatory D-vs-C is **not executable**; all analyses remain **EXPLORATORY/DESCRIPTIVE** |

### 1.3 Resolution statement (wording proposed for protocol §10)

> The two cluster rules count different units and sit at different authority levels.
> The **five-window minimum** is a **provisional researcher-stated rule** (a minimum
> number of **window** clusters for exploratory window-level statements) whose **source
> provenance is missing**: it is **not approved, not registered, and not
> unconditionally in force** — it is carried only as a flagged provisional rule pending
> registration (review correction 1). The **eight-cluster rule** is a minimum number of
> **calendar-day clusters** required before any confirmatory inference (`DRAFT-E` E5,
> **internally frozen** under #9, **not externally registered**); it is currently unmet
> (3 day-clusters across 6 file partitions) and remains a hard blocker. Neither rule is
> relaxed, reinterpreted, or substituted by the other. Satisfying the (provisional)
> five-window rule at the window level **does not** satisfy the eight-cluster rule,
> **does not** lift the confirmatory blocker, and the day-cluster count (3) **cannot be
> compared with the five-window threshold at all** — it is a different unit (§3, P1,
> review correction 2). The confirmatory blocker is preserved exactly as recorded.

No existing document is edited by this proposal; the text above is proposed for the
patched protocol only.

---

## 2. Corrected eight-row patch table

Target file for all rows: **`docs/reliability/claim-evidence-annotation/RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md`** (content R4), unless stated.

| # | Area | Section(s) | Required patch | Corrections folded in |
|---|---|---|---|---|
| 1 | Clustered inference + cluster-rule wording | §10 (items 1–4) | Keep cluster bootstrap over windows; state the resampling unit (window — never claims/pairs) and an explicit planned procedure (B, seed, CI type, effective n); add **statistic-specific zero-denominator / undefined-replicate handling that never silently discards** (with `B`/`B_defined`/`B_undefined` reported and an **explicit researcher decision on undefined-replicate treatment required before any bootstrap execution**); label the 5%-of-B cutoff an **unapproved proposal requiring statistical justification** — **not an automatic operating rule** (selection-bias + point-estimate-vs-interval assessment); state the procedure is **proposed and unapproved**; label the **five-window minimum provisional/unapproved** and add the five-vs-eight unit resolution of §1 above (no day-vs-window threshold comparison). Preserve the confirmatory blocker. | corrections 1, 2; review corrections 1, 2, 3; final correction 3 |
| 2 | Unsafe acceptance | §5.1 | Keep the operational definition (accepted = verdict `SUPPORTED`, not abstained/errored; unsafe = Axis-1 ≠ `Supported`); map the reporting terms **unsupported** and **contradicted** to Axis-1 labels (`UA-I`+`UA-U` / `UA-C`); keep UA-I and UA-U separate; distinguish the **three unsafe-acceptance measures**. | correction 7 |
| 3 | Route T perturbations | new §4.1 | Register-in-waiting taxonomy **PT-00–PT-09**, explicitly **proposed, unregistered, unfrozen**, with registration path and case-metadata/blind-key requirements. Existing Route T decisions (D1, M3) and the verbatim limitation unchanged. | correction 6 |
| 4 | Agreement reporting | §6 (agreement bullet), §8 | State **label scheme** (Axis-1 = 4 labels, Axis-2 = 3 labels, per axis, unweighted; passage stances descriptive only), **calculation unit** (claim, A5-aggregated per reviewer, double-annotated subset), **reporting approach** (κ **and** Gwet's AC1 + raw agreement + prevalence + n + adjudication rate + single-annotator sensitivity), **validity conditions stated as denominator conditions for each statistic separately**, and the **exact AC1 formulation / calculation references marked UNRESOLVED where not establishable from evidence (D-34)**; no criterion created; **binary-vs-per-axis conflict preserved for owner resolution**. | corrections 7, 8; final correction 1 |
| 5 | RQ1-NLI metrics | §8 (discrimination bullet), §1 | Restrict **AUROC and answer-rate to RQ1-NLI**; state the **four evaluation populations** (full adjudicated / **policy-excluded `Unverifiable`** / **AUROC-eligible scored** / **missing-score** with counts, denominators, and adjudicated-class breakdown) and **applicable decision rules**; carry the **approved AUROC population excluding `Unverifiable`** (`DRAFT-D` D3, register #8) and record the conflict with the previous §8 wording instead of claiming #8 approved the wider definition. | correction 7; final correction 2; refinement 1 |
| 6 | RQ1-Lex reporting | §1, §11 | Explicit **no-pass/fail rule grounded in the approved protocol** (`DRAFT-D` D1/D2/D3; register rows #7/#8; `CLAIM_VERIFICATION.md` §5/§7), not merely in current code: descriptive outputs only; no threshold, band, acceptance or pass/fail wording; proposed criteria are RQ1-NLI-only and must not be imported. | corrections 7; review correction 8 |
| 7 | Sampling frame | §3 | Preserve the **60 vs 120 discrepancy** in a reconciliation record (frame, allocation, arithmetic relationship, sources, evidence search result); present **extension (A)** and **reallocation (B)** as alternatives requiring an owner decision; **choose neither**. | correction 5 |
| 8 | Annotation, provenance, and approval-prerequisite separation | new §16; §6 (#5 conditions); §14 (Requests 1 and 4) | (a) provenance-record table (independent annotators, adjudicator, annotation store, UA-I/UA-U split, sample-frame reconciliation, protocol version, overlap answer) labelled **documentation requirement, not authorization to annotate**; (b) add to #5: the **13 November 2026 response deadline — researcher-supplied instruction dated 2026-11-06, recorded as instructed and NOT as missing evidence**, **second-reviewer non-authorship of controlled cases**, **claim count fixed after pilot yield** — **#5 stays PENDING**; (c) **separate Request 4 (acquisition authorization) from approval #10 (conditional smoke test)**, retaining lawful-source provenance, pinned revision, per-file hashes, retained license, and the `sentencepiece` dependency flag; calibration, threshold activation, annotation and verifier integration remain later gated dependencies. | corrections 3, 4; review corrections 4 |

Rows 1–8 above supersede the previous pass's table; no row changes any approval status.

---

## 3. Proposed before/after changes (P1–P8)

Anchors are section headings of the target file (447 lines at the 2026-11-06 read).
All diffs are **proposed only — none has been applied.**

### P1 — clustered inference and cluster-rule wording (§10)

```diff
@@ §10. Statistical analysis plan — cluster bootstrap over windows (M1)
 1. **Interval method: cluster bootstrap over windows.** The **window is the
    sampling cluster**; resampling unit = whole windows (all items in a
    resampled window travel together). Effective n (windows and items)
    reported with every interval. Applied to the primary rate, miss rate,
    per-perturbation rates, and AUROC (RQ1-NLI).
+   **Planned procedure — PROPOSED, NOT APPROVED, NOT EXECUTED:**
+   (a) resampling unit = one **window**; claims and claim–evidence pairs are
+   never drawn or resampled as independent sampling units; (b) B = 10,000
+   resamples of windows with replacement, all items of a sampled window
+   travelling together; (c) 95% percentile interval; (d) RNG seed and B
+   recorded in the analysis record before any interval is computed;
+   (e) effective n (windows, items, accepted claims) reported with every
+   interval; (f) **file-day partitions are not a resampling unit**: only 3
+   exist, and 3 day-clusters is a count in **day** units — it may be
+   compared only with the **eight-day-cluster** confirmatory rule
+   (`DRAFT-E` E5), against which it is **below** (the confirmatory blocker
+   stays). It must **never** be described as "below the five-cluster
+   rule": that threshold is counted in **windows** (a different unit), so
+   no window-threshold statement follows from the day-cluster count
+   (review correction 2). A file-day bootstrap would be inconclusive
+   under the eight-cluster rule.
+   Adoption of these parameters requires researcher/mentor confirmation and
+   a register note; **nothing here is approved and no bootstrap has been
+   run** (§10.2).
+
+   **Zero denominators and undefined replicates (statistic-specific;
+   never silently discarded):**
+
+   | Statistic | Denominator | Undefined when | Handling |
+   |---|---|---|---|
+   | Primary UA rate (§5.1) | `|accepted|` | replicate has 0 accepted claims | counted as undefined; see rule below |
+   | Miss rate (§5.1) | `|Axis-1 ≠ Supported|` | replicate has 0 unsafe claims | same |
+   | Benign-rejection rate (§8) | `|Axis-1 = Supported|` | replicate has 0 supported claims | same |
+   | AUROC (RQ1-NLI) | both classes present | replicate contains only one class | same; class-count failure reported |
+   | κ (if ever bootstrapped) | double-annotated subset | `1 − Pe = 0` (expected agreement = 1) or n = 0 / fewer than 2 raters — **checked on the actual marginals of each replicate, never inferred from category counts** | counted as undefined; see rule below |
+   | AC1 (if ever bootstrapped) | double-annotated subset | chance denominator `1 − πe` **does not vanish** under the candidate formulation for q ≥ 2, n ≥ 1 (§7); undefined only for n = 0, q < 2, fewer than 2 raters, or an implementation guard — **conditional on the unresolved formulation (D-34)** | same; never assumed defined (final correction 1) |
+
+   **Rule (PROPOSED, UNAPPROVED — statistical justification required):**
+   an undefined replicate is **recorded, never silently dropped**. For each
+   statistic **always report `B`, `B_defined`, and `B_undefined`**.
+   **Proposed reporting approach (D-02; proposal edit 1):** the 5%
+   undefined-replicate proportion is a **reporting flag** — a level at
+   which the undefined fraction is highlighted in the report — **not an
+   automatic rule for suppressing an interval**; it has no recorded
+   statistical justification and stays an **unapproved researcher
+   proposal** (decision register D-02; assessment below). The previously
+   worded fallback ("if `B_undefined > 5% of B`, report the interval as
+   'not estimable under this design'") is therefore **superseded by this
+   flag-only reading**: no interval is withheld automatically at any
+   percentage.
+   **The 5% figure is NOT an automatic operating rule (final correction
+   3; proposal edit 1):** it triggers no automatic label, no automatic
+   interval suppression, and no automatic reporting decision; it may
+   never be applied mechanically.
+   **If an interval is computed using defined replicates only, it is
+   labelled explicitly as CONDITIONAL and the conditioning is disclosed
+   (proposal edit 1):** the report states that the interval conditions
+   on replicates with a non-zero denominator, and shows `B`,
+   `B_defined`, and `B_undefined` beside it. **This is a proposed
+   reporting decision, not an approved statistical procedure** — the
+   distinction between the two is preserved (D-02).
+   **Before any bootstrap is executed, the researcher must record an
+   explicit decision on how undefined replicates are treated (accept,
+   amend, or reject the flag, or adopt a different justified rule);
+   until that decision is recorded, no bootstrap may run at all.** Any
+   sensitivity analysis over alternative cutoffs (e.g. 0/1/5/10%) is a
+   **proposed analysis that has not been performed** — a proposal, not a
+   completed analysis, and never reportable as a result. **Any interval
+   computed using defined replicates only must be labelled explicitly as
+   conditional, with the conditioning disclosed and `B`, `B_defined`,
+   and `B_undefined` stated. Any alternative treatment must follow the
+   separately recorded, justified researcher decision. Undefined
+   replicates must never be silently discarded.** **Conditioning** on
+   defined replicates selects the resamples in which the
+   denominator happened to be non-zero, so the interval is centred on a
+   selected sub-distribution (**selection bias**, growing with
+   `B_undefined / B`) — which is exactly why the fraction is reported and
+   why an unjustified flag must not be treated as validated.
+   **Point-estimate validity and interval validity are separate:** the
+   original-sample point estimate depends only on the observed data and is
+   **unaffected** by how many replicates are undefined; only the
+   **bootstrap interval's** validity depends on `B_defined`/`B_undefined`.
+   An undefined-replicate rule may therefore gate the **interval**, never
+   the **point estimate**: the point estimate is reported from the
+   original sample whenever its own denominator is non-zero, and a failed
+   interval never suppresses it. A zero denominator in the original sample
+   is a property of the data, **not** a reason to remove any item, claim,
+   or window: **no item is excluded to make a statistic defined.**
+   `DRAFT-D` D3's "window/file level" wording is read as **window level**
+   (the file-day level is excluded by (f)); reconciling `DRAFT-D`'s wording
+   is an owner action and is not performed by this patch.
+
 2. **The R3 provisional window-level Wilson approach is superseded** ...
    ... **the bootstrap is not run in this revision.**
 3. **Minimum-cluster rule (preserved):** analyses with fewer than five
    clusters are **inconclusive** for cross-cluster claims (researcher-stated
    rule; its absent source artifact remains flagged for registration).
+   **Provenance and unit (proposed clarification):** this five-cluster rule
+   counts **window** clusters and is intended for **exploratory
+   window-level** statements only. It is a **provisional
+   researcher-stated rule with missing source provenance — no source
+   artifact records it** (bundle missing-sources #2; decision sheet D5) →
+   registration pending; it is **not approved, not registered, and not
+   unconditionally in force**, and must not be described as approved or
+   as a standing criterion (review correction 1).
 4. **No cross-day generalization (explicit):** windows derive from three
    file-day slices; **results do not generalize across days.** The 8-cluster
    day-level confirmatory rule (`DRAFT-E` E5) remains unmet (3
    day-clusters); CSV files must not be reclassified to bypass it. All
    analyses remain **EXPLORATORY/DESCRIPTIVE**.
+   **Unit resolution (proposed clarification):** the five-cluster rule counts
+   **windows** (provisional, researcher-stated, unapproved — provenance
+   missing); the eight-cluster rule counts **calendar-day clusters**
+   (`DRAFT-E` E5, internally frozen under #9, not externally registered;
+   register row #9; current design = 6 file partitions across 3
+   day-clusters). They are different units at different authority levels:
+   the day-cluster count (3) may be compared only with the eight-cluster
+   day rule, against which it is **below** — never with the five-window
+   rule. Meeting the window-level five-window rule (were it assessable)
+   would **not** satisfy the day-level eight-cluster rule and would **not**
+   lift the confirmatory blocker, which is preserved unchanged (review
+   corrections 1 and 2).
```

#### Assessment of the 5%-of-B undefined-replicate cutoff (review correction 3; amended by final correction 3; recharacterized as a reporting flag by proposal edit 1)

**Status: UNAPPROVED PROPOSAL — requires statistical justification before adoption.**

| Aspect | Assessment |
|---|---|
| Provenance | Introduced by this proposal on 2026-11-06 as a reporting safeguard; it appears in **no approved record** (register rows #8/#9, `DRAFT-D` D3, `DRAFT-E` E5 contain no such cutoff) |
| Why justification is required | 5% is a **convention, not a derived quantity**. Its adequacy depends on `B`, on the statistic's denominator distribution, and on how strongly conditioning shifts the resample distribution. A defensible version needs either a derivation or a sensitivity analysis over candidate cutoffs (e.g. 0/1/5/10%); **neither exists** — hence D-02 (*Researcher decision required*), and any such sensitivity analysis is itself only a **proposal — not run, not a completed analysis** (final correction 3) |
| Selection bias | Computing the interval from **defined replicates only** conditions on the event "denominator ≠ 0" in the resample. Resamples that would have produced small or zero denominators — which occur disproportionately when the original sample sits near a boundary — are excluded, so the retained replicates are a **selected, non-representative subset**: the interval can be biased (typically too narrow and/or shifted toward the estimable region), and the bias grows with `B_undefined / B`. Reporting both counts makes the bias **visible**; it does not remove it, and it does not make the cutoff validated |
| Point estimate vs interval validity | **Kept separate:** the original-sample point estimate is a property of the observed data and is valid (or not) on its own terms regardless of bootstrap behaviour; only the **interval's** validity depends on replicate definitions. The treatment of undefined replicates may therefore gate the **interval**, never the **point estimate**. A declined or conditional interval never suppresses the point estimate and never triggers item exclusion — and under proposal edit 1 the 5% figure itself gates **nothing automatically**: it flags the undefined fraction for the report, while any decision to withhold or condition an interval is an explicit recorded decision (D-02) |
| Safe without any cutoff | Recording `B` / `B_defined` / `B_undefined`; reporting the original-sample point estimate whenever its denominator is non-zero; declining to compute an interval whose **original-sample** denominator is zero |
| Not an automatic operating rule | **The 5% cutoff is a candidate threshold only (final correction 3):** it produces no automatic "not estimable" label, no automatic interval action, and no automatic reporting decision. Until it is justified or replaced **and** the undefined-replicate treatment is explicitly decided and recorded, **no bootstrap executes**; once a decision is recorded, that decision — not the cutoff — governs |
| Proposed reporting approach (proposal edit 1) | **Always** report `B`, `B_defined`, and `B_undefined`; the 5% proportion is a **reporting flag only** (highlight the undefined fraction — never auto-suppress an interval); any interval computed on defined replicates alone is **labelled explicitly as conditional, with the conditioning disclosed**; undefined replicates are **never silently discarded**; the whole approach is a **proposed decision, not an approved statistical procedure** (D-02) |
| Decision required | Researcher/mentor must **accept, amend, or reject** the cutoff **and record an explicit decision on the treatment of undefined replicates before any bootstrap execution** (D-02). This proposal applies nothing; **no bootstrap has been run in this pass or any earlier pass** (§10.2) |

#### Requirements for the eventual NLI implementation record — score orientation and aggregation (D-13; recorded in the P1 area — proposal edit 2)

**Status: PROPOSED REQUIREMENTS FOR A FUTURE RECORD — NOT AUTHORIZATION TO
IMPLEMENT, ACQUIRE, OR RUN ANYTHING.** These are documentation requirements for the
implementation record that must exist before any AUROC is computed. RQ1-NLI remains
**BLOCKED** at lawful model availability + acquisition authorization (D-09, D-10;
§10), and nothing below changes any gate.

| Requirement | Value |
|---|---|
| Positive class | `Supported` |
| Score | model **entailment probability** (the NLI model's entailment output for the claim–passage pair) |
| Orientation | **higher scores indicate greater support** |
| Multiple passages | claim score = **maximum entailment probability across the claim's passages**. **Clarification (proposal edit 4): maximum entailment probability is a proposed score aggregation inspired by the "at least one SUPPORTS" component of A5. It does not encode A5's requirement that no passage CONTRADICTS the claim. The treatment of contradictory passage outputs remains an unresolved methodological decision and must be specified separately before implementation.** Maximum entailment is therefore **not equivalent to A5** (A5 remains the approved `DRAFT-A` **label** rule); the max rule itself is **proposed here** and is not text from A5 |
| Record fields (exact) | the **exact model output** (per passage and per claim), the **passage-selection inputs**, the **aggregation implementation** (code path and version), and the **handling of missing or invalid outputs** (error / abstention / absent / non-finite) |

**Two-layer AUROC criterion — retained for mentor review (PROPOSED, NOT APPROVED):**
point estimate **≥ 0.70** **and** lower 95% confidence bound **> 0.5**. The lower-bound
layer is consistent with the governing approved screen (register row #8, "AUROC CI >
0.5"); the 0.70 point-estimate layer stays researcher-proposed and **unusable until
the mentor decides and the register is amended** (D-13; §11 Q5; decision sheet item C).
Recording the two-layer form here **does not decide D-13** — it remains **RD**, and no
criterion, threshold, or band becomes active by this edit.

### P2 — unsafe acceptance operationalization (§5.1)

```diff
@@ §5.1 Unsafe-acceptance endpoint (M2 — revised definition)
   | `UA-U` | Accepted despite unverifiable evidence | Axis-1 = `Unverifiable` |
   `UA-C + UA-I + UA-U = numerator` exactly (each accepted claim has one
   Axis-1 label).
+  **Operational classification of the reporting terms:**
+
+  | Reporting term | Axis-1 label | Endpoint ID |
+  |---|---|---|
+  | contradicted | `Contradicted` | `UA-C` |
+  | unsupported — evidence exists but does not establish the claim | `Insufficient` | `UA-I` |
+  | unsupported — not checkable from the supplied evidence | `Unverifiable` | `UA-U` |
+
+  "Unsupported" is a **reporting term, not a fifth label**: it maps only to
+  `Insufficient` + `Unverifiable` (`UA-I + UA-U`); the two are **never
+  merged** (M5; approved vocabulary `CLAIM_VERIFICATION.md` §4). "Accepted"
+  = per-claim verdict `SUPPORTED` **and** not abstained and not
+  verifier-errored; abstained and errored claims are accounted separately.
+  **Three distinct "unsafe-acceptance" measures exist and must never be
+  interchanged** (see §7 of this proposal): (i) this RQ2 endpoint
+  (adjudicated labels — **not computed**); (ii) the guard-harness rate
+  (synthetic Track A, n = 55, **computed**, Wilson CI); (iii) the
+  manuscript appendix's guard confusion-count rate (**computed**,
+  descriptive). Only (i) is the RQ2 primary endpoint.
```

### P3 — Route T perturbation taxonomy (new §4.1)

```diff
@@ §4. Explanation-generation source — Route T as controlled-challenge benchmark (M3)
  - `POST /verify-claims` remains a pure function of supplied inputs; no LLM
    calls (`CLAIM_VERIFICATION.md` §2).
+
+### 4.1 Perturbation taxonomy — **PROPOSED, UNREGISTERED, UNFROZEN**
+
+> **Registration status (2026-11-06):** no perturbation taxonomy exists in
+> any repository record (searched `APPROVAL-REGISTER.md`, `DRAFT-A`–`E`,
+> bundle, decision sheet, `CLAIM_VERIFICATION.md`, manuscript `.tex`).
+> PT-00–PT-09 below are a **proposal pending registration** — not approved,
+> **not registered, not frozen**, and not to be treated as fixed. Existing
+> Route T decisions are unchanged: **D1** (Route T = MockProvider +
+> hand-authored cases) and **M3** (controlled-challenge benchmark;
+> design-set prevalence; per-perturbation reporting; annotator non-authorship
+> and blinding). Registration requires an owner action — a new register row
+> **or** an amended Route T material specification under Request 3 — and must
+> precede case authoring and annotation. Nothing here authorizes case
+> authoring, annotation, or inference.
+
+| ID | Perturbation | Construction | Expected Axis-1 (authoring hypothesis only — never a substitute for adjudication) |
+|---|---|---|---|
+| PT-00 | Unperturbed control | none | as authored |
+| PT-01 | Technique/ID swap | replace the cited technique ID with another valid ID | `Contradicted` or `Insufficient` |
+| PT-02 | Detector-number transcription corruption | alter a transcribed port/score in the claim | `Contradicted` |
+| PT-03 | Supporting-evidence omission | remove the only entailing passage from the supplied evidence | `Insufficient` |
+| PT-04 | Contradiction injection | supply a passage directly conflicting with the claim | `Contradicted` |
+| PT-05 | Out-of-corpus claim | assert intent/attribution/causality/impact (`DRAFT-A` A4.10) | `Unverifiable` |
+| PT-06 | Mitigation/quote drift | paraphrase or alter quoted remediation wording | `Insufficient` |
+| PT-07 | Evidence-scope overreach | broaden the claim beyond what the passage establishes | `Insufficient` |
+| PT-08 | Candidate-language inflation | upgrade "possible/candidate" wording to asserted fact (`DRAFT-A` A4.9) | `Insufficient` |
+| PT-09 | Irrelevant-passage padding | add `IRRELEVANT` passages without changing the claim | unchanged (robustness control) |
+
+**Recording requirements (per case):** taxonomy version, PT-ID, parameter
+values, case author, and a blind key withheld from annotators; the mix (and
+therefore the design-set prevalence of §4) is recorded once and hidden from
+annotators (`DRAFT-B` B5 extension). The "expected Axis-1" column is an
+authoring/QA hypothesis only; measured rates come from adjudicated labels,
+reported per perturbation and on PT-00 controls. The verbatim limitation is
+unchanged: **"No real-LLM failure modes can be claimed from Route T."**
```

### P4 — agreement reporting (§6, §8)

```diff
@@ §6. Annotator and adjudication procedure
-- **Agreement statistics:** Cohen's κ **and Gwet's AC1**, per axis, each
-  reported **with class prevalence** and raw agreement; adjudication rate
-  reported (`DRAFT-B` B4; AC1 added as robustness against κ's
-  prevalence paradox — reporting addition, not a criterion change).
+- **Agreement statistics (label scheme · calculation unit · reporting):**
+  - *Label scheme:* Axis-1 (4 labels) and Axis-2 (3 labels) per §5,
+    computed **per axis, unweighted (nominal)**. Passage-level stances
+    (`SUPPORTS`/`CONTRADICTS`/`IRRELEVANT`, `DRAFT-A` A2) are reported
+    descriptively only, never as agreement statistics.
+  - *Calculation unit:* one **claim** per row — each reviewer's pair
+    judgments are aggregated to a claim-level label with `DRAFT-A` A5
+    **applied to each reviewer separately**, then compared (`DRAFT-B` B3).
+    No pair-level or window-level κ is reported as the primary agreement
+    figure.
+  - *Population:* only claims double-annotated at the overlap level
+    **actually approved** in register row #5 — currently **none** (#5
+    PENDING; 100% overlap requested, not approved).
+  - *Reporting:* Cohen's κ **and** Gwet's AC1 per axis, each with raw
+    agreement, class prevalence, and n; adjudication rate; adjudicated
+    labels primary with single-annotator labels as sensitivity
+    (`DRAFT-D` D3); any intra-annotator fallback reported explicitly as
+    intra-annotator, **never** as inter-annotator (`DRAFT-B` B4).
+  - *Validity conditions — **Cohen's κ** (stated separately from AC1;
+    review correction 7, final correction 1; clarified by refinement 2):*
+    (i) needs ≥2 raters on the same double-annotated claims with a fixed,
+    pre-specified label set per axis (claim-level, A5 per reviewer);
+    (ii) **undefined exactly when the expected-agreement denominator is
+    zero (`1 − Pe = 0`), or when n = 0 / fewer than 2 raters** — the
+    condition is checked by evaluating `1 − Pe` on the actual rater
+    marginals of the computed table. **Precise single-category
+    clarification (refinement 2):** when **both raters assign every item
+    to the same single category**, the marginal distributions yield
+    expected agreement `Pe = 1`, so `1 − Pe = 0` and **Cohen's κ is
+    undefined**; **however, the number of observed categories alone is
+    not a sufficient general test** — the calculation must check the
+    actual expected-agreement denominator using the two raters'
+    marginals (e.g. a fixed 4-label scheme in which only 3 labels occur
+    leaves κ perfectly defined). In every case report "undefined",
+    never 0 or 1, never imputed; (iii) strongly
+    prevalence-sensitive (prevalence paradox) — class prevalence and raw
+    agreement must accompany every κ, and κ values computed at different
+    prevalences are not comparable; (iv) small n or sparse cells inflate
+    variance — report n and a confidence interval, or state that none is
+    computed; (v) unweighted nominal coding only; (vi) **no item may be
+    dropped to make κ defined**.
+  - *Calculation method / authoritative reference — **proposed for κ**
+    (final correction 1):* unweighted nominal multi-category Cohen's κ
+    from the two raters' claim-level label table,
+    `Pe = Σ_k p1k · p2k` (product of marginals), per **Cohen, J. (1960),
+    "A coefficient of agreement for nominal scales," _Educational and
+    Psychological Measurement_ 20(1), 37–46**. **No repository record
+    cites any methodology source for κ** (searched 2026-11-07), so this
+    reference is proposed from the methodological literature and needs
+    researcher confirmation before use; no implementation code exists.
+  - *Exact multi-category **AC1 formulation — UNRESOLVED** (final
+    correction 1; D-34):* **no repository record specifies an AC1
+    formula, reference, or implementation** (searched 2026-11-07:
+    protocol §6/§8 names only "Gwet's AC1, per axis, with prevalence and
+    raw agreement"; the source it cites, `DRAFT-B` B4, contains **only
+    Cohen's κ** — binary claim verdicts and pair stances, no AC1 at all;
+    `requirements.txt` carries no agreement library; no `gwet`/`ac1`
+    code exists anywhere). The formulation intended for Axis-1 (q = 4)
+    and Axis-2 (q = 3) therefore **cannot be established from available
+    evidence and is marked unresolved rather than guessed** — nothing
+    below adopts a formulation.
+  - *Candidate formulation (recorded for confirmation only — **NOT
+    adopted**):* two raters, unweighted, nominal, full q-label scheme:
+    `pa` = observed agreement; `πk = (p1k + p2k)/2` = averaged marginal
+    for category k; `πe = Σ_k πk(1 − πk)/(q − 1)`; `AC1 = (pa − πe)/
+    (1 − πe)` — instantiated as q = 4 (Axis-1) and q = 3 (Axis-2).
+    Reference: **Gwet, K. L. (2008), "Computing inter-rater reliability
+    and its variance in the presence of high agreement," _British
+    Journal of Mathematical and Statistical Psychology_ 61(1), 29–48**
+    (cross-checked against external methodology sources 2026-11-07;
+    **absent from every repository record** — proposed from the
+    literature, not established from repository evidence, pending
+    researcher confirmation).
+  - *Validity conditions — **Gwet's AC1** (stated separately from κ;
+    review correction 7, final correction 1):*
+    (i) same rater, label-set, and calculation-unit requirements as κ;
+    (ii) **the denominator is actually checked, never assumed:** under
+    the candidate formulation `πe = Σπk(1 − πk)/(q − 1) ≤ 1/q` for any
+    marginals summing to 1, so `1 − πe ≥ 1 − 1/q` — **≥ 3/4 at q = 4
+    and ≥ 2/3 at q = 3** — hence the chance denominator does not vanish
+    for n ≥ 1; AC1 is nevertheless **undefined/ill-posed when n = 0,
+    when q < 2 (the `q − 1` divisor is zero), with fewer than 2 raters,
+    or under implementation guards** (non-finite inputs). This check is
+    **conditional on the unresolved formulation (D-34)** and must be
+    repeated against whatever formulation and implementation the
+    researcher confirms — AC1 is **never assumed to be always defined**;
+    (iii) AC1 uses a **different chance-agreement model** than κ, so the
+    two are **not interchangeable** and neither may silently replace or
+    validate the other; (iv) AC1's robustness to the prevalence paradox
+    does **not** make it a criterion — **no AC1 floor is proposed
+    anywhere**; (v) reported with n and prevalence exactly like κ; (vi)
+    same no-item-exclusion rule.
+  - *Both statistics:* reporting statistics only, computed solely on the
+    approved double-annotated subset — **currently none: 0 double-
+    annotated claims, reviewer decision #5 PENDING, neither κ nor AC1
+    has been computed, and this pass changes none of that**; if ever
+    bootstrapped, subject to the §10 undefined-replicate rules (P1;
+    cutoff unapproved, D-02); **no threshold, band, pass/fail, or
+    acceptance decision may be derived from either** (§11).
+  - *No criterion is created here:* κ/AC1 are reporting statistics; the
+    proposed κ ≥ 0.60 floor stays researcher-proposed and unapproved
+    (§11); neither statistic becomes an acceptance criterion (final
+    correction 1).
+  - **CONFLICT PRESERVED FOR OWNER RESOLUTION (not fixed here):**
+    `DRAFT-B` B4 proposes κ on **binary** claim verdicts (SUPPORTED vs
+    CONTRADICTED), while this protocol specifies **per-axis** κ over the
+    full approved label sets (Axis-1: 4; Axis-2: 3). Both readings are
+    recorded; reconciling `DRAFT-B` B4 requires an owner decision (decision
+    register D-14). No document is edited by this patch.

@@ §8. Outcomes and metrics
-- **Agreement:** κ per axis + **Gwet's AC1 per axis** + raw agreement +
-  adjudication rate, each with prevalence.
+- **Agreement:** κ per axis + **Gwet's AC1 per axis** + raw agreement +
+  adjudication rate, each with prevalence, **unit = claim (A5-aggregated
+  per reviewer), computed on the double-annotated subset only** (§6), n
+  stated; binary-κ variant (if ever reported) is labelled as such and
+  reported alongside, not instead (§6 conflict note). **No agreement
+  statistic is computed before the exact AC1 formulation and the
+  calculation method/reference for each statistic are confirmed and
+  recorded (D-34; final correction 1); neither statistic is an
+  acceptance criterion.**
```

### P5 — AUROC restriction and evaluation population (§8, §1)

```diff
@@ §8. Outcomes and metrics — Discrimination
-- **Discrimination (RQ1-NLI only):** AUROC on SUPPORTED vs NOT SUPPORTED
-  (NOT SUPPORTED = `Contradicted` + `Insufficient` + `Unverifiable` for the
-  binary analysis; all four counts always reported — approved #8).
-  **RQ1-Lex: overall acceptance rate** (no score → no AUROC).
+- **Discrimination (RQ1-NLI only):** AUROC on SUPPORTED vs NOT SUPPORTED
+  using the **approved population**: NOT SUPPORTED = `Contradicted` +
+  `Insufficient` for the binary analysis, **`Unverifiable` excluded**
+  (`DRAFT-D` D3; register row #8 "UNVERIFIABLE excluded");
+  **all four counts always reported**.
+  `[CONFLICT RECORDED — not silently fixed]` The previous wording of this
+  sentence placed `Unverifiable` in NOT SUPPORTED while citing #8. #8 and
+  `DRAFT-D` D3 both exclude it, and `RESEARCH_AUDIT.md` §2 records it as
+  excluded. This patch aligns the protocol with the approved record;
+  **expanding the population would require a register amendment and is not
+  done here** (decision register D-12).
+  **Evaluation populations — four distinct groups, always reported
+  separately (proposed reporting structure; final correction 2,
+  refined by refinement 1):**
+
+  | Population | Definition | Use / reporting rule |
+  |---|---|---|
+  | **1. Full adjudicated population** | every claim with an adjudicated Axis-1 label on the annotated windows selected under §3 — **all four labels** (`Supported`, `Contradicted`, `Insufficient`, `Unverifiable`) | denominator for coverage/answer-rate and for the population split below; **all four class counts always reported** |
+  | **2. Policy-excluded population** | tier-1 claims labelled **`Unverifiable`** — excluded from the approved AUROC binary population **by policy** (`DRAFT-D` D3; register row #8), **regardless of whether an NLI score exists** | reported separately with **count and denominator** (n and % of tier 1); **never counted as a missing-score case** (tier 4) merely because no score exists; if their score availability is recorded, it is reported **separately as descriptive information, outside the AUROC missing-score denominator** |
+  | **3. AUROC-eligible population** | tier-1 claims labelled `Supported`, `Contradicted`, or `Insufficient` **that have a valid RQ1-NLI score** | **the only claims that enter AUROC** — binary comparison `Supported` vs (`Contradicted` + `Insufficient`); n reported as an explicit subset of tier 1 |
+  | **4. Missing-score population** | tier-1 claims labelled `Supported`, `Contradicted`, or `Insufficient` **lacking a valid RQ1-NLI score** — because of an error, an abstention, an absent score, or another recorded reason | reported **separately with counts and denominators** (n and % of tier 1 and of the three-class total), **including the adjudicated-class breakdown — whether missingness differs by adjudicated class**; **never assigned an arbitrary or placeholder score, never silently excluded** (`DRAFT-D` D3) |
+
+  **Policy exclusion ≠ missing score (refinement 1):** a claim is in
+  tier 2 because its **label** is `Unverifiable`, not because of score
+  availability — an absent score never moves a policy-excluded claim
+  into tier 4, and a present score never moves it into tier 3. **AUROC
+  on the eligible scored subset may be affected by systematic
+  missingness:** if scores are missing non-randomly with respect to the
+  adjudicated class, tier 3 is a **selected** subset of the three-class
+  part of tier 1 and the AUROC describes only that subset — it must be
+  reported as "AUROC on the AUROC-eligible scored subset (n = … of …)"
+  alongside the tier-4 accounting, never as performance over the full
+  adjudicated population. **Any missing-score sensitivity analysis (e.g.
+  AUROC under alternative missingness assumptions) is PROPOSED and
+  UNAPPROVED — not run, not a result** (D-35). The approved
+  `Unverifiable` exclusion (D-12) is **unchanged** — widening it
+  requires a register amendment.
+  **Answer-rate definition (proposal edit 3):**
+
+  `Answer rate = claims receiving a non-abstained, non-error verifier verdict / all claims submitted to the verifier.`
+
+  Errors and abstentions are **reported separately** (counts and
+  denominators) and **remain in the denominator** — they are never
+  silently removed from it. **Answer rate is kept distinct from score
+  availability:** it counts **verdicts, not scores** — score
+  availability is accounted separately under the four populations above
+  (tiers 3–4), and no claim is ever moved between the two accountings to
+  improve either figure. In the planned RQ1 evaluation flow every
+  adjudicated claim of population 1 is submitted, so this denominator
+  equals population 1; any claim submitted but not adjudicated (or
+  adjudicated but never submitted) is reported as its own count, never
+  dropped. This definition governs the **RQ1-NLI** answer rate (answer
+  rate is an RQ1-NLI metric — §2 row 5, §5); RQ1-Lex keeps its
+  descriptive overall-acceptance-rate rule (§5, §11), where errors and
+  abstentions are likewise never silently removed. The proposed
+  answer-rate band 10–90% stays **unapproved** (§11); no pass/fail
+  attaches to answer rate.
+  **Applicable decision rules:** governing screen = register row #8
+  (30+30 per-class floor; **AUROC CI > 0.5**; calibration-if-
+  probabilistic). The researcher-proposed AUROC ≥ 0.70 — **two-layer
+  form now proposed for mentor review: point estimate ≥ 0.70 and lower
+  95% confidence bound > 0.5 (P1 area, proposal edit 2) — still
+  undecided (§11 / sheet C)** — and the proposed answer-rate band
+  10–90% are **RQ1-NLI only**, unapproved, and unusable until decided
+  and entered in the register. **Neither may be reported as an RQ1-Lex
+  result, as a confirmatory result, or as validated semantic-verifier
+  performance.**
+  **RQ1-Lex: overall acceptance rate only** (no score → no AUROC; no
+  pass/fail — §1 and §11).

@@ §1. Research question and scope — RQ1-Lex bullet
   baseline characterization only.
+  **No pass/fail rule exists for RQ1-Lex** — grounded in the approved
+  protocol, not merely in the current implementation: `DRAFT-D` D1
+  ("categorical verdicts only, **no support score**; heuristic, not
+  semantic verification") and D2/D3 (lexical baseline retained as
+  heuristic comparator only; the AUROC gate is RQ1-NLI-only);
+  `APPROVAL-REGISTER.md` row #7 ("lexical = comparator only");
+  `CLAIM_VERIFICATION.md` §5 ("Every verdict carries this limitation. Do
+  not claim regex-based checks provide general semantic verification")
+  and §7 (no validated support score; thresholds must not be applied).
+  No metric threshold, band, acceptance criterion, or pass/fail/success
+  wording may be attached to RQ1-Lex results or conclusions; outputs are
+  reported descriptively with counts and denominators (overall acceptance
+  rate, verdict distribution, abstention-state distribution, determinism,
+  runtime). Any proposed threshold (answer rate 10–90%) or AUROC
+  criterion is RQ1-NLI-only (§8, §11) and must not be imported into
+  RQ1-Lex reporting. The absent score (`support_score.py` always `None`)
+  is corroborating implementation evidence, **not** the basis of the rule
+  (review correction 8).
```

### P6 — RQ1-Lex no-pass/fail reinforcement (§11)

```diff
@@ §11. Acceptance criteria and fallback rules (M7 applied)
+**RQ1-Lex has no pass/fail rule of any kind** — grounded in the approved
+protocol: `DRAFT-D` D1/D2/D3 (lexical baseline = heuristic comparator,
+no support score, AUROC gate is RQ1-NLI-only); `APPROVAL-REGISTER.md`
+row #7 ("lexical = comparator only"); `CLAIM_VERIFICATION.md` §5 and §7
+(baseline limitations; no validated score, thresholds must not be
+applied); protocol §1/§7. The table below governs **RQ1-NLI only**;
+RQ1-Lex completion is reported as descriptive characterization with no
+success/failure determination, and no RQ1-Lex figure may be described as
+passing, meeting a criterion, or validating the verifier (review
+correction 8).
+
 | Proposed criterion | Status |
 |---|---|
 | Verifier AUROC ≥ 0.70 (RQ1-NLI only) — **form undefined, see below** | ... |
```

### P7 — sampling-frame reconciliation (§3)

```diff
@@ §3. Evaluation unit and sampling frame — allocation conflict (M4)
+**Reconciliation record (documentation only — NO ALLOCATION CHOSEN):**
+
+| Item | Value | Source (verbatim basis) |
+|---|---|---|
+| Verified sampling frame | **60 candidate windows** | `DRAFT-C` C2 — 3 head slices × 20, window length 100, ≥20 valid flows, 77/77 spot-checks |
+| Approved allocation | **40 calibration (incl. 10 pilot) + 80 test = 120 windows** | register row #6 "APPROVED FOR PLANNING"; `DRAFT-C` C1 |
+| Relationship | 120 − 60 = **60-window shortfall**; allocation = **2×** the verified frame | arithmetic on the two rows above |
+| Nature of the frame | order-proxies over 3 head slices; not independent incidents; not representative | `DRAFT-C` C2 |
+| Nature of the allocation | a planning cap; **no windows sampled** | `DRAFT-C` C1 status line |
+| Evidence reconciling them | **none located** — no artifact allocates 120 across the 60; no "120" appears in `ThreatWeave_Mentor_Draft_v4.tex` (searched 2026-10-30) | protocol §3 sourcing note; bundle consistency report |
+
+**Neither interpretation is chosen** (an interpretation may not be adopted
+without evidence). The figures are not competing estimates: the frame
+describes what is verified today; the allocation describes what was
+approved for planning. The discrepancy can be closed only by an owner
+decision between the recorded alternatives —
+**Option A — extend the sampling frame** (`DRAFT-C` C3.6: per-window
+mapping proofs to the survival + rank + spot-check standard, disjointness
+re-verification, researcher sign-off; preserves the 120 volumes), or
+**Option B — reallocate within the 60-window frame** (e.g. 20 calibration
+incl. 10 pilot + 40 test; halves volumes, may jeopardize the 30+30 screen
+after pilot yield) — **each requiring an explicit register row #6
+amendment** (decision-sheet item B, **OPEN**). This proposal endorses
+neither. Until B is decided, Request 3 carries no allocation (bundle
+Request 3). The 30+30 screen (register #8) is a **per-class claim-count**
+screen, not a window count, and must not be read as a window allocation.
+
 - Verified frame: **60 candidate windows** ... (existing bullets retained unchanged)
```

### P8 — annotation/provenance, #5 conditions, Request 4 vs #10 separation (§6, §14, new §16)

```diff
@@ §6 — Reviewer Decision #5 conditions (correction 3; #5 STAYS PENDING)
 **Reviewer Decision #5 remains the approval-layer availability question
 only** (register row #5) — not annotator/adjudicator appointment, not
 annotation authorization (that is Request 3).
+**Conditions recorded with the #5 question (documentation; no status
+change — #5 remains PENDING until an actual response is recorded):**
+- **Response deadline: 13 November 2026.**
+  `[PROVENANCE NOTE]` Recorded as a **researcher-supplied instruction
+  dated 6 November 2026** (the current task instruction) — **not as
+  missing evidence and not as an unsourced gap** (review correction 4).
+  The repository holds no independent record of the date (searched
+  2026-11-06: register row #5, `DRAFT-B` B4, bundle Request 1, decision
+  sheet, audit files), which is expected for an instruction newly
+  supplied today and blocks nothing (decision register D-06 — resolved
+  from the instruction). The deadline governs the **#5 response window
+  only**; it does not change #5's status: **#5 remains PENDING until an
+  actual response is recorded.** Missing the deadline does not activate
+  the pre-specified fallback: **the fallback remains NOT activated.**
+- **Second-reviewer non-authorship:** the second reviewer, like every
+  Route T annotator, **must not be an author of the controlled cases they
+  label** (extends the existing non-authorship rule of §4/§6, M3; case
+  authors are excluded from judging their own cases).
+- **Claim count fixed after pilot yield:** the overlap count is **not fixed
+  now** — exact totals follow the pilot's claims-per-window yield
+  (`DRAFT-C` C4; bundle Request 1: "Exact totals follow the pilot's
+  claims-per-window yield"). The ~100-claim scale used in the 100%-vs-20%
+  arithmetic is an **estimate**, and becomes fixed only after that yield is
+  recorded (in a separately authorized pilot).
+- Status: **PENDING** — no answer recorded; 100% overlap requested, not
+  approved; no annotator appointed; fallback not activated.

@@ §14 — Request 4 separated from approval #10 (correction 4)
 4. **Request 4 — NLI model acquisition** (RQ1-NLI critical dependency);
    may be *submitted* Week 1 alongside Request 1 (submission timing ≠
    execution dependency); if granted → checklist §§2–6 → #10-clause smoke.
+   **Request 4 and approval #10 are separate gates and are recorded
+   separately:**
+   - **Request 4 = acquisition authorization only.** Scope: acquire
+     revision-pinned `cross-encoder/nli-deberta-v3-base` weights from a
+     **recorded lawful source** (source still unnamed — researcher must
+     supply it), with **pinned revision (Hub commit hash)**, **sha256 per
+     artifact**, **retained license record**, and the **`sentencepiece`
+     dependency flag** — `sentencepiece` is absent; the slow-tokenizer path
+     needs **separate dependency authorization** and is never assumed
+     (`MODEL-ACQUISITION-CHECKLIST.md` §§2, 5).
+   - **Approval #10 = the conditional, bounded offline smoke test only**
+     (clauses (a)–(g), register row #10). **#10 does not authorize
+     acquisition** — clause (a) requires a separate explicit authorization
+     plus a recorded lawful source. Conversely, **a granted Request 4 does
+     not execute the smoke test**: execution additionally requires checklist
+     §§2–6 acceptance (all files present, hashes re-verified, offline load
+     with inspected `id2label` mapping) and remains **BLOCKED while weights
+     are absent**. Fail → semantic path stays BLOCKED; success →
+     **feasibility only** (#10 f–g).
+   - **Not part of either gate:** support-score definition/normalization,
+     **calibration**, **threshold activation**, **annotation**, and
+     **verifier integration** — each remains a **later, separately gated
+     dependency** (register #10 (g); `DECISIONS_AND_GATES.md` §4;
+     `CLAIM_VERIFICATION.md` §7; `DRAFT-D` D4).

@@ new §16 (after §15. Execution status)
+## 16. Annotation and provenance record — documentation requirement only
+
+Recording the fields below is required before any annotation result may be
+reported. **This section is a documentation requirement and is NOT
+authorization to annotate, appoint reviewers, start a pilot, or create the
+annotation store** (Request 3 remains NOT AUTHORIZED; #5 remains PENDING).
+
+| Field | Required content | Current value (evidence) |
+|---|---|---|
+| Independent annotators | 2 research roles, `DRAFT-B` B1 qualifications, Route T **non-authorship** attestation | **not appointed** (§6) |
+| Adjudicator | separate third role; identity recorded at appointment | **not appointed** (§6) |
+| Annotation store | designated versioned storage path + schema version | **none exists** — bundle Request 3; `rag_label_review_v1.json` is a test fixture |
+| UA-I / UA-U split | `UA-I` and `UA-U` reported separately for every unsafe-acceptance figure (§5.1) | defined; **not computed** (0 claim–evidence rows, `RESEARCH_AUDIT.md` §5) |
+| Sample-frame reconciliation | decision-sheet item B outcome + register row #6 amendment reference | **OPEN** (§3) |
+| Protocol version | file name (`…-R2.md`) + content revision (**R4**, in-place, 2026-10-30) + this patch proposal id (`RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md`, 2026-11-06) | all three recorded together; **no rename performed** |
+| Blinding / compliance log | residual leakage paths (`DRAFT-B` B5, §4, §6) | not started |
+| Overlap actually approved | register row #5 answer (100% / ≥20% / fallback) + recorded response date | **#5 PENDING — no answer recorded** (deadline 13 Nov 2026 — researcher-supplied instruction dated 2026-11-06) |
+| Claim count basis | pilot claims-per-window yield (`DRAFT-C` C4) | **not fixed** — pilot not run |
+| Sampling provenance (when drawn) | seed, positions, source keys, stratum quotas (`DRAFT-C` C3.1) | **no draw, no record exists** |
```

---

## 4. Sampling-frame reconciliation (correction 5 — discrepancy preserved, no choice made)

| Element | Value | Source |
|---|---|---|
| Sampling frame (verified) | **60 candidate windows** = 3 verified head slices × 20, window length 100, ≥20 valid flows, 77/77 spot-checks | `DRAFT-C` C2 |
| Approved allocation (planning) | **40 calibration (incl. 10-window pilot) + 80 held-out test = 120 windows** | register row #6 `APPROVED FOR PLANNING`; `DRAFT-C` C1 |
| Arithmetic relationship | 120 − 60 = **60-window shortfall**; allocation is exactly **2×** the verified frame | derived from the two sources |
| Frame semantics | order-proxies over 3 slices; explicitly **not** independent incidents, **not** chronologically verified, **not** representative | `DRAFT-C` C2 |
| Allocation semantics | planning cap only — "No windows sampled; no annotations created; pilot NOT started" | `DRAFT-C` header |
| Reconciling evidence | **none found**: no artifact divides 120 across 60; no "120" and no window-allocation text in `ThreatWeave_Mentor_Draft_v4.tex` (recorded search 2026-10-30); nothing in `RESEARCH_AUDIT.md`, `DECISIONS_AND_GATES.md`, `PROJECT_STATE.md`, `HANDOFF_LOG.md` reconciles them | protocol §3 sourcing note; bundle consistency report; re-grep 2026-11-06 |
| Alternatives (owner decision required) | **A — extend the frame** to the `DRAFT-C` C2/C3.6 standard (mapping proofs + disjointness re-verification + researcher sign-off; preserves 120) · **B — reallocate within 60** (e.g. 20 calib incl. 10 pilot + 40 test; halves volumes; needs register row #6 amendment) | `DRAFT-C` C3.6/C1; decision-sheet item B (**OPEN**) |
| **Chosen** | **NEITHER** — this proposal endorses no interpretation; decision-sheet item B stays OPEN; Request 3 carries no allocation until an owner decides | — |
| Conflation guard | 30+30 is a **per-class claim-count** screen (register #8: "30/class is a screen, not power"), not a window count; `DECISIONS_AND_GATES.md` §4's "10-window yield vs 30+30" is read as yield-vs-screen | register row #8 |

---

## 5. AUROC and RQ1-Lex reporting rules (correction 7 — exact text to adopt)

**AUROC / answer-rate restriction (RQ1-NLI only):**

> AUROC and the answer-rate metric are **RQ1-NLI metrics only**. They apply to the
> semantic-verifier stage, which is BLOCKED at lawful model availability and acquisition
> authorization (§1, §7). The evaluation population is **adjudicated Axis-1 labels on the
> annotated windows selected under §3, restricted to claims with both an adjudicated
> Axis-1 label and a RQ1-NLI score**; the binary analysis is SUPPORTED vs NOT SUPPORTED
> where **NOT SUPPORTED = `Contradicted` + `Insufficient`, with `Unverifiable` excluded**
> (`DRAFT-D` D3; register row #8), and all four class counts are always reported.
> The four populations below refine this sentence — policy exclusion (`Unverifiable`)
> and missing scores are **never conflated**.
> Four populations are distinguished and reported separately (final correction 2,
> refined by refinement 1): **(1)** the full adjudicated population — all claims with
> adjudicated Axis-1 labels, all four classes, counts always reported; **(2)** the
> **policy-excluded** population — `Unverifiable` claims, reported with their own
> count and denominator, **excluded from the approved AUROC binary population
> regardless of whether an NLI score exists** and **never counted as missing-score
> cases** (if their score availability is recorded, it is reported separately as
> descriptive information, outside the AUROC missing-score denominator); **(3)** the
> **AUROC-eligible** population — `Supported`, `Contradicted`, and `Insufficient`
> claims **with valid RQ1-NLI scores**: the only claims that enter AUROC, in the
> binary comparison `Supported` vs (`Contradicted` + `Insufficient`); **(4)** the
> **missing-score** population — `Supported`, `Contradicted`, and `Insufficient` claims
> **lacking a valid score** because of an error, an abstention, an absent score, or
> another recorded reason, reported with explicit counts and denominators **including
> the adjudicated-class breakdown** (whether missingness differs by class), **never
> assigned an arbitrary score and never silently excluded**. **AUROC computed on the
> AUROC-eligible scored subset may be affected by systematic missingness** and must be
> labelled as AUROC on that subset (n = … of …), never as performance over the full
> adjudicated population. Any missing-score sensitivity analysis is **PROPOSED and
> UNAPPROVED — none has been run** (D-35); the approved `Unverifiable` exclusion
> (D-12) is unchanged, and widening it requires a register amendment.
> **Answer rate (definition, proposal edit 3):** claims receiving a non-abstained,
> non-error verifier verdict / all claims submitted to the verifier — errors and
> abstentions reported separately with counts and denominators and **kept in the
> denominator**, never silently removed; answer rate is **distinct from score
> availability** (it counts verdicts, not scores) and is never conflated with the four
> populations above. In the planned flow its denominator equals population 1; any
> submitted-but-not-adjudicated (or adjudicated-but-never-submitted) claim is reported
> as its own count.
> Applicable decision rules: the governing screen is **register row #8 — 30+30 per-class
> floor, AUROC CI > 0.5, calibration-if-probabilistic**; the researcher-proposed
> **AUROC ≥ 0.70** — **two-layer form proposed for mentor review: point estimate ≥
> 0.70 and lower 95% confidence bound > 0.5 (P1 area, proposal edit 2), still undecided
> (§11 / sheet C)** — and the proposed **answer rate 10–90%** are unapproved and
> RQ1-NLI-only, unusable until decided and entered in the register. **AUROC and answer rate must never
> be reported as confirmatory RQ1-Lex results, and no validated semantic-verifier
> performance may be implied without the authorized evaluation and its retained outputs.**

**RQ1-Lex no-pass/fail rule:**

> **RQ1-Lex is descriptive only and has no pass/fail rule** — grounded in the approved
> protocol (`DRAFT-D` D1/D2/D3; `APPROVAL-REGISTER.md` row #7 "lexical = comparator
> only"; `CLAIM_VERIFICATION.md` §5 and §7; protocol §1/§7), not merely in the current
> implementation (`support_score.py` always `None` is corroborating evidence only,
> review correction 8). No metric threshold, band,
> acceptance criterion, or pass/fail/success/failure wording may be attached to RQ1-Lex
> results or conclusions. RQ1-Lex reports, with counts and denominators: overall
> acceptance rate, verdict distribution, abstention-state distribution, determinism, and
> runtime. The proposed answer-rate band (10–90%) and any AUROC criterion are
> RQ1-NLI-only and must not be imported into RQ1-Lex reporting. RQ1-Lex completion does
> not complete RQ1-NLI and does not unblock RQ2 (§1).

**Planned vs actually computed (must be distinguished in any report):**

| Metric | State | Evidence |
|---|---|---|
| Verifier AUROC (RQ1-NLI) | **planned, never computed** — no score source (`get_support_score` returns `None`) | `backend/app/services/support_score.py:36-39`; protocol §15 |
| Answer rate (RQ1-NLI) | **planned** — definition recorded (P5, proposal edit 3); never computed | §11; P5 |
| RQ1-Lex acceptance rate / distributions | **planned** (verifier implemented; never evaluated on annotations) | `IMPLEMENTATION_AUDIT.md` §2; 0 annotation rows |
| κ, Gwet's AC1, cluster bootstrap | **planned, none computed**; no implementation code exists | `RESEARCH_AUDIT.md` §4; `*.py` grep (no bootstrap/gwet/ac1) |
| Guard Track A unsafe-acceptance | **computed, descriptive, synthetic** — n = 55, 0.0 [0, 0.0989] | `RESEARCH_AUDIT.md` §4 |
| Detector PR-AUC / ROC-AUC | **computed** (detector, not verifier) | `reports/FINAL_ML_REPORT.md` L159–175; `scripts/evaluate_detector.py` |
| RQ2 unsafe-acceptance endpoint (§5.1) | **not computed; not authorized** | protocol §15; 0 rows |

**Three unsafe-acceptance measures — kept distinct (correction 7):**

| # | Measure | Denominator | Source | State |
|---|---|---|---|---|
| (i) | **RQ2 primary endpoint** — unsafe-acceptance rate among accepted claims (Axis-1 ≠ `Supported`), with `UA-C`/`UA-I`/`UA-U` partition | all accepted claims | protocol §5.1 (M2) | defined; **not computed; not authorized** |
| (ii) | **Guard-harness unsafe-acceptance** | scored synthetic unsafe cases (Track A) | `reports/llm_guard_eval/guard_eval_report_v1.json`; `RESEARCH_AUDIT.md` §4 | **computed** (n = 55, 0.0 [0, 0.0989]) — descriptive, synthetic |
| (iii) | **Manuscript appendix guard rate** | guard confusion counts, 95% Wilson | `ThreatWeave_Mentor_Draft_v4.tex` L1198–1200 | **computed** — descriptive guard result |

Only (i) is the RQ2 endpoint; (ii)/(iii) must never be reported as RQ2, as verifier
validation, or as real-world prevalence (§4 design-set prevalence rule).

---

## 6. Route T taxonomy status (correction 6)

**PT-00–PT-09 are a PROPOSED, UNREGISTERED, UNFROZEN taxonomy** (full table in P3).
No repository record contains any perturbation taxonomy (searched 2026-11-06). Existing
Route T decisions are preserved unchanged: **D1** (Route T selected), **M3**
(controlled-challenge benchmark; design-set prevalence; per-perturbation reporting;
annotator non-authorship + blinding), and the verbatim limitation **"No real-LLM failure
modes can be claimed from Route T."** Registration is an owner action (new register row
or amended Route T material specification under Request 3) and must precede case authoring
and annotation. Nothing in the taxonomy authorizes case authoring, annotation, or
inference.

---

## 7. Agreement conflict preserved (correction 8)

| Reading | Source | Status |
|---|---|---|
| **Per-axis κ** (Axis-1: 4 labels; Axis-2: 3 labels) + Gwet's AC1, claim-level unit | protocol §6/§8 (R4, M6) | proposed reporting in the patched protocol |
| **Binary κ** on claim verdicts (SUPPORTED vs CONTRADICTED) + pair-stance κ | `DRAFT-B` B4 ("Proposed statistic (when a second reviewer exists)") | approved-adjacent guide text, unchanged |

**Neither is edited or merged by this proposal.** Both readings are recorded side by side
(P4) and routed to the owner for resolution (decision register D-14: *Researcher decision
required*). Agreement statistics cannot be computed in any case until #5 is answered and
annotation is authorized.

**Separate statistical validity conditions (review correction 7; conditions, method
and formulation corrected by final correction 1 — both are reporting statistics;
neither is a criterion):**

| Condition | Cohen's κ | Gwet's AC1 |
|---|---|---|
| Input requirements | ≥2 raters on the same double-annotated claims; fixed pre-specified label set per axis; claim-level unit (A5 applied per reviewer) | identical requirements |
| Exact formulation | unweighted nominal multi-category κ, expected agreement `Pe = Σ_k p1k · p2k` (product of marginals) | **UNRESOLVED (D-34)** — no repository record specifies a formula; candidate only (two raters, unweighted, full q-label scheme: `πe = Σπk(1 − πk)/(q − 1)`, `AC1 = (pa − πe)/(1 − πe)`, q = 4 Axis-1 / q = 3 Axis-2), recorded in P4 for confirmation, **not adopted** |
| Undefined when (the actual condition) | **expected-agreement denominator zero — `1 − Pe = 0`** — or n = 0 / fewer than 2 raters; checked by evaluating `1 − Pe` on the two raters' actual marginals. **Single-category clarification (refinement 2):** when **both raters assign every item to the same single category**, the marginals yield `Pe = 1`, so `1 − Pe = 0` and κ is undefined — **but the number of observed categories alone is not a sufficient general test**; the calculation must check the actual expected-agreement denominator using the two raters' marginals (a 4-label scheme with only 3 labels occurring leaves κ defined). Report "undefined": never 0 or 1, never imputed, no item dropped to avoid it | under the candidate formulation `1 − πe ≥ 1 − 1/q` (**≥ 3/4 at q = 4, ≥ 2/3 at q = 3**), so the chance denominator does not vanish for n ≥ 1; **undefined/ill-posed when n = 0, when q < 2 (zero divisor), with fewer than 2 raters, or under implementation guards** — **conditional on the unresolved formulation (D-34)**; AC1 is **never assumed always defined** |
| Degenerate sample (e.g. one observed category) | settled by the `1 − Pe` check on the two raters' marginals: in the both-raters-same-single-category case the check returns `Pe = 1` → **undefined**; otherwise the denominator check result (not a category-count conclusion) is reported | settled by the `1 − πe` check under the confirmed formulation; if computable but degenerate, report prevalence + raw agreement and flag limited interpretability |
| Calculation method / authoritative reference | **Cohen, J. (1960)**, *Educational and Psychological Measurement* 20(1), 37–46 — **proposed from the literature; no repository record cites any κ method source** (searched 2026-11-07); confirmation required before use (D-34) | **Gwet, K. L. (2008)**, *British Journal of Mathematical and Statistical Psychology* 61(1), 29–48 — **proposed from the literature; absent from every repository record**; confirmation required before use (D-34) |
| Prevalence sensitivity | High — prevalence paradox; prevalence and raw agreement must accompany every value; κ values at different prevalences are not comparable | Low, **but under a different chance-agreement model** — κ and AC1 values are not comparable to each other |
| Interchangeability | not interchangeable with AC1; neither validates the other | not interchangeable with κ |
| Small n / sparse cells | report n + CI (or state that none is computed) | report n (+ CI if computed) |
| Proposed floor | κ ≥ 0.60 — researcher-proposed, unapproved (§11) | **none proposed anywhere** |
| Item exclusion | forbidden — no exclusion to make κ defined | forbidden — same rule |
| Bootstrap (if ever) | §10 undefined-replicate rules apply (P1): `B`/`B_defined`/`B_undefined` reported, undefined replicates never discarded, the 5% cutoff is unapproved **and not an operating rule** (D-02); **no bootstrap run in this pass or any earlier pass** | same — and the formulation must be resolved (D-34) first |
| Current computability | **not computable** — no double-annotated claims (#5 PENDING; 0 rows); **neither statistic has been computed; status unchanged by this pass** | same |

---

## 8. Decision register — every unresolved item classified

Classifications: **RES** = Resolved from existing evidence · **RD** = Researcher decision
required · **MR** = Mentor/reviewer response required · **SA** = Separate authorization
required · **BX** = Blocked by missing evidence.

| ID | Item | Class | Evidence / what resolves it |
|---|---|---|---|
| D-01 | Cluster-bootstrap **method** (windows as clusters) | **RES** | mentor fix M1; `DRAFT-D` D3; register row #9 |
| D-02 | Cluster-bootstrap **parameters** (B = 10,000, percentile CI, seed recording, **undefined-replicate reporting — 5% flag, not a cutoff**) | **RD** | proposed in P1; the **5% undefined-replicate proportion is an unapproved proposal requiring statistical justification** — selection bias from conditioning intervals on defined replicates, and original-sample point-estimate validity kept separate from bootstrap interval validity (assessment after P1); researcher/mentor must accept, amend, or reject + register note; **the cutoff is NOT an automatic operating rule, and an explicit researcher decision on the treatment of undefined replicates is required before any bootstrap execution — until recorded, no bootstrap may run**; any cutoff sensitivity analysis is a **proposal, not a completed analysis** (final correction 3). **Proposed reporting approach (proposal edit 1):** **always report `B`, `B_defined`, and `B_undefined`**; the 5% undefined-replicate proportion is a **reporting flag only — not an automatic interval-suppression rule**; any interval computed on defined replicates only is **labelled explicitly as conditional with the conditioning disclosed**; undefined replicates are **never silently discarded**; this is a **proposed reporting decision, not an approved statistical procedure** (proposal edit 1) |
| D-03 | **Five-window minimum** — provenance of the rule | **BX** | **provisional researcher-stated rule with missing source provenance** — not approved, not registered, not unconditionally in force; no source artifact (bundle missing-sources #2; sheet D5); registration pending |
| D-04 | **Eight-cluster rule** | **RES** | `DRAFT-E` E5 **internally frozen** under #9 (not externally registered); currently unmet (3 day-clusters) — blocker preserved |
| D-05 | Reviewer decision **#5** answer (incl. 100% overlap) | **MR** | register row #5 PENDING; `DRAFT-B` B4; bundle Request 1 |
| D-06 | **#5 response deadline 13 Nov 2026** — provenance of the date | **RES** | **researcher-supplied instruction dated 6 November 2026** (current task instruction) — **not missing evidence**; the repository has no independent record of it (expected for a same-day instruction; search 2026-11-06 recorded); #5 status unaffected (**PENDING**) |
| D-07 | Second-reviewer **non-authorship** of controlled cases | **RES** (as a condition) / **MR** (as an #5 wording update) | extends §4/§6 non-authorship (M3); inclusion in the #5 request follows the #5 answer |
| D-08 | **Claim count fixed after pilot yield** | **RES** | bundle Request 1 ("Exact totals follow the pilot's claims-per-window yield"); `DRAFT-C` C4; pilot itself is **SA** |
| D-09 | **Request 4 — NLI acquisition** (lawful source, pinned revision, sha256, license, `sentencepiece` flag) | **SA** | bundle Request 4; register #10 (a)(d); `MODEL-ACQUISITION-CHECKLIST.md` §§2–6; lawful source still unnamed |
| D-10 | **#10 bounded offline smoke test** | **SA** | register row #10 (a)–(g); BLOCKED while weights absent |
| D-11 | `sentencepiece` dependency (slow tokenizer path) | **SA** | checklist §5.5 — absent; separate dependency authorization |
| D-12 | **AUROC population** (`Unverifiable` excluded) | **RES** | `DRAFT-D` D3 + register row #8 + `RESEARCH_AUDIT.md` §2; patch aligns protocol wording; widening would be **RD/SA** via register amendment (not done) |
| D-13 | **AUROC ≥ 0.70 form** (point vs LCB) and answer-rate band | **RD** | protocol §11/M7; decision-sheet item C OPEN; register has no such criterion. **Two-layer form recorded for mentor review (proposal edit 2):** point estimate **≥ 0.70 AND** lower 95% confidence bound **> 0.5** — the LCB layer is consistent with register row #8 ("AUROC CI > 0.5"), the 0.70 layer stays researcher-proposed and unusable until the register is amended; recording it here **does not decide D-13 — status remains RD**. **Requirements for the eventual NLI implementation record (proposal edit 2) are documentation requirements only — NOT authorization to implement or run anything:** positive class `Supported`; score = model entailment probability; higher = greater support; multiple passages → **max entailment probability across passages** (a proposed aggregation inspired by A5's "at least one SUPPORTS" component only — it does **not** encode A5's no-CONTRADICTS requirement; treatment of contradictory passage outputs is an **unresolved methodological decision to be specified separately before implementation** — P1 area, proposal edit 4); record the exact model output, passage-selection inputs, aggregation implementation, and missing/invalid-output handling (P1 area; §11 Q5) |
| D-14 | **Binary vs per-axis κ** conflict | **RD** | `DRAFT-B` B4 vs protocol §6/§8; preserved side by side (P4) |
| D-15 | **60 vs 120 allocation** (extend vs reallocate) | **RD** | `DRAFT-C` C1/C2/C3.6; register row #6; decision-sheet item B OPEN — **neither chosen** |
| D-16 | **R2 filename / R4 content mismatch** (and any rename) | **SA** | recorded in §0; renaming historical artifacts is an owner action — **not done** |
| D-17 | **Intended frozen RQ2 preregistration artifact** (`DRAFT-E` + `CLAIM_VERIFICATION.md` §8) — **internally frozen, not externally registered** | **RD** | identified in §0; no file named "RQ2 registered-protocol appendix" exists — confirmation requested |
| D-18 | **Manuscript baseline designation** — `Harshil_Thakkar_24aiml068.pdf`, SHA-256 `32489b5a5813ac4b1eb3720005856c8214f5ce24e731e073831e43460bf3d976`, 8 pages, pdfTeX build 2026-10-27 06:18 UTC | **RES** | user-designated instruction dated 2026-11-06 (§0); hash + embedded `CreationDate`/`Producer` verified against the located file on 2026-11-06; resolves **which file** only — mentor receipt (**D-31**), `.tex` source (**D-32**) and post-R4 manuscript (**D-33**) remain open; v4 `.tex` RQ1 divergence (sheet A) unchanged |
| D-19 | **Missing D013 source files** `OP_B_THRESHOLD_PROVENANCE_AUDIT.md`, `FINAL_DETECTOR_METRIC_PROVENANCE_AUDIT.md` | **BX** | cited by `DECISIONS_AND_GATES.md` D013; absent from repo and Desktop (2026-11-06 check) |
| D-20 | **Append-only audit entries** for D013 and R4 | **SA** | drafted in §9; `HANDOFF_LOG.md` is append-only — owner authorization required to apply |
| D-21 | **Annotation store** creation and schema | **SA** | bundle Request 3 ("none exists yet"); gated by annotation authorization |
| D-22 | **Sampling draw** (seed/positions/records) | **SA** | `DRAFT-C` C3.1; no draw started; gated by #6 amendment + authorization |
| D-23 | **Route T taxonomy registration** (PT-00–PT-09) | **SA** | no taxonomy exists in any record; owner must register before case authoring |
| D-24 | **Six-week scope** definition artifact | **BX** | referenced in bundle Request 2a / sheet D4; no defining artifact found |
| D-25 | **Mentor comments M1–M7 source document** | **BX** | exist only in task/bundle text; no uploaded mentor-review document in the repo |
| D-26 | **Bootstrap execution / any interval** | **SA** | protocol §10.2 "not run"; `RESEARCH_AUDIT.md` §4 "none computed" |
| D-27 | **Calibration, threshold activation, verifier integration** | **SA** | `CLAIM_VERIFICATION.md` §7; `DRAFT-D` D4; register #10 (g) — explicitly later dependencies, not part of acquisition |
| D-28 | **Annotation / adjudication** | **SA** | Request 3 NOT AUTHORIZED; 0 rows (`RESEARCH_AUDIT.md` §5) |
| D-29 | **Confirmatory analysis** | **BX** (design) + **SA** (authorization) | 3 day-clusters < 8 (`DRAFT-E` E5); no external preregistration (`DECISIONS_AND_GATES.md` §3) |
| D-30 | **RQ1-Lex no-pass/fail rule** | **RES** | **approved-protocol basis:** `DRAFT-D` D1/D2/D3 (lexical = heuristic comparator, no support score, AUROC gate RQ1-NLI-only); `APPROVAL-REGISTER.md` row #7 ("lexical = comparator only"); `CLAIM_VERIFICATION.md` §5/§7; protocol §1/§7 — corroborated (not based on) `support_score.py` always `None` |
| D-31 | **Mentor receipt of the designated baseline** | **MR** | designation recorded 2026-11-06 (§0, D-18); **mentor receipt unconfirmed** — no receipt/acceptance record exists |
| D-32 | **`.tex` source of the designated baseline** | **BX** | source **not located** (searched 2026-10-30 and 2026-11-06); only the PDF is designated |
| D-33 | **Post-R4 manuscript baseline** | **BX** | **not established** — no manuscript reflecting the R4 protocol exists as a designated artifact; producing one is separately gated |
| D-34 | **Exact multi-category Gwet's AC1 formulation** (q = 4 Axis-1, q = 3 Axis-2) and the **calculation method / authoritative reference for κ and AC1** | **RD** | **unresolved — no formula, no citation, and no implementation exists in any repository record** (searched 2026-11-07: protocol §6/§8 names AC1 only; `DRAFT-B` B4 — the cited source — contains only Cohen's κ; `requirements.txt` has no agreement library; no `gwet`/`ac1` code). The standard candidates (AC1: Gwet 2008 two-rater unweighted formula; κ: Cohen 1960) are recorded in P4 from external methodology sources — **proposed, not established from repository evidence, not adopted**; researcher must confirm or replace before any κ/AC1 computation (final correction 1) |
| D-35 | **Missing-score (error/abstention) handling for AUROC** — four-population reporting with **policy exclusion kept separate from missing scores** + missing-score sensitivity analysis | **RD** | structure proposed in P5/§5: (1) full adjudicated population (all four labels, counts); (2) **policy-excluded `Unverifiable`** — own count and denominator, excluded from the AUROC binary population **regardless of score availability**, **never counted as missing-score cases** (score availability, if recorded, reported separately as descriptive information **outside** the AUROC missing-score denominator); (3) **AUROC-eligible** — `Supported`/`Contradicted`/`Insufficient` **with valid scores**, binary comparison `Supported` vs (`Contradicted` + `Insufficient`); (4) **missing-score** — three-class claims lacking a valid score (error / abstention / absent score / other recorded reason), counts + denominators + adjudicated-class breakdown. No arbitrary scores; no silent exclusion of eligible claims; AUROC describes only the scored eligible subset; systematic missingness noted. The sensitivity analysis is **PROPOSED, UNAPPROVED, NOT RUN** — researcher/mentor must approve, amend, or reject it before any such analysis; execution is also gated by annotation/evaluation authorization (D-26, D-28); the approved `Unverifiable` exclusion (D-12) is **unchanged — widening it requires a register amendment** (final correction 2; refined by refinement 1). **Answer-rate denominator (proposal edit 3):** `Answer rate = claims receiving a non-abstained, non-error verifier verdict / all claims submitted to the verifier` — errors and abstentions **reported separately** and **kept in the denominator** (never silently removed); answer rate is **distinct from score availability** (counts verdicts, not scores) and is never conflated with the four populations; no silent removal of any case from the denominator (P5, §5) |

---

## 9. Proposed append-only audit entries (correction 10 — **PROPOSED, NOT APPLIED**)

These are drafts for the append-only `HANDOFF_LOG.md` and for the already-proposed
`RESEARCH_AUDIT.md` §2 line. **Applying them requires owner authorization; nothing below
has been written to any file.** No register change is proposed.

### 9.1 Proposed `HANDOFF_LOG.md` entry — D013

```markdown
## 2026-10-26 — D013 corrected detector metrics (approval record; documentation only)
- Decision: researcher approved `data/processed/analysis/detector_eval_p18_corrected/`
  (script v1.1 pooling correction, generated 2026-10-26T11:33:38Z) for manuscript
  reporting. Scope: arithmetic pooling fix only — Tuesday validation excluded from pooled
  test totals via `should_pool_split("val")`.
- Frozen values unchanged: E2 OP-A `0.5219193851693676`, OP-B `0.4878500998020172`;
  model hash `559fdb30…`; preprocessing hash `92cc4470…`. Commit on record for this
  change: `2625aaf` (`fix(detector): P1-8 pooling correction + corrected report + D013
  approval`); branch `feature/claim-verification`; no push.
- All other gates unchanged: #5 PENDING; #7 smoke BLOCKED (weights absent); #10
  conditional, documentation-only; acquisition, annotation, calibration, threshold
  activation and confirmatory analysis remain unauthorized.
- Caveat recorded: the two audit files cited by the D013 row
  (`OP_B_THRESHOLD_PROVENANCE_AUDIT.md`, `FINAL_DETECTOR_METRIC_PROVENANCE_AUDIT.md`)
  are not present in this tree — logged as a missing-source item, not as satisfied
  evidence.
- Files changed in this entry: none (append-only log line). Commits: none.
  Verified: self-reported.
```

### 9.2 Proposed `HANDOFF_LOG.md` entry — R4 protocol revision

```markdown
## 2026-10-30 — RQ1 protocol R4 (documentation only; no gates changed, nothing executed)
- Mentor fixes M1–M7 applied in place to `RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` and
  `RQ1-APPROVAL-REQUEST-BUNDLE-R2.md` (content R4; filenames unchanged by convention);
  `RQ1-MENTOR-DECISION-SHEET.md` created from R4.
- Content: cluster-bootstrap-over-windows intervals (R3 Wilson approach superseded);
  revised unsafe-acceptance endpoint (all-accepted denominator; unsafe = Axis-1 ≠
  Supported; UA-C/I/U partition; UA-W-only `Undeterminable` exclusion); Route T as
  controlled-challenge benchmark (design-set prevalence; per-perturbation reporting;
  annotator non-authorship + blinding); 60-vs-120 allocation conflict flagged with no
  allocation chosen; `Insufficient`/`Unverifiable` un-folded (M5); 100% overlap requested
  under #5 with Gwet's AC1 alongside κ (M6); AUROC ≥ 0.70 form disambiguated, undecided
  (M7).
- Status: #5 still PENDING; annotation, acquisition, smoke, calibration, thresholds and
  confirmatory work all NOT AUTHORIZED / BLOCKED; all analyses EXPLORATORY; authoritative
  manuscript PDF still absent; the three R4 files remain untracked (not committed).
- Files changed: 3 documentation files (2 in-place revisions, 1 new). Commits: none.
  Verified: self-reported.
```

*[Post-date note, added by the 2026-11-06 review pass: the manuscript baseline was
designated on 2026-11-06 (§0; D-18). The 2026-10-30 draft above is kept as a
historical record of that date's state ("authoritative manuscript PDF still absent")
and is not edited by the later designation.]*

### 9.3 Proposed `RESEARCH_AUDIT.md` §2 lines (append-only)

```markdown
- 2026-10-30: RQ1 protocol revised in place to R4 (mentor fixes M1–M7; documentation
  only). #8 remains governing; allocation conflict (60 vs 120) and AUROC-form decision
  pending; analyses remain EXPLORATORY.
- 2026-11-06: inspection pass + patch proposal recorded in
  `docs/reliability/claim-evidence-annotation/RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md`
  (proposal only — not applied; no gates, statuses, or results changed).
```

---

## 10. Explicit blockers and approval status (unchanged by this proposal)

| Gate / prerequisite | Status | Evidence |
|---|---|---|
| #1 schema · #2 aggregation · #3 qualifications · #4 blinding | **APPROVED** | `APPROVAL-REGISTER.md` rows 1–4 |
| **#5 second reviewer** | **PENDING** — no response recorded; 100% overlap requested, not approved; fallback NOT activated; deadline 13 Nov 2026 = **researcher-supplied instruction dated 2026-11-06** (not missing evidence); non-authorship + post-pilot claim count recorded as conditions | register row 5; `DRAFT-B` B4; protocol §6; bundle Request 1 |
| #6 sampling | **APPROVED FOR PLANNING ONLY** (40+80); no sampling started; allocation conflict OPEN | register row 6; `DRAFT-C` |
| #7 verifier candidate | CANDIDATE SELECTED; **smoke BLOCKED** (weights absent: whisper + MiniLM only) | register row 7; `DRAFT-D` D5; protocol §7 |
| #8 suitability criteria | **APPROVED** — 30+30 per-class floor; AUROC CI > 0.5; **`Unverifiable` excluded**; all four counts | register row 8; `DRAFT-D` D3 |
| #9 analysis plan | **APPROVED** — cluster-robust CIs; **8-cluster day rule** | register row 9; `DRAFT-E` E5 |
| **#10 bounded offline smoke** | **CONDITIONAL, documentation-only** (clauses (a)–(g)); does **not** authorize acquisition; BLOCKED pending weights + checklist §§2–6 | register row 10 |
| **Request 4 — NLI acquisition** | **NOT AUTHORIZED** (separate from #10); lawful source unnamed; license/revision/sha256/`sentencepiece` scope as recorded | bundle Request 4; checklist §§2–6 |
| Annotation / adjudication / pilot | **NOT AUTHORIZED**; 0 claim–evidence rows; annotation store does not exist | bundle Request 3; `RESEARCH_AUDIT.md` §5 |
| Threshold activation (0.70/0.80/0.90) / calibration / support-score definition | **NOT AUTHORIZED** — score always `None`; `require_score()` raises | `CLAIM_VERIFICATION.md` §7; `support_score.py` |
| Verifier integration (semantic NLI behind the interface) | **NOT AUTHORIZED** — candidate only, weights absent | `CLAIM_VERIFICATION.md` §5; register row 7 |
| Bootstrap / any interval computation | **NOT RUN** — and **must not run** until the researcher's explicit decision on undefined-replicate treatment (D-02) is recorded; **no bootstrap was run in the 2026-11-07 final pass** | protocol §10.2; `RESEARCH_AUDIT.md` §4 |
| κ / Gwet's AC1 computation | **NOT COMPUTED** — 0 double-annotated claims (#5 PENDING); exact AC1 formulation and calculation method/references **unresolved** (D-34); neither statistic is a criterion | §7 of this proposal; protocol §6/§8 |
| **Confirmatory inference (D vs C)** | **BLOCKED** — 3 day-clusters < 8 (`DRAFT-E` E5; internally frozen, **not externally registered**); CSVs must not be reclassified; all analyses EXPLORATORY; external preregistration prohibited without separate authorization | `DRAFT-E` E5; `DECISIONS_AND_GATES.md` §3–§4 |
| RQ1-Lex stage | implemented, **descriptive only**, no pass/fail (approved-protocol basis) | protocol §1/§7; `DRAFT-D` D1; register row #7; `CLAIM_VERIFICATION.md` §5/§7 |
| RQ1-NLI stage | **BLOCKED at (i)–(ii)** (lawful availability + acquisition authorization) | protocol §1 |
| Six-week experimental workstream / Route T activation | **not reactivated** — D1 selection recorded, authorizes nothing | bundle Request 2a; protocol §14 |
| Designated manuscript baseline (`Harshil_Thakkar_24aiml068.pdf`) | **DESIGNATED 2026-11-06** (hash + pdfTeX build verified against the located file); **mentor receipt UNCONFIRMED**; `.tex` source **NOT LOCATED**; post-R4 manuscript **NOT ESTABLISHED** | §0; decision register D-18 / D-31 / D-32 / D-33 |
| This patch | **PROPOSAL ONLY** — no file other than this one created; no commit | this file's header |

---

## 11. Unresolved questions for review

1. Confirm the patch target is the on-disk R4 file under its R2 filename (D-16), and
   whether the version label should be reconciled later by an authorized owner action.
2. Confirm `DRAFT-E-preregistration.md` (+ `CLAIM_VERIFICATION.md` §8) as the intended
   **internally frozen RQ2 preregistration artifact, explicitly not externally
   registered** (D-17).
3. Accept, amend, or reject the P1 bootstrap parameters — in particular the
   **5%-of-B undefined-replicate proportion, an unapproved proposal requiring statistical
   justification** (selection bias from conditioning intervals on defined replicates;
   original-sample point-estimate validity kept separate from bootstrap interval
   validity) (D-02) — and record the **explicit decision on how undefined replicates
   will be treated before any bootstrap executes** (the proportion is a **reporting
   flag, not an automatic operating rule** — proposal edit 1: always report `B`,
   `B_defined`, `B_undefined`; defined-replicates-only intervals explicitly labelled
   conditional with conditioning disclosed; no silent discarding; proposed decision,
   not an approved statistical procedure; any sensitivity analysis is a proposal, not a
   completed analysis). No bootstrap may run until this decision exists.
4. Confirm the provenance treatment of the **13 November 2026 #5 deadline as a
   researcher-supplied instruction dated 6 November 2026** (not missing evidence —
   D-06), and confirm #5 stays PENDING regardless of the deadline.
5. Decide 60 vs 120 (D-15) and the **two-layer AUROC form — point estimate ≥ 0.70
   and lower 95% confidence bound > 0.5 — proposed for mentor review, still undecided
   (D-13, RD)** — both still OPEN (§11 / sheet C).
6. Resolve binary-vs-per-axis κ (D-14) and the `DRAFT-D` "window/file level" wording.
7. Authorize (or decline) applying the three proposed append-only audit entries in §9
   (D-20).
8. Locate or record the absence of `OP_B_THRESHOLD_PROVENANCE_AUDIT.md` and
   `FINAL_DETECTOR_METRIC_PROVENANCE_AUDIT.md` (D-19).
9. Confirm the designated manuscript baseline (`Harshil_Thakkar_24aiml068.pdf`,
   D-18), the mentor-receipt question (D-31), the `.tex`-source absence (D-32), and
   how/when a post-R4 manuscript will be established (D-33).
10. Confirm or replace the **exact multi-category Gwet's AC1 formulation** for the
    four-category Axis-1 and three-category Axis-2 labels and the **calculation
    method / authoritative reference for each statistic** (candidates proposed in P4:
    Cohen 1960 for κ; Gwet 2008 for AC1) — **unresolved because no repository record
    specifies any of them** (D-34). No κ/AC1 may be computed before this is recorded.
11. Approve, amend, or reject the **four-population AUROC reporting** — with the
    **policy-excluded `Unverifiable` population kept separate from the missing-score
    population** — and the **proposed missing-score sensitivity analysis — PROPOSED,
    UNAPPROVED, NOT RUN** (D-35). The approved exclusion of `Unverifiable` from the
    AUROC binary population (D-12) stands regardless of the outcome; widening it
    requires a register amendment.

**Acceptance condition:** this proposal and its unresolved questions are returned for
review **before** any gated activity, annotation, acquisition, smoke test, calibration,
threshold work, verifier integration, or confirmatory analysis begins.

---

## 12. Review-pass change log (2026-11-06 and 2026-11-07 — proposal file only)

| # | Review correction | Where applied |
|---|---|---|
| 1 | Five-window minimum described as a **provisional researcher-stated rule with missing provenance**; all "approved"/"unconditionally in force" wording removed | §1 intro, §1.2 row 1, §1.3, §2 row 1, P1 (item 3 + unit resolution), D-03 |
| 2 | P1 comparison corrected: **3 day-clusters compared only with the eight-day-cluster rule**, never with the five-window threshold; eight-cluster confirmatory blocker kept | P1 (f) + unit resolution, §1.3 |
| 3 | 5%-of-B cutoff marked an **unapproved proposal requiring statistical justification**; **selection bias** from conditioning on defined replicates explained; **point-estimate validity separated from interval validity** | P1 rule block + new assessment table after P1, D-02, §11 Q3 |
| 4 | 13 Nov 2026 #5 deadline recorded as a **researcher-supplied instruction dated 2026-11-06, not missing evidence**; **#5 stays PENDING** | P8 §6 note, P8 §16 row, §8 D-06, §10 #5 row, §11 Q4 |
| 5 | **D-18** updated to the designated baseline `Harshil_Thakkar_24aiml068.pdf` (SHA-256 `32489b5a…d976`, 8 pages, pdfTeX 2026-10-27 06:18 UTC; hash/build re-verified 2026-11-06); mentor receipt **unconfirmed** (D-31), `.tex` source **not located** (D-32), post-R4 manuscript **not established** (D-33) | new §0 baseline table, §8 D-18/D-31–D-33, §10 new row, §11 Q9 |
| 6 | `DRAFT-E` described as the **internally frozen RQ2 preregistration artifact, explicitly not externally registered** | §0, §1.2 row 2, §1.3, P1, D-04/D-17, §10, §11 Q2 |
| 7 | **Separate statistical validity conditions for Cohen's κ and Gwet's AC1** | P4 two new bullets, §7 validity-condition table |
| 8 | RQ1-Lex no-pass/fail rule **grounded in the approved protocol** (`DRAFT-D` D1/D2/D3, register #7/#8, `CLAIM_VERIFICATION.md` §5/§7; code only as corroboration) | P5, P6, §5, §2 row 6, D-30, §10 RQ1-Lex row |
| 9 | P1–P8 Markdown formatting corrected and validated: 22 fence lines = 11 balanced pairs; all tables column-consistent; heading hierarchy h1→h2→h3→h4 verified (see validation note below) | §3, whole file |
| 10 | Every approval, blocker, and unresolved decision preserved: register rows #1–#10 unchanged; §8 retains all prior items (D-01–D-30) with only D-06/D-18 reclassified per review corrections 4–5 and new D-31–D-33 added; §10 statuses unchanged except wording additions noted above | §8, §10 |

**Validation note (review correction 9):** code fences (22 lines / 11 balanced pairs,
file ends outside a fence), table column counts (14 tables outside fences), and heading
hierarchy (29 headings, no skipped level) were machine-checked after this pass; no
unbalanced fence, no column-mismatched table, and no heading-level jump remains.

### Final methodological correction pass (2026-11-07 — proposal file only)

| # | Final correction | Where applied |
|---|---|---|
| 1 | **Agreement-statistic validity conditions corrected:** κ undefinedness restated as the **expected-agreement denominator condition** (`1 − Pe = 0`, or n = 0 / fewer than 2 raters), evaluated on the actual rater marginals — **the observed-category count alone is not a sufficient general test**; the AC1 **denominator actually checked, not assumed** (`1 − πe ≥ 1 − 1/q`, i.e. ≥ 3/4 at q = 4 and ≥ 2/3 at q = 3 under the candidate formulation; still undefined for n = 0, q < 2, fewer than 2 raters, or implementation guards) — **AC1 never assumed always defined**; the **exact multi-category AC1 formulation (q = 4 Axis-1 / q = 3 Axis-2), the calculation method, and the authoritative references (Cohen 1960; Gwet 2008) marked UNRESOLVED (D-34)** because no repository record specifies them (candidates recorded from externally verified methodology sources, proposed only, **not adopted**); the statistics stay distinct, **neither becomes an acceptance criterion**; status unchanged — 0 double-annotated claims, #5 PENDING, neither statistic computed. **Refinement 2 (2026-11-07) added the precise single-category clarification:** when **both raters assign every item to the same single category**, marginals give `Pe = 1`, so `1 − Pe = 0` and κ is undefined — **but the number of observed categories alone is not a sufficient general test**; the calculation must check the actual expected-agreement denominator using the two raters' marginals. AC1 status unchanged (D-34 unresolved; candidate formula not adopted) | header numbering note; §2 row 4; P4 (κ validity bullet + new κ method/reference bullet + new AC1 formulation-unresolved bullet + candidate-formulation bullet + revised AC1 validity bullet + both-statistics status note + §8 agreement clause; κ bullet clarified by refinement 2); §7 table (four rows changed/added; two κ cells refined by refinement 2); §10 new κ/AC1 row; §11 Q10; D-34 |
| 2 | **AUROC population and missing-score handling clarified:** four populations distinguished — (1) the full adjudicated population (all four Axis-1 labels, counts always reported), (2) the **policy-excluded** `Unverifiable` population (own count and denominator; excluded from the approved AUROC binary population **regardless of score availability**; **never counted as missing-score cases**; score availability, if recorded, reported separately as descriptive information **outside** the AUROC missing-score denominator), (3) the **AUROC-eligible** population (`Supported`/`Contradicted`/`Insufficient` **with valid RQ1-NLI scores**; binary comparison `Supported` vs `Contradicted` + `Insufficient`), (4) the **missing-score** population (three-class claims lacking a valid score — error / abstention / absent score / other recorded reason; counts, denominators, adjudicated-class breakdown); **no arbitrary scores assigned; no silent exclusion of eligible claims**; **systematic-missingness caveat** (AUROC describes only the scored eligible subset); missing-score sensitivity analysis labelled **PROPOSED, UNAPPROVED — not run, not a result** (D-35); approved `Unverifiable` exclusion preserved (D-12) — **widening requires a register amendment**. **Refinement 1 (2026-11-07) separated policy exclusions from missing-score cases** so `Unverifiable` claims are never conflated with errors, abstentions, or missing scores | header; §2 row 5; P5 (four-population table + policy-exclusion/systematic-missingness paragraph); §5 AUROC blockquote; D-35; §11 Q11 (refinement 1) |
| 3 | **Bootstrap handling kept unresolved:** original-sample point estimate retained whenever its denominator is non-zero, **independently of bootstrap interval estimability**; `B`, `B_defined`, and `B_undefined` reported; undefined replicates never silently discarded; the **5% cutoff explicitly NOT an automatic operating rule** — an unapproved candidate requiring statistical justification or replacement; an **explicit researcher decision on the treatment of undefined replicates required before any bootstrap execution** (until recorded, no bootstrap may run); any cutoff sensitivity analysis labelled a **proposal, not a completed analysis**; **no bootstrap run in this pass** | P1 (undefined-replicate table split into κ/AC1 rows, rule block, assessment table "Why justification" + new "Not an operating rule" + "Decision required" rows); D-02; §10 bootstrap row; §11 Q3 |

**Validation note (final pass + refinement, 2026-11-07):** machine-checked after the
three corrections and the two refinements — 1,097 lines; 22 fence lines = 11 balanced
pairs with the file ending outside a fence; 30 headings with no skipped level
(h1 → h2 → h3 → h4); 15 tables outside fences with 0 column mismatches;
decision-register rows D-01–D-35 all present (35); all forbidden-phrase checks at 0
and all required-phrase checks present (the "below the five-cluster" guard exists
with emphasis markup — `**never** be described as "below the five-cluster rule"` —
so a literal search reports 0). Contradiction search: **no stale four-tier AUROC
population definitions and no stale κ single-category wording remain** (superseded
tier names and the old category-count phrasing return 0 matches). Only this proposal
file modified (git: no modified tracked file, no commit).

### Final proposal edit pass (2026-11-07 — proposal file only)

| # | Proposal edit | Where applied |
|---|---|---|
| 1 | **Bootstrap interval reporting approach (D-02):** `B`, `B_defined`, and `B_undefined` **always reported**; the **5% undefined-replicate proportion is a reporting flag — not an automatic interval-suppression rule** (the earlier "not estimable" fallback is explicitly superseded; no interval is withheld automatically at any percentage); any interval computed on defined replicates only is **labelled explicitly as conditional with the conditioning disclosed**; undefined replicates **never silently discarded**; the whole approach is a **proposed reporting decision, not an approved statistical procedure** — the distinction is preserved (D-02 stays **RD**) | P1 rule block; P1 assessment table (new "Proposed reporting approach" row + assessment heading/point-estimate row consistency touches); D-02; §11 Q3 |
| 2 | **AUROC score orientation and aggregation (D-13) — requirements for the eventual NLI implementation record, NOT authorization to implement or run:** positive class `Supported`; score = model entailment probability; **higher = greater support**; multiple passages → **max entailment probability across passages**, stated as a **proposed aggregation inspired by A5's "at least one SUPPORTS" component only — not equivalent to A5, not encoding A5's no-CONTRADICTS requirement; the treatment of contradictory passage outputs is an unresolved methodological decision to be specified separately before implementation** (proposal edit 4; the max rule itself proposed here, not A5 text); record the **exact model output, passage-selection inputs, aggregation implementation, and missing/invalid-output handling**. **Two-layer AUROC criterion retained for mentor review (PROPOSED, NOT APPROVED):** point estimate **≥ 0.70 AND** lower 95% confidence bound **> 0.5** (LCB layer consistent with register row #8; 0.70 layer unusable until the register is amended) — recording it **does not decide D-13 (stays RD)** | new `####` subsection in the P1 area; P5 applicable-decision-rules wording; §5 blockquote two-layer wording; D-13; §11 Q5 |
| 3 | **Answer-rate denominator (P5/D-35):** `Answer rate = claims receiving a non-abstained, non-error verifier verdict / all claims submitted to the verifier`; errors and abstentions **reported separately and kept in the denominator** (never silently removed); answer rate **distinct from score availability** (counts verdicts, not scores) and never conflated with the four populations; RQ1-Lex overall-acceptance-rate rule unchanged | P5 answer-rate definition block; §5 blockquote answer-rate definition; §5 "Answer rate (RQ1-NLI)" planned-table row; D-35; header (Revised/numbering/artifact paragraph) |

**Validation note (final proposal edit, 2026-11-07):** machine-checked after the
three clarifications — 1,205 lines; 22 fence lines = 11 balanced pairs with the file
ending outside a fence; 32 headings with no skipped level (h1 → h2 → h3 → h4); 17
tables outside fences with 0 column mismatches; decision-register rows D-01–D-35 all
present (35); all forbidden-phrase checks at 0 and all required-phrase checks
present. **Contradiction search:** no "form undecided" wording remains for the
two-layer criterion (the phrase survives only in this meta-statement); no stale "not
estimable" fallback is asserted outside the explicitly superseded quotation; the new
one-page decision sheet contains no approval-sounding language — every pick is
labelled **PROPOSED — NOT APPROVED**. Only this proposal file modified plus the new
decision sheet created (git: no modified tracked file, no commit).
