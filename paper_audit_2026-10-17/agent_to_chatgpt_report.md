# Agent-to-ChatGPT Report — ThreatWeave Manuscript Audit

Audit date: 2026-10-17. Auditor mode: documentation-only, read-only.
No experiments, tests, downloads, model/API calls, annotations, threshold
changes, code edits, commits, staging, or approval changes were performed.

---

## 1. Executive summary

The repository contains exactly **one** ThreatWeave manuscript candidate:
`ThreatWeave_Mentor_Draft_v2.tex` (untracked, 54,153 bytes, SHA-256
`27021F4A8846510B3AC50B5DE5862628469BDE6B14FACBE37E6130BB5C13C6C6`).
All seven previously reported audit files exist and were hashed. Repository
HEAD matches the reported commit `e3f42256bb875e87be77b8064d6dc21a5a93b19e`;
tracked files are clean.

The manuscript is **structurally complete and internally consistent** by
static inspection (environments, braces, labels/refs, and a 19↔19
citation/bibliography match all check out), but it is **UNCOMPILED** (no LaTeX
engine exists on this machine and installation is out of scope). All
substantive numerical claims were re-traced to primary artifacts. The
previously reported detector pooling conflict is **analytically resolved**
(the `detector_eval_p18/report.md` "pooled test days" figure silently includes
the 421,760 validation rows; proven by exact arithmetic), but the defective
artifact itself remains uncorrected in the repository.

