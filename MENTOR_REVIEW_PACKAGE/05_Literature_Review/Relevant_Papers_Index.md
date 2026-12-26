# Relevant Papers Index — ThreatWeave (mentor package, 2026-10-17)

**Curated index of the 15 locally screened PDFs.** Source directory (unchanged,
not copied into this package):
`C:\Users\Admin\Desktop\Refernce Papers\`.

**Redistribution note:** the PDF files themselves are **deliberately NOT
included** in this mentor package — redistribution rights for the publisher
versions are not established. Only bibliographic metadata and screening
findings (which are facts about the papers) are reproduced here. Original
paths are preserved above so any paper can be opened locally.

**Extraction caveat (applies to every entry):** pages 1–3 + last 2 pages were
inspected via local `pypdf` extraction; body sections were not. Entries say
whether findings beyond the abstract were visible.

---

## A. Cited in the manuscript (9) — metadata verified from the local PDFs

| # | Paper | Venue/ID (as printed in the PDF) | Method & evaluation type | Relevant finding | Stated limitation | Relationship to ThreatWeave | Inspected portions |
|---|---|---|---|---|---|---|---|
| C1 | **Fernandez Saura et al. (2026)** — *Enhancing federated intrusion detection through LLM-driven alert enrichment and collaborative threat information sharing* | Future Generation Computer Systems 178 (2026) 108319; DOI 10.1016/j.future.2025.108319 | Federated IDS; alerts below a confidence threshold re-evaluated by local LLM + Federated RAG; Non-IID CICIDS2017, 4 LLMs | Recall 75.85→91.47 %, F1 86.27→95.54 %; ~100–250 ms inference | "potential model poisoning and deployment complexity"; detection metrics only — explanation reliability never measured | **Closest architectural precedent**: detector-confidence-gated LLM+RAG, but conditions *triage*, not the explanation policy | pp. 1–3 + last 2 |
| C2 | **Taysi et al. (2026)** — *Evidence-First Retrieval Augmented Generation with Claim Repair for Security Operations Center Workflows* (EFIR) | ICHORA 2026 (IEEE); DOI 10.1109/ICHORA69329.2026.11537178 | SOC RAG pipeline: routing, claim verification (4 verdicts), relinking, repair; 240-query benchmark + 3,060-query ablation; 300-claim human annotation | Checker accuracy 0.91, κ=0.692; 96.8 % of ablation queries already clean | KEV-seeded corpus; "metric comparability is only partial"; baselines are in-stack reimplementations | The adjudication standard ThreatWeave has not met (0/42); verification+repair precedent (P2) | pp. 1–3 + last 2 |
| C3 | **Albeez et al. (2026)** — *CyberFluxAI: A GenAI-Powered System for Rapid and Explainable Cybersecurity Incident Response* | IEEE Access 14 (2026), p. 71525; DOI 10.1109/ACCESS.2026.3688669 | ELK + ATT&CK + RAG over playbooks; policy-as-code action gating; CIDDS/FluxSim/ACTION-Bench | MTTD 1.43 s, MTTR 3.30 s; faithfulness score reported | "research prototype … not yet been validated in a live SOC"; body pages not extracted (whether the score conditions retrieval/generation not fully visible) | Strongest overlap: anomaly score + grounded narratives — but the score gates *actions* | pp. 1–3 + last 2 (body not extracted — flagged) |
| C4 | **Blefari et al. (2026)** — *CyberRAG: An agentic RAG cyber attack classification and reporting tool* | Future Generation Computer Systems 176 (2026) 108186; DOI 10.1016/j.future.2025.108186 | Agentic RAG classification + reporting (SQLi/XSS/SSTI) | >94 % per-class accuracy (final 94.92 %); explanations 0.94 BERTScore, 4.9/5 expert eval | Conditioned on classifier labels, not detector risk; no claim decomposition | **Metadata collision**: distinct from the same-named `zhao2024cyberrag` (arXiv:2412.14191) cited in the repo — the manuscript disambiguates both | pp. 1–3 + last 2 |
| C5 | **Stephen & Vignesh (2026)** — *Uncertainty-guided claim-level verification with adaptive retrieval for hallucination mitigation in LLMs* (VICTOR) | Computers and Electrical Engineering 140 (2026) 111514; DOI 10.1016/j.compeleceng.2026.111514 | Token-entropy-guided claim verification + BM25 retrieval + revision + abstention; FEVER/HaluEval/TruthfulQA; gemma3:1b CPU | Establishes uncertainty-guided verification+abstention as an *evaluated comparator class* | General domain; signal is generator-side entropy, not an external detector | The comparator family ThreatWeave must beat (P3) | pp. 1–3 + last 2 |
| C6 | **Pandilova et al. (2026)** — *The Grounded-but-Wrong Gap in Cybersecurity RAG: Evidence from a Bilingual Benchmark and Multi-Judge Evaluation* (SENTINEL-QA) | Information 2026, 17, 790; DOI 10.3390/info17080790 | 70 bilingual items, 146 sources; 4 pipelines × 3 generators × k∈{1,3,5}; 4-model judge panel (7,280 records) | Grounding and correctness **decouple**; augmentation "can even degrade factual correctness while grounding holds steady"; top-5 coverage 63 % | Judge-based measurement, not human adjudication | Justifies the evaluation-design premise: adjudicated claim–evidence labels, not retrieval metrics, as the outcome | pp. 1–3 + last 2 |
| C7 | **Loumachi et al. (2025)** — *Advancing Cyber Incident Timeline Analysis Through Retrieval-Augmented Generation and Large Language Models* (GenDFIR) | Computers 2025, 14, 67; DOI 10.3390/computers14020067 | Llama 3.1 8B + RAG timeline reconstruction; DFIR metrics + human evaluation | Reliability/robustness evaluated on synthetic incident events | Synthetic ground truth; human evaluation supports, does not adjudicate | Reliability-of-explanations overlap without a detector signal | pp. 1–3 + last 2 |
| C8 | **Adediran, Awuson-David & Ahmed (2026)** — *Retrieval-Augmented Large Language Model for AWS Cloud Threat Detection and Modelling: CloudTrail Mitre ATT&CK Mapping* | CMC 87(2):100 (2026); DOI 10.32604/cmc.2026.077606 (venue line run-together in extraction — MEDIUM confidence) | Two-step RAG (Gemini 2.5 Pro); 200 CloudTrail events, expert annotation, 90 % IAA | 78 % acc / 85 % prec / 79 % F1 vs 46 %/45 % baseline; error taxonomy: retrieval-generation gaps 60 %, KB gaps 20 %, ambiguous truth 20 % | 200-event dataset; 2.3× cost, 2.7× latency | The retrieval-quality arm; its error taxonomy motivates a third (risk-conditioned) policy | pp. 1–3 + last 2 |
| C9 | **Tellache et al. (2025)** — *Advancing Autonomous Incident Response: Leveraging LLMs and Cyber Threat Intelligence* | arXiv:2508.10677 (preprint; no venue/DOI visible) | RAG enriching SIEM alerts with CTI; LLM-as-judge cross-validated by experts (real + simulated alerts) | Groundedness scored as an outcome | Prompt-level abstention instruction but no uncertainty signal; numeric results not visible in extracted pages | Grounding-scoring practice precedent | pp. 1–3 + last 2 |

## B. Screened but NOT cited (6) — recorded, pending mentor decision (item D7)

| # | Paper | Venue/ID (verified) | Why recorded but not cited |
|---|---|---|---|
| S1 | Gandhi (2023) — *RAG-Driven Cybersecurity Intelligence…* | IJRAI 6(3), DOI 10.15662/IJRAI.2023.0603003 | Low venue tier; self-reported synthetic-ground-truth effect sizes; no bearing on the detector-signal proposition |
| S2 | Alanazi et al. (2024) — *A Hybrid Machine Learning Framework for Security Intrusion Detection* | CSSE 48(3), DOI 10.32604/csse.2024.042401 | Detector-side baseline (FSVM); results not visible in extracted pages; non-CICIDS2017 Kaggle dataset |
| S3 | Guerra et al. (2025) — *A cases and clusters framework for recording, retrieving, and reusing response plans…* | Eng. Appl. of AI 160 (2025) 111831; DOI 10.1016/j.engappai.2025.111831 | CBR/ontology response-plan retrieval; qualitative XAI argument only, no detector signal or grounding metric |
| S4 | Chen et al. (2024) — *Explainable Deep Learning-Based Feature Selection and Intrusion Detection…* | Sensors 24, 5223; DOI 10.3390/s24165223 | SHAP feature-selection interpretability (detector-side); zero overlap with explanation policies |
| S5 | Li et al. (2025) — *RLFE-IDS: … Retrieval Augmented Generation and Large Language Model* | Computer Networks 268 (2025) 111341; DOI 10.1016/j.comnet.2025.111341 | RAG-augmented IDS classification; accuracy-only evaluation, no explanation component; stated: "performance … on other test sets was not satisfactory" |
| S6 | Tendikov et al. (2024) — *Security Information Event Management data acquisition and analysis methods…* | Results in Engineering 22 (2024) 102254; DOI 10.1016/j.rineng.2024.102254 | SIEM/ML data-engineering baseline; no LLM/retrieval stage |

## C. Manuscript references not covered by this screening

The manuscript's 28-entry bibliography also contains the pre-existing project
references (CICIDS2017 dataset paper, Isolation Forest, MiniLM, FAISS,
scikit-learn, MITRE ATT&CK, LLM-guard/guardrails sources, calibration and
selective-prediction literature, etc.). Those were citation-verified in round 1
against their canonical metadata (`literature_verification_table.md`); they
were not part of the 15-PDF local screening.

*Index compiled 2026-10-17 from the local screening record; no network access,
no DOI resolution, no invented metadata. Re-verify any field against the local
PDF before submission use.*
