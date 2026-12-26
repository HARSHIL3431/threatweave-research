# THREATWEAVE_CADET_REFERENCED_WORK_AUDIT.md
## Technical Audit of Additional Related Work Cited by Cadet et al. (2026)

**Audit Scope:** Bibliographic verification and technical review of candidate related works cited in Cadet et al. (2026), *Retrieval-Augmented LLMs for Security Incident Analysis*, arXiv:2603.18196v3.
**Candidate Focus Clues:** AgCyRAG, GraphRAG for network security, LogLLM, LogPrompt.
**Audit Date:** 2026-10-26.

---

### 1. Bibliographic Identification and Disambiguation

| Candidate Clue | Exact Paper Title | Full Author List | Year | Venue / Identifier | Citation Context in Cadet et al. | Identity Status |
|---|---|---|---|---|---|---|
| **AgCyRAG** | *AgCyRAG: an Agentic Knowledge Graph based RAG Framework for Automated Security Analysis* | Kabul Kurniawan, Rayhan Firdaus Ardian, Elmar Kiesling, Andreas Ekelhart | 2025 | CEUR Workshop Proceedings / RAGE-KG @ ISWC 2025 | Cited in §2 (Related Work) as contemporary agentic KG-RAG for security log/incident QA | **Verified** |
| **GraphRAG for network security** | *Towards the Application of GraphRAG to Network Security* | Marco Carvalho, Fitzroy Nembhard, Dhanish Mehta | 2025 | Florida Online Journals (FLAIRS 38, DOI: 10.32473/flairs.38.1.138895) | Cited in §2 (Related Work) as graph-augmented RAG mapping network monitoring logs to ontologies | **Verified** |
| **LogLLM** | *LogLLM: Log-based Anomaly Detection Using Large Language Models* | Wei Guan, Jian Cao, Shiyou Qian, Jianqi Gao, Chun Ouyang | 2025 | IEEE Transactions / arXiv:2312.16498 (published 2024–2025) | Cited in §2 (Related Work) as an LLM anomaly detector using encoder-decoder architecture for system logs | **Verified** |
| **LogPrompt** | *LogPrompt: Prompt Engineering Towards Zero-Shot and Interpretable Log Analysis* | Yilun Liu, Shimin Tao, Weibin Meng, Feiyu Yao, Xiaofeng Zhao, Hao Yang, et al. | 2024 | IEEE/ACM International Conference on Software Engineering (ICSE 2024) | Cited in §2 (Related Work) as zero-shot prompt-engineering framework for log parsing and anomaly classification | **Verified** |

---

### 2. Screening Against ThreatWeave Research Dimensions

| Dimension | AgCyRAG (Kurniawan et al.) | GraphRAG in NetSec (Carvalho et al.) | LogLLM (Guan et al.) | LogPrompt (Liu et al.) |
|---|---|---|---|---|
| **1. Domain** | Cybersecurity incident & threat analysis | Network security monitoring telemetry | System / Software log anomaly detection | System / Software log parsing & anomaly detection |
| **2. RAG for security evidence** | **Yes** (KG + Vector hybrid) | **Yes** (Ontology Graph + Vector) | **No** (Direct sequential classification) | **No** (Prompt engineering over raw/parsed logs) |
| **3. Detector-risk conditioning** | **No** (No upstream detector score; agent query routing) | **No** (Static ontology graph traversal) | **No** (Model itself is the detector) | **No** (Model itself is the detector) |
| **4. Retrieval adaptation** | Dynamic agent selection (KG vs. vector) | Subgraph extraction based on query entity | None (No retrieval) | None (In-context prompt templates) |
| **5. Claim-level verification** | **No** (Generates answer with entity links; no claim checker) | **No** (High-level summary generation) | **No** (Binary anomaly label) | **No** (Binary anomaly label + textual rationale) |
| **6. Uncertainty / Abstention** | **No** | **No** | **No** | **No** |
| **7. Human adjudication** | Expert qualitative scoring (subjective QA) | Qualitative usability examples | Benchmark automated F1 (HDFS/BGL) | Benchmark automated F1 (HDFS/BGL) |
| **8. Matched-cost comparison** | **No** | **No** | **No** | **No** |

---

### 3. Detailed Technical Audits

#### 3.1 AgCyRAG (Kurniawan et al., 2025)
- **Problem & Contribution:** Standard vector-based RAG fails to capture relational dependencies across heterogeneous cybersecurity taxonomies (CVE, CWE, CAPEC, MITRE ATT&CK) and enterprise logs. AgCyRAG introduces an agentic hybrid retrieval framework that queries both a structured Knowledge Graph and a vector index.
- **Architecture & Workflow:**
  - Multi-agent orchestrator receives analyst queries and classifies intent.
  - Cypher-generating agent queries Neo4j for relational paths (e.g., ATT&CK technique $\rightarrow$ mitigation $\rightarrow$ CVE).
  - Dense retriever fetches unstructured text chunks from threat intelligence reports.
  - Synthesis agent consolidates retrieved graph subgraphs and document snippets into final analyst briefing.