Two issues should be fixed before the draft is shared with the mentor:
(a) the E1-vs-E2 pooled table compares columns computed on **different row
sets** (1,384,922 vs 1,596,226 rows) without saying so; (b) the related-work
and gap sections do **not** account for the 15 local reference PDFs in
`C:\Users\Admin\Desktop\Refernce Papers\`, two of which appear, by filename,
to address uncertainty-guided claim verification and evidence-first RAG claim
repair — i.e., the closest known work to the proposed gap.

The central hypothesis remains **BLOCKED** exactly as recorded (no calibrated
risk signal, 0/42 adjudications, reviewer decision #5 PENDING, approval #10
conditional documentation-only, smoke BLOCKED on absent weights, 3 of 8
required day-clusters, real-LLM Track B not executed).

---

## 2. Repository branch and HEAD

- Branch: `feature/claim-verification`
- HEAD: `e3f42256bb875e87be77b8064d6dc21a5a93b19e` — **matches the reported hash**
- Last commit: `e3f4225 2026-10-14 17:58:51 +0530 docs(audit): establish shared project memory`
- Prior chain: `2dc68d1` → `69c1b36` → `0deb402` → `d0162ee` (unchanged)
- Note: `PROJECT_STATE.md:13` still records HEAD `2dc68d1…` — stale wording
  inside an authoritative file (pre-dates commit `e3f4225`); reported, **not**
  edited.

## 3. Working-tree status

`git status --porcelain=v1 -uall` — 9 untracked entries, **0 modified, 0 staged**:

- `ThreatWeave_Mentor_Draft_v2.tex` (new manuscript, never committed:
  `git log --all -- ThreatWeave_Mentor_Draft_v2.tex` is empty)
- `paper_audit_2026-10-17/` — 6 audit files (this report is the 7th)
- `frontend/public/Video/threatweave_demo_.mp4`, `frontend/test-results/.last-run.json`
  (pre-existing excluded assets)

Status was identical before and after the audit (read-only proof).

## 4. Audit files located and read

| File | Bytes | mtime | SHA-256 (first 16) | Status |
|---|---|---|---|---|
| `ThreatWeave_Mentor_Draft_v2.tex` | 54,153 | 2026-10-17 14:29:51 | `27021F4A8846510B` | untracked |
| `paper_audit_2026-10-17/claim_evidence_traceability_matrix.md` | 12,809 | 14:22:10 | `C363373F2605A7F1` | untracked |
| `paper_audit_2026-10-17/literature_verification_table.md` | 9,585 | 14:23:16 | `D52EC05C316DE3B6` | untracked |
| `paper_audit_2026-10-17/numerical_results_audit.md` | 7,608 | 14:22:10 | `915765FB32329771` | untracked |
| `paper_audit_2026-10-17/mentor_review_checklist.md` | 5,627 | 14:24:15 | `6BFD71F43A78F642` | untracked |
| `paper_audit_2026-10-17/completion_report.md` | 7,590 | 14:24:15 | `10C6A97AF27941BA` | untracked |
| `paper_audit_2026-10-17/compilation_report.md` | 4,038 | 14:30:34 | `B4310E62DE53F220` | untracked |
| `paper_audit_2026-10-17/agent_to_chatgpt_report.md` | created by this task | — | see §12 | untracked |

Authoritative records re-inspected (all tracked, all clean at HEAD, therefore
identical to their committed versions): `PROJECT_STATE.md`,
`IMPLEMENTATION_AUDIT.md`, `RESEARCH_AUDIT.md`, `DECISIONS_AND_GATES.md`,
`HANDOFF_LOG.md`, and the approval register
`docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md`.

Primary result artifacts re-inspected this session:
`reports/FINAL_ML_REPORT.md` (§7–§12), `docs/reliability/DETECTOR_EVALUATION_REPORT.md`,
`data/processed/analysis/detector_eval_p18/report.md`,
`data/processed/analysis/analysis_summary.json`,
`data/processed/experiments/{with_port,baseline_no_port}/results.json`,
`data/combined/MANIFEST.json`, `data/mitre/vectorstore/metadata.json`,
`backend/tests/fixtures/rag_benchmark_v{1,2}.json`, `rag_baseline_v{1,2}.json`,
`rag_label_review_v1.json`, `reports/llm_guard_eval/guard_eval_report_v1.json`,
`docs/reliability/{CLAIM_VERIFICATION,LLM_GUARD_EVALUATION_PROTOCOL,RAG_BENCHMARK_LABEL_AUDIT}.md`.

## 5. Manuscript candidates and version comparison

| Candidate | Where | Verdict |
|---|---|---|
| `ThreatWeave_Mentor_Draft_v2.tex` | repo root | **only** `.tex` in the repository; sole manuscript candidate |
| `ThreatWeave_Mentor_Draft.tex` | nowhere under `C:\Users\Admin\Desktop` | does not exist (recursive search; zero `.tex` files besides v2) |
| `.bib` files | none anywhere | manuscript uses an inline `thebibliography` |
| Generated PDF of the manuscript | none | no compile has ever run |
| Prior drafts (`.docx`/`.md` manuscript) | none ThreatWeave-related | `Documents\AI_FINAL.docx`, `SEM 4\SGP\Technical_paper…docx` are unrelated coursework |
| P0 backup tree `C:\Users\Admin\Desktop\threatweave-p0-20261013-235717\` | older snapshot | contains no `.tex` (backup predates the manuscript) |

No version competition exists: v2 is the first and only manuscript. It is
**untracked**, so it has no commit provenance — the hash below is the only
integrity anchor.

Profile of v2: 1,116 lines · ~6,463 words · 18 `\section` (14 numbered body
sections + References + 3 appendices) · 33 subsections · 9 tables · 0 figures ·
19 `\bibitem` · 28 `\cite` commands (35 key instances, 19 unique) · evidence
labels `[VERIFIED]`/`[DESCRIPTIVE ONLY]`/`[PRELIMINARY]`/`[UNSUPPORTED]`/
`[BLOCKED]` present throughout · incorporates the numerical-results audit
(§10.4 pooling conflict, §10.3 PortScan, §10.6/10.7 retrieval and guard
tables) and mirrors the literature-verification findings (§3 caveat at
lines 164–167).

## 6. Recommended manuscript

- **Path:** `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v2.tex`
- **SHA-256:** `27021F4A8846510B3AC50B5DE5862628469BDE6B14FACBE37E6130BB5C13C6C6`
- **Basis:** it is the only candidate; it is the newest artifact (mtime
  2026-10-17 14:29:51); it explicitly supersedes the non-existent v1; its
  claims map to the current audit set.

## 7. Evidence-to-claim findings

Classifications: VERIFIED / DESCRIPTIVE ONLY / PRELIMINARY / UNSUPPORTED /
BLOCKED. "Exact evidence" cites file and line/section.

| Claim | MS section | Evidence status | Supporting artifact | Exact evidence | Limitation | Required correction |
|---|---|---|---|---|---|---|
| E2 = `with_port`, 60 features; E1 = `baseline_no_port`, 59 features | §6.2, App. A | VERIFIED | `with_port/results.json`, `baseline_no_port/results.json`, `DECISIONS_AND_GATES.md` §1 | feature counts and experiment IDs in both records | runtime serves E2 only | none |
| Thresholds OP-A `0.5219193851693676` / OP-B `0.4878500998020172` (E2); `0.6576679754826764` / `0.48229628252383705` (E1) | §6.2 Table 2 | VERIFIED | experiment records + decision table | identical values in `results.json` and `DECISIONS_AND_GATES.md:13` | OP-B values exist only in sweep CSVs + code constant (no versioned provenance record) | open item: versioned OP-B record (documentation, owner-authorized) |
| Score = `-score_samples()`, larger = more anomalous, decision `score >= threshold` | §5 Workflow, §6.2, App. A | VERIFIED | `DECISIONS_AND_GATES.md:14`, `DETECTOR_EVALUATION_REPORT.md` §1 | "Decision: `score >= threshold`, verified in serving code and tests" | code not re-executed (read-only audit) | none |
| E2 pooled test OP-A: P 0.6265 / R 0.6262 / F1 0.6264 / FPR 0.1316; OP-B: 0.4959 / 0.7157 / 0.5858 / 0.2565 | §10.1 Table 3 | DESCRIPTIVE ONLY | `FINAL_ML_REPORT.md:137-151`, `DETECTOR_EVALUATION_REPORT.md:49-50`, `analysis_summary.json:545-553` | confusion TP 297,751 / FP 302,717 / FN 118,277 / TN 877,481 sums to 1,596,226 (test-only) | dominated by DoS/DDoS days; single 2017 lab dataset; no CIs | keep per-day table; add E1 row-set caveat (see below) |
| E1 pooled OP-A F1 0.0005; OP-B F1 0.6123 | §10.1 Table 3 | DESCRIPTIVE ONLY | `FINAL_ML_REPORT.md:139,149`; `analysis_summary.json:91-99` | E1 test_pooled counts sum to **1,384,922**, not 1,596,226 | E1 and E2 pooled columns are computed on **different row sets** (Wednesday 573,272 vs 602,393; PortScan 105,728 vs 204,927 per `FINAL_ML_REPORT.md:166,177`) | **add caveat at line 588** that the side-by-side columns are not matched rows |
| PortScan PR-AUC 0.0324 (no port) vs 0.5075 (with port) | §10.3 | DESCRIPTIVE ONLY | `baseline_no_port/results.json:398` = `0.03239951715552811`; `with_port/results.json:399` = `0.5074917439259481` | exact values from both experiment records | one partition of one dataset; threshold-free only; E2 thresholded recall 0.0083 (OP-A) / 0.1019 (OP-B) | none (wording already forbids generalization) |
| Splits: Monday train (502,981 benign), Tuesday validation, Wed–Fri test; dedup before split | §6.1 | VERIFIED | `MANIFEST.json:5` (`total_rows 2830743`, `duplicate_rows 403550`), `DETECTOR_EVALUATION_REPORT.md` §1, §6 | split lineage + pre-split dedup documented | idealized test set (removes train-test duplicates) | none |
| Retrieval baselines v1 P@5 0.2533 / R@5 0.6000 / MRR@5 0.5356 (17/15 cases); v2 0.2625 / 0.6250 / 0.5177 (25/16) | §10.6 Table 4 | PRELIMINARY | `rag_baseline_v1.json:642-652`, `rag_baseline_v2.json:826-836` | exact floats in fixtures; coverage 1.0 | synthetic, non-adjudicated labels; regression-tripwire status only | keep "synthetic" label (present) |
| Claim verifier: lexical baseline, no semantic entailment; verdict vocab + invariants; abstention states | §8 | VERIFIED (behavior) | `CLAIM_VERIFICATION.md` §3–§7 | "deterministic-lexical-v1 is a **baseline heuristic, not semantic proof**" | no accuracy claim possible; no annotations | none |
| Guard Track A: n_scored 55/57, unsafe-accept 0.0 [0, 0.0989], benign-reject 0.05 [0.0089, 0.2361], guard-reject 0.6545 | §10.7 Table 5 | DESCRIPTIVE ONLY | `guard_eval_report_v1.json:14-33` (`ci95 [0.0, 0.0989042…]`, `[0.008881…, 0.236135…]`), `track: A-synthetic-only` (line 1343) | interval method = Wilson, from `LLM_GUARD_EVALUATION_PROTOCOL.md:27,36,51` (not printed in the JSON) | synthetic fixture; zero observed ≠ safety proof | cite protocol for interval method (present in caption, line 687) |
| Real-LLM Track B status | §10.8 Table 6 | VERIFIED (BLOCKED) | `LLM_GUARD_TRACK_B_EVALUATION_P1_25.md:5` | "Readiness decision and evidence: BLOCKED" | — | none |
| Annotation/adjudication: 0/42 claim-evidence records; 0/25 retrieval label cases | §10.6, §10.8 | VERIFIED | `rag_label_review_v1.json` (42 records, all `pending`/`null`), `RAG_BENCHMARK_LABEL_AUDIT.md:101` | "Human review recorded: 0 of 25 unique cases (42 review records, all pending)" | blocks any reliability claim | none |
| Support-score calibration not established; 0.70/0.80/0.90 frozen, inactive; risk bands `unavailable` | §8.2 | VERIFIED (BLOCKED) | `CLAIM_VERIFICATION.md` §6–§7 | `support_score` always `None`; `require_score()` raises | calibration gated by approval #10 clause (g) | none |
| Confirmatory inference / cluster requirement | §9.4 | VERIFIED (BLOCKED) | `DECISIONS_AND_GATES.md:42` | "6 partitions / 3 day-clusters < 8-cluster rule" | no p-values, CIs, or effect sizes exist for detector results | none (none are manufactured) |
| Central hypothesis: calibrated detector-risk signal improves explanation reliability | Abstract, §2.2, §4.2 | BLOCKED | `RESEARCH_AUDIT.md` §4–§5, `CLAIM_VERIFICATION.md` §7 | no calibrated signal, no labels, policies gated | untested; framed as question only | never state/imply confirmation (currently compliant) |
| Research gap / novelty | §3, §4.1 | PRELIMINARY (and under-challenged) | `RESEARCH_AUDIT.md` §1 (literature review ABSENT) + 15 local PDFs in `C:\Users\Admin\Desktop\Refernce Papers\` | manuscript labels the gap PRELIMINARY "non-systematic" | local reference set not screened; two filenames suggest close prior work ("Uncertainty-guided claim-level verification with adaptive retrieval"; "Evidence-First RAG with Claim Repair for SOC Workflows") | **screen the local PDFs and re-state the gap before sharing** |
| Reproducibility: 92-test batch; 12/12 score reproduction; API == pipeline | §11.1 | PRELIMINARY (recorded) | `IMPLEMENTATION_AUDIT.md:37-41`, `DETECTOR_EVALUATION_REPORT.md` §1/§7 | recorded self-reported runs | not re-executed; full suite and E2E never run | keep "recorded" wording (present) |
| Operational integration / end-to-end | §5 Table 1 | VERIFIED (as behavior) / BLOCKED (as validation) | `IMPLEMENTATION_AUDIT.md` §2, §5 | verify endpoint has no UI caller; flags default false; "Do not claim production readiness" | no runtime claim for `/verify-claims`, no automated E2E, no Docker/CI | none (draft makes no readiness claim) |

## 8. Detector-metric conflict audit — RESOLVED (analytically)

Sources re-read this session:

1. `DETECTOR_EVALUATION_REPORT.md:49-50` (test-only, 6 files): OP-A
   TP 260,525 / FP 155,302 / TN 1,024,896 / FN 155,503 → P 0.6265, R 0.6262,
   **F1 0.6264**, FPR 0.1316; OP-B **F1 0.5858**, FPR 0.2565.
   Row sum = **1,596,226** ✔ (matches the stated test total).
2. `FINAL_ML_REPORT.md:137-151` — identical numbers, identical row counts.
3. `analysis_summary.json:545-553` (`test_pooled`, E2 OP-B) — identical
   counts and `f1 0.5858380160866349`; third independent agreement.
4. `detector_eval_p18/report.md:9-14` — labelled "pooled test days" but
   OP-A TP 260,527 / FP 202,537 / TN 1,390,269 / FN 164,653 → **F1 0.5866**;
   OP-B **F1 0.5401**. Row sum = **2,017,986**.

Arithmetic proof of the defect (no experiment run):
- ΔFN = 164,653 − 155,503 = **9,150**; ΔTP = +2 → Δattacks = **9,152**,
  exactly Tuesday's attack count (9,152).
- ΔFP = 202,537 − 155,302 = **47,235**; ΔTN = 1,390,269 − 1,024,896 =
  **365,373** → Δbenign = **412,608**.
- 9,152 + 412,608 = **421,760** = the recorded validation size
  (`DETECTOR_EVALUATION_REPORT.md:40`: "421,760 val + 1,596,226 test").

Conclusion: `detector_eval_p18/report.md` pools **validation + test** while
labelled "pooled test days". Its numbers are internally consistent; its label
is wrong. The manuscript (§10.4, lines 627–637) already uses the correct
test-only values and discloses the defect. **Status: conflict explained;
repository artifact still uncorrected (out of scope to modify here) — remains
an open documentation defect.**

PortScan PR-AUC leads confirmed exactly:
0.03239951715552811 (E1, `baseline_no_port/results.json:398`) vs
0.5074917439259481 (E2, `with_port/results.json:399`).

Additional finding (not in the earlier report): the E1/E2 pooled columns in
manuscript Table 3 rest on **different denominators** (E1 1,384,922 vs E2
1,596,226) — see §7 and §13-A1.

## 9. Literature and citation audit

- Total references: **19** (`\bibitem` keys: sharafaldin2018, buc zak→
  `buczak2016survey`, liu2008isolation, du2017deeplog, meng2019loganomaly,
  guo2021logbert, lewis2020rag, gao2023ragsurvey, es2023ragas, simoni2024morse,
  zhao2024cyberrag, min2023factscore, dhuliawala2023cove, manakul2023selfcheckgpt,
  wadden2020factfiction, maynez2020faithfulness, xiong2024uncertainty,
  guo2017calibration, mitreattack).
- Bibliographically verified (prior session, against Crossref/ACL/arXiv
  primary records): **19/19**. Breakdown: 8 DOI-verified via
  publisher records (sharafaldin, buc zak, liu, du, meng, guo2021, wadden,
  maynez); 5 arXiv-verified with venue stated in the source record
  (lewis, min, manakul, xiong, guo2017calibration); **5 preprint-only**
  (gao2023ragsurvey "Ongoing Work", es2023ragas venue unknown,
  simoni2024morse status unknown, zhao2024cyberrag acceptance only via arXiv
  comment, dhuliawala2023cove status unknown); 1 website reference
  (mitreattack — version not pinned, not re-fetched).
- Citations without bibliography entries: **0**. Bibliography entries never
  cited: **0** (28 `\cite`, 35 key instances, 19 unique ↔ 19 `\bibitem`).
- Duplicates: **0**. Placeholder/vague references: **0** (every entry carries
  a DOI or arXiv ID).
- **Bibliographic ≠ substantive:** metadata was verified, but full texts of
  cited papers were not read in this audit; the related-work sentences
  describe problem/method/contribution as recorded in primary metadata only.
- **Local literature not incorporated:** `C:\Users\Admin\Desktop\Refernce Papers\`
  contains **15 PDFs** (cybersecurity RAG, claim verification, alert
  enrichment, incident-timeline RAG, intrusion detection, etc.). Filename
  mapping: `CyberRAG.pdf` plausibly = cited `zhao2024cyberrag`; the other 14
  are uncited. Two are directly on-topic for the gap:
  `Uncertainty-guided claim-level verification with adaptive retrieval.pdf`
  and `Evidence-First_Retrieval_Augmented_Generation_with_Claim_Repair_for_Security_Operations_Center_Workflows.pdf`.
  **Limitation: this model cannot open PDFs (PDF input unsupported), so their
  contents were not verified.** The earlier statement "no source paper PDFs
  exist" was true only of the repository, not the Desktop.
- **Gap support:** the manuscript itself downgrades the gap to PRELIMINARY
  (§4.1, lines 276–288) — correct, and it must stay that way until the local
  PDF set is screened.

## 10. LaTeX static audit and compilation status

Status: **UNCOMPILED** — no engine present (pdflatex/latexmk/tectonic/
xelatex/lualatex/MiKTeX/TeX Live all absent; installation prohibited by task).
All results below are static source checks, not compiler output.

| Check | Result |
|---|---|
| Document class / packages | `article[11pt]` + `geometry`, `booktabs`, `array`, `amsmath`, `hyperref` — all standard Overleaf packages (lines 10–18) |
| `\begin`/`\end` balance | 28/28; per-environment counts all match (table 9/9, tabular 9/9, enumerate 3/3, itemize 3/3, quote 1/1, abstract 1/1, thebibliography 1/1, document 1/1) |
| Brace balance | `{` 441 = `}` 441 |
| Labels / refs | 16 labels, all unique; 8 `\ref` — **all resolve**; no duplicate labels; no undefined refs |
| Citations | 28 `\cite`, 19 unique keys ↔ 19 `\bibitem` — **0 unresolved, 0 uncited** |
| Special characters | no unescaped `%` (mid-line), no unescaped `#` (only macro params lines 20–21), `ATT\&CK` escaped (lines 260, 330, 362), `_` only inside math/`\texttt` |
| Graphics/external files | none (`\includegraphics` absent; no `.bib`, no `\input`/`\include`) |
| Table column/row consistency | all 9 tables: header column count matches every row (checked `lcc`, `lrrrrr`, `lcccc`, `lll`, 4×`p{}`-specs) |
| Likely formatting risks | (a) appendix table lines 1049–1093: long unbreakable `\pth{...}` paths inside `p{7.6cm}` columns (e.g., line 1060 65-char path, lines 1063, 1065, 1067) → overfull boxes/column overflow; (b) caption line 714 carries a 65-char monospace path (fits full width, low risk); (c) wide `p{}` tables (lines 245, 322, 719, 1053) total 13.2–15.2 cm vs ~16.5 cm text width — acceptable but dense |
| Should compile on Overleaf? | **Expected yes** (static evidence only): no known error-class construct; verify via pdfLaTeX per `compilation_report.md` |

