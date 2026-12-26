# THREATWEAVE_INCIDENT_ANALYSIS_PAPER_AUDIT.md

**Documentation-only literature audit — no experiments, annotations, model runs, threshold changes, or approval changes were performed.**
Date of audit: 2026-10-24 · Auditor context: repository `C:\Users\Admin\Desktop\demo`, branch `feature/claim-verification` @ `2dc68d1de068f984e315fc58d3a0f969896ecee4`.
Status of this file: **saved to the local repository root** (project-attached, untracked, no commit made or authorized).

---

## 1. Executive summary

- **Target paper identified:** Cadet, Singh, Mamania, Koh, Fitts, Van Bruggen, Boboila, Chin, and Oprea (2026), *Retrieval-Augmented LLMs for Security Incident Analysis* — **arXiv:2603.18196**, version 3 (4 May 2026), published at the ACM Conference on AI and Agentic Systems (CAIS 2026). The identification is driven by the "17 scenarios" + incident-analysis + LLM + arXiv-v3 search clues, all of which were verified against the original arXiv record and the full text of v3.
- **One discovery clue was contradicted by the project records:** the prompt describes the paper as "already referenced in the project's literature comparison matrix." No literature comparison matrix exists in this repository (`RESEARCH_AUDIT.md` §1 records the literature review as ABSENT), and the target paper appears **nowhere** in any project record (grep for `Cadet`, `Dartmouth`, `Oprea`, `2603.18196`, `Security Incident Analysis`, `Retrieval-Augmented LLMs` → zero matches). The related clue "previously identified as missing from the manuscript patch" is **confirmed**: the paper is absent from the manuscript's 28-entry bibliography and from the 15-PDF local screening corpus.
- **Second candidate considered and rejected:** GenDFIR (Loumachi, Ghanem, Ferrag; arXiv:2409.02572 / *Computers* 2025, 14, 67). It is an incident-analysis LLM paper, but it is **already cited** in the manuscript (`loumachi2025timeline`), so it cannot be the paper "missing from the manuscript patch," and its published version contains no "17 scenarios" figure (local PDF full-text check). Its arXiv v3 (25 Sep 2024) carries a different title ("…Through Rule-Based AI and Large Language Models"). See §2.
- **Main technical finding:** the target paper evaluates RAG-based forensic question-answering and attack reconstruction over SIEM logs with an 8-model cost/performance comparison, a retrieval-depth (`k`) ablation, and no-RAG/Suricata-only baselines. It has **no upstream learned detector, no detector-risk conditioning, no claim-level verification stage, no verification-pass control, and only prompt-level abstention**. Its citations to evidence chunks are self-reported by the model and are measured only as a soft "multi-chunk cite rate."
- **Novelty verdict:** **Gap needs narrowing** (§12). The paper does not contradict ThreatWeave's specific gap (calibrated detector-risk-conditioned explanation policy, evaluated at matched cost against retrieval-quality and answer-uncertainty policies with adjudicated claim-support outcomes), but it establishes that **retrieval-depth sensitivity and cost accounting for incident-analysis recall** are no longer untouched territory. Any broad wording of the ThreatWeave gap must be narrowed accordingly.
- **Scope discipline:** nothing was downloaded to the workspace beyond read-only web retrieval of source documents; no code, data, thresholds, approvals, audit history, `.tex`, or `.bib` files were modified. The canonical manuscript was **not** touched.

---

## 2. Discovery trail and target-paper identification

### 2.1 Project-state recovery (per mandatory procedure §2.1)

| File | Key content relevant to this audit |
|---|---|
| `PROJECT_STATE.md` | Literature/manuscript row explicitly marked "ABSENT (literature, paper)"; 5 audit files untracked; gates summarized |
| `RESEARCH_AUDIT.md` | §1: **"Literature review — ABSENT"** — no matrix, no `.bib`/`.tex` for the research paper, no PRISMA record; novelty claims UNVERIFIED. §4: Track B unexecuted, policies unevaluated. §5: 0/42 annotations, register #5 PENDING, 3 day-clusters < 8-cluster rule. §6: manuscript was 0% at audit time |
| `DECISIONS_AND_GATES.md` | Frozen detector decisions (E2 `with_port`, 60 feats, OP-A `0.521919…`; E1 59 feats; `-score_samples()`), lexical verifier default-off, gates: no acquisition/inference/annotation/confirmatory analysis without authorization |
| `HANDOFF_LOG.md` | Latest entries: 2026-10-14 memory-system setup (the 5 audit files created); no literature-related session recorded |
| `IMPLEMENTATION_AUDIT.md` | Verify surface = `POST /verify-claims`, deterministic lexical v1, default 503, no UI caller — confirms current verifier baseline is lexical |

Cross-checks performed:

