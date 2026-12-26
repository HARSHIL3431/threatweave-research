# Refinement Validation Report — ThreatWeave_Mentor_Draft_v3.tex (2026-10-17)

Static, read-only validation of the corrected manuscript. No LaTeX engine exists on
this machine and none was installed, so **no compilation was performed**. Everything
below is a source-level check.

## 1. Artifact identity

| File | SHA-256 | Bytes | Status |
|---|---|---|---|
| `ThreatWeave_Mentor_Draft_v2.tex` | `27021F4A8846510B3AC50B5DE5862628469BDE6B14FACBE37E6130BB5C13C6C6` | 54,153 | Unchanged (hash verified before and after v3 creation) |
| `ThreatWeave_Mentor_Draft_v3.tex` | `DFE7DB6D0BA70F0924FE3456D80585DD106191598D66A18F78C13C4397DE304F` | 63,716 | New; the recommended review candidate |

Repository state during the whole task: branch `feature/claim-verification`,
HEAD `e3f42256bb875e87be77b8064d6dc21a5a93b19e`, tracked files clean, nothing
staged or committed.

## 2. Structural LaTeX checks (v3)

| Check | Result |
|---|---|
| Document class / packages | `article[11pt]`; `geometry`, `booktabs`, `array`, `amsmath`, `hyperref` — all standard Overleaf packages; unchanged from v2 |
| Environment balance | 28 `\begin` / 28 `\end`; per-environment counts all match (table 9/9, tabular 9/9, enumerate 3/3, itemize 3/3, quote 1/1, abstract 1/1, thebibliography 1/1, document 1/1) |
| Brace balance | `{` 487 = `}` 487 (escape-aware count) |
| Citations | 41 `\cite` commands, 51 key instances, 28 unique keys ↔ 28 `\bibitem`s — **0 unresolved, 0 uncited, 0 duplicate keys** |
| Labels / refs | 18 labels, all unique; **0 undefined `\ref`**; 0 duplicate labels |
| Tables | 9 tables; every non-`\multicolumn` row's `&`-count matches its column spec (checked with a brace-aware parser) |
| Special characters | No unescaped `%` (mid-line); no unescaped `#` (only macro parameters in `\newcommand`, lines 26–27); `ATT\&CK` escaped; no bare `_` outside math/`\texttt` |
| External files | No `\includegraphics`, no `\input`/`\include`, no external `.bib` — document is self-contained |
| New-character encoding risk | New references use ASCII/TeX-transliterated author names (Turkish dotted/dotless I transliterated, noted in the bibitem); no raw UTF-8 accents were introduced |

Two false positives produced by the first checker run were traced to the checker
itself (a column counter that counted the `c` in `cm`; and literal-bracket matching
for labels that are actually emitted by the `\evid{}` macro). After fixing the
checker, all nine tables and all evidence labels verified clean. One **real** defect
introduced during drafting — a citation key mismatch (`loumachi2025gendfir` vs
bibitem `loumachi2025timeline`) — was found by the checker and fixed; the re-run is
clean.

## 3. Number consistency: manuscript ↔ source records

Every number touched or added in v3 was re-read from its primary artifact:

| Manuscript statement (v3) | Source | Verified value |
|---|---|---|
| Tuesday validation PR-AUC `0.0397` | `data/processed/experiments/with_port/results.json:177` | `0.03972951969629967` → 0.0397 at 4 dp ✔ |
| E1 pooled rows 1,384,922 | `FINAL_ML_REPORT.md` §10 E1 per-day totals (573,272+143,093+190,835+158,851+105,728+213,143) | sums to 1,384,922 ✔ |
| E2 pooled rows 1,596,226 | `FINAL_ML_REPORT.md` §10 E2 per-day totals; `DETECTOR_EVALUATION_REPORT.md:40` | ✔ |
| Wednesday 573,272 vs 602,393 | `FINAL_ML_REPORT.md:166` / `:177` | ✔ |
| Friday–PortScan 105,728 vs 204,927 | `FINAL_ML_REPORT.md:170` / `:181` | ✔ |
| E1 2,233,420 / E2 2,520,967 unique rows (dedup effect) | `FINAL_ML_REPORT.md:24-29` | ✔ ("removing Destination Port before dedup merges more duplicate vectors, so E1 and E2 operate on slightly different row sets") |
| "E1 value / E2 value" marking convention | `FINAL_ML_REPORT.md:207` | ✔ |
| EFIR checker accuracy 0.91, κ=0.692, 300 claims | local PDF `Evidence-First…pdf`, abstract | ✔ (quoted in screening table) |
| EFIR 240-query + 3,060-query ablation, 22,884 docs | local PDF | ✔ |
| CyberRAG 94.92% / 0.94 BERTScore / 4.9-of-5 | local PDF `CyberRAG.pdf` | ✔ |
| VICTOR: FEVER/HaluEval/TruthfulQA, entropy-guided, abstention | local PDF | ✔ |
| SENTINEL-QA: 70 items, grounding⊥correctness decoupling | local PDF | ✔ |
| Federated IDS: recall 75.85→91.47%, CICIDS2017, confidence-threshold escalation | local PDF | ✔ |
| CyberFluxAI: MTTD 1.43 s / MTTR 3.30 s (not in manuscript; screening only) | local PDF | ✔ |