Suggested fixes (NOT applied; manuscript left untouched):
1. Redefine `\pth` (line 21) to a breakable form, e.g. `\newcommand{\pth}[1]{\url{#1}}`
   (hyperref already loads `url`), to remove the appendix overflow risk at
   lines 1056–1074.
2. After the first Overleaf compile, review the log for overfull boxes in
   tables at lines 245, 322, 719, 1053.

## 11. Mentor-readiness ratings

| # | Dimension | Rating | Justification |
|---|---|---|---|
| 1 | Research question clarity | READY WITH CAVEATS | RQ/RQ1–RQ3 explicit and consistently labelled BLOCKED/DESCRIPTIVE; depends on a calibration step that does not yet exist |
| 2 | Literature review quality | NEEDS REVISION | no systematic search; 15 local reference PDFs unincorporated (2 apparently close works), PDF contents unread; related work rests on metadata only |
| 3 | Novelty defensibility | NEEDS REVISION | no novelty claim is made (good), but the §4.1 gap statement cannot be defended until the local reference set — including uncertainty-guided claim verification and SOC claim-repair RAG titles — is screened |
| 4 | Methodological reproducibility | READY WITH CAVEATS | frozen configs, thresholds, split lineage and metric definitions documented with artifact paths; OP-B provenance record missing; no code/environment appendix |
| 5 | Experimental evidence quality | READY WITH CAVEATS | all numbers traced to primary artifacts and honestly labelled DESCRIPTIVE ONLY/PRELIMINARY; evidence itself is single-dataset and synthetic-fixture level (by design) |
| 6 | Statistical validity | BLOCKED | no CIs/p-values/effect sizes exist for detector results; 8-cluster rule unmet (3 day-clusters); manuscript correctly reports none, but confirmatory claims are impossible |
| 7 | Citation integrity | READY WITH CAVEATS | 19/19 resolved, 0 dup, 0 placeholders; 5 preprint-only, several venues rest on arXiv comments, ATT&CK version unpinned, full texts not read |
| 8 | Evidence-to-claim traceability | READY | 29-claim matrix + 28-item numerical audit; every in-text label maps to an artifact |
| 9 | LaTeX structure | READY WITH CAVEATS | static checks clean (env/brace/label/cite balance); UNCOMPILED; minor table-overflow risks |
| 10 | Ethical & approval compliance | READY | documentation-only work; all gates restated accurately; no gated activity performed or implied |

