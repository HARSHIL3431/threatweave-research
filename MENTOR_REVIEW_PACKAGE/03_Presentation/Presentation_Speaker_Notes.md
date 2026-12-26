# Presentation Speaker Notes — ThreatWeave Mentor Deck

Companion to `ThreatWeave_Mentor_Presentation.pptx` (10 slides, generated
2026-10-17 via local PowerPoint automation; SHA-256
`0394B18625697F69AA0251AF10C7D71D248F5C63E22761F71B9BE6347DF0B4B7`).
Notes are **not** embedded in the `.pptx`; keep this file beside the deck.

**Global rules while presenting:** every current result is "descriptive",
"preliminary", or "recorded"; every proposal is "proposed", "planned", or
"blocked". Never say *validated*, *significant*, *calibrated*, or *novel* about
anything the project currently has.

---

## Slide 1 — Title and research motivation (≈20 s)

- Open with the honest status line on the slide: documentation-stage
  manuscript, **not compiled**, central hypothesis **blocked and untested**.
- One-sentence motivation: detectors raise alerts, LLMs write reports, and
  both fail silently — the project asks how to connect them *measurably*.
- If asked why the title block says "draft v2" in the `.tex`: cosmetic
  carry-forward from the v2 template; recorded in `02_Main_Paper/manuscript_status.md`,
  deliberately not edited during packaging.

## Slide 2 — Problem statement (≈30 s)

- Anchor the two failure modes in our own data, not in rhetoric:
  - detector spurious-feature dependence = our PortScan PR-AUC finding
    (0.03 → 0.51);
  - "grounded but wrong" = the failure mode documented in the screened
    literature (grounding and correctness decouple).
- End on the premise: risk + evidence + claim-checking, connected honestly.

## Slide 3 — Research gap and related work (≈40 s)

- Stress the word **preliminary**: 15 papers, convenience sample, pages 1–3
  + last 2 pages inspected — not a systematic search.
- The four "established" bullets are the *floor*, not our contribution:
  retrieval grounding (CTI-RAG/CyberRAG/EFIR/...), SOC claim repair (EFIR,
  300-claim annotation, κ=0.692), uncertainty abstention (VICTOR), and
  detector-confidence-gated triage (federated-IDS pipeline on CICIDS2017 —
  detection metrics only).
- The punchline is the "NOT established" line: nobody screened conditioned the
  **explanation policy** on a **calibrated** detector-risk signal and tested
  reliability against retrieval/uncertainty comparators.
- If asked about novelty: "no novelty claim is made; no systematic prior-art
  record exists" — quote the slide.

## Slide 4 — Research questions and proposed contribution (≈40 s)

- Read the RQ verbatim; say the words **open** and **blocked for testing**
  out loud.
- RQ1/RQ2 blocked for concrete reasons (no score definition; 0/42 labels).
- RQ3 is the only one with content, and it is descriptive only.
- Proposed contribution = the *test design*, not a result. Point to
  `01_Research_Overview/Proposed_Contribution_and_Research_Questions.md` for
  the five-column contribution table.

## Slide 5 — ThreatWeave system architecture (≈35 s)

- Walk the diagram left → right once, slowly: frozen detector → retrieval →
  LLM explanation (default-off) → lexical claim verification + abstention →
  guarded output.
- Emphasise the two boundary facts under the diagram: `/detect` never calls
  the LLM (by architecture), and the support score is always unavailable by
  design (thresholds frozen as data, never active).
- "[VERIFIED] as implemented code structure" — say explicitly: verified as
  *code*, not as end-to-end performance.

## Slide 6 — Current implementation and experimental evidence (≈45 s)

- Read the labels, not just the numbers: VERIFIED / DESCRIPTIVE ONLY /
  PRELIMINARY / RECORDED.
- Pooled F1 0.6264/0.5858: one dataset, DoS-dominated, **no confidence
  intervals**.
- Port shortcut (0.03 → 0.51) is our best "why calibration matters" evidence.
- Retrieval numbers are **synthetic-label regression controls** — say that
  before anyone mistakes them for quality claims.
- Close on the last line: manuscript complete and source-traced but **NOT
  COMPILED** — Overleaf steps are in the package.

## Slide 7 — Evaluation methodology and proposed comparisons (≈40 s)

- Everything on this slide is PROPOSED/PLANNED/BLOCKED — say so first.
- Name the comparator families: A1/A2 (open) vs A3/C/D/placebo (gated).
- The statistics story in one breath: cluster-robust CIs planned; the
  8-cluster confirmatory rule is **unmet** (3 day-clusters), so no
  confirmatory inference is currently executable.

## Slide 8 — Limitations, blockers, and approval status (≈45 s)

- This is the credibility slide — do not skip details:
  - pooling defect (validation+test silently pooled, 2,017,986 rows;
    disclosed; artifact uncorrected);
  - E1/E2 different row sets — not a matched comparison (1,384,922 vs
    1,596,226 pooled rows);
  - 0/42 and 0/25 labels; degenerate Tuesday; tiny-n Thursday-afternoon;
  - approvals: #5 pending (blocks all annotation), #7 blocked, #10
    conditional documentation-only;
  - manuscript not compiled.
- If the mentor asks "what is the worst-case outcome?" — answer: the central
  hypothesis may simply be untestable at current annotation volume; that is
  why the gates exist.

## Slide 9 — Proposed next steps (≈35 s)

- Steps 1–5 are documentation/decision actions the mentor can enable today.
- Step 6 is the research programme proper (calibration → policy comparison →
  Track B → 8-cluster analysis) and is blocked behind them.
- Point at the `[BLOCKED]` line: nothing here runs without explicit
  authorization.

## Slide 10 — Questions for the mentor (≈20 s)

- Ask the five questions as written; do not paraphrase away the hard parts
  ("defensible", "missing", "next milestone").
- Show that answers get recorded verbatim in
  `07_Mentor_Checklist/Decisions_and_Action_Items.md` — currently blank by
  design.

**Total ≈ 5 min.** For a 3-minute version, keep slides 1, 4, 6, 8, 10 and
compress the rest to one sentence each.
