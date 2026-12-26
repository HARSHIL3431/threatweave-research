# Source Artifact Manifest — MENTOR_REVIEW_PACKAGE (2026-10-17)

Every file in the package, its provenance, and its SHA-256 (computed at
packaging time). **Any edit to any file invalidates its hash — recompute
before reuse.** `Copied` = byte-identical transfer from a repository source;
`New` = authored for this package from the sources named in its row.

Repository state at packaging: branch `feature/claim-verification`, HEAD
`e3f42256bb875e87be77b8064d6dc21a5a93b19e`, tracked tree clean, nothing
staged/committed/pushed.

---

## 1. Files (23 total: 21 hashed below + 2 written after hashing)

| Rel. path | Description | Original source path | Copied/New | SHA-256 | Evidence limitation |
|---|---|---|---|---|---|
| `README_FIRST.md` | Package orientation, honest-status summary, integrity anchors | — | New | `B98A737825BB62713FCBA62B84D125DEB7A3FA45409720958174BFF9E83D542F` | Summary document; not evidence itself |
| `01_Research_Overview/Research_Overview.md` | Executive summary + problem/approach/RQ/status overview | authoritative files + manuscript + audits | New | `CB41755DF5F2E8A97842A46AE7C4B6C9CCB4C1EF7DC6074607EDC4AE9006254B` | Every figure inherits its primary-source limitation |
| `01_Research_Overview/Mentor_Meeting_Script.md` | 3–5 min spoken script with timing marks | same | New | `D09A655F4C2DA6968D44A03AB4D324CAB09AEE9FCB5E54CD60E39328F47727DD` | Script, not evidence |
| `01_Research_Overview/Proposed_Contribution_and_Research_Questions.md` | RQ/RQ1–RQ3, six-proposition separation, contribution table | manuscript §4.1–§4.2; screening report | New | `C7BE26C1AF5BE6956BC6F956A2B17DE29C67E4122B855285AD5806BE9B5147A3` | All contributions `PROPOSED`; no evidence of effect |
| `02_Main_Paper/ThreatWeave_Mentor_Draft_v4.tex` | Authoritative manuscript (byte-identical copy) | `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v4.tex` | **Copied** | `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234` | **NOT COMPILED**; author block placeholders; title block still says "draft v2" (cosmetic carry-forward) |
| `02_Main_Paper/manuscript_status.md` | Title/hash/static-checks/compilation status/risks | manuscript + static-check reports | New | `3B581DB15ADE6BF0B1C847332120329A10291BC4487BD922561BC887C776A314` | Static checks ≠ compilation |
| `02_Main_Paper/OVERLEAF_INSTRUCTIONS.md` | Exact compile steps + log/PDF inspection + outcome record | `final_compilation_report.md` §3 (updated for v4) | New | `1BE1D76339FA3803AE3DBBDCD5083AB56A380A56FF31C1BDD7B43CEE3E201BC0` | Instructions unexecuted; page estimate is not a verified count |
| `03_Presentation/ThreatWeave_Mentor_Presentation.pptx` | 10-slide mentor deck (incl. original architecture diagram) | generated locally from verified content via installed PowerPoint (COM) | New | `0394B18625697F69AA0251AF10C7D71D248F5C63E22761F71B9BE6347DF0B4B7` | Rendered but not visually proofread page-by-page; content inherits evidence labels |
| `03_Presentation/Presentation_Speaker_Notes.md` | Per-slide notes + honesty rules + timing | same sources as deck | New | `89F77BD2B2C0D41B8E927304D4E12A4CF81A7691F811138BA0843B26FAF8D1D4` | Notes, not evidence |
| `04_Evidence_and_Results/Claim_Evidence_Summary.md` | Claim-level evidence table with 5-class labels | `claim_evidence_traceability_matrix.md`, primary artifacts | New | `4220E27AB72F99A8B2E88816B73CDCA2ACFBF3C2605AEB12B63E704E40BF9689` | Lexical verification ≠ semantic entailment; all rows dated 2026-10-17 |
| `04_Evidence_and_Results/Numerical_Results_Summary.md` | Every manuscript number → primary source + denominators + correction history | `FINAL_ML_REPORT.md` §9–§10, `results.json`, `analysis_summary.json`, audits | New | `77D7B4BCD82E8B8D601D9946E018C94FFB05BC830D8E71E35C1764E17DFE06CE` | Transcription only; no recomputation (per-day table re-verified against §10 during packaging) |
| `04_Evidence_and_Results/Results_Limitations.md` | 18 numbered limitations (L1–L18) with evidence | audits + primary artifacts | New | `3CFA4F37C72E854647D001BCDA63EA7AE9E65E3C0BF8AA5D5E72F7BE0F519C6B` | Constraints on interpretation; removing any needs authorised change |
| `05_Literature_Review/Literature_Review_Summary.md` | Screening method, five-proposition outcome, gap rationale | `refinement_round/local_pdf_literature_screening.md` | New | `99BE3E39334A9402D46C7CC06074B9A3EFAF30CBD9653FBF02D1C2C6CBED3821` | Convenience sample; pages 1–3 + last 2 only; gap `PRELIMINARY` |
| `05_Literature_Review/Research_Gap_and_Novelty_Status.md` | Gap/novelty status + upgrade requirements + competing explanations | screening report; `RESEARCH_AUDIT.md` §1 | New | `4F5B00B5A5D0088BC8D80281E77B6C047FAFDE0D7BD1ED364DFEF216D4BB9F3A` | Novelty UNVERIFIED; no systematic search |
| `05_Literature_Review/Relevant_Papers_Index.md` | Curated index: 9 cited + 6 uncited, verified metadata, original paths | `C:\Users\Admin\Desktop\Refernce Papers\` (15 PDFs, read in place) | New (index only) | `8946D45F5AAA5A04BF6DC37D07D8A3E26B0E40C9F9CDEE899D4ABC1AAEB92A3B` | **PDFs not copied** (redistribution rights unestablished); extraction-limited findings |
| `06_Methodology_and_Validation/Proposed_Methodology.md` | Full proposed design with PROPOSED/PLANNED/BLOCKED labels | `DRAFT-A…E`, decision table, audits | New | `D9C7DC43A436EB326C344B50F7404FBF8101E2B2CD9436D47878AC53CD9E4B0D` | Design document; no step executed |
| `06_Methodology_and_Validation/Validation_Plan_and_Blockers.md` | Gated pipeline V1–V12 with exact blockers | register + gates + audits | New | `CDA38D6BBDB94A5994B246727146DACDA44BB61ECC3AC612E11BC53B8D2F1149` | Statuses dated 2026-10-17; re-verify before acting |
| `06_Methodology_and_Validation/Approval_Status.md` | Exact register state (re-read), authorised vs not | `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md` (read-only) | New | `BFFC4CDF9AFFE3560C964A7E0996F36ED0854FA4FA01F4304BE940F6E38D3F55` | Reproduction of register; register is authoritative |
| `07_Mentor_Checklist/Mentor_Review_Checklist.md` | 14-item review checklist with pre-filled statuses | audits + this package | New | `4F8E4939673661A34029D3819E3150E5364C78CEEA55928EDE3AAC84B52A656E` | Statuses dated; items marked DECISION/VERIFY |
| `07_Mentor_Checklist/Questions_for_Mentor.md` | Five headline questions with sub-questions | package content | New | `E2F476CDE92996A84717D846E4ED373F33E95B079FA37729E7AB686B4138D37B` | Deliberately unanswered |
| `07_Mentor_Checklist/Decisions_and_Action_Items.md` | Blank ruling form + open-decision list (D1–D9, A1–A3, milestone shortlist) | register + gates + audits | New | `C1184BD26909D4653015FDB6A3617546543213BAAFEB21CB6B7ADE25BB7524F3` | No decisions filled in |
| `08_Audit_and_Provenance/Source_Artifact_Manifest.md` | This manifest | — | New | *not self-embedded* (self-reference); hash reported in the session's final response | Invalid if this file is edited |
| `08_Audit_and_Provenance/Package_Integrity_Report.md` | Creation/copy/verification report | — | New | *written after hashing*; hash reported in the session's final response | Invalid if edited |

## 2. Repository sources consulted (read-only; none modified)

| Source | Role | Observed SHA-256 (2026-10-17) |
|---|---|---|
| `ThreatWeave_Mentor_Draft_v4.tex` | Authoritative manuscript | `34A4A51BF37FB171CDC61407D101316213CD3532DEF56AB95FD5B79D112DE234` |
| `ThreatWeave_Mentor_Draft_v3.tex` | Prior version (preserved) | `DFE7DB6D0BA70F09…` (unchanged, matches recorded `DFE7DB6D…304F`) |
| `ThreatWeave_Mentor_Draft_v2.tex` | Prior version (preserved) | `27021F4A8846510B…` (unchanged, matches recorded `27021F4A…C6C6`) |
| `PROJECT_STATE.md` | Authoritative file (consulted) | `F444BBC8536C2184…` |
| `IMPLEMENTATION_AUDIT.md` | Authoritative file (consulted) | `944F11AA20558893…` |
| `RESEARCH_AUDIT.md` | Authoritative file (consulted) | `89D39EFF3FDBCF7D…` |
| `DECISIONS_AND_GATES.md` | Authoritative file (consulted) | `CEB44D54947C62DE…` |
| `HANDOFF_LOG.md` | Authoritative file (consulted) | `AC5569BC26174358…` |
| `docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md` | Approval source of truth (re-read) | `A21ED7B4595F5E31…` |
| `reports/FINAL_ML_REPORT.md` | Pooled + per-day primary numbers | read-only |
| `data/processed/experiments/with_port/results.json` · `baseline_no_port/results.json` | Thresholds, PR-AUC/ROC-AUC | read-only |
| `data/processed/analysis/analysis_summary.json` | Validation F1 (`opB.val.f1`) | read-only |
| `paper_audit_2026-10-17/**` (rounds 1–3) | Traceability matrix, numerical audit, screening, diff/validation/compilation reports | read-only |
| `C:\Users\Admin\Desktop\Refernce Papers\*.pdf` (15) | Literature screening (read in place; **not copied**) | read-only |

## 3. Deliberate omissions (recorded per instructions)

- **No reference PDFs copied** into the package — redistribution rights for
  publisher versions are not established; the curated index preserves
  original paths instead.
- **No audit folders duplicated** — `paper_audit_2026-10-17/` (rounds 1–3,
  ~15 files) stays in the repository; this package cites and hashes them by
  path rather than copying, to avoid divergent copies.
- **No data, model artifacts, weights, datasets, or experiment outputs**
  copied (size and relevance); no credentials, `.env` files, API keys, or
  private environment files included.
- **No compiled PDF** — none exists (not compiled).