**Ready for mentor review:** **YES, with caveats** — shareable as a
documentation-stage draft once Priority-A fixes (§13) are applied or
explicitly flagged to the mentor. It is structurally complete and
evidence-honest; it is not a completed study.

**Ready for publication submission:** **NO.** Blocked by the untested
hypothesis, missing human adjudication (0/42), pending reviewer decision #5,
absent score calibration, unmet cluster rule, unexecuted real-LLM Track B,
unscreened local literature, unresolved repository pooling defect, and an
unverified (uncompiled) LaTeX build.

## 12. Scientific blockers and approval gates (current, re-verified)

- Approval **#5** — PENDING (no second reviewer; fallback not activated).
- Approval **#10** — CONDITIONAL, documentation-only (clauses a–g: no
  acquisition; isolated offline smoke only; no code/detector/threshold
  changes; sha256 pinning; fail→BLOCKED; success→feasibility only; score /
  agreement / pilot / calibration / confirmatory stay gated).
- Approval **#7** — candidate selected, SMOKE BLOCKED (weights absent;
  model acquisition not authorized).
- Approvals #1–#4, #6, #8, #9 — approved (register, unchanged at HEAD).
- Claim–evidence annotations 0/42; retrieval label adjudication 0/25
  (DI-001 open).
- 8-cluster confirmatory rule unmet (6 partitions / 3 day-clusters).
- Support-score/risk calibration not established; risk bands `unavailable`.
- Real-LLM Track B not executed (readiness BLOCKED).
- OP-B threshold provenance record missing (values frozen, no change).
- `detector_eval_p18/report.md` mislabelled pooling still present.

