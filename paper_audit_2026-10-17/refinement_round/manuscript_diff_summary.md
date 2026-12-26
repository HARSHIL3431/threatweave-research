# Manuscript Diff Summary — v2 → v3 (2026-10-17)

- **Source:** `ThreatWeave_Mentor_Draft_v2.tex` (SHA-256 `27021F4A8846510B3AC50B5DE5862628469BDE6B14FACBE37E6130BB5C13C6C6`) — **unchanged, verified by hash after the operation**.
- **Target:** `ThreatWeave_Mentor_Draft_v3.tex` (SHA-256 `DFE7DB6D0BA70F0924FE3456D80585DD106191598D66A18F78C13C4397DE304F`, 63,716 bytes).
- **Diff size:** 169 insertions, 12 deletions across 6 edited regions (`git diff --no-index`: 1 file changed, 169 insertions(+), 12 deletions(-)).
- **Rule applied:** only the three authorized Priority-A corrections plus the minimal supporting edits (labels, provenance header) they require. No numbers other than the authorized PR-AUC were changed; no gates, claims, tables of results, or evidence labels were weakened or removed.

---

## Edit 1 — Header provenance block (lines 2–14)

**Change:** version marker v2 → v3; added a provenance comment recording the parent hash and the exact correction set.

**Why:** file-safety requirement — v3 must be traceable to the exact v2 bytes it derives from, and must state that only the three Priority-A corrections were applied.

**Claim impact:** none (comments only; stripped before typesetting).

## Edit 2 — Priority-A correction 1: E1/E2 row-set caveat (Section 10.1)

Two sub-edits:

**(a) Table 3 caption** (`tab:pooled`, v3 lines ~650–657): added one sentence:
> "The E1 and E2 columns are computed on \emph{different row sets} (see text below) and are not a matched-pair comparison."

**(b) New caveat paragraph after the table** (v3 lines ~683–696): added a paragraph stating, with source-traceable numbers:
- E1 removes Destination Port *before* de-duplication, which merges more duplicate vectors (E1 2,233,420 unique rows; E2 2,520,967 unique rows — source: `reports/FINAL_ML_REPORT.md` §4/§10).
- E1 pools **1,384,922** test rows; E2 pools **1,596,226** test rows.
- Per-partition differences: Wednesday 573,272 vs. 602,393; Friday–PortScan 105,728 vs. 204,927 (source: `FINAL_ML_REPORT.md` §10 per-day tables, lines 162–182).
- Explicit instruction that column differences **must not be attributed solely to the port feature**, because the comparison is confounded by the differing row sets.
- Note that the source record marks such pairs as "E1 value / E2 value".
- Evidence label: `\evid{DESCRIPTIVE ONLY}`.

**Why:** the audit found the E1/E2 pooled columns rest on different denominators (E1 1,384,922 vs E2 1,596,226), so the side-by-side table could be misread as a matched comparison attributing all differences to the port feature. All numbers in the caveat were read from the primary artifact (`FINAL_ML_REPORT.md` lines 24–29, 162–182), not recomputed. No metric was recalculated; nothing was removed from the table.

**Claim impact:** strengthens an existing descriptive claim by bounding its interpretation. No new performance claim added.

## Edit 3 — Priority-A correction 2: Tuesday validation PR-AUC (Section 10.2, `tab:perday`)

**Change (single cell):** Tuesday row PR-AUC `0.0400` → **`0.0397`**.

**Source verification:** `data/processed/experiments/with_port/results.json` line 177: `"pr_auc": 0.03972951969629967` (validation_results block, split `Tuesday-Validation`, 421,760 samples). Four-decimal rounding → `0.0397`. The manuscript's other per-day PR-AUC values were re-checked against the same file (0.8605, 0.0338, 0.0034, 0.0183, 0.5075, 0.6541 — all correct).

**Rounding rule:** four decimals, matching the column's other entries. No other metric in the table or the source record was touched.

## Edit 4 — Priority-A correction 3: screened local literature (Section 3)

**4a. §3 preamble** (v3 lines ~172–177): added one sentence noting the October 2026 documentation-only screening of 15 local papers, that nine are cited in the new subsection, and that the screening "narrows the gap statement but does not convert it into a systematic review."

