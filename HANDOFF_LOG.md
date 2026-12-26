# HANDOFF_LOG.md — Substantive session record (append-only; never rewrite history)

Conventions: HEADs/dates as recorded in-session; test results are recorded executions (not re-verified later);
verification column = self-reported unless "independently verified" is stated (none below are).

## 2026-10-13 — P0 preservation checkpoint
- Workstream: preservation. Start: `feature/claim-verification @ d0162ee`, dirty (5 mod +143, 32 untracked).
- Actions: state capture; `robocopy /MIR /XF *.env` to `C:\Users\Admin\Desktop\threatweave-p0-20261013-235717\`
  (exit 1 = copied); inventory reconcile (41,260 files; delta = exactly the 2 excluded `.env` files).
- Checks: 46-file SHA-256 manifest (`P0-SHA256-MANIFEST.csv`), 0 mismatches; post-op `git status` identical.
- Files changed: none in repo (manifest + log written outside repo). Commits: none.
- Remaining: commit-or-backup decision for dirty tree. Next: P1 boundary audit. Verified: self-reported.

## 2026-10-13 — P1 project-boundary audit (read-only)
- Actions: implementation-vs-research inventory; completion matrix; shared-records list; separation-options
  comparison (single-repo + workflow separation recommended; no blind full-copy).
- Files changed: none. Commits: none. Next: P2 commit plan. Verified: self-reported.

## 2026-10-13 — P2 commit plan + P3 readiness review (read-only)
- Actions: A–F classification of 5 modified + 32 untracked paths; secret scans clean; 3-commit sequence
  (surface → tests → docs); video/test-results exclusion rationale; owner-decision list (OP-B record, route count,
  `.env.example` flag, `.gitignore`, video home, branch/push policy).
- Corrections: commit counts stated as 32 file paths (30 collapsed); vectorstore tests belong in Commit 2.
- Files changed: none. Commits: none. Next: P4 verification. Verified: self-reported.

## 2026-10-13/14 — P4 pre-commit verification (read-only + fresh tests)
- Actions: scope/state/isolation/contract-count verification; fresh offline run
  `pytest tests/integration/test_verify_api.py tests/unit/test_verification_policy.py` → 15 passed, exit 0;
  import/config check (flag False, 9 routes, lexical-v1) exit 0. Route-count FAIL item identified (8 vs 9).
- Files changed: none. Commits: none. Next: P5 one-line fix. Verified: self-reported.

## 2026-10-14 — P5 authorized correction (one-line edit + fresh tests)
- Authorization: `API_CONTRACT.md:3` `8 routes` → `9 routes` only. Start HEAD `d0162ee`.
- Actions: edit applied; `git diff` proved single-token delta with prior +6 intact; fresh 15-test run → 15 passed,
  exit 0 (incl. default-503); import/config check exit 0; side effects = gitignored caches only.
- Files changed: `API_CONTRACT.md` (1 token). Commits: none. Next: Commit 1 execution. Verified: self-reported.

## 2026-10-14 — Commit 1 execution (authorized)
- Pre-checks: branch/HEAD/empty-stage/scope all pass. Staged exactly 15 explicit paths; `--check` clean.
- Commit: `0deb4022a3d0e7…` — `feat(verify): add isolated claim-verification surface` (+2231/−1). No push.
- Remaining: Commit-2 scope (11 test files) + docs + excluded assets. Next: Commit-2 review. Verified: self-reported.

## 2026-10-14 — Commit-2 review (read-only + fresh tests, no staging)
- Actions: scope/state review; import + secret/net scans clean; helpers = 0 tests; frozen-fact cross-check
  (E2 values asserted; E1 pinned in artifacts/docs by design); fresh 11-file batch → **92 passed**, exit 0
  (per-file: 32/6/8/4/7/11/3/5/7/9/0); full-suite extra evidence deferred (not substituted).
- Files changed: none. Commits: none. Next: Commit-2 execution. Verified: self-reported.

## 2026-10-14 — Commit-2 whitespace finding + authorized fix + execution
- Finding: staged `--check` flagged one trailing space (`test_claim_evidence.py:44`); stopped per protocol.
- Authorization: remove that character only. Verified one-char unstaged delta; re-staged; `--check` clean;
  focused file → 4 passed, exit 0.
- Commit: `69c1b36525f9f7b…` — `test(verify): add verification and frozen-detector regression tests` (+948/−0).
  No push. Remaining: 9 docs + excluded assets. Next: Commit-3 review. Verified: self-reported.

## 2026-10-14 — Commit-3 review (read-only, no staging)
- Finding: task text listed `DRAFT-A.md…DRAFT-E.md` (absent); actual files use full suffixed names — mapping
  recorded; no doc references the short names. All 9 docs hash-matched to P0 manifest; gates (#5 PENDING, #10
  conditional) and validity wording verified; preflight-table staleness + day-cluster phrasing noted (non-blocking).
- Files changed: none. Commits: none. Next: Commit-3 execution. Verified: self-reported.

## 2026-10-14 — Commit-3 execution (authorized)
- Pre-checks: branch/HEAD/empty-stage/no-modified/9-files/gates all pass. Staged exactly 9 explicit paths;
  `--check` exit 0. Commit: `2dc68d1de068f98…` — `docs(reliability): add claim-verification protocols` (+669/−0).
  No push. Remaining: video + test-results (excluded by design). Next: post-commit integrity audit.
  Verified: self-reported.

## 2026-10-14 — Post-commit integrity audit (read-only)
- Actions: ancestry (linear `d0162ee→0deb402→69c1b36→2dc68d1`), scopes (15/11/9 exact), clean tree, manifest
  recheck (33/35 match; 2 diffs = the two authorized post-backup edits, proven), gates at HEAD (flag False,
  #5 PENDING, #10 conditional), forbidden-touch scan (ml_service/.env/.gitignore/models: zero hits).
- Verdict: PASS WITH LIMITATIONS (no test runs per protocol; remote freshness unverified; recheck scoped to
  manifest). Files changed: none. Commits: none. Next: memory-system setup. Verified: self-reported.

## 2026-10-14 — Shared memory-system setup (this task, authorized writes only)
- Actions: Phase-A discovery (state matched; 5 audit files absent; backup intact); created exactly these 5
  root files: `PROJECT_STATE.md`, `IMPLEMENTATION_AUDIT.md`, `RESEARCH_AUDIT.md`, `DECISIONS_AND_GATES.md`,
  `HANDOFF_LOG.md`. Seeded strictly from verified session evidence; missing items marked UNKNOWN/UNVERIFIED.
- Files changed: 5 new root files (untracked). Commits: none (staging a memory commit is an owner decision).
- Remaining: owner review of new files; `.gitignore`/video/OP-B follow-ups; annotation preconditions.
- Next: owner decides whether to commit the memory files and which workstream resumes. Verified: self-reported.

## 2026-11-07 — Mentor-approval decision recording (documentation-only pass)
- Authorization: mentor approval received 2026-11-07 for the one-page sheet
  `docs/reliability/claim-evidence-annotation/RQ1-MENTOR-DECISION-SHEET-PROPOSED-PICKS.md`; task = record
  decisions in the audit files. **Mentor name, response wording, and approval timestamp not supplied — not
  invented.** Start HEAD `2625aaf` (branch `feature/claim-verification`).
- Actions: re-read `PROJECT_STATE.md`, `RESEARCH_AUDIT.md`, `DECISIONS_AND_GATES.md`, `IMPLEMENTATION_AUDIT.md`,
  `APPROVAL-REGISTER.md`, both decision sheets (no reliance on prior summaries); recorded **mentor-approved
  decisions** (D-13 two-layer AUROC ≥0.70 AND LCB>0.5; D-15 60-window reallocation ~20 calib incl. 10 pilot +
  40 test; D-05/#5 arrangement 100% overlap + non-author condition; D-18 dated baseline + SHA-256, re-hashed
  read-only → identical; D-34 references; D-14 per-axis κ; D-02 reporting approach; D-35 four-population
  reporting) in `DECISIONS_AND_GATES.md` §6; **researcher methodological selections** (R-A score =
  `max(ent) − max(contra)` across passages, distinct from A5; R-B bootstrap B=10,000 / fixed seed / 95%
  percentile / `B`,`B_defined`,`B_undefined` / conditional labelling; R-C nominal Gwet AC1 primary + Cohen κ
  alongside with references and estimator recorded, **CI method unspecified — flagged**; R-D four-population
  reporting with approved binary AUROC population retained) in §7; pending/owner actions + unchanged gates in
  §8; dated notes added to `PROJECT_STATE.md` (incl. HEAD re-verified) and `RESEARCH_AUDIT.md` §2/§4/§5/§6;
  implementation-dependency note added to `IMPLEMENTATION_AUDIT.md` §6.
- Flags (not resolved): register rows #5/#6 and criteria entries **unchanged** (owner action); sheet's own D-05
  text still says "#5 remains PENDING" while the arrangement is recorded as approved; the 1,208-line proposal
  (plain max-entailment wording) **not edited** per restriction — superseded wording flagged instead; sheet file
  itself left at its pre-decision "PROPOSED — NOT APPROVED" text (historical artifact).
- Files changed: 5 audit files (all untracked, no tracked file touched). Commits/staging: none.
- Not run: experiments, model acquisition, annotation, window sampling, bootstrap, calibration, threshold
  activation, verifier integration, confirmatory analysis. Verified: self-reported.

## 2026-11-07 (Phase 2) — Register reconciliation + implementation handoff (documentation-only)
- Authorization: Phase 2 instruction dated 7 Nov 2026 — reconcile the approval register with the 7 Nov
  mentor approval; record the aggregation specification and remaining dependencies; write an implementation
  handoff. Mentor name/wording/timestamp still not supplied — not invented. Start HEAD `2625aaf`.
- Actions: re-read the five audit files, `APPROVAL-REGISTER.md`, both decision sheets, and exact proposal
  wording (κ ≥ 0.60 found in proposal §11 as researcher-proposed/unapproved); **appended** a dated section to
  `APPROVAL-REGISTER.md` (rows #1–#10 preserved verbatim) recording D-13 criteria (AUROC ≥ 0.70, LCB > 0.50,
  κ ≥ 0.60, RQ1-NLI only, criteria ≠ results), D-15 planning allocation (60 max / ~20 calib incl. 10 pilot /
  40 test, planning only), D-05 100%-overlap arrangement (non-author reviewer; **identity/availability
  unresolved**; annotation NOT authorized), D-18 baseline + SHA-256 (designation ≠ receipt ≠ current
  manuscript), and D-02/D-14/D-34/D-35 — plus an explicit four-way distinction table (decision approved /
  register updated / availability confirmed / activity authorized). Added `DECISIONS_AND_GATES.md` §9
  (register reconciliation, aggregation spec `max(ent) − max(contra)` with its five open implementation
  details and "no threshold approved", remaining dependencies, contradiction flags) and dated pointers in §6/
  §7/§8; extended `IMPLEMENTATION_AUDIT.md` §6; created
  `docs/handoffs/THREATWEAVE_RQ1_IMPLEMENTATION_HANDOFF_2026-11-07.md` (9 sections; lexical verifier stated
  as the current baseline and not a validated semantic entailment model); dated one-line updates in
  `PROJECT_STATE.md` and `RESEARCH_AUDIT.md`.
- Flags: **κ ≥ 0.60 now an acceptance criterion contradicts the proposal's and this repo's earlier "κ never an
  acceptance criterion" wording** — recorded with provenance in the register + §9.4, proposal not edited;
  sheet D-13 listed only the two AUROC layers (κ layer sourced from the Phase 2 instruction + proposal §11);
  AC1 CI method still unspecified; 8-cluster rule unmet; 60-window allocation does not prove class counts;
  reviewer not identified; D-31/D-32/D-33 open.
- Correction to the immediately previous entry: the five audit files are **tracked** (`git status` shows
  ` M` — modified tracked file), not untracked as that entry states; its edit list is otherwise accurate.
- Files changed: `APPROVAL-REGISTER.md`, `DECISIONS_AND_GATES.md`, `IMPLEMENTATION_AUDIT.md`,
  `PROJECT_STATE.md`, `RESEARCH_AUDIT.md`, `HANDOFF_LOG.md` (this entry), new handoff document (untracked).
  Code/protocol/DRAFT/manuscript/proposal untouched. Commits/staging: none.
- Not run: any experiment, acquisition, annotation, sampling, bootstrap, reliability calculation,
  calibration, threshold activation, verifier integration, confirmatory analysis. Verified: self-reported.

## 2026-11-07 (provenance correction) — Researcher-adopted after AI-assisted review; mentor confirmation pending
- Authorization: bounded documentation instruction dated 7 Nov 2026 — correct provenance of the four
  enumerated items; record window-level cluster bootstrap; AC1-primary wording → κ-primary; diff report.
  Documentation only. Start HEAD `2625aaf`.
- **Correction to earlier entries in this log (append-only, so stated here rather than rewritten):** the
  2026-11-07 event recorded in the two entries above as "mentor approval" was an **AI-assisted review** of
  the one-page sheet and the R4 proposal — **it must never be described as mentor review, and the real
  mentor has approved nothing recorded here.** Specifically:
  - **AUROC ≥ 0.70; lower 95% confidence bound > 0.50; Cohen's κ ≥ 0.60; and the claim aggregation formula
    `max(entailment_probability) − max(contradiction_probability)`** now carry the status:
    **Researcher-adopted after AI-assisted review; mentor confirmation pending.**
  - The line-95 "R-C nominal Gwet AC1 primary + Cohen κ" description is superseded: the working
    specification is **Cohen's κ primary, Gwet's AC1 prevalence-robust companion**.
- **Corrected in this pass:** `DECISIONS_AND_GATES.md` (§6 title/provenance/table header/D-13 row; §6
  conflicts paragraph; §7 title + R-A/R-B/R-C; §8 title + gates bullet; §9.1 attribution note; §9.2 status;
  §9.4 flag 1 rewritten + new flag 4); `APPROVAL-REGISTER.md` dated section (title, provenance paragraph,
  attribution flag, distinctions "Decision approved" row, D-13 header + κ scoping, D-14/D-34 bullets,
  window-level bootstrap in D-02, D-15/D-05/D-18/D-02-group headers marked "attribution unverified");
  `RESEARCH_AUDIT.md` (§2 dated note, §4 bootstrap/reliability note, §5 dated note, §6 baseline note);
  `PROJECT_STATE.md` (blockers bullet, next-steps line, footer); `IMPLEMENTATION_AUDIT.md` §6 (NLI status,
  window-level bootstrap, κ-primary flip); handoff document (header/status, §3, §4, §5, §6, §7 provenance
  bullet, §8 dep 4, §9 gates). Rows #1–#10 and all approval statuses/gates unchanged; proposal, protocol,
  sheets, DRAFTs, code untouched.
- **Recorded:** the protocol specifies **window-level cluster bootstrap** (whole window = resampling unit;
  never claims/pairs) — decision not reopened; κ ≥ 0.60 stays scoped to the **proposed** RQ1-NLI acceptance
  criterion with values unchanged.
- **Discrepancy reported, not resolved:** seven non-enumerated entries (D-15, D-05, D-18, D-02, D-14, D-34,
  D-35) recorded under the same 2026-11-07 event still carry "(approved 2026-11-07)" attributions — flagged
  as **unverified** (`DECISIONS_AND_GATES.md` §9.4 flag 4), neither reclassified nor endorsed.
- Files changed: the six audit files above + this log + the handoff document. Nothing staged or committed;
  no code, tests, models, datasets, or experiment outputs touched. Not run: any experiment, acquisition,
  annotation, sampling, bootstrap/reliability calculation, calibration, threshold activation, verifier
  integration, confirmatory analysis. Verified: self-reported.

## 2026-11-10 — TW-PV-01 v1.0 adopted (researcher-approved design; mentor review pending; documentation only)

- **Decision:** the researcher approved **`TW-PV-01` Version 1.0 — Predictor-Validity Protocol** on
  **10 November 2026**, as a **research-design and methodology adoption only**. Mentor review: **PENDING**.
  External registration: **NOT COMPLETED**. Activity authorization: **NONE**.
- **Protocol file (new):** `docs/reliability/claim-evidence-annotation/TW-PV-01_Predictor_Validity_Protocol_v1.0.md`
  (path adapted to the repository's existing protocol home — no `research/` directory exists here; the
  preferred `research/protocols/` path was not created so the protocol set stays in one place).
- **Audit files updated (appended only; no historical decision, row, or status deleted or rewritten):**
  - `DECISIONS_AND_GATES.md` — new **§10, D-PV-01** (decision, scope, next dependency, explicit NOT-granted
    list; §1–§9 untouched).
  - `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md` — new appended section
    **"Researcher decision — 10 November 2026"**, entry **PV-01** (protocol, APPROVED, date, mentor PENDING,
    registration NOT COMPLETED, and all eight activity authorizations **NOT GRANTED**). **Rows #1–#10
    preserved verbatim; Requests 3 and 4 not altered; no pending approval converted into an approval.**
  - `PROJECT_STATE.md` — new **"Research design state — TW-PV-01"** section with the five-state distinction
    (design adopted / mentor review / external registration / activity authorized / activity executed).
  - `RESEARCH_AUDIT.md` — new **§7** (why predictor validity precedes Policy D; PV-RQ1/PV-RQ2; H1/H2;
    predictor/outcome definitions; comparators M-A…M-D; feasibility limits; the 3-cluster limitation;
    missing generator uncertainty; annotation/sampling restrictions; evidence required before conclusions;
    **explicit statement that no predictor-validity results exist**).
  - `IMPLEMENTATION_AUDIT.md` — new **§7** research-dependency note (Policy D must not proceed until
    predictor validity is evaluated and separate approvals obtained; no implementation implied).
  - `HANDOFF_LOG.md` — this entry.
- **Content recorded:** predictor `A_w = -score_samples(x_w)` (frozen E2, **uncalibrated anomaly score, not a
  probability**); outcome mapping `SUPPORTED`=0 / `CONTRADICTED`=1 / `INSUFFICIENT`=1 / **`UNVERIFIABLE`
  excluded and separately reported**, full four-label distribution; comparators M-A…M-D with
  **generator-uncertainty availability unverified** (so no incremental-validity claim beyond entropy-based
  approaches such as VICTOR if that layer is absent); unit of analysis = atomic claim linked to window,
  score, explanation/claim-extraction version, exact passages, retrieval metadata/corpus version, and
  adjudication record, with untraceable records excluded with reasons and same-window claims grouped;
  planned (not executed) blinded sampling, grouped out-of-sample evaluation, cluster-aware uncertainty,
  AUROC/AUPRC/Brier/log-loss/calibration and the M-C→M-D change, **no test-set tuning, no post-hoc pass/fail
  threshold**.
- **Preserved, unchanged:** the **8-independent-cluster rule** (available 3 day-clusters do not satisfy it;
  days must not be artificially split and called independent clusters); register rows #1–#10; Requests 3 and
  4 (**NOT AUTHORIZED**); `DRAFT-A`…`DRAFT-E`; the RQ1/RQ2 protocol definitions; the `DRAFT-E`
  **D vs budget-matched entropy-driven C** vs manuscript "evidence-driven" mismatch (still open, not
  reconciled); all earlier flagged discrepancies including the unverified mentor attributions.
- **Mentor status:** **pending — no mentor response exists.** Nothing in this pass invents, implies, or
  assumes a mentor review of TW-PV-01 or of anything else; no mentor name, wording, or timestamp is recorded
  because none was supplied.
- **Not run / not done:** no experiment, detector or verifier run, annotation, adjudication, sampling, data
  collection, model acquisition, smoke test, bootstrap or reliability statistic, calibration, threshold or
  risk-band activation, Policy C/D implementation, verifier integration, confirmatory analysis, placebo run,
  external registration, or manuscript change. No `.tex`, code, dataset, model artifact, or experiment output
  was modified. Nothing staged or committed; no branch, reset, checkout, stash, or push. Verified:
  self-reported.

## 2026-11-11 — RQ1-SEA-01 v1.0 adopted (predictor validity integrated into RQ1 as secondary exploratory analysis; documentation only)

- **Decision:** the researcher approved **`RQ1-SEA-01` Version 1.0** on **11 November 2026** — integrate
  predictor validity into the existing RQ1 verifier-validation study as a **secondary exploratory
  analysis**, by formal append-only amendment. Scope: **research design and documentation only.**
  Activity authorization: **NONE.**
- **Mentor feedback: RECEIVED and incorporated** — methodological feedback (interpretation correction;
  Route L requirement; `A_w = Q_0.95` window aggregation; pre-sampling frame inspection and stratification
  by anomaly-score distribution + attack class; single parsimonious pre-specified logistic model replacing
  the M-A…M-D ladder; proposed `-0.03 <= delta_AUROC <= +0.03` margin; generator-uncertainty sensitivity
  rules; secondary/critical-path status) relayed in the researcher's instruction dated 11 November 2026.
  **No mentor-authored artifact exists in the repository, and this is NOT a formal mentor approval** —
  **formal mentor confirmation of `RQ1-SEA-01`: PENDING**; no mentor name, wording, or timestamp is
  recorded beyond the relay.
- **Amendment (new file):** `docs/reliability/claim-evidence-annotation/RQ1-SEA-01_Predictor-Validity-Secondary-Exploratory-Amendment.md`
  — **appended into** the authoritative RQ1 protocol
  `docs/reliability/claim-evidence-annotation/RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` (Revision R4, in-
  place revision convention) **as §16**; §1–§15 untouched. **Not externally registered; no frozen/
  registered RQ1 version exists** (verified 2026-11-11), so the append was permitted; if a registered
  version later appears, the amendment must be re-anchored through an explicit amendment process.
- **`TW-PV-01` v1.0 preserved historically:** the file
  `TW-PV-01_Predictor_Validity_Protocol_v1.0.md` and its 10 Nov 2026 approval (D-PV-01 / PV-01) are
  **unchanged byte-for-byte**; differences (PV-RQ2 narrowing, 95th-percentile aggregation, ladder
  replacement, interpretation correction) are documented in the amendment rather than rewritten.
- **Governance files changed (appended only; no historical decision, row, or status deleted or
  rewritten):**
  - `DECISIONS_AND_GATES.md` — new **§11, D-RQ1-SEA-01** (decision, mentor-feedback provenance,
    reconciliation requirement, full scope, explicit NOT-granted list; §1–§10 untouched).
  - `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md` — new section **"Researcher
    decision — 11 November 2026"**, entry **PV-02** (design/documentation only; mentor feedback RECEIVED;
    formal mentor confirmation PENDING; nine activity authorizations NOT GRANTED). **Rows #1–#10 preserved
    verbatim; Requests 3 and 4 unaltered; no pending approval converted.**
  - `PROJECT_STATE.md` — new **"Research design state — RQ1-SEA-01"** section (five-state distinction:
    design adopted / mentor feedback / formal mentor confirmation / registration / activity authorized /
    activity executed), plus the historical-vs-current note for TW-PV-01 v1.0.
  - `RESEARCH_AUDIT.md` — new **§8** (rationale and v1.0 relationship; revised design; changed sampling
    strategy; Route L dependency; interpretation correction; limitations/blockers; critical-path status;
    evidence required; **explicit "No predictor-validity results exist."**).
  - `IMPLEMENTATION_AUDIT.md` — new **§8** dependency note (Route L, `Q_0.95` aggregation, and claim→window
    metadata capture do not exist and are separately gated; no implementation implied).
  - `HANDOFF_LOG.md` — this entry.
- **Preserved, unchanged:** the **8-independent-cluster rule** (three day-clusters do not satisfy it; no
  artificial day splitting); register rows #1–#10; Requests 1–4 (3 and 4 NOT AUTHORIZED); `DRAFT-A`…`DRAFT-E`
  (§E2 blocks, §E5 cluster rule); RQ1/RQ2 protocol definitions and Revision R4's UNAPPROVED status; the
  RQ1 protocol §1–§15; `TW-PV-01` v1.0; all previously flagged discrepancies including the unverified
  mentor attributions and the `DRAFT-E` **D vs budget-matched entropy-driven C** vs manuscript
  "evidence-driven" mismatch (still open, not reconciled).
- **Critical path:** the secondary analysis **must not become a dependency of the six-week primary
  RQ1/RQ2 critical path**. The **Friday, 20 November 2026 fallback** is recorded in the amendment as a
  researcher-supplied instruction dated 11 November 2026 — **verified 2026-11-11 that no existing schedule
  record in the repository contains a 20 November fallback** (only the 13 Nov 2026 #5 deadline,
  researcher-supplied 6 Nov 2026, and the D-24 six-week scope with no defining artifact were found).
- **Unresolved feasibility/approval dependencies:** Route L blocked (separate unauthorized request; no
  real-LLM artifacts); window/flow/aggregation documentation absent; metadata instrumentation not
  implemented and not authorized; 3 day-clusters < 8; generator-uncertainty availability unverified;
  0 of 42 labels (DI-001); #5 PENDING; sampling/annotation/acquisition/smoke/calibration/bootstrap/
  confirmatory all NOT GRANTED; **formal mentor confirmation of `RQ1-SEA-01` PENDING**; **formal document
  reconciliation required** (patch-proposal/review record per the
  `RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md` convention); external registration NOT COMPLETED.
- **Not run / not done:** no experiment, detector or verifier run, Route L execution, explanation
  generation, annotation, adjudication, sampling, data collection, metadata instrumentation, model
  acquisition, smoke test, bootstrap or reliability statistic, calibration, threshold or risk-band
  activation, Policy C/D implementation, verifier integration, confirmatory analysis, placebo run, external
  registration, or manuscript change. No `.tex`, code, dataset, model artifact, or experiment output was
  modified. Nothing staged or committed; no branch, reset, checkout, stash, or push. The stale duplicate
  `ThreatWeave Project` repository was not edited or synchronized. Verified: self-reported.