## 13. Prioritized corrections

**Priority A — essential before mentor review (documentation-only, permitted):**
1. **A1 — E1/E2 row-set caveat.** At `ThreatWeave_Mentor_Draft_v2.tex:588`
   add that Table 3's E1 and E2 columns rest on different denominators
   (E1 pooled n = 1,384,922 vs E2 n = 1,596,226; per-day totals differ in
   `FINAL_ML_REPORT.md:166` vs `:177`) and are therefore not a matched-pair
   comparison.
2. **A2 — Screen the local literature set.** Reconcile §3 (lines 164–272) and
   §4.1 (lines 276–288) with the 15 PDFs in `C:\Users\Admin\Desktop\Refernce
   Papers\`, especially the uncertainty-guided claim-verification and
   evidence-first SOC claim-repair titles; keep the gap marked PRELIMINARY
   until then, and add one sentence stating the local set is unscreened.
3. **A3 — Precision nit.** Line 611 prints Tuesday validation PR-AUC as
   `0.0400`; source is `0.0397295…` (`with_port/results.json:177`), reported as
   `0.040` in `DETECTOR_EVALUATION_REPORT.md:67` → print `0.0397` or `0.040`.
4. **A4 — Compile once on Overleaf** (pdfLaTeX, single file) and review the
   log for the table-overflow risks at lines 245/322/719/1049–1093; optional
   `\pth`→`\url` redefinition (line 21).

**Priority B — later research tasks (gated or out of scope tonight):**
reconcile/correct `detector_eval_p18/report.md`; versioned OP-B threshold
record; adjudicate 42 label records; resolve approval #5; define and validate
the support score on separated calibration data; authorize and run the
bounded NLI smoke; execute Track B; systematic literature search with a
recorded eligibility protocol; satisfy the 8-cluster rule before any
confirmatory comparison.

## 14. Exact paths for follow-up

- Manuscript: `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v2.tex`
- Audit folder: `C:\Users\Admin\Desktop\demo\paper_audit_2026-10-17\`
  (`claim_evidence_traceability_matrix.md`, `literature_verification_table.md`,
  `numerical_results_audit.md`, `mentor_review_checklist.md`,
  `completion_report.md`, `compilation_report.md`, this report)
- Authoritative records: `C:\Users\Admin\Desktop\demo\{PROJECT_STATE,IMPLEMENTATION_AUDIT,RESEARCH_AUDIT,DECISIONS_AND_GATES,HANDOFF_LOG}.md`
  and `docs\reliability\claim-evidence-annotation\APPROVAL-REGISTER.md`
- Detector conflict artifacts: `docs\reliability\DETECTOR_EVALUATION_REPORT.md`,
  `reports\FINAL_ML_REPORT.md`, `data\processed\analysis\detector_eval_p18\report.md`,
  `data\processed\analysis\analysis_summary.json`
- Detector records: `data\processed\experiments\with_port\results.json`,
  `data\processed\experiments\baseline_no_port\results.json`
- Retrieval/guard: `backend\tests\fixtures\rag_benchmark_v{1,2}.json`,
  `rag_baseline_v{1,2}.json`, `rag_label_review_v1.json`,
  `reports\llm_guard_eval\guard_eval_report_v1.json`
- Unscreed local literature: `C:\Users\Admin\Desktop\Refernce Papers\` (15 PDFs)

---

## PASTE THIS SUMMARY INTO CHATGPT

**ThreatWeave manuscript audit — 2026-10-17 (documentation-only, read-only).**

Repository: `C:\Users\Admin\Desktop\demo`, branch `feature/claim-verification`,
HEAD `e3f42256bb875e87be77b8064d6dc21a5a93b19e` (verified, matches report);
tracked files clean, 9 untracked paths (new manuscript + 6 audit files + 2
pre-existing asset dirs). Nothing was staged, committed, modified, or run.

**Authoritative manuscript:** `C:\Users\Admin\Desktop\demo\ThreatWeave_Mentor_Draft_v2.tex`
— the only `.tex`/manuscript in the repository (v1 never existed; no `.bib`;
no generated PDF). SHA-256:
`27021F4A8846510B3AC50B5DE5862628469BDE6B14FACBE37E6130BB5C13C6C6`
(54,153 B, 1,116 lines, ~6,463 words, 18 sections incl. References + 3
appendices, 9 tables, 0 figures, untracked/never committed).

**Structure & LaTeX:** static audit clean — 28/28 environments balanced,
braces 441/441, 16 unique labels, all 8 `\ref` resolve, 28 `\cite` (19 unique
keys) ↔ 19 `\bibitem` with 0 unresolved/0 uncited/0 duplicates, no unescaped
`%`/`#`, `ATT\&CK` escaped, no external graphics or `.bib`. Status:
**UNCOMPILED** — no LaTeX engine exists on the machine (installation was out
of scope); likely formatting risks: unbreakable `\texttt` paths in the
appendix table (lines 1049–1093) and wide `p{}` tables (lines 245, 322, 719).