**4b. New subsection §3.5 "Screened local literature and the detector-signal question"** (`\label{sec:localscreen}`, v3 lines ~247–301): ~55 lines, three paragraphs:
1. Framing: five propositions (a)–(e) the screening tested; convenience-sample disclaimer; six uncited papers classified as detector-side/SIEM-data/retrieval-prototype studies.
2. Propositions (a)/(b)/(c): EFIR (300-claim human annotation, checker accuracy 0.91, κ=0.692 — explicitly contrasted with this project's 0-of-42 status), CyberRAG-Blefari (4.9/5 expert eval; disambiguated from the same-titled `zhao2024cyberrag` preprint), groundedness-scoring incident response (Tellache), DFIR timeline human-evaluated reliability (Loumachi), CloudTrail error taxonomy (Adediran: retrieval-generation + KB gaps), VICTOR (entropy-guided verification + abstention = evaluated comparator class), SENTINEL-QA (grounding⊥correctness decoupling = caution against grounding-only metrics).
3. Proposition (d): closest precedent = federated-IDS confidence-gated LLM+RAG on CICIDS2017 (conditions triage/retrieval, detection metrics only); CyberFluxAI (anomaly signal feeds policy-as-code action gating, not explanation policy; prototype, not live-SOC validated). Neither evaluates explanation reliability as a function of a detector signal. Closes with `\evid{PRELIMINARY}` and the sample-not-systematic caveat.

**4c. §4.1 gap statement** (v3 lines ~356–377): rewritten to separate the five propositions explicitly, state that evidence for propositions 1–4 does not establish proposition 5, and keep the two original preliminary-status reasons (non-systematic search; calibration is the blocked step). The gap remains labelled **PRELIMINARY**. No novelty claim was added; the "no identical study in our sample ≠ absence in field" caveat was retained verbatim in substance.

**4d. New label** `\label{sec:gap}` on the Research Gap section (referenced from the new subsection).

**Claim impact:** the gap statement became narrower and better supported but was *not* upgraded in confidence. New comparative statements about other papers are drawn from their local full texts (quoted in `local_pdf_literature_screening.md`); no performance claim about ThreatWeave was added or strengthened.

## Edit 5 — Bibliography: nine new `\bibitem` entries (Section References)

All nine entries have bibliographic metadata recovered from the local PDF full texts (title page + DOI lines); nothing was invented or resolved online:

| Key | Source (local PDF) | Metadata recovered |
|---|---|---|
| `taysi2026efir` | Evidence-First…SOC Workflows.pdf | ICHORA 2026; DOI 10.1109/ICHORA69329.2026.11537178; 5 authors (names transliterated from Turkish, noted in the entry) |
| `blefari2026cyberrag` | CyberRAG.pdf | FGCS vol. 176, art. 108186, 2026; DOI 10.1016/j.future.2025.108186; 5 authors |
| `stephen2026victor` | Uncertainty-guided….pdf | Computers & Electrical Engineering vol. 140, art. 111514, 2026; DOI 10.1016/j.compeleceng.2026.111514; 2 authors |
| `pandilova2026grounded` | The Grounded-but-Wrong Gap….pdf | Information vol. 17, no. 8, art. 790, 2026; DOI 10.3390/info17080790; 5 authors |
| `fernandez2026federated` | Enhancing federated intrusion detection….pdf | FGCS vol. 178, art. 108319, 2026; DOI 10.1016/j.future.2025.108319 (first author + et al.) |
| `albeez2026cyberfluxai` | CyberFluxAI.pdf | IEEE Access vol. 14, p. 71525, 2026; DOI 10.1109/ACCESS.2026.3688669; end page not visible (noted) |
| `tellache2025air` | Advancing Autonomous Incident Response.pdf | arXiv:2508.10677, 2025 (no venue visible; preprint entry) |
| `loumachi2025timeline` | Advancing Cyber Incident Timeline Analysis….pdf | Computers vol. 14, no. 2, art. 67, **2025**; DOI 10.3390/computers14020067 |
| `adediran2026cloudtrail` | Retrieval-Augmented LLM for AWS….pdf | Computers, Materials & Continua vol. **87**, no. 2, art. 100, 2026; DOI 10.32604/cmc.2026.077606 |

Corrections made during drafting (caught by re-reading the extractions): the Loumachi volume year was first written as 2026 (correct: 2025) and the Adediran volume was first written as 14 (correct: 87); both were fixed before finalizing. An end-page range for the IEEE Access entry was drafted but removed (only the start page is visible in the local copy).

---

## Explicitly NOT changed

- All detector numbers, thresholds, confusion counts, PR-AUC/ROC-AUC values, retrieval metrics, guard rates, and confidence intervals (except the one authorized PR-AUC cell).
- All evidence labels (`VERIFIED`/`DESCRIPTIVE ONLY`/`PRELIMINARY`/`UNSUPPORTED`/`BLOCKED`) — counts unchanged where not deliberately extended (see below).
- The central research question, RQ1–RQ3, objectives O1–O4 — still framed as questions/BLOCKED.
- Approval-register table (`tab:approvals`), limitations section, pooling-inconsistency section (§10.4), guard/retrieval tables, appendices.
- The five authoritative audit files; `ThreatWeave_Mentor_Draft_v2.tex` (hash-verified unchanged).
- Evidence-label counts (measured, v2 → v3): `VERIFIED` 9 → 9, `DESCRIPTIVE ONLY` 8 → 9 (+1: the new E1/E2 caveat paragraph), `PRELIMINARY` 8 → 9 (+1: the §3.5 screening close), `UNSUPPORTED` 2 → 2, `BLOCKED` 10 → 10. No label was deleted, downgraded, or applied to a claim it did not previously mark.

## Verification performed on v3

- Environments 28/28 balanced; braces 487/487; 41 `\cite` commands / 51 key instances / 28 unique keys ↔ 28 `\bibitem`s, 0 unresolved, 0 uncited, 0 duplicates; 18 labels unique, 0 undefined `\ref`s; all 9 tables column-consistent; no unescaped `%`/`#`; no `\includegraphics`/`\input`; no bare `_`.
- One self-caught defect during checking: an intermediate draft cited `loumachi2025gendfir` while the bibitem was `loumachi2025timeline` (unresolved key) — fixed and re-verified clean.
- Status: **UNCOMPILED — Overleaf compilation still required** (no local LaTeX engine exists; none was installed).
