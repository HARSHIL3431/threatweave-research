# Overleaf Compilation Instructions — ThreatWeave_Mentor_Draft_v3.tex (2026-10-17)

**Compilation status: UNCOMPILED — Overleaf compilation still required.** No LaTeX
engine (pdfLaTeX, XeLaTeX, LuaLaTeX, tectonic, MiKTeX, TeX Live) exists on the
authoring machine, and installing one was out of scope. The manuscript is a single
self-contained `.tex` file: no `.bib`, no figures, no `\input`, no local packages.

## Steps

1. Create or open an Overleaf project (any name, e.g. `ThreatWeave-mentor-review`).
2. Upload `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v3.tex`
   (SHA-256 `DFE7DB6D0BA70F0924FE3456D80585DD106191598D66A18F78C13C4397DE304F`,
   63,716 bytes). Verify the hash after upload if your workflow allows.
3. Set it as the main document (Menu → Main document).
4. Menu → Compiler: **pdfLaTeX**. Bibliography: none (the bibliography is inline
   `thebibliography`; do **not** run BibTeX/Biber).
5. Compile. Expect roughly 16–20 pages at 11pt with 1in margins (estimate only —
   not a verified page count).
6. Inspect the **Log** for: undefined references/citations, multiply-defined labels,
   overfull hbox warnings, missing characters (Unicode errors), and multiply-defined
   bibitem warnings.
7. Inspect the **PDF**: title/abstract, all 9 tables (§3.6, §5, §9.1, §10.1, §10.2,
   §10.6, §10.7, §9.3 approvals, appendix provenance), the References list
   (28 entries), and the three appendices.

## Specific things to check on the first compile

| Risk | Where | What to look for |
|---|---|---|
| Unbreakable `\texttt` paths overflow `p{}` columns | Appendix provenance table (~v3 lines 1170–1215); approvals caption (~line 810) | Overfull hbox warnings; text spilling past column edges. Fix if seen: redefine `\pth` to `\url` (`\newcommand{\pth}[1]{\url{#1}}`, hyperref already loads `url`) or shorten the displayed paths |
| Dense 4-column `p{}` table | §3.6 comparison table (~lines 303–340) | Column text crowding; acceptable but verify readability |
| 6-column numeric table | §10.2 per-day table (~line 710) | Fits at `\small`; verify no overrun |
| New bibliography entries | References, entries 20–28 | All 9 new entries render; DOIs line-wrap sanely; no "Missing character" warnings (names are ASCII/TeX-transliterated by design) |
| Cross-references | `\ref{sec:localscreen}`, `\ref{sec:gap}` (new) | Resolve to §3.5 and §4 respectively; no "??" |
| Citations | 28 keys | No undefined citations; numeric labels in order of first appearance |

## If errors appear

- **Undefined control sequence**: report the exact line; do not ad-hoc fix without
  recording it in `refinement_round/`.
- **Unicode/missing character warnings**: none expected (no raw UTF-8 accents were
  added). If any appear elsewhere, note the line.
- **Overfull tables**: prefer the `\pth`→`\url` redefinition over resizing the page;
  do not change margins silently.
- Any content fix made in Overleaf must be back-ported to the local `.tex` and
  re-hashed; never leave the local and Overleaf copies divergent without recording
  both hashes.

## Recording the result

After a successful compile, record in this folder: compile date, Overleaf project
name, engine used, page count, warning summary, and the SHA-256 of the resulting
PDF. Only after that may the manuscript be described as compiled.
