# Overleaf Compilation Instructions — ThreatWeave Mentor Draft v4

**Current status: `NOT COMPILED`.** These steps are for the user; no compile
was performed by the packaging agent (no Overleaf access, no local LaTeX
engine, no network use).

**File to compile:** `02_Main_Paper/ThreatWeave_Mentor_Draft_v4.tex`
**Expected SHA-256:** `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234` (63,856 bytes)

The manuscript is a **single self-contained file**: no `.bib`, no figures, no
`\input`, no local packages. Everything else is standard Overleaf packages
(`geometry`, `booktabs`, `array`, `amsmath`, `hyperref`).

## A. Upload and settings

1. Go to Overleaf → **New Project → Upload Project** → select
   `MENTOR_REVIEW_PACKAGE/02_Main_Paper/ThreatWeave_Mentor_Draft_v4.tex`
   (or the original at `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v4.tex` —
   hashes are identical).
2. Optional but recommended: verify the uploaded file's hash locally before
   upload and record it in the compilation record (§D).
3. **Menu → Main document:** `ThreatWeave_Mentor_Draft_v4.tex`.
4. **Menu → Compiler:** **pdfLaTeX**.
5. **Menu → Bibliography:** **None** — the bibliography is an inline
   `thebibliography` environment (28 `\bibitem`s). Do **not** run BibTeX or
   Biber; doing so will produce no benefit and may add errors.
6. Click **Recompile**.

**Expected outcome:** success, roughly 16–20 pages (estimate only — not a
verified page count). Treat any result other than a clean compile as a finding,
not an inconvenience.

## B. Inspect the compilation log (checklist)

Record presence/absence of each:

- [ ] `Undefined control sequence` (would indicate a real source error)
- [ ] `LaTeX Warning: Reference '…' undefined` / `??` markers in the PDF
      (expected: none — static check found 18 labels, 0 undefined refs)
- [ ] `LaTeX Warning: Citation '…' undefined` (expected: none — 28 keys ↔ 28
      bibitems)
- [ ] `Overfull \hbox` — **expected in the appendix provenance table**
      (long `\texttt` paths). Note each line number and severity.
- [ ] `Missing character: There is no <name> in font …` (expected: none — no
      raw UTF-8 accents were added; author names are transliterated)
- [ ] `multiply defined` / duplicate-label warnings (expected: none)
- [ ] Font/package substitution warnings (record, usually benign)

## C. Inspect the rendered PDF (not just the log)

- [ ] Title page: title, placeholder author block, and the status line
      *"structurally complete; not a completed or validated study"*.
- [ ] Abstract and evidence labels render as `[VERIFIED]`, `[DESCRIPTIVE ONLY]`,
      `[PRELIMINARY]`, `[BLOCKED]`, `[UNSUPPORTED]`.
- [ ] **All 9 tables** are inside the margins and readable:
      §3.6 related-work comparison · §5 architecture · §9.1 detector config ·
      §10.1 pooled · **§10.2 per-day — the Tuesday row must read
      `0.0000 | 0.1233 | 0.0397 | 0.7344`** · §10.6 retrieval · §10.7 guard ·
      §9.3 approvals · appendix provenance table.
- [ ] References section: **28 entries**, DOIs wrap sanely, no garbled names.
- [ ] Three appendices present; cross-references (`§3.5`, `§4`) resolve — no `??`.
- [ ] Page breaks: no heading orphaned at a page bottom; no table split
      awkwardly across pages (booktabs tables may split — acceptable if rows
      stay intact).

## D. If defects appear

| Defect | Action |
|---|---|
| Overfull boxes from `\pth` paths in the appendix table | Apply the documented fix: change the definition on line 27 to `\newcommand{\pth}[1]{\url{#1}}`, recompile, then **record the new local SHA-256** and keep the local and Overleaf copies identical |
| Undefined reference/citation | Record the exact warning text; do not edit content without recording it as an authorised change |
| Table overflow | Prefer the `\pth`→`\url` fix or shorten displayed paths; **do not silently change margins or font sizes** |
| Encoding warning | Record line number; no raw non-ASCII was intentionally added |

Any content fix made in Overleaf must be **back-ported** to the local `.tex`
and re-hashed. Never let the local and Overleaf copies diverge without
recording both hashes.

## E. Record the outcome (required before the manuscript may be called compiled)

Append to `08_Audit_and_Provenance/Package_Integrity_Report.md` (or a new
`compilation_record.md` in this folder):

1. Date and time of compile.
2. Overleaf project name/URL (no credentials).
3. Compiler used (must say pdfLaTeX) and bibliography setting (None).
4. **Page count.**
5. Full warning list from §B (or "none").
6. Results of every §C checkbox.
7. SHA-256 of the downloaded PDF.
8. Any fixes applied, with the pre- and post-fix SHA-256 of the `.tex`.

Only after this record exists may the manuscript status change from
**NOT COMPILED** to **COMPILED (Overleaf, pdfLaTeX, date)**.