**Evidence:** every headline number re-traced to primary artifacts —
E2 `with_port` 60 feats / E1 59 feats; thresholds OP-A `0.5219193851693676`,
OP-B `0.4878500998020172` (E1: `0.6576679754826764` / `0.48229628252383705`);
score `-score_samples()`, decision `score >= threshold` (all VERIFIED).
E2 test-only pooled OP-A P 0.6265 / R 0.6262 / F1 0.6264 / FPR 0.1316 and
OP-B F1 0.5858 / FPR 0.2565 confirmed by three independent sources
(`FINAL_ML_REPORT.md:137-151`, `DETECTOR_EVALUATION_REPORT.md:49-50`,
`analysis_summary.json:545-553`) — DESCRIPTIVE ONLY.
PortScan PR-AUC exactly 0.03239951715552811 (E1) vs 0.5074917439259481 (E2).
Retrieval v1 P@5 0.2533/R@5 0.6000/MRR@5 0.5356 (17/15 cases), v2
0.2625/0.6250/0.5177 (25/16), labels synthetic, 0/42 adjudicated — PRELIMINARY.
Guard Track A: n=55/57, unsafe-accept 0.0 [0, 0.0989], benign-reject
0.05 [0.0089, 0.2361], Wilson intervals (method from
`LLM_GUARD_EVALUATION_PROTOCOL.md`, not the JSON) — DESCRIPTIVE ONLY, synthetic.

