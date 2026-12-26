# MENTOR REVIEW PACKAGE — ThreatWeave (README FIRST)

**Package date:** 17 October 2026 · **Repository:** `C:\Users\Admin\Desktop\demo`
· **Branch:** `feature/claim-verification` @ `e3f42256bb875e87be77b8064d6dc21a5a93b19e`
(tracked tree clean; nothing staged, committed, or pushed)

## Read this first (60 seconds)

ThreatWeave is a research prototype chaining a **frozen** Isolation-Forest
intrusion detector (CICIDS2017) → MITRE ATT&CK retrieval → LLM incident
explanations → lexical claim verification with abstention. This package is a
**documentation-only** mentor pack over existing artifacts. Three facts govern
everything inside:

1. **The central hypothesis is BLOCKED and untested.** The research question —
   *does a calibrated detector-risk signal improve cybersecurity explanation
   reliability beyond retrieval-quality and answer-uncertainty policies?* —
   is an open question. 0 of 42 claim–evidence labels are adjudicated; no
   calibrated signal exists; approval #5 is PENDING and gates all annotation.
2. **The manuscript is NOT COMPILED.** `ThreatWeave_Mentor_Draft_v4.tex`
   (SHA-256 `34A4A51B…E234`) is structurally complete and fully
   source-traced, but no LaTeX engine exists locally and no Overleaf session
   was used. Compile instructions are in `02_Main_Paper/`.
3. **Every number is traced to a primary artifact**, with evidence labels
   (`VERIFIED` / `DESCRIPTIVE ONLY` / `PRELIMINARY` / `UNSUPPORTED` /
   `BLOCKED`) throughout. Nothing was executed, annotated, calibrated, or
   statistically tested to produce this package.

## The 90-second tour

| If you have… | Read |
|---|---|
| 2 minutes | `01_Research_Overview/Research_Overview.md` → its Executive Summary section |
| 5 minutes (spoken) | `01_Research_Overview/Mentor_Meeting_Script.md` |
| 10 minutes (slides) | `03_Presentation/ThreatWeave_Mentor_Presentation.pptx` (+ speaker notes beside it) |
| To review the science | `02_Main_Paper/ThreatWeave_Mentor_Draft_v4.tex` + `manuscript_status.md` |
| To check the numbers | `04_Evidence_and_Results/Claim_Evidence_Summary.md`, `Numerical_Results_Summary.md`, `Results_Limitations.md` |
| To judge the gap | `05_Literature_Review/` (three files) |
| To judge the plan | `06_Methodology_and_Validation/` (three files) |
| To give decisions | `07_Mentor_Checklist/` — checklist, five questions, blank ruling form |
| To audit this package | `08_Audit_and_Provenance/` (manifest + integrity report) |

## The five decisions we need (details in `07_Mentor_Checklist/`)

1. Is the research question sufficiently narrow?
2. Is the contribution defensible after the related-work review (gap status:
   PRELIMINARY)?
3. What methodology or baselines are missing?
4. Which approvals must be resolved next (#5 first — it gates all annotation)?
5. What should the next milestone prioritize?

## Honest limitations the mentor must see

- **Pooling defect:** a report labelled "pooled test days" silently includes
  validation rows (2,017,986 rows); the manuscript uses test-only figures and
  discloses it; the defective artifact is still uncorrected.
- **E1 vs E2 are not a matched comparison** (port removed before dedup →
  different row sets: 1,384,922 vs 1,596,226 pooled rows) — differences must
  not be attributed solely to the port feature.
- **Port shortcut:** PortScan PR-AUC 0.0324 → 0.5075 when the destination-port
  feature is present — a spurious-feature caution for any future risk signal.
- **Synthetic-only evidence** for the retrieval benchmark and guard Track A;
  real-LLM Track B never executed; verifier is lexical, "not semantic proof".
- **No confirmatory statistics** are executable (8-cluster rule unmet, 3
  day-clusters); no CIs or p-values exist for detector metrics.
- **Novelty: UNVERIFIED, none is claimed** — 15-paper convenience screening
  is not a systematic review.

## What was and was not done here

**Done:** read-only inspection of the repository and audit artifacts;
creation of mentor-facing documents; local generation of the `.pptx` via the
installed PowerPoint; SHA-256 hashing; static consistency checks.

**Not done (prohibited or impossible):** no experiments, benchmarks, or tests;
no downloads; no external LLM/API calls; no annotation or adjudication; no
calibration or threshold activation; no statistical analysis; no modification
of code, data, model artifacts, experiment outputs, the five authoritative
audit files, or the approval register; no commits/staging/pushing; no
compilation claim (none occurred); no network access.

## Integrity anchors

- Manuscript copy in `02_Main_Paper/` is byte-identical to the original
  (SHA-256 `34A4A51B…E234`, verified both sides).
- All 23 packaged files are listed in
  `08_Audit_and_Provenance/Source_Artifact_Manifest.md` — 21 with embedded
  SHA-256; the manifest and integrity report are hashed after writing (their
  hashes are reported in the session's final response).
- `08_Audit_and_Provenance/Package_Integrity_Report.md` records what was
  created vs copied, hash matches, source-file non-modification, and the
  unavailable deliverables.
- Any edit to any packaged file invalidates its recorded hash — recompute
  before reuse.
