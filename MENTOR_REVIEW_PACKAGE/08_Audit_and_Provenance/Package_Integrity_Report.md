# Package Integrity Report — MENTOR_REVIEW_PACKAGE (2026-10-17)

Verification of what was produced, what was copied, what was untouched, and
what could not be produced. Hashes of the manifest and of this report are not
self-embedded (self-reference); they are reported in the session's final
response and are recomputable with `Get-FileHash -Algorithm SHA256`.

---

## 1. What was created vs copied

| Category | Count | Files |
|---|---|---|
| **Copied byte-identical from the repository** | 1 | `02_Main_Paper/ThreatWeave_Mentor_Draft_v4.tex` |
| **Newly authored for this package** | 22 | README + 3 overview + 2 main-paper docs + 2 presentation files (1 generated binary + 1 notes) + 3 evidence + 3 literature + 3 methodology + 3 checklist + 2 audit files |
| **Total** | **23** | matches the requested structure exactly (no folder omitted, no empty file created) |

## 2. Manuscript copy verification

| Check | Result |
|---|---|
| Original path | `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v4.tex` |
| Original SHA-256 (before packaging) | `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234` |
| Copy SHA-256 (after copy) | `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234` — **match** |
| Original re-hashed at end of packaging | identical (unchanged) |
| Older versions preserved | v2 `27021F4A…`, v3 `DFE7DB6D…` — both re-hashed, unchanged |
| Renaming/relabelling | none — no older manuscript presented as v4; no "compiled"/"final" label applied |

## 3. Source-file non-modification (the repository was read, never written)

| Check | Result |
|---|---|
| `git status --porcelain` | 7 lines, **all untracked new paths** (v2/v3/v4 manuscripts, `paper_audit_2026-10-17/`, `MENTOR_REVIEW_PACKAGE/`, `frontend/public/Video/`, `frontend/test-results/`) — **zero modified tracked files** |
| `git diff` / `git diff --cached` | empty — **nothing modified, nothing staged** |
| HEAD | `e3f42256bb875e87be77b8064d6dc21a5a93b19e` (unchanged) |
| Five authoritative audit files | re-hashed at packaging end; tracked and unmodified (git-clean proof above) |
| Approval register | re-read in full; unmodified; statuses reproduced, not changed |
| Code, data, model artifacts, experiment outputs | not opened for writing at any point |
| Commits / pushes / history rewrites | none performed |

## 4. Deliverable verification

| Required deliverable | Status |
|---|---|
| All 23 files exist and are non-empty | **verified** (sizes 3.4 KB – 63.9 KB; re-counted at report time) |
| SHA-256 recorded | 21 files in the manifest; manifest + this report hashed after write |
| Presentation generated? | **YES — `.pptx` actually generated** (55,672 B; valid Open XML/ZIP, `PK` magic; 10 slide parts verified by reading the archive; 4 arrow glyphs verified as U+2192; no leftover PowerPoint process). Built with the locally installed PowerPoint via COM automation — **no download, no network** |
| Manuscript compiled? | **NO — NOT COMPILED.** No local LaTeX engine (`pdflatex`/`latexmk`/`tectonic`/`xelatex`/`lualatex` all absent); no Overleaf session accessible; no upload, log, page count, or PDF inspection claimed anywhere in the package |
| Internal relative links | folder references (`01_…` … `08_…`) point to real paths inside the package; repository paths are absolute and exist (spot-checked) |
| Every metric has a source | yes — each row of `04_Evidence_and_Results/` names a primary artifact path; the per-day table was re-verified against `FINAL_ML_REPORT.md` §10 during packaging (an initial transcription error was caught and corrected before final hashing) |
| No planned experiment described as completed | verified — all pipeline steps are `PROPOSED`/`PLANNED`/`BLOCKED`; the V1–V12 table shows every research step as not executed |
| No pending approval described as approved | verified — #5 shown PENDING, #7 BLOCKED, #10 CONDITIONAL everywhere they appear |
| All scientific limitations visible | L1–L18 in `Results_Limitations.md`; limitations repeated in README, deck (slides 6/8), overview, and methodology |

## 5. Unavailable / intentionally absent items (honest record)

| Item | Reason |
|---|---|
| Compiled PDF of the manuscript | no engine + no Overleaf access — user action required |
| Reference PDFs in the package | redistribution rights unestablished; curated index with original paths provided instead |
| Copies of `paper_audit_2026-10-17/` files | intentionally not duplicated (cited by path + hash to avoid divergent copies) |
| Page-by-page visual proofread of the `.pptx` | archive-level verification done (text runs, shapes, arrows); a human glance before presenting is recommended |
| Any new experimental number | out of scope by authorisation — none exists in this package |

## 6. Residual risks (recorded, not hidden)

1. **Stale HEAD in `PROJECT_STATE.md:13`** (`2dc68d1…` vs actual
   `e3f42256…`) remains uncorrected — correcting it requires authorising an
   edit to an authoritative file (open decision D9).
2. **Title block of the manuscript still reads "draft v2"** (cosmetic
   carry-forward) — the manuscript was deliberately not edited during
   packaging.
3. **`detector_eval_p18/report.md`** still mislabels its pooled rows — owner
   action (D5).
4. Any edit to any packaged file invalidates its manifest hash — recompute
   before reuse.

*Report written after the manifest; both files are the last two created. No
experiment, test, download, annotation, calibration, or compilation was
performed at any point in producing this package.*
