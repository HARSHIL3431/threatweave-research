# Literature Review Summary — ThreatWeave (mentor package, 2026-10-17)

**What this is:** a summary of the documentation-only literature screening
performed 2026-10-17. **What this is not:** a systematic review. The gap
statement that rests on it is labelled **PRELIMINARY** everywhere it appears.

Primary record (repository, unchanged):
`paper_audit_2026-10-17/refinement_round/local_pdf_literature_screening.md`
(SHA-256 `085CC07C…534E` at time of creation). Companion:
`paper_audit_2026-10-17/literature_verification_table.md` (round-1 citation
verification of the manuscript's original 19 references).

---

## 1. How the screening was done

- **Corpus:** all 15 PDFs held in `C:\Users\Admin\Desktop\Refernce Papers\`
  (a pre-existing local collection assembled earlier in the project).
- **Tooling:** locally installed `pypdf` (Python 3.12.4) — **no downloads, no
  network, no DOI resolution online**.
- **Extraction coverage:** the first 3 pages (title/authors/abstract) and the
  last 2 pages (references/declarations) of each PDF. **Body pages were not
  extracted** — method details beyond the abstract may be missing, and every
  such field is recorded as "not visible in extraction".
- **Metadata discipline:** every title/venue/DOI was recovered from the
  extracted text, never from filenames. Unconfirmable fields are marked
  "not visible".
- **Screening questions per paper:** (a) does an upstream detector
  risk/confidence score condition retrieval or explanation? (b) claim-level
  verification/repair? (c) uncertainty-guided retrieval/abstention? (d)
  explanation reliability evaluated as an outcome? (e) cybersecurity domain?

## 2. Outcome in one table (five propositions, kept separate)

| Proposition | Screening outcome | Key evidence papers |
|---|---|---|
| P1 — retrieval grounds cybersecurity explanations | **SUPPORTED** in the screened set | Gandhi 2023; Tellache 2025 (arXiv); Loumachi 2025 (Computers); Albeez 2026 (CyberFluxAI, IEEE Access); Blefari 2026 (CyberRAG, FGCS); Taysi 2026 (EFIR, ICHORA); Adediran 2026 (CloudTrail RAG, CMC); Pandilova 2026 (SENTINEL-QA, Information) |
| P2 — claims can be verified/repaired | **SUPPORTED** | Taysi 2026 (EFIR: four-verdict claim verification + repair, 300-claim annotation, checker accuracy 0.91, κ=0.692); Stephen & Vignesh 2026 (VICTOR) |
| P3 — uncertainty guides retrieval/abstention | **SUPPORTED for generator-side signals** | VICTOR (token-entropy-guided verification depth + abstention; general domain) |
| P4 — detector confidence conditions downstream LLM analysis | **PARTIALLY SUPPORTED** — triage/retrieval conditioning exists (Fernandez Saura 2026, FGCS: alerts below a confidence threshold re-evaluated by LLM+Federated RAG, same dataset CICIDS2017); action gating exists (CyberFluxAI) | Fernandez Saura 2026; Albeez 2026 |
| P5 — a **calibrated** detector-risk signal **improves explanation reliability** (tested vs retrieval-quality and uncertainty policies) | **NOT evaluated in any of the 15 screened papers; untested in ThreatWeave** | — |

## 3. The two papers a mentor should read first

1. **Fernandez Saura et al. 2026** (federated IDS + LLM alert enrichment,
   FGCS 178:108319) — the closest architectural precedent: detector-confidence
   gating of LLM+RAG on CICIDS2017. But the signal conditions **triage**,
   evaluation reports **detection metrics only** (recall 75.85→91.47 %, F1
   86.27→95.54 %), and explanation reliability is never measured.
2. **Taysi et al. 2026** (EFIR, ICHORA) — the annotation standard ThreatWeave
   has not met: adjudicated claim–evidence labels exist there (300 claims,
   κ=0.692), while ThreatWeave stands at **0/42**.

SENTINEL-QA (Pandilova 2026) additionally establishes the *evaluation-design
premise*: grounding and factual correctness decouple — "it can even degrade
factual correctness while grounding holds steady" — so grounding alone is an
insufficient reliability target, which is why adjudicated claim–evidence
labels (not retrieval metrics) are the proposed outcome measure.

## 4. Why the gap statement is still `PRELIMINARY`

1. **Convenience sample** — 15 locally held papers, not a systematic search;
   no database queries, no PRISMA flow, no eligibility preregistration
   (`RESEARCH_AUDIT.md` §1 records the literature review as otherwise ABSENT).
2. **Partial extraction** — pages 1–3 + last 2 only; a detector-signal→policy
   link hidden in a body section would not have been seen (explicitly flagged
   for CyberFluxAI, where the anomaly score visibly gates *actions* but body
   pages were not extracted).
3. **Absence in the sample ≠ absence in the field** — stated in the
   manuscript §4.1 in exactly these terms.
4. **The gap only becomes an opportunity if RQ1 succeeds** — no calibrated
   risk signal exists to condition anything; the blocked step is the same
   one the gap depends on.

## 5. Citation-integrity notes carried into the manuscript

- **Metadata collision:** the repository's `zhao2024cyberrag`
  (arXiv:2412.14191, ontology-KG CyberRAG) is a **different work** from the
  local `CyberRAG.pdf` (Blefari et al., FGCS 176:108186, 2026). The v3
  manuscript disambiguates both explicitly; do not merge their metadata.
- Two drafting errors were caught and corrected during v3 authoring against
  the local PDFs (Loumachi year 2025 not 2026; Adediran volume 87 not 14);
  an invented end-page was removed rather than guessed.
- All new bibliographic metadata was read from the local PDFs; no online DOI
  resolution was performed.

## 6. What a mentor decision is needed on

Six screened papers were **recorded but not cited** (venue tier, detector-side
only, or no bearing on the propositions): Gandhi 2023 (IJRAI), Alanazi 2024
(CSSE), Guerra 2025 (EAAI), Chen 2024 (Sensors), Li 2025 (Computer Networks),
Tendikov 2024 (Results in Engineering). Whether any belongs in the related-work
discussion is an open mentor decision
(`07_Mentor_Checklist/Decisions_and_Action_Items.md`, item D7).