**Detector conflict RESOLVED analytically (no rerun):**
`detector_eval_p18/report.md` ("pooled test days", 2,017,986 rows, F1
0.5866/0.5401) silently includes validation: ΔFN+ΔTP = 9,152 attacks and
ΔFP+ΔTN = 412,608 benign = 421,760 = the recorded validation size, so its
pooled set = 1,596,226 test + 421,760 val. Test-only values are correct; the
manuscript already uses them and discloses the defect (§10.4, lines 627–637).
The defective artifact itself remains uncorrected in the repository.

**New finding:** manuscript Table 3 (lines 569–583) puts E1 and E2 pooled
columns side by side although E1's pooled denominator is 1,384,922 rows vs
E2's 1,596,226 (per-day totals differ: Wednesday 573,272 vs 602,393;
PortScan 105,728 vs 204,927) — the columns are not a matched comparison; a
caveat at line 588 is required.

**Literature:** 19 references, 19/19 bibliographically verified (8
DOI/publisher, 5 arXiv-with-venue, **5 preprint-only**, 1 website); 0
unresolved citations, 0 uncited entries, 0 placeholders. But: cited full
texts were not read, and 15 local reference PDFs exist in
`C:\Users\Admin\Desktop\Refernce Papers\` that are **not** reflected in the
bibliography — two titles are directly on-point for the research gap
("Uncertainty-guided claim-level verification with adaptive retrieval" and
"Evidence-First RAG with Claim Repair for SOC Workflows"). PDF contents could
not be verified (PDF input unsupported by the auditing model). The gap claim
must remain PRELIMINARY (as §4.1 currently states) until that set is screened.

**Blockers/gates (unchanged, re-verified):** approval #5 PENDING; #10
conditional documentation-only; #7 smoke BLOCKED (weights absent, acquisition
unauthorized); annotations 0/42; retrieval labels 0/25; 8-cluster rule unmet
(3 day-clusters); support-score calibration not established; real-LLM Track B
not executed; OP-B provenance record missing. Central hypothesis (calibrated
detector-risk signal improves explanation reliability) remains **BLOCKED and
untested** — the draft correctly presents it only as a framing question.

**Readiness:** mentor review = **YES with caveats** (apply Priority-A fixes
first); publication submission = **NO**. Ratings: RQ clarity READY WITH
CAVEATS; literature review NEEDS REVISION; novelty defensibility NEEDS
REVISION; methodology reproducibility READY WITH CAVEATS; evidence quality
READY WITH CAVEATS; statistical validity BLOCKED; citation integrity READY
WITH CAVEATS; traceability READY; LaTeX structure READY WITH CAVEATS
(UNCOMPILED); approval compliance READY.

**Next steps:** (A1) add the E1/E2 row-set caveat at line 588; (A2) screen the
15 local PDFs and re-state the gap in §3/§4.1; (A3) fix Tuesday PR-AUC
precision at line 611 (0.0400 → 0.0397/0.040); (A4) compile the single .tex
on Overleaf with pdfLaTeX and inspect the log; (B, gated) adjudicate 42
labels, resolve #5, version the OP-B record, correct `detector_eval_p18/report.md`,
calibrate a support score under explicit approval, then Track B and the
preregistered policy comparison.

Audit outputs: `C:\Users\Admin\Desktop\demo\paper_audit_2026-10-17\`
(matrix, literature table, numerical audit, checklist, completion report,
compilation report, this report). No experiments, tests, downloads,
annotations, model calls, commits, or approval changes occurred.