Other per-day PR-AUC values in `tab:perday` were re-checked against
`with_port/results.json` lines 177/219/284/333/366/399/432: 0.0397, 0.8605, 0.0338,
0.0034, 0.0183, 0.5075, 0.6541 — all correct at 4 dp.

**No number was recalculated, and no experiment, test, or benchmark was run.**

## 4. Traceability and evidence-label audit (v3)

- All claims that were `DESCRIPTIVE ONLY`/`PRELIMINARY` in v2 keep their labels and
  their sources; the count changed only by the two authorized additions
  (`VERIFIED` 9→9, `DESCRIPTIVE ONLY` 8→9, `PRELIMINARY` 8→9, `UNSUPPORTED` 2→2,
  `BLOCKED` 10→10).
- New comparative statements in §3.5 are attributed to named local full texts and
  are about *other papers' reported behaviour*, not about ThreatWeave's results.
- The EFIR human-annotation contrast is stated as a limitation of *this* project
  ("unlike the present project … supports its verifier with a 300-claim human
  annotation study") — it does not claim ThreatWeave has annotations (it has 0/42).
- The gap statement (§4.1) now separates five propositions and explicitly states
  that evidence for propositions 1–4 does not establish proposition 5. The RQ
  remains a question; RQ1–RQ3 remain BLOCKED; no novelty, deployment-readiness,
  calibrated-probability, or human-validated-reliability claim was added.
- Lexical verification is still described as "a baseline heuristic, not semantic
  proof"; anomaly scores are still not described as calibrated probabilities.

## 5. Literature/screening consistency check

- 15/15 local PDFs screened (all extracted successfully with locally installed
  `pypdf`; no network used). 9 cited, 6 recorded in the screening table only.
- New bibitem metadata was recovered from the local PDFs' own title pages and DOI
  lines. Two drafting errors were caught and corrected before finalizing (Loumachi
  year 2026→2025; Adediran volume 14→87); an invented end-page range for the IEEE
  Access entry was removed.
- The `CyberRAG` name collision (Blefari FGCS 2026 vs the cited `zhao2024cyberrag`
  preprint) is disambiguated in the manuscript text and in the screening table.
- Gap language vs evidence: the strongest overlapping works (federated IDS;
  CyberFluxAI) are cited *in the gap statement itself* as partial support for
  proposition 4, so the manuscript cannot be read as overlooking them.

## 6. Known remaining issues (not introduced by v3; carried forward)

1. **UNCOMPILED** — no local LaTeX engine; Overleaf compilation required (see
   `overleaf_compilation_instructions.md`).
2. Wide-table layout risks unchanged from v2: unbreakable `\pth{}` paths in the
   appendix table (v3 lines ~1170–1215) and dense `p{}` tables at §3.6/§5/§9;
   recommend the optional `\pth`→`\url` redefinition after the first compile if
   overfull boxes appear.
3. The pooling inconsistency between `detector_eval_p18/report.md` and the two
   evaluation reports remains an open repository documentation defect (§10.4 of the
   manuscript continues to disclose it; the artifact itself is not corrected —
   out of scope and unowned here).
4. Six screened PDFs are not cited in the manuscript (detector-side/SIEM/retrieval-
   prototype studies); recorded in the screening table only. If the mentor wants
   them cited, that is a separate, explicitly authorized edit.
5. All approval gates stand: #5 PENDING, #7 smoke BLOCKED, #10 conditional
   documentation-only, 0/42 annotations, 0/25 retrieval labels, 8-cluster rule
   unmet, support-score calibration not established, Track B not executed.
