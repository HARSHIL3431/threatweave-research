# Manuscript Status — ThreatWeave Mentor Draft v4

## Identity

| Field | Value |
|---|---|
| **Title** | *ThreatWeave: Log Anomaly Detection with Evidence-Grounded Incident Reports: A Documentation-Stage Manuscript for Mentor Review* (verbatim from `\title`, lines 31–32) |
| **Source filename (package copy)** | `MENTOR_REVIEW_PACKAGE/02_Main_Paper/ThreatWeave_Mentor_Draft_v4.tex` |
| **Original source path** | `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v4.tex` |
| **SHA-256 (original and copy, verified identical)** | `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234` |
| **Size** | 63,856 bytes · 1,277 lines |
| **Repository state at packaging** | branch `feature/claim-verification`, HEAD `e3f42256bb875e87be77b8064d6dc21a5a93b19e`, tracked tree clean, manuscript untracked (never committed) |
| **Lineage** | v2 (`27021F4A…C6C6`, preserved) → v3 (`DFE7DB6D…304F`, preserved: Priority-A corrections + literature screening) → **v4** (this copy: two Tuesday-validation cells corrected to source-true 4-dp values) |
| **Author block** | placeholders — `[Author name(s) — placeholder]` etc. (never filled; no identities invented) |

## Compilation status: **NOT COMPILED**

- **No local LaTeX engine exists** on the authoring machine — re-verified:
  `pdflatex`, `latexmk`, `tectonic`, `xelatex`, `lualatex` all absent; no TeX
  Live, no MiKTeX. None was installed (prohibited).
- **No Overleaf session was accessible** to the packaging agent; no upload or
  compile occurred; no network was used.
- Consequently there is **no page count, no compilation log, no rendered PDF,
  and no visual inspection**. The document must be described as
  **`UNCOMPILED — Overleaf compilation still required`** until a real compile
  is performed and recorded (`OVERLEAF_INSTRUCTIONS.md` in this folder).
- Do **not** label this document "compiled", "camera-ready", or "final
  publication version".

## Static-check results (source-level only; provenance)

Performed on v4 during the final-handoff round, read-only, scripted checks —
recorded in `paper_audit_2026-10-17/final_mentor_handoff/final_compilation_report.md`
and `paper_audit_2026-10-17/refinement_round/refinement_validation_report.md`
(the latter contains the full methodology and the two checker false-positives
that were themselves corrected):

| Check | Result |
|---|---|
| Environment balance | 28 begin / 28 end — balanced (table 9, tabular 9, enumerate 3, itemize 3, quote 1, abstract 1, thebibliography 1, document 1) |
| Brace balance | 487 / 487 (escape-aware) |
| Citations ↔ bibliography | 41 `\cite` commands, 51 key instances, 28 unique keys ↔ 28 `\bibitem`s — **0 unresolved, 0 uncited, 0 duplicates** |
| Labels / references | 18 labels, all unique — **0 undefined `\ref`**, 0 duplicate labels |
| Tables | 9 tables; every non-multicolumn row's column count matches its spec |
| Special characters | no unescaped `%`/`#`; `ATT\&CK` escaped; no bare `_` |
| External dependencies | none — no `\includegraphics`, no `\input`, no external `.bib` (self-contained) |
| Encoding risk | new references use ASCII/TeX-transliterated names (no raw UTF-8 accents) |

**What these checks cannot establish:** anything requiring typesetting —
page breaks, table widths, overfull boxes, engine-specific behaviour, page
count. Static checks are **not** compilation.

## Known formatting risks (to inspect at first compile)

1. **Unbreakable `\texttt` paths in the appendix provenance table**
   (`\pth{}` inside `p{7.6cm}` columns) — likely overfull boxes. Documented
   fix if seen: redefine line 27 to `\newcommand{\pth}[1]{\url{#1}}`
   (hyperref already loads `url`), then re-hash locally and keep Overleaf and
   local copies identical.
2. Dense `p{}` comparison tables (§3.6 related work, §5 architecture, §9.3
   approvals) — verify readability, no column overflow.
3. Six-column numeric per-day table (§10.2) at `\small` — verify no overrun.
4. **Cosmetic carry-forward:** the title block (`\date`, line 36) still reads
   *"Mentor-review draft v2 — 17 October 2026"* although the file is v4. This
   is a deliberate non-edit during packaging (the manuscript was not modified
   while packaging); it does not affect content or compilation. Recommended as
   a one-line, explicitly authorised edit before external sharing.

## Scientific claims that remain preliminary or blocked (in the manuscript)

- **Gap statement §4.1 — `PRELIMINARY`**: convenience screening of 15 local
  PDFs, not a systematic search; five propositions explicitly separated;
  no novelty claim.
- **Detector results §10 — `DESCRIPTIVE ONLY`**: one dataset, six test
  partitions, no confidence intervals, DoS-dominated pooling; E1/E2 columns
  explicitly **not a matched row-set comparison** (caveat in caption + text).
- **Pooling defect §10.4 — disclosed**: `detector_eval_p18/report.md` labels a
  validation+test pool as "test days"; manuscript uses test-only figures; the
  defective artifact remains uncorrected.
- **Retrieval benchmark §10.6 — `PRELIMINARY`**: synthetic labels, 0/25
  adjudicated, regression-control status only.
- **Guard evidence §10.7 — `DESCRIPTIVE ONLY`**: Track A synthetic only
  (n=55, unsafe-accept 0.0, Wilson CI [0, 0.0989]); Track B **`BLOCKED`**.
- **Central hypothesis / RQ1 / RQ2 — `BLOCKED`**: no calibrated signal, 0/42
  annotations, policies gated, 8-cluster rule unmet.
- **Lexical verifier**: described exactly as the repository documents it —
  "a baseline heuristic, not semantic proof".
- Evidence-label census in v4: `VERIFIED` 9, `DESCRIPTIVE ONLY` 9,
  `PRELIMINARY` 9, `UNSUPPORTED` 2, `BLOCKED` 10.

## Authority

Compilation status and static checks above were **re-verified during
packaging**; scientific statuses were re-read from the authoritative register
and audit files during packaging (see `06_Methodology_and_Validation/Approval_Status.md`).
Older reports in `paper_audit_2026-10-17/` are consultable sources, not proof —
every figure in this package is traced to its primary artifact in
`08_Audit_and_Provenance/`.