- **Relevance to ThreatWeave:** Shows that structured knowledge graphs enhance multi-hop incident reasoning. However, retrieval is query-driven; there is **no upstream detector anomaly risk signal**, **no claim-level verification pass**, and **no uncertainty-guided abstention policy**.

#### 3.2 Towards the Application of GraphRAG to Network Security (Carvalho et al., 2025)
- **Problem & Contribution:** Network monitoring tools generate voluminous, disconnected telemetry. Proposes applying Microsoft GraphRAG principles to construct dynamic entity-relationship graphs from network flow and firewall logs.
- **Architecture & Workflow:** Converts Zeek/Suricata logs into graph nodes (IP, Port, Protocol, Session) connected by communication edges. An LLM queries community summaries and graph hierarchies to summarize network incidents.
- **Relevance to ThreatWeave:** Demonstrates graph-based context retrieval for network traffic. However, it lacks quantitative verification of generated statements, contains no anomaly risk conditioning, and does not evaluate cost-matched explanation reliability.

#### 3.3 LogLLM (Guan et al., 2025)
- **Problem & Contribution:** Traditional log anomaly detection depends on fragile log parsers (e.g., Drain). LogLLM introduces a parser-free collaborative architecture using an encoder (BERT) for per-log semantic embedding and a decoder (Llama) for autoregressive sequence anomaly detection.
- **Relevance to ThreatWeave:** Belongs strictly to the anomaly detection literature. LogLLM is an anomaly detector, not an explanation system; it does not employ RAG, claim verification, or selective risk conditioning.

#### 3.4 LogPrompt (Liu et al., 2024)
- **Problem & Contribution:** Zero-shot log anomaly detection and parsing without requiring domain retraining. Uses structured in-context prompt engineering with few-shot demonstrations to instruct LLMs to identify abnormal log lines and provide natural-language rationales.
- **Relevance to ThreatWeave:** Provides an early precedent for generating qualitative rationales alongside log anomaly classifications. However, it does not retrieve external evidence (no RAG), does not verify generated rationales against ground-truth evidence, and is evaluated only on synthetic/system log benchmarks (HDFS, BGL) rather than network intrusion detection datasets like CICIDS2017.

---

### 4. Claim Evidence Ledgers for Audit B

| Paper | Candidate Claim | Source Location | Evidence | Status | Safe Manuscript Wording |
|---|---|---|---|---|---|
| **AgCyRAG** | Kurniawan et al. combine KG and vector RAG for security incident analysis | Kurniawan et al. (2025) §3–4 | Multi-agent Neo4j + vector store architecture | **Verified** | "Hybrid knowledge-graph and vector RAG systems have been proposed for security analysis (Kurniawan et al., 2025)." |
| **AgCyRAG** | AgCyRAG conditions retrieval on anomaly detector confidence | Kurniawan et al. (2025) | Evaluated on user queries; no detector upstream | **Contradicted** | "AgCyRAG routes queries via agentic intent classification rather than upstream detector confidence scores." |
| **GraphRAG in NetSec** | Carvalho et al. evaluate claim-level verification on network logs | Carvalho et al. (2025) | Qualitative case studies; no claim verification | **Contradicted** | "Carvalho et al. (2025) demonstrate graph construction from network logs without claim verification." |
| **LogLLM / LogPrompt** | LogLLM and LogPrompt evaluate incident explanation reliability | Guan et al. (2025); Liu et al. (2024) | Evaluated on HDFS/BGL anomaly classification F1 | **Contradicted** | "LogLLM and LogPrompt focus on log anomaly detection accuracy rather than evidence-grounded incident explanation reliability." |

---

### 5. Summary of Audit B Findings

None of the additional papers cited by Cadet et al. (AgCyRAG, GraphRAG for network security, LogLLM, LogPrompt):
1. Condition retrieval depth or verification policies on an upstream detector anomaly score.
2. Deconstruct generated incident narratives into discrete claims to verify factual entailment against log evidence.
3. Evaluate uncertainty-guided verification passes or selective abstention.
4. Measure human-adjudicated claim reliability under matched computational cost.

Consequently, while these papers enrich the related-work landscape of security log analysis and graph-augmented RAG, they do **not** invalidate ThreatWeave's proposed research gap.
