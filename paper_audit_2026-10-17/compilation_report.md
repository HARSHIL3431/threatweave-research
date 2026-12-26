# LaTeX Compilation Report — 2026-10-17

**Engine used:** none available

## Environment

The following LaTeX engines were checked on this Windows machine (PowerShell, `Get-Command` plus common install locations and a filesystem search). None were found:

| Engine | On PATH? | Notes |
|---|---|---|
| `pdflatex` | **No** | `CommandNotFoundException`; no `pdflatex.exe` found anywhere on `C:\` (searched to depth 5) |
| `latexmk` | **No** | `CommandNotFoundException` |
| `tectonic` | **No** | `CommandNotFoundException` |
| `xelatex` | **No** | `CommandNotFoundException` |
| `lualatex` | **No** | `CommandNotFoundException` |
| `miktex-pdflatex` | **No** | `CommandNotFoundException` |

Also checked and absent: MiKTeX (user and system installs), TeX Live 2024/2025 (`C:\texlive\...`) — no such directories exist.

## Result

**NOT COMPILED — no engine available**

No LaTeX distribution (MiKTeX, TeX Live, Tectonic) is installed on this machine, and per the audit constraints no software was installed and no network access was used. The document `ThreatWeave_Mentor_Draft_v2.tex` could not be compiled or PDF-verified locally.

**The document is UNCOMPILED.** Everything below is either "not measurable" or derived from a static (text-level) inspection of the source, not from a real LaTeX run.

## Errors

**None recorded** — no compilation was attempted, so no LaTeX errors were produced (and none can be ruled out). A real `pdflatex` run is required to determine whether the source has errors.

## Warnings

No LaTeX log exists, so the following checks are **not measurable** locally:

- Undefined references: **unknown** (requires compilation)
- Undefined/multiply-defined citations: **unknown** (requires compilation)
- Missing bibliography entries: **unknown** (requires compilation)
- Overfull/underfull box counts: **unknown** (requires compilation)
- Missing character warnings: **unknown** (requires compilation)

**Static cross-check performed instead** (text-level, read-only, not a substitute for compilation):

- The file is self-contained: `\documentclass[11pt]{article}` with only standard packages (`geometry`, `booktabs`, `array`, `amsmath`, `hyperref`), an inline `thebibliography` environment, no external `.bib`, no `\include`/`\input`, and no `\includegraphics`.
- **Bibliography: 19 `\bibitem` entries** are present — matching the expected 19.
- There are **27 `\cite` commands using 19 unique citation keys**. A static diff shows **all 19 cited keys have a matching `\bibitem`**, i.e. **all citations appear resolvable and all 19 bibliography entries exist** — so no "undefined citation" or "missing bibliography entry" errors are expected from the bibliography itself. (Caveat: this is a textual check, not a compiler result.) This count reflects the file after the final edit (every bibliography entry is now cited at least once).

## If not compiled: how to compile on Overleaf

Since no engine is available locally, compile the document on Overleaf (the .tex file is a single self-contained file — no .bib, no image files needed):

1. Go to <https://www.overleaf.com> and sign in (create a free account if needed).
2. Click **New Project → Upload Project**, then select the single file `ThreatWeave_Mentor_Draft_v2.tex` from `C:\Users\Admin\Desktop\demo\`. (If Overleaf asks for a main document, it will auto-detect this .tex file.)
3. Open **Menu** (☰, top-right of the editor) and set **Compiler → pdfLaTeX**. Optionally set **TeX Live version** to the latest available.
4. No BibTeX/Biber configuration is needed: the references are an inline `thebibliography` environment, not an external `.bib` file, so there is no separate bibliography pass.
5. Click **Recompile**. Inspect the **Logs** panel for errors, undefined references/citations, overfull boxes, and missing characters, and download the PDF via the **Download PDF** button if it compiles.

**Reminder: as of this report, the document `ThreatWeave_Mentor_Draft_v2.tex` is UNCOMPILED and its compile status is unverified.**