- **"17 scenarios" phrase in project records:** grep for `17 scenarios` / `seventeen scenarios` / `comparison matrix` over the whole repository → **no match for a paper**. The only "17" near "scenario" in project files is ThreatWeave's own RAG benchmark ("17 shared scenarios" in `docs/reliability/RAG_HUMAN_ADJUDICATION_GUIDE.md`) — unrelated to any paper.
- **Literature artifacts that do exist:** `ThreatWeave_Mentor_Draft_v2/v3/v4.tex` (manuscript with §3 "Related Work and Critical Comparison" and comparison table `tab:related`), `MENTOR_REVIEW_PACKAGE/05_Literature_Review/` (3 files), `paper_audit_2026-10-17/literature_verification_table.md`, `paper_audit_2026-10-17/refinement_round/local_pdf_literature_screening.md`, `paper_audit_2026-10-17/refinement_round/manuscript_diff_summary.md`, `MENTOR_REVIEW_PACKAGE/05_Literature_Review/Relevant_Papers_Index.md` (15 local PDFs in `C:\Users\Admin\Desktop\Refernce Papers\`).
- **No `.bib` file exists anywhere** (`glob **/*.bib` → 0). The manuscript uses inline `\bibitem`s (28 entries).
- **"Literature comparison matrix":** the closest objects are (a) the manuscript's `tab:related` table (`ThreatWeave_Mentor_Draft_v4.tex:312-346`) and (b) `Relevant_Papers_Index.md`. Neither contains the target paper.

### 2.2 Candidate identification

| Clue (from prompt; treated as unverified search hints) | GenDFIR (Loumachi et al.) | Cadet et al. (target) |
|---|---|---|
| Incident-analysis / network-forensics paper involving LLMs | Partially (DFIR *timeline* analysis) | Yes (security incident analysis over network/IDS/auth logs) |
| In the project's literature comparison matrix | Contradicted (not in matrix either — no matrix exists) | Contradicted (absent from all project records) |
| arXiv v3 discusses 17 scenarios | Unverified for v3; published version contains no "17 scenarios" (local PDF full-text regex check, 0 hits near '17') | **Verified** (v3 abstract, §5, §6, Table 8: 17 malware scenarios) |
| Missing from the manuscript patch | Contradicted — cited as `loumachi2025timeline` in v2/v3/v4 | **Confirmed** — not in the 28-key bibliography, not in the 15-PDF screening |
| "Closest related work" designation | Designated closest elsewhere is Fernández Saura et al. 2026 (per `Literature_Review_Summary.md` §3) — applies to both candidates equally | Same caveat |

**Decision:** Cadet et al. (arXiv:2603.18196) is selected as the target because it is the only candidate satisfying the two discriminating clues (arXiv **v3** + **17 scenarios**, and **absent from the manuscript**). The "already referenced in the matrix" clue is **reported as contradicted**, not silently dropped. Per §2.6 of the prompt: no residual multi-candidate ambiguity remains for the discriminating clues; the designations "closest related work" and "referenced in a matrix" could not be confirmed against project records because **those records do not exist** — this is reported here rather than papered over.

---

## 3. Bibliographic identity

| Field | Value | Verification status |
|---|---|---|
| Exact title | *Retrieval-Augmented LLMs for Security Incident Analysis* | **Verified** (arXiv abs v3, v1; full-text header of HTML v3) |
| Authors (published order) | 1. Xavier Cadet (Dartmouth College), 2. Aditya Vikram Singh (Northeastern University), 3. Harsh Vijay Mamania (Northeastern University), 4. Edward Koh (Dartmouth College), 5. Alex Fitts (PUNCH Cyber Analytics), 6. Dirk Van Bruggen (PUNCH Cyber Analytics), 7. Simona Boboila (Northeastern University), 8. Peter Chin (Dartmouth College), 9. Alina Oprea (Northeastern University) | **Verified** (arXiv abs page + HTML v3 title block with affiliations; note: the arXiv abs page lists "Harsh Mamania", the v3 title block says "Harsh Vijay Mamania") |
| Year / venue / status | 2026; ACM Conference on AI and Agentic Systems (CAIS 2026), San Jose, CA, USA; peer-reviewed proceedings paper | **Partially verified** — arXiv comment field ("In ACM Conference on AI and Agentic Systems, CAIS 2026, San Jose, CA, USA") and the official artifact README both state CAIS 2026; ACM DL direct fetch returned HTTP 403 (blocked), so the publisher page itself was not inspected |
| DOI (publisher) | 10.1145/3786335.3813136; pages 103–123; ACM DL record published 26 May 2026 | **Partially verified** — from the indexed ACM Digital Library record retrieved via search (title/authors/venue/pages/DOI consistent); not confirmed by direct publisher-page inspection |
| DOI (arXiv/DataCite) | 10.48550/arXiv.2603.18196 | **Verified** (arXiv abs page) |
| Official publisher page | `https://dl.acm.org/doi/10.1145/3786335.3813136` | **Partially verified** (access blocked at audit time) |
| arXiv identifier | arXiv:2603.18196 [cs.CR]; cs.AI cross-list; CC BY 4.0 | **Verified** |
| arXiv version history | v1: 18 Mar 2026 18:45:56 UTC (63 KB); v2: 20 Mar 2026 14:29:57 UTC (63 KB); v3: 4 May 2026 14:42:23 UTC (94 KB), current/latest | **Verified** (submission-history block on abs page) |
| Exact v3 link | `https://arxiv.org/abs/2603.18196v3` · PDF `https://arxiv.org/pdf/2603.18196v3` · HTML `https://arxiv.org/html/2603.18196v3` | **Verified** (HTML v3 opened and read in full for this audit) |
| Funding | DARPA, contract W912CG23C0031 (Acknowledgements, v3) | **Verified** (v3 §Acknowledgements) |
| Artifact repository | `https://github.com/neu-nds2/llm-sec-incident-analysis` (MIT license; code + 17 pre-extracted scenarios + scoring tools + `REPRODUCIBILITY.md`) | **Verified** (repository opened; structure and scenario list read) |
| Artifact DOI | Zenodo DOI 10.5281/zenodo.19895153 (README badge + suggested BibTeX `doi` field) | **Unverified** — Zenodo record not opened; also note the README's suggested BibTeX places the **artifact** DOI in the `doi` field of a `@inproceedings` entry, which would be a metadata error if copied literally |

### Differences between arXiv v3 and earlier versions / published version

| Aspect | v1 (18 Mar 2026) | v3 (4 May 2026) | Published (CAIS '26, per indexed ACM record) |
|---|---|---|---|
| LLM providers evaluated | **5** | **8** | 8 (abstract identical to v3) |
| Malware scenarios | **4** | **17** | 17 |
| Headline recall | Claude/DeepSeek **100% across all four scenarios** | Claude **94%**, DeepSeek **89%**, Llama 81%, Cisco 71%, GPT 64–69% across 17 scenarios | Same as v3 (abstract) |
| AD attack-step detection | 100% precision, **82% recall** | 100% precision, **up to 96% recall** | 100% precision, up to 96% |
| Evidence | v1 abstract (fetched directly) | v3 abstract + full text (fetched directly) | Abstract text via indexed ACM record; **full-text comparison not performed (ACM DL blocked)** |

**Critical audit note:** the "17 scenarios" figure is a **v3-and-later fact**. Any number copied from v1 (4 scenarios, 100% recall, 82% AD recall) would be wrong for the current and published version. Conversely, the published-version full text was not compared line-by-line with v3 (§4).

---

## 4. Source and version audit

| Source | What was inspected | Depth |
|---|---|---|
| arXiv abs page `2603.18196` | metadata, abstract, comments, full submission history | Full page |
| arXiv abs page `2603.18196v1` | v1 abstract + history | Full page |
| **arXiv HTML v3** `arxiv.org/html/2603.18196v3` | **entire document: §1–§9, references, Appendices A–K** (read in full, ~3,541 extracted lines) | **Full-text review** |
| arXiv abs page `2409.02572` (GenDFIR, disambiguation) | metadata, v1–v4 history, v3 title change | Full page |
| Local PDF `Advancing Cyber Incident Timeline Analysis…pdf` (Computers 2025, 14, 67) | title page (authors, DOI, dates), full-text search for "17 … scenario" (0 hits) | Targeted full-text search + first page |
| GitHub `neu-nds2/llm-sec-incident-analysis` | README (scenario list, quick start, parameters, citation), repo structure | Full README |
| ACM DL `10.1145/3786335.3813136` | **direct fetch failed (403)**; only indexed record available via search | Metadata-only (partial) |
| Project records (5 audit files, manuscript v2/v3/v4, mentor package, `paper_audit_2026-10-17/*`, `Relevant_Papers_Index.md`, local-PDF screening) | full reads and greps | Full / targeted |

**Differences between arXiv v3 and the published version:** verified only at the abstract level (published abstract matches v3's claims: 17 scenarios, 94%/89%, AD 100%/96%, CAIS 2026). **The published full text was not inspected** (access denied at audit time); equivalence of sections, tables, and appendix content between v3 and the proceedings version is therefore **Unverified**. Treat v3 figures as v3 figures.

---

## 5. Research problem and methodology

### 5.1 Problem and motivation (author statements, v3 §1)

- Problem: SOC incident investigation requires synthesizing evidence across IDS alerts, network telemetry, and endpoint/authentication logs; analyst capacity cannot keep pace with alert volume; existing detection yields "classifications or rankings, not the narrative reconstruction that incident responders require" (§1, author quote).
- Application domain: Security Operations Center incident investigation — forensic question-answering and attack-sequence reconstruction over heterogeneous security logs.
- Research questions (v3 §5, author-stated): RQ1 feasibility of a RAG system on security incident analysis; RQ2 model comparison (performance/latency/cost); RQ3 effect of retrieved-chunk count `k`; RQ4 necessity of RAG preprocessing vs raw logs; RQ5 alignment of generated defense recommendations with expert actions.
- Shortcomings of prior work targeted: alert-level triage/classification rather than end-to-end incident analysis; context-window limits on raw logs; hallucination and opacity of LLMs addressed by grounding on retrieved evidence (§1–§2).
- Operational setting assumed: an existing SIEM (implemented on Security Onion / Elasticsearch exposing a query API), a known network topology supplied as prompt context, analysis at defined time intervals, sub-minute-to-minutes latency budget (§4.1, §7.4).

*Reviewer interpretation (distinct from authors' claims):* the paper is a systems-and-evaluation paper, not a reliability-methodology paper — its dependent variable is indicator-level recall/precision of answers against reference sets, not explanation reliability per se.

### 5.2 Methodology and architecture (v3 §3–§4)

Pipeline as implemented:

1. **Inputs:** raw SIEM logs (Suricata alerts, Zeek connection records, Windows/Kerberos authentication events) for 17 PCAP-based malware-traffic scenarios, plus one controlled Active Directory red-team exercise (§6, §7).
2. **Security Context Extraction (§4.2):** a **rule-based** library of IOC extraction queries (Elasticsearch API), each tagged with MITRE ATT&CK techniques (AD library: 9 query types; malware library: 6 techniques; Appendix J: together 16 of ~200 Enterprise techniques), paired with aggregators that compress thousands of events into ranked patterns. *This is deterministic query selection — there is no learned detector, no anomaly score, and no classifier confidence anywhere in the pipeline.*
3. **Embedding/index (§4.3):** outputs split into semantically meaningful chunks (aggregation results), embedded with **all-mpnet-base-v2**, indexed in **FAISS** (cosine similarity), serialized to disk (build once per dataset).
4. **Retrieval (§4.3, §5):** per question, top-`k` chunks by vector similarity; **default k = 7**, static per run; hyperparameters temperature 0.1, max output tokens 4000.
5. **LLM analysis (§4.3, Appendix B):** single call per question with a structured prompt: analyst role → forensic question → grounding instruction ("Answer with specific evidence (IPs, timestamps, hostnames) or state 'Not found in provided data' if insufficient") → mandatory two-line output `FINAL ANSWER = […]` and `CITED CHUNKS = [filenames]` (self-reported chunk attribution, "Do not invent filenames") → network context → retrieved chunks tagged with source filenames.
6. **Output (§4.3):** structured incident report: per-question findings with evidence and source-file attribution, summary section, and reproducibility metadata (provider, chunk count, retrieval settings, timing).
7. **Evaluation scorer (§5):** exact/set overlap between parsed answer sets and reference indicator sets → precision, recall (set-valued questions get proportional partial credit); AD task scored per attack step against a manually extracted reference timeline.

**Distinctions the audit must preserve (per prompt §4C):**

| Signal | Present in target paper? |
|---|---|
| Rule-based event selection | **Yes** — the IOC query library (deterministic filters + aggregations) |
| Classifier confidence / anomaly score | **No** — no learned detector exists in the pipeline |
| LLM uncertainty estimate | **No** — none elicited or reported |
| Retrieval quality measurement | Offline `k`-sweep affects recall, but retrieval quality itself is not scored (no relevance labels) |
| Evidence-support / claim-entailment score | **No** — no claim decomposition or entailment checking |
| Detector-risk-conditioned retrieval | **No — absolutely not attributable to this paper** (`k` is a static hyperparameter swept offline; nothing in §3–§4 or Appendices conditions retrieval on a risk signal) |

Human oversight: none in the loop — outputs are machine-scored; no analyst-in-the-loop protocol is described.

---

## 6. Dataset and scenario audit

| Item | Reported value | Source location | Verification status | Caveat |
|---|---|---|---|---|
| Malware-traffic scenarios | **17** scenarios (Table 8 lists 17 rows) | v3 §5–§6, Table 8, Appendix A | **Verified** (v3 full text; row count confirmed in Table 8) | v1 had only 4 — do not mix versions |
| Scenario sources | Malware-Traffic-Analysis.net (8), Unit 42 Wireshark Quizzes (4), SANS ISC contests (5) | v3 §6, Appendix A; corroborated by artifact README (8+4+5=17) | **Verified** (two independent sources consistent) | Public, curated — not a random sample of real incidents |
| Data type / provenance | Real publicly available PCAPs + Security Onion log exports (Suricata/Zeek/Windows events) | v3 §6, Appendix A | **Verified** (author statements) | PCAP→SIEM ingestion pipeline not independently reproduced here |
| Total volume | 321 MB PCAPs; **94,948** log events | v3 §6; Appendix A "Total" row (94,948) | **Verified** (author-stated; per-scenario log counts sum consistent with total in Table 8) | Not independently recomputed from raw data |
| Forensic questions | **129** across 17 scenarios | v3 §6 | **Verified** (author-stated) | Per-scenario questionnaires are scenario-tailored; released in code (Appendix D), not enumerated in the paper |
| Reference indicators | **218** | v3 §6 | **Verified** (author-stated) | Reference sets are **non-exhaustive by design** (§5 author statement) |
| Multi-chunk set-valued questions | **42 of 129** | v3 §6.2 | **Verified** (author-stated) | Basis of the "structural recall" denominator |
| AD scenario | 1 controlled red-team exercise (Metasploit → ESC1 cert abuse → Kerberos forgery → PSExec → SCADA SSH), 3 five-minute windows (15:30–35, 15:35–40, 15:40–46), reference steps R = 11 / 8 / 7 (26 total) | v3 §7, Table 6 | **Verified** (author statements) | **n = 1 attack, 1 environment, 1 team**; reference "manually extracted through exhaustive log review" by the authors |
| AD defense reference | Blue-team actions per window (RC, RK, RD, RP, DU) | v3 §7.3, Table 7 | **Verified** | Scoring applies **two author-defined semantic-equivalence rules** (isolate≈restart DC; disable≈reset password) — inflates apparent coverage relative to literal matching |
| Train/val/test splits | **None** — zero-shot prompting, no training | v3 §5 | **Verified** (no training described anywhere in the paper) | No learned components to split |
| Evaluation protocol | Recall primarily (malware), P/R (AD); baselines: no-RAG (1 scenario), Suricata-only (1 scenario); `k`-ablation; cost model | v3 §5–§6.5 | **Verified** | Baselines run on **fake_auth only** (n=1 of 17 scenarios) |
| Models | Claude Sonnet 4; DeepSeek V3; GPT-4; GPT-4o; GPT-5-mini; GPT-5.2; Llama 3.1:70b (Ollama); Cisco Foundation-Sec-8B | v3 §5 | **Verified** | No dated API versions/snapshots; GPT-4 price replaced by GPT-4.1 price (Table 5 footnote) |
| Inference settings | temperature 0.1; max output tokens 4000; k=7 default; prompt limit 60,000 chars (failure-mode section mentions 20K→60K change) | v3 §5, §8 | **Verified** | Prompt-limit change mid-evaluation indicates configuration iteration on the evaluated data |
| Hardware | Not specified in the paper (local models "GPU deployment"); repo README: ≥16 GB VRAM for Cisco 8B | v3 §5; artifact README | **Partially verified** | Paper itself reports no hardware |
| Human evaluators / IAA | **None for generated outputs**; references from published expert solutions (external) and author manual extraction (AD); no inter-rater agreement reported anywhere | v3 §5, §6, §7 | **Verified (absence)** — full text and Appendices contain no human-rating study or κ | Distinguish: expert-authored *reference solutions* ≠ human evaluation of *model outputs* |
| Reproducibility artifacts | GitHub repo with query library, RAG pipeline, evaluation scripts, pre-extracted results, 17 scenario configs, `REPRODUCIBILITY.md`, `paper_results.md`; Zenodo DOI (README badge) | v3 §1 footnote 1; repo verified live | **Verified** (repository exists and contains the claimed directories) | Contents beyond the README (e.g., exact pre-computed reports) not exhaustively inspected |

---

## 7. Metrics and results verification

All values below are **author-reported unless marked otherwise**, from **arXiv v3**.

### 7.1 Metrics definitions (v3 §5)

| Metric | Definition per paper | Denominator |
|---|---|---|
| Precision / Recall (answer sets) | \|A∩R\|/\|A\| and \|A∩R\|/\|R\| over parsed indicator sets; single-value questions scored binary; set-valued get proportional partial credit | Reference indicator sets (218 indicators; 129 questions) |
| Recall (malware, headline) | Macro-average of per-scenario recall | 17 scenarios |
| Structural recall ("hard") | Recall on the 42 set-valued questions whose reference indicators span ≥2 chunks | 42 multi-chunk questions |
| Multi-chunk cite rate ("soft") | Fraction of set-valued answers whose **self-reported** `CITED CHUNKS` span ≥2 chunks | set-valued answers |
| AD attack-step recall/precision | Matched steps vs manually extracted reference steps per 5-min window | R = 11/8/7 steps |
| Defense recommendation P/R | Matches vs Blue-team actions per window, after **two semantic-equivalence rules** | Table 7 rows |
| Cost per analysis | `N_calls × (T_in/1e6·P_in + T_out/1e6·P_out)` with **assumed** N=8, T_in=3000, T_out=400 | — |
| Latency | avg time/scenario and per/question | — |

### 7.2 Reported results (selected, with auditor checks)

| Claim | Value | Location | Type | Auditor check | Limitation |
|---|---|---|---|---|---|
| Best average recall | Claude Sonnet 4 **94%**, DeepSeek V3 **89%** across 17 scenarios | §6.1 Table 1, abstract | Author-reported | **My recomputation of Table 1's Claude column = 1604/17 = 94.35% → rounds to 94 ✓; DeepSeek = 1516/17 = 89.2% ✓** | Macro-average over 17 curated scenarios; **no confidence intervals anywhere in the paper** |
| Local deployment recall | Llama 3.1:70b **81%**, Cisco Foundation-Sec-8B **71%**; GPT variants 64–69% | §6.1 Table 1 | Author-reported | Column averages internally consistent (macro) | Model-version snapshots (e.g., Ollama digest) not pinned in paper |
| Context-size ablation | k=1: Claude 39% vs GPT 46%; k=7: Claude 94% vs GPT 67%; k=14 plateau/slight decline | §6.3 Table 3 | Author-reported | Internally consistent; same 17 scenarios × 8 LLMs | `k` swept **statically per run**; not adaptive, not conditioned on any signal |
| No-RAG baseline | fake_auth: RAG 100% vs no-RAG 50% (Claude/DeepSeek); no-RAG sees 0.6–4.3% of 3,694 logs | §6.4 Table 4 | Author-reported | Consistent with stated context limits | **n = 1 scenario**; sliding-window alternative estimated (24×8=192 calls) but not run |
| Suricata-only baseline | **40% recall** on fake_auth, different failure mode | §6.4 (text) | Author-reported | Arithmetic not checkable (no table) | n = 1 scenario |
| AD attack-step detection | Claude/DeepSeek **96%** recall at **100% precision**; range 46–96% across 8 LLMs | §7.1 Table 6, abstract | Author-reported | 11+8+6 = 25 of 26 reference steps = 96.15% ✓ | n = 1 attack; precision 100% on a 3-window single exercise; **no CI** |
| Defense recommendations | Claude **89% recall / 76% precision** avg over 3 windows | §7.3 Table 7 | Author-reported | Recall (1+1+0.667)/3 = 88.9% ✓; precision (0.6+1+0.667)/3 = 75.6% ≈ 76% ✓ (macro) | Two author-applied semantic-equivalence scoring rules; n = 3 windows |
| Cost | DeepSeek **$0.008**/analysis vs Claude **$0.12** → **15×** cheaper; 1,000/day ≈ $240 vs $3,600/month | §6.5 Table 5, abstract | Author-reported, **model-based estimate** | 0.12/0.008 = 15 ✓; monthly figures consistent with 30 days ✓; derived from **assumed** token counts, not billing records | Token sizes assumed (3000/400); GPU cost excluded for local models; GPT-4 price is a substitute (GPT-4.1) |
| Latency | 100 s (Claude) to 376 s (Cisco) per scenario; AD window < 2 min for slowest model | §6.5 Table 5, §7.4 | Author-reported | — | Single-run timing methodology not described |
| Cross-source integration | Claude structural recall 89% / multi-chunk cite 95%; GPTs 47–53% / 31–38% | §6.2 Table 2 | Author-reported | — | Cite rate is **self-reported by the model** — not verified against actual chunk content; labeled "hard"/"soft" by the authors themselves |
| Precision (set-valued) | Aggregate Claude 107/141, DeepSeek 90/120 TP/predicted | Appendix H | Author-reported | — | Authors concede true precision "may be higher than reported"; parsing adjustment for sentence-form answers is ad hoc |

### 7.3 Claim checks requested by the prompt

| Previously circulated claim | Status in target paper v3 |
|---|---|
| "17 scenarios evaluation" | **Verified for v3 only** (v1: 4 scenarios) |
| "Timeline or incident-report accuracy" | The paper reports **answer-indicator recall/precision** and **attack-step recall** — there is no "report accuracy" or "timeline accuracy" metric as such; do not relabel |
| "Relevance or factual correctness" | Neither term is a metric in this paper; correct names are precision/recall over indicator sets |
| "Exact-match performance" | Single-value questions are scored as exact/binary matches (§5); set-valued get partial credit — if cited, say "exact match for single-value questions, proportional credit for set-valued questions" |
| "Comparisons against baselines" | Verified: no-RAG and Suricata-only baselines exist but **only on one of 17 scenarios** |
| "Generalization beyond evaluated scenarios" | **Not established** — no held-out generalization claim is made for the query library; the authors state the query library "was developed iteratively for the evaluated attack types" (§4.2) |

---

## 8. Evidence-grounding and claim-verification audit

| Capability | Status in target paper | Evidence |
|---|---|---|
| Evidence retrieval | **Implemented and central** | §4.2–§4.3 (query extraction → embedding → FAISS top-k) |
| Source attribution / citation generation | **Implemented**; measured only as a **self-reported** "multi-chunk cite rate" (soft metric) | Appendix B prompt (`CITED CHUNKS = …`); §6.2 Table 2; Appendix E commentary |
| Evidence coverage | **Not measured** (no coverage metric over claims) | Absent from §5 metric list |
| Claim-level entailment / support verification | **Absent** — no claim decomposition, no NLI, no checker, no second pass; one LLM call per question (`N_calls = 8` for 8 questions) | §4.3, §5; no verification component in architecture |
| Contradiction detection | **Absent** | Not present in paper |
| Factual correctness evaluation | **Answer-set correctness only** (indicator precision/recall vs reference answers) | §5 |
| Abstention when evidence insufficient | **Prompt-level instruction only** ("Not found in provided data"); observed qualitatively (Claude answers "Not found" at k=1, §6.3); **no abstention policy, no abstention-rate metric** | Appendix B; §6.3 |
| Human adjudication of outputs | **Absent** — no human evaluation of generated answers; references are expert-published solutions (malware) or author-extracted (AD); no κ | §5–§7; no human-eval section anywhere in v3 |

**Bottom line (§4F of prompt):** the paper provides evidence retrieval and self-attributed citations; it does **not** check generated claims against retrieved evidence. Providing `CITED CHUNKS` does not establish that the cited chunk entails the answer — and the paper never claims otherwise. The authors' own framing ("grounding LLM responses … enabling evidence-based reasoning that analysts can verify," §4.3) places verification on the human analyst, outside the evaluated system.

---

## 9. Strengths and limitations

### Strengths (evidence-backed)

1. **Real, public, expert-sourced evaluation material** — 17 PCAP-based scenarios from three established challenge sources with published solutions (§6); transparent scenario table (Table 8).
2. **Honest ablations** — `k`-sweep (Table 3), no-RAG and Suricata-only baselines (Table 4), failure-mode taxonomy with concrete remediation (§8).
3. **Cost-aware model comparison** across cloud and local deployments, including security-specialized vs general models (§6.5, Figure 2).
4. **Reproducibility artifacts** — code, query library, per-scenario configs, pre-computed reports released (§1 footnote; repository verified live).
5. **Version transparency** — v3 substantially expanded evaluation (4 → 17 scenarios, 5 → 8 models) rather than restating v1's rosier numbers.

### Limitations acknowledged by the authors

1. Query library scope: 16 of ~200 ATT&CK Enterprise techniques; coverage tied to available data sources (Appendix J).
2. Query-library development was "iterative… for the evaluated attack types" (§4.2) — acknowledged non-independence between tool and evaluation.
3. Failure modes split into query coverage / retrieval size limits / LLM reasoning, with architectural fixes (§8).
4. Window size must be tuned to threat characteristics; latency should be judged against response time, not attack time (§7.4).
5. Reference sets are non-exhaustive, so reported precision may understate true precision (Appendix H).

### Additional concerns identified by this reviewer (not the authors')

1. **No claim-level verification of any kind** — the system cannot detect its own unsupported statements; citations are self-reported and unvalidated.
2. **Baseline coverage is thin** — no-RAG and Suricata-only on 1 scenario of 17; no comparison against alternative context-construction strategies.
3. **Evaluation-tool iteration on evaluated data** — prompt limits raised (20K→60K) and question wording amended *after* observing errors (§8) risks overfitting the harness to the benchmark; no held-out scenario set remains.
4. **AD evidence base is a single exercise (n = 1)** with an author-built reference; 100% precision claims rest on 26 reference steps.
5. **No uncertainty quantification** — no CIs, no repeated runs, no significance tests anywhere in the paper.
6. **Cost figures are estimates** from assumed token counts, not measured billing.

---

## 10. Threats to validity (reviewer assessment)

| Threat type | Assessment | Evidence status |
|---|---|---|
| Internal validity | Moderate: metrics are deterministic scorer outputs over fixed artifacts, but prompt/query iteration during evaluation (§8) and the two equivalence rules in defense scoring (§7.3) introduce researcher degrees of freedom | **Partially verified** (author-described, not independently re-run) |
| Construct validity | Recall over indicator sets is a **proxy** for incident-analysis usefulness; "multi-chunk cite rate" does not measure grounding correctness (self-reported); defense-recommendation recall is shaped by equivalence rules | **Verified** as a design property of the metrics |
| External validity | Weak by construction: 17 curated public challenge scenarios + 1 lab AD exercise; the authors limit scope (§4.2, Appendix J) | **Verified** (author statements + reviewer judgment) |
| Dataset representativeness / independence | Scenarios are independent challenges from 3 sources, but multi-host scenarios bundle 3 machines / 5+ malware families; scenario difficulty varies by log volume (Table 8) | **Partially verified** |
| Baseline adequacy | No-RAG/Suricata-only on n=1; no head-to-head with other security-RAG systems (no comparison to CyberRAG/AgCyRAG at system level) | **Verified** (absence in paper) |
| Metric suitability | Recall primary is justified by non-exhaustive references (§5) but makes cross-model recall partly a measure of answer-set breadth; precision reported only for set-valued subset | **Verified** (author reasoning recorded) |
| Leakage / circularity | Reference answers come from the same public challenge solutions used to design questions; queries were validated "against known attack data" (§4.2) — possible alignment between extraction queries and reference indicators | **Partially verified** (reviewer concern; paper acknowledges iterative development) |
| Human evaluation quality | **No human evaluation of outputs exists** — neither strong nor weak to assess; reference construction by authors (AD) has no IAA | **Verified (absence)** |
| Reproducibility | Strong relative to peers (artifacts released); API model versions unpinned, hardware unreported | **Partially verified** |
| Cost / latency / scalability | Cost model documented; per-scenario processing 100–376 s; retrieval index built once; no scaling study beyond the evaluated corpus | **Partially verified** |
| Security & privacy considerations | Not discussed beyond deployment modality (cloud vs local) and data-governance rationale for local models (§6.1); no threat model against poisoned/ manipulated logs or prompt injection | **Verified (absence)** |

---

## 11. ThreatWeave comparison matrix

Context rechecked against current audit files: CICIDS2017 + E2 `with_port` 60-feat Isolation Forest (OP-A `0.521919…`), E1 `baseline_no_port` reference, `-score_samples()` higher=more anomalous (`DECISIONS_AND_GATES.md` §1); lexical verifier default-off (`IMPLEMENTATION_AUDIT.md` §2); 0/42 labels, 3 day-clusters < 8-cluster rule, Track B unexecuted (`RESEARCH_AUDIT.md` §4–5); research question = exploratory/descriptive estimation of risk-conditioned retrieval depth / verification passes / abstention vs policy C at matched cost (`DRAFT-E` framing per `RESEARCH_AUDIT.md` header).

| Dimension | Target paper (Cadet et al., v3) | ThreatWeave (current recorded state) | Existing prior art (screened) | Implication for novelty | Evidence status |
|---|---|---|---|---|---|
| Application domain | SOC incident analysis over SIEM logs (PCAP-derived + AD) | Network intrusion detection → grounded incident explanations (CICIDS2017 flows → MITRE RAG → LLM) | EFIR, CyberRAG, CloudTrail RAG, GenDFIR adjacent | Strongly overlapping domain (incident explanation/analysis) | Verified both sides |
| Detection mechanism | **None** (rule-based IOC query library; no learned detector) | Frozen Isolation Forest (E2), unsupervised anomaly score | Fernández Saura: detector-gated LLM triage (CICIDS2017) | Target paper has no detector at all — no competition on the detector axis | Verified |
| Detector-risk conditioning | **Absent** | **Proposed (BLOCKED)** — condition explanation policy on calibrated detector-risk signal | Fernández Saura (threshold-gated triage), CyberFluxAI (action gating) — partial precedents | **Core differentiator survives this paper** | Verified / BLOCKED |
| Retrieval-depth control | `k` fixed per run; offline sweep k∈{1,3,5,7,14} → recall curve (Table 3) | Retrieval depth is one of the three policy axes to be estimated (evidence-only policy C = baseline) | SENTINEL-QA swept k∈{1,3,5} in cybersecurity QA | **Overlap:** retrieval-depth sensitivity is now demonstrated in the same application domain — narrow any claim that "nobody studies retrieval depth effects here" | Verified (paper) |
| Verification-pass control | **Absent** (single LLM call per question) | Proposed (BLOCKED) — verification passes as policy axis; current verifier lexical-v1, default-off | EFIR (claim verification + repair), VICTOR (entropy-guided passes) | Differentiator survives; precedent exists elsewhere | Verified |
| Claim-level evidence support | **Absent** (answer-set scoring + self-reported citations only) | Not established either — lexical heuristic "not semantic proof", no validated support score, 0/42 adjudicated | EFIR: 300-claim annotation, acc 0.91, κ=0.692 | Neither system has validated claim-support; ThreatWeave must not imply otherwise | Verified |
| Abstention | Prompt-level "Not found" instruction only; no policy, no metric | Implemented abstention states (6 states) in the verify surface, unvalidated, default-off | VICTOR: evaluated abstention | ThreatWeave's abstention exists architecturally but is unvalidated — architectural novelty only, not performance novelty | Verified |
| Human evaluation | **None** on outputs | **Incomplete**: 0/42 claim-evidence labels; reviewer #5 PENDING | EFIR (300 claims, κ), GenDFIR (human eval) | Both lag EFIR; ThreatWeave cannot claim evaluation superiority | Verified |
| Reliability metrics | Indicator recall/precision; structural recall; soft cite rate | Planned E3 metric list; retrieval P@5/R@5/MRR@5 (synthetic, regression-tripwire only) | SENTINEL-QA: grounding⊥correctness; Ragas-style metrics | Target paper's metrics ≠ explanation reliability; ThreatWeave's outcome measure (adjudicated claim-support) remains unevaluated everywhere in screened set | Verified |
| Matched-cost comparison | Cost-per-analysis reported per model; cost-vs-recall plot; **no policy comparison at matched cost** | Proposed (planned, not run) — compare policies at matched cost | (none in screened set) | "Matched cost" as a *comparison design* still unaddressed, though cost accounting itself now has a precedent in this domain | Verified (paper) / Planned (TW) |
| Dataset & scenario diversity | 17 public PCAP scenarios (3 sources) + 1 AD exercise | CICIDS2017 only (1 lab dataset, 5 days); RAG bench 25 synthetic scenarios, 0 adjudicated | GenDFIR: synthetic incident events; CloudTrail: 200 events | Target paper has materially broader scenario diversity than ThreatWeave's recorded evaluation base | Verified |
| Experimental maturity | 8 models × 17 scenarios × k-sweep × baselines; artifacts released; peer-reviewed proceedings | Descriptive detector metrics only; 0 confirmatory analyses; policies gated; Track B unexecuted | Fernández Saura (full detection metrics); EFIR (ablation) | ThreatWeave's **experimental maturity is strictly behind** this paper — do not imply otherwise in the manuscript | Verified |
| Operational deployment evidence | None (paper claims feasibility/latency only; no live-SOC deployment) | None (research prototype; production readiness explicitly not claimed) | CyberFluxAI (prototype, not live-SOC validated); Singh et al. (analyst-usage study) | Neither deployed; deployment evidence remains open in the field | Verified |

**Overall comparison verdict:** ThreatWeave has *more policy components* than the target paper, but fewer experiments, no annotations, and no validated outcome measure. Component count is not evidence of novelty or superiority.

---

## 12. Research-gap and novelty verdict

Answering §6's nine questions explicitly:

1. **What does the target paper establish?** That a RAG pipeline over rule-based SIEM queries can answer forensic questions over 17 public malware scenarios with macro-recall up to 94% (v3), that retrieval depth `k` strongly and non-monotonically mediates recall (Table 3), that RAG preprocessing beats raw-log feeding on a single scenario, and that model choice drives cost/latency/recall trade-offs (8 configurations). Artifact-level reproducibility is provided.
2. **Overlap with ThreatWeave?** Domain overlap (incident explanation/analysis from security logs), component overlap (RAG over a security knowledge index, source-file attribution in outputs, cost accounting, retrieval-depth as a hyperparameter). No overlap on detector-risk conditioning, verification passes, claim-level support, or abstention policy.
3. **Which ThreatWeave capabilities are already established elsewhere?** Retrieval depth sensitivity (this paper + SENTINEL-QA); uncertainty-guided verification/abstention (VICTOR); claim verification + repair with human adjudication (EFIR); detector-confidence gating of LLM+RAG (Fernández Saura); action gating with faithfulness scores (CyberFluxAI). Every ThreatWeave *component* class has precedent.
4. **Does it evaluate detector-risk-conditioned retrieval/verification/abstention?** **No.** None of the three exists in its pipeline (§5.2).
5. **Does it isolate such controls with suitable baselines?** Not applicable for risk conditioning (absent); it does isolate `k` (ablation) and RAG (no-RAG baseline, n=1).
6. **Does it measure incident-explanation reliability at matched cost?** **No.** It reports cost and answer recall jointly, but never compares *policies* at matched cost and never measures claim-level reliability.
7. **What is genuinely unaddressed by this paper?** Calibrated detector-risk-conditioned explanation policy; claim-level evidence-support verification; abstention as an evaluated policy; adjudicated claim–evidence outcomes; matched-cost policy comparison; any learned detector upstream.
8. **Effect on the proposed ThreatWeave gap:** it **refines/narrows** it — two of the three proposed policy axes (retrieval depth; cost-awareness) now have demonstrated precedent *within incident analysis*, so a broad gap statement ("nobody studies how retrieval depth or cost affects incident-analysis performance") would be **contradicted** by this paper. The *calibrated-detector-risk × claim-support-reliability* combination remains unevidenced.
9. **Additional related work to check before any novelty claim:** (a) the six screened-but-uncited papers (S1–S6) if not re-screened at full text; (b) AgCyRAG, GraphRAG-for-network-security, LogLLM/LogPrompt (cited by Cadet et al. but not screened by ThreatWeave); (c) a systematic search is still absent (`RESEARCH_AUDIT.md` §1) — this paper was found by targeted search, not systematic retrieval.

### Verdict: **Gap needs narrowing**

**Reasoning:** the specific P5-style gap ("calibrated detector-risk signal conditions the explanation policy; reliability compared against retrieval-quality and answer-uncertainty policies at matched cost under adjudicated labels") is **not** addressed or contradicted by Cadet et al. However, adjacent phrasings are now unsafe: retrieval-depth effects on incident-analysis performance (this paper's Table 3) and cost-per-analysis accounting in the same application domain are established, and an LLM-based incident-analysis benchmark with public artifacts now exists. The gap statement must be narrowed from "nobody evaluates how much retrieval/verification affects incident explanations" to the detector-risk-conditioned, claim-level, matched-cost, adjudicated formulation — and it remains **PRELIMINARY/UNVERIFIED** because the literature search is still non-systematic (`Research_Gap_and_Novelty_Status.md` §2).

**What would change the verdict:**
- To *Contradicted*: evidence (anywhere) that a calibrated upstream detector score has been shown to improve adjudicated claim-level explanation reliability vs retrieval/uncertainty policies — nothing in this paper.
- To *Gap remains plausible but unproven*: a systematic search (PRISMA, databases, eligibility) that finds no work combining detector-score conditioning with claim-level reliability at matched cost.
- To *Insufficient evidence*: discovery that the local screening or this identification missed further close work (always possible given the convenience sample).

---

## 13. Proposed manuscript paragraph

> **PROPOSED — NOT INSERTED** (canonical `ThreatWeave_Mentor_Draft_v4.tex` was not modified by this audit.)

```latex
Retrieval-augmented incident analysis has recently been evaluated end-to-end:
Cadet et al.~\cite{cadet2026ragllm} build a forensic question-answering and
attack-reconstruction system that reduces SIEM logs (Suricata alerts, Zeek
connections, authentication events) through a rule-based, MITRE
ATT\&CK-tagged query library, retrieves aggregated chunks by embedding
similarity, and prompts eight LLM configurations to answer forensic
questions. Across 17 public malware-traffic scenarios they report macro
recall of up to 94\%, and a retrieval-depth ablation shows that recall is
strongly sensitive to the number of retrieved chunks ($k$), while no-RAG
and alerts-only baselines fail for different reasons (context limits vs.
missing data sources). The work also quantifies per-analysis cost across
cloud and local models. Two scope qualifications matter for the present
paper: their upstream filtering is a fixed rule-based query library rather
than a learned detector score, and evaluation is scored at the level of
answer-indicator overlap against published reference solutions, with no
claim-level verification stage, no abstention policy, and no human
adjudication of generated outputs. Our research question is complementary
rather than competitive: we ask whether a \emph{calibrated detector-risk}
signal should condition retrieval depth, verification passes, and
abstention in incident explanations, evaluated as claim-level reliability
at matched cost against retrieval-quality and answer-uncertainty policies
--- a comparison neither \cite{cadet2026ragllm} nor the works in
Section~\ref{sec:localscreen} perform, and one our current protocols
(\textsc{Draft-E}) define but have not yet executed (\evid{BLOCKED}).
```

**Integration requirements satisfied:** correct citation; verified objective/method only; only v3-verified evaluation details; explicit relationship to evidence-grounded incident explanation; precise contrast with the ThreatWeave research question; scope qualification (no detector, no claim verification); no superiority claims; no fabricated metrics; **no implication that Cadet et al. use detector-risk conditioning**; **no claim that ThreatWeave has results** (BLOCKED marker retained).

---

## 14. Proposed BibTeX entry

```bibtex
@inproceedings{cadet2026ragllm,
  author    = {Cadet, Xavier and Singh, Aditya Vikram and Mamania, Harsh and
               Koh, Edward and Fitts, Alex and Van Bruggen, Dirk and
               Boboila, Simona and Chin, Peter and Oprea, Alina},
  title     = {Retrieval-Augmented {LLMs} for Security Incident Analysis},
  booktitle = {Proceedings of the ACM Conference on AI and Agentic Systems
               (CAIS '26)},
  year      = {2026},
  pages     = {103--123},
  doi       = {10.1145/3786335.3813136},
  note      = {arXiv:2603.18196. Also at
               \url{https://github.com/neu-nds2/llm-sec-incident-analysis}}
}
```

- **Citation key recommendation:** `cadet2026ragllm` (matches the official artifact README's suggested key — reduces cross-artifact mismatch; no collision with existing keys: manuscript keys checked, `*rag*` keys currently in use are `lewis2020rag`, `gao2023ragsurvey`, `zhao2024cyberrag`, `simoni2024morse`).
- **Verification notes:** title/authors/year/venue — **Verified** (arXiv v3 + artifact README). `pages 103--123` and `doi 10.1145/3786335.3813136` — **Partially verified** (indexed ACM DL record only; direct publisher page returned 403 during the audit). Do **not** copy the artifact README's `doi = {10.5281/zenodo.19895153}` — that is the *artifact* DOI, not the paper DOI.

---

## 15. Claims that remain unverified

| ID | Claim | Why unverified | Safe wording |
|---|---|---|---|
| U1 | Published CAIS version is content-identical to arXiv v3 | ACM DL inaccessible (403); only abstract compared | "arXiv v3 reports…" / "the CAIS '26 abstract states…" |
| U2 | ACM DOI `10.1145/3786335.3813136` and pages `103–123` | From indexed ACM record, not direct publisher inspection | Cite DOI with "as recorded in the ACM Digital Library entry" until re-checked |
| U3 | 94,948 log events / 321 MB / 218 indicators | Author-stated; raw data not re-ingested by auditor | "The paper reports…" |
| U4 | Zenodo artifact DOI `10.5281/zenodo.19895153` | Record not opened | Omit or mark "per artifact README" |
| U5 | v1→v3 scenario expansion beyond abstracts (v2 content) | v2 HTML not inspected (63 KB, same size as v1) | "v1's abstract covers 4 scenarios; v3 covers 17" |
| U6 | Exact full per-scenario questionnaires (129 questions) | Released in code repo, not enumerated in paper; repo contents not exhaustively inspected | "129 questions as reported in §6" |
| U7 | Whether the published version retains all v3 appendices/tables | Same as U1 | Cite v3 explicitly for all table numbers |
| U8 | "Closest related work" / "referenced in the matrix" premise | No matrix exists in project records | State plainly: identified via the 17-scenario + arXiv-v3 + absent-from-manuscript clues |

---

## 16. Approval gates and blocked follow-up activities

Inspected `DECISIONS_AND_GATES.md` (§3–§4) before listing these. **This audit performed none of the following**; each remains prohibited without separate explicit authorization:

1. ❌ Acquiring model weights (DeBERTa/NLI or otherwise — register #10 clause (a)).
2. ❌ Running model inference or smoke tests (#7 smoke BLOCKED; weights absent).
3. ❌ Any new experiment, benchmark rerun, or Track B execution.
4. ❌ Human annotation or adjudication (#5 PENDING; 0/42 unchanged).
5. ❌ Activating or recalibrating verification thresholds (0.70/0.80/0.90 frozen-as-data, never active).
6. ❌ Modifying application code, `.env`, `.gitignore`, detectors, thresholds, or experimental artifacts.
7. ❌ Confirmatory statistical analysis (8-cluster rule unmet: 3 day-clusters; no registered preregistration).
8. ❌ Changing approval records or rewriting audit history.
9. ❌ Editing the canonical manuscript (`ThreatWeave_Mentor_Draft_v*.tex`) or any `.bib`/`.tex` — **not done**; the proposed paragraph (§13) and BibTeX (§14) are proposals only.

**Authorized activity performed:** writing this new report file only. Follow-up that *would* require authorization: inserting the paragraph into the manuscript (owner/mentor decision), resolving the ACM DOI/pages check (documentation-only, needs owner review), and any systematic literature search upgrade (mentor scope decision per `Research_Gap_and_Novelty_Status.md` §3).

---

## 17. Audit trail and references

**Primary sources inspected (this audit):**
1. `https://arxiv.org/abs/2603.18196` — metadata + version history (v1/v2/v3).
2. `https://arxiv.org/abs/2603.18196v1` — v1 abstract (4-scenario baseline for version diff).
3. `https://arxiv.org/html/2603.18196v3` — **full text** (§1–§9, references, Appendices A–K).
4. `https://github.com/neu-nds2/llm-sec-incident-analysis` — official artifact README (read in full).
5. `https://dl.acm.org/doi/10.1145/3786335.3813136` — **blocked (403)**; ACM metadata via indexed record only.
6. `https://arxiv.org/abs/2409.02572` — GenDFIR metadata/version history (disambiguation).
7. Local PDF: `C:\Users\Admin\Desktop\Refernce Papers\Advancing Cyber Incident Timeline Analysis Through Retrieval-Augmented Generation and Large Language Models.pdf` (title page + full-text search).

**Project records inspected:**
`PROJECT_STATE.md` · `RESEARCH_AUDIT.md` · `DECISIONS_AND_GATES.md` · `HANDOFF_LOG.md` · `IMPLEMENTATION_AUDIT.md` · `ThreatWeave_Mentor_Draft_v2/v3/v4.tex` (related-work, gap, bibliography, `tab:related`) · `MENTOR_REVIEW_PACKAGE/README_FIRST.md` · `…/05_Literature_Review/{Literature_Review_Summary,Relevant_Papers_Index,Research_Gap_and_Novelty_Status}.md` · `paper_audit_2026-10-17/{literature_verification_table,completion_report,numerical_results_audit,claim_evidence_traceability_matrix}.md` · `paper_audit_2026-10-17/refinement_round/{local_pdf_literature_screening,manuscript_diff_summary,chatgpt_handoff_report,refinement_validation_report}.md` · `docs/reliability/RAG_HUMAN_ADJUDICATION_GUIDE.md` (grep context) · glob/grep sweeps for `.bib`, "17 scenarios", "comparison matrix", `Cadet`/`Oprea`/`2603.18196`.

### Claim-level evidence ledger

| Claim ID | Candidate claim | Source/version | Exact location | Supporting evidence | Status | Safe manuscript wording |
|---|---|---|---|---|---|---|
| L01 | Paper is Cadet et al., *Retrieval-Augmented LLMs for Security Incident Analysis* | arXiv:2603.18196 v3 | abs page + HTML v3 title block | Title, 9 authors with affiliations | Verified | "Cadet et al. (2026)" |
| L02 | v3 is current, dated 4 May 2026 | arXiv v3 | Submission history | v1 18 Mar, v2 20 Mar, v3 4 May 2026 | Verified | "arXiv v3, May 2026" |
| L03 | v3 evaluates 17 malware scenarios | arXiv v3 | §5, §6, Table 8, abstract | "We evaluate our method on 17 scenarios (Table 8)"; 17 rows | Verified | "17 public malware-traffic scenarios (v3)" |
| L04 | v1 evaluated only 4 scenarios / 5 providers | arXiv v1 | v1 abstract | "five LLM providers … all four malware scenarios" | Verified | (version note only) |
| L05 | Published at CAIS 2026, DOI 10.1145/3786335.3813136, pp. 103–123 | arXiv comment + indexed ACM record | abs page comment field; ACM DL entry | Consistent across two records | Partially verified | "CAIS 2026 (ACM); arXiv:2603.18196" |
| L06 | Best macro recall 94% (Claude) / 89% (DeepSeek) | arXiv v3 | §6.1 Table 1 | Author table; auditor recomputed 94.35/89.2% ✓ | Verified (author-reported, internally consistent) | "reports macro recall up to 94%" |
| L07 | Retrieval depth k strongly affects recall | arXiv v3 | §6.3 Table 3 | k=1→7: 39→94 (Claude); k=14 plateau | Verified | "a k-ablation shows recall is highly sensitive to retrieval depth" |
| L08 | No-RAG baseline: 50% vs 100% recall (fake_auth) | arXiv v3 | §6.4 Table 4 | Author table; logs-seen column 0.6–4.3% | Verified, n=1 caveat | "on a single scenario, no-RAG halves recall for the best models" |
| L09 | AD attack-step detection 96% recall @ 100% precision | arXiv v3 | §7.1 Table 6 | 25/26 steps across 3 windows | Verified, n=1 caveat | "on one controlled AD exercise (26 reference steps)" |
| L10 | DeepSeek 15× cheaper than Claude per analysis | arXiv v3 | §6.5, abstract | $0.12 vs $0.008 from assumed tokens | Verified as estimate | "an estimated 15× cost difference (assumed token counts)" |
| L11 | No learned detector / no anomaly score in pipeline | arXiv v3 | §3.2, §4.2, Appendix J | Rule-based query library only | Verified (absence) | "upstream filtering is a fixed, rule-based query library" |
| L12 | No detector-risk-conditioned retrieval | arXiv v3 | §4.3, §6.3 | k static per run, swept offline | Verified (absence) | "retrieval depth is a fixed hyperparameter, not signal-conditioned" |
| L13 | No claim-level verification stage | arXiv v3 | §4.3, §5, Appendix B | Single call per question; no checker/NLI | Verified (absence) | "no claim-level verification stage" |
| L14 | Abstention is prompt-level only | arXiv v3 | Appendix B; §6.3 | "Not found in provided data" instruction; no abstention metric | Verified | "abstention is an instruction, not an evaluated policy" |
| L15 | Citations are self-reported (soft metric) | arXiv v3 | §6.2, Appendix B/E | `CITED CHUNKS` model-generated; "soft" label by authors | Verified | "model-self-reported chunk citations, measured as a soft metric" |
| L16 | No human evaluation of outputs / no IAA | arXiv v3 | §5–§8, Appendices | Absence after full-text review; AD reference author-extracted | Verified (absence) | "no human adjudication of generated outputs is reported" |
| L17 | Paper absent from ThreatWeave records | Repository | grep Cadet/2603.18196 → 0; 28 bibitems; 15-PDF index | Negative search over all project files | Verified | (audit-internal fact) |
| L18 | No literature matrix exists in project | `RESEARCH_AUDIT.md` §1 | line "Literature review — ABSENT" | No `.bib`, no matrix file found | Verified | (audit-internal fact) |
| L19 | ThreatWeave 8-cluster rule still unmet (3 day-clusters) | `DECISIONS_AND_GATES.md` §4 | prerequisites list | "currently 6 partitions / 3 day-clusters — unmet" | Verified current | (do not claim confirmatory status) |
| L20 | Artifact repository exists with 17 scenarios and scoring tools | GitHub repo | README | Directories evaluation/llm_analyzer/log_extraction/scoring; 8+4+5=17 | Verified | "code and evaluation artifacts are publicly released" |
| L21 | Query library covers 16/~200 ATT&CK techniques | arXiv v3 | Appendix J | Author statement + Table 10 | Verified (author-reported) | "coverage is scoped to 16 of ~200 Enterprise techniques" |
| L22 | Defense-recommendation scoring uses two equivalence rules | arXiv v3 | §7.3 | Explicit author description | Verified | "after two author-defined semantic-equivalence rules" |

---

*End of report. File path: `C:\Users\Admin\Desktop\demo\THREATWEAVE_INCIDENT_ANALYSIS_PAPER_AUDIT.md` (local, project-attached, untracked; no commit made). No other file in the repository was created, modified, or deleted by this audit.*
