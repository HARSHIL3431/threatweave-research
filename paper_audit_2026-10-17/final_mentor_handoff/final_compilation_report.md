# Final Compilation Report — ThreatWeave Mentor Draft (2026-10-17)

## 1. Source verification (completed)

| Item | Expected | Verified | Status |
|---|---|---|---|
| Branch | `feature/claim-verification` | `feature/claim-verification` | ✔ matches |
| HEAD | `e3f42256bb875e87be77b8064d6dc21a5a93b19e` | `e3f42256bb875e87be77b8064d6dc21a5a93b19e` | ✔ matches |
| v3 SHA-256 before work | `DFE7DB6D0BA70F0924FE3456D80585DD106191598D66A18F78C13C4397DE304F` | same | ✔ matches; work proceeded |
| v2 unchanged | `27021F4A…C6C6` | `27021F4A8846510B3AC50B5DE5862628469BDE6B14FACBE37E6130BB5C13C6C6` | ✔ unchanged |
| v3 unchanged after v4 creation | — | `DFE7DB6D…304F` | ✔ unchanged |
| Working tree | clean (tracked) | clean; only untracked additions | ✔ |
| Authoritative files | unmodified | `git status` on all five + register: empty | ✔ |

`refinement_round/overleaf_compilation_instructions.md` was re-read before any work.

## 2. Tuesday-validation cell correction (new v4)

Both flagged discrepancies were confirmed against primary records before any edit:

| Cell | Printed (v3) | Source record | Verified value | 4-dp rule |
|---|---|---|---|---|
| Tuesday OP-B F1 | `0.1230` | `data/processed/analysis/analysis_summary.json:542` (`opB.val.f1`) | `0.12333957346183819` | **0.1233** |
| Tuesday ROC-AUC | `0.7340` | `data/processed/experiments/with_port/results.json:178` (`validation_results.roc_auc`) | `0.7343633189091378` | **0.7344** |

Root cause: the Tuesday row was originally transcribed from the 3-decimal summary in
`DETECTOR_EVALUATION_REPORT.md:67` (values `0.123` and `0.734`) and zero-padded to
4 decimals, while every other row was transcribed at 4 decimals from the primary
per-day records. The other four Tuesday cells were re-verified and are correct
(Attack n 9,152; OP-A F1 `0.0000` ← 7.09e-05; PR-AUC `0.0397`, fixed in v3).

**Action:** created `ThreatWeave_Mentor_Draft_v4.tex` (v3 preserved byte-identical).
Exactly two table cells changed, plus the header provenance comment. A
comment-stripped body diff of v3 vs v4 confirms the Tuesday row is the **only**
substantive difference. No other metric was touched; no metric was recalculated.

| File | SHA-256 | Bytes |
|---|---|---|
| `ThreatWeave_Mentor_Draft_v3.tex` (preserved) | `DFE7DB6D0BA70F0924FE3456D80585DD106191598D66A18F78C13C4397DE304F` | 63,716 |
| **`ThreatWeave_Mentor_Draft_v4.tex` (current candidate)** | `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234` | 63,856 |

Static validation of v4 (source-level, see §4): environments 28/28 balanced;
braces 487/487; 51 citation key instances / 28 unique keys ↔ 28 `\bibitem`s
(0 unresolved, 0 uncited); 18 labels, 0 duplicates, 0 undefined `\ref`s.

## 3. Compilation status: **NOT COMPILED**

Honest disclosure — this agent **has no access to any Overleaf project** (no
credentials, no authenticated session, and network access outside the permitted
workflow is not authorized), and **no local LaTeX engine exists** on this machine
(re-verified this round: `pdflatex`, `latexmk`, `tectonic`, `xelatex`, `lualatex`
all absent; no TeX Live, no MiKTeX). Therefore:

- **Source uploaded to Overleaf:** none (no upload performed).
- **Compiler selected:** none (pdfLaTeX required, see steps below).
- **Compilation result:** **NOT COMPILED.**
- **Page count:** unknown — cannot be stated without a compile.
- **Errors/warnings/undefined references/layout defects:** cannot be observed
  without a compile. Source-level risk assessment (below) is not a substitute.
- **Rendered-PDF inspection:** **not performed** — no PDF exists.

No compilation claim of any kind is made.

### Exact steps for the user to compile (single file, ~4 minutes)

1. Go to Overleaf → New Project → **Upload Project** → select
   `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v4.tex`
   (SHA-256 `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234`).
2. Menu → **Main document**: `ThreatWeave_Mentor_Draft_v4.tex`.
3. Menu → **Compiler**: **pdfLaTeX**. Menu → **Bibliography**: **None**
   (the bibliography is inline `thebibliography`; do not run BibTeX/Biber).
4. Click **Recompile**. Expected: success, roughly 16–20 pages (estimate only).
5. Open the **Log** and check for: `Undefined control sequence`, `LaTeX Warning:
   Reference ... undefined`, `Citation ... undefined`, `Overfull \hbox`,
   `Missing character`, `multiply defined`.
6. Visually inspect the **PDF**: title/abstract; the 9 tables (§3.6 comparison,
   §5 architecture, §9.1 detector config, §10.1 pooled, §10.2 per-day — verify the
   Tuesday row now reads `0.0000 | 0.1233 | 0.0397 | 0.7344`, §10.6 retrieval,
   §10.7 guard, §9.3 approvals, appendix provenance); References (28 entries);
   the three appendices.
7. Known layout risk to look for: long `\texttt` file paths in the appendix
   provenance table may overflow their `p{}` columns (overfull boxes). If seen,
   apply the documented fix — replace line 27's definition with
   `\newcommand{\pth}[1]{\url{#1}}` — then **record the new local hash** and keep
   the Overleaf copy and local copy identical.
8. Record in this folder: compile date, Overleaf project name, engine, page count,
   warning list, and the SHA-256 of the downloaded PDF. Only after that may the
   manuscript be described as compiled.

## 4. What static checks can and cannot establish

Established at source level for v4: balanced environments/braces, citation↔bibliography
consistency (28↔28, nothing unresolved), label/reference consistency, table
column/row consistency, no unescaped special characters, no external file
dependencies, no raw non-ASCII characters that could trigger pdfLaTeX encoding
errors. **Not established:** anything requiring typesetting — page breaks, table
widths, overfull boxes, font/encoding behavior in the actual engine, and the
rendered page count. The manuscript must be labelled **UNCOMPILED** until step 8
is done.
