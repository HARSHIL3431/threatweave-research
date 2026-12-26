# THREATWEAVE_COMBINED_GAP_MATRIX_AND_RECOMMENDATION.md
## Combined Literature Gap Comparison Matrix and Manuscript Recommendations

**Audit Scope:** Comprehensive synthesis of Audit A (six uncited papers S1–S6), Audit B (Cadet-referenced works: AgCyRAG, GraphRAG in NetSec, LogLLM, LogPrompt), and the primary Cadet et al. (2026) paper (arXiv:2603.18196v3).
**Status:** Documentation-only literature review synthesis.
**Date:** 2026-10-26.

---

### 1. Combined Cross-Paper Comparison Matrix

| Paper | Detector-Risk Conditioning | Retrieval Adaptation | Claim Verification | Verification Passes | Abstention | Human-Adjudicated Outcomes | Reliability Metrics | Cost Comparison | Evidence Limitations | Relevance to ThreatWeave |
|---|---|---|---|---|---|---|---|---|---|---|
| **Cadet et al. (2026)** (*CAIS/arXiv:2603.18196*) | **No — verified absent** | **Partial** (Offline top-k sweep k=1..15, Tab 3) | **No — verified absent** | **No — verified absent** | **No — verified absent** | **Partial** (Subjective SME rubric, 17 scenarios) | **Partial** (Recall / F1 of extracted IoCs) | **Yes — verified** ($/analysis across 8 LLMs) | Synthetic/semi-synthetic; no flow NIDS; no detector | High (Primary related work in DFIR log RAG) |
| **S1: Gandhi (2023)** (*IJRAI*) | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **Partial** (Self-reported hallucination rate) | **No — verified absent** | Low venue tier; synthetic CTI ground truth | Background only (CTI RAG) |
| **S2: Alanazi et al. (2024)** (*CSSE*) | **Not applicable** | **Not applicable** | **Not applicable** | **Not applicable** | **Not applicable** | **No — verified absent** | **No** (IDS Accuracy only) | **No — verified absent** | Tabular Kaggle dataset; no explanation layer | Baseline IDS only |
| **S3: Guerra et al. (2025)** (*EAAI*) | **No — verified absent** | **Partial** (Cluster-based CBR search) | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No** (Retrieval precision) | **No — verified absent** | Manual IR adaptation; no LLM narrative | Background only (CBR playbooks) |
| **S4: Chen et al. (2024)** (*Sensors*) | **Not applicable** | **Not applicable** | **Not applicable** | **Not applicable** | **Not applicable** | **No — verified absent** | **No** (IDS Accuracy / F1) | **No — verified absent** | SHAP used for feature reduction only | Baseline tabular XAI |
| **S5: Li et al. (2025)** (*Comput. Netw.*) | **No — verified absent** | **No — verified absent** (Fixed k nearest flows) | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No** (Flow classification Acc) | **No — verified absent** | RAG classifies flows; no explanations | Baseline RAG-IDS |
| **S6: Tendikov et al. (2024)** (*RINENG*) | **Not applicable** | **Not applicable** | **Not applicable** | **Not applicable** | **Not applicable** | **No — verified absent** | **No** (Classification F1) | **No — verified absent** | SIEM ML clustering; no LLM | Telemetry baseline |
| **AgCyRAG** (*Kurniawan et al. 2025*) | **No — verified absent** | **Partial** (Multi-agent KG vs. vector routing) | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** (Subjective spot checks) | **No** (Qualitative QA accuracy) | **No — verified absent** | Small prototype; no anomaly risk input | Architecture comparator (KG-RAG) |
| **GraphRAG in NetSec** (*Carvalho et al. 2025*) | **No — verified absent** | **Partial** (Graph entity extraction) | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No** (Usability demonstration) | **No — verified absent** | Case study; no quantitative benchmarks | Architecture comparator (Graph) |
| **LogLLM** (*Guan et al. 2025*) | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No** (Log anomaly F1) | **No — verified absent** | System log classification; no RAG | Anomaly detection baseline |
| **LogPrompt** (*Liu et al. 2024*) | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No — verified absent** | **No** (Parsing & anomaly F1) | **No — verified absent** | Zero-shot prompt templates; no RAG/checker | Baseline prompt rationale |
| **ThreatWeave (Target Design)** | **Yes (Proposed)** | **Yes (Proposed)** | **Yes (Proposed)** | **Yes (Proposed)** | **Yes (Proposed)** | **Yes (Design standard)** | **Yes (Claim-level support / Grounding)** | **Yes (Matched cost / latency)** | Deterministic verifier; labels pending (0/42) | Evaluates incremental policy effect |

---

### 2. Research-Gap Reassessment and Verdict

#### 2.1 Answering the Explicit Evaluation Questions
1. **Precedents for components:** 
   - RAG for cybersecurity log analysis is well established (Cadet et al., 2026; Gandhi, 2023; Loumachi et al., 2025).
   - Claim-level verification exists in general NLP (VICTOR: Stephen & Vignesh, 2026) and SOC query QA (EFIR: Taysi et al., 2026).
   - Detector confidence gating LLM triage exists in federated IDS (Fernandez Saura et al., 2026), but measures only detection metrics.
2. **Conditioning LLM on detector risk:** Fernandez Saura et al. (2026) gate whether an alert undergoes LLM triage, and CyberFluxAI (Albeez et al., 2026) gates automated remediation actions based on anomaly scores. **Zero** identified papers condition explanation generation policies (retrieval depth, verification passes, abstention) on calibrated detector risk.
3. **Retrieval adaptation:** Evaluated statically in Cadet et al. (sweep of $k \in \{1, 3, 5, 10, 15\}$) and dynamically via multi-agent routing in AgCyRAG. Neither conditions adaptation on detector risk signals.
4. **Claim-level evidence verification:** Present in EFIR (Taysi et al., 2026) and VICTOR (Stephen & Vignesh, 2026). Absent in Cadet et al., AgCyRAG, GraphRAG, LogLLM, and LogPrompt.
5. **Uncertainty-guided verification / abstention:** Present in VICTOR (Stephen & Vignesh, 2026) using token entropy. Absent in cybersecurity-specific incident analysis papers.
6. **Human-adjudicated claim-support labels:** EFIR (Taysi et al., 2026) evaluated 300 claims with inter-rater agreement ($\kappa=0.692$). Cadet et al. evaluated incident-level scenario rubrics. ThreatWeave has designed an adjudication protocol but recorded progress is currently 0/42 labels.
7. **Matched-cost comparisons:** Cadet et al. (2026) present cost-per-analysis accounting ($/query), but do not compare adaptive explanation policies against fixed policies at matched cost.
8. **Substantially identical research design:** **No identified paper** combines detector-risk-conditioned retrieval depth, claim-level verification passes, and selective abstention evaluated on human-adjudicated claim reliability under matched cost.

#### 2.2 Research-Gap Verdict
**Verdict:** **Gap needs narrowing**.

**Justification:** While no audited paper implements the exact combination, the research gap must not be broadly phrased as "the first study of RAG in cybersecurity incident analysis" (preempted by Cadet et al. 2026 and Loumachi et al. 2025) or "the first claim-verification system in SOC workflows" (preempted by EFIR / Taysi et al. 2026). 

The narrowest defensible gap is strictly:
> Evaluating whether conditioning retrieval depth, verification passes, and selective abstention on a calibrated detector-risk signal yields an incremental gain in claim-level explanation reliability over retrieval-quality and generator-uncertainty policies at matched inference cost.

---

### 3. Manuscript Recommendations (PROPOSED — NOT INSERTED)

*The following paragraphs are recommendations only; manuscript files have not been modified.*

#### 3.1 Proposed Related Work Additions (§3)

```latex
% PROPOSED — NOT INSERTED
\paragraph{RAG in Network Intrusion and Log Analysis.}
While early applications of retrieval augmentation in network intrusion detection focused primarily on flow classification by retrieving exemplar traffic records~\cite{li2025rlfe}, recent work expands RAG to post-detection forensics and incident triage. Cadet et al.~\cite{cadet2026ragllm} systematically benchmarked multiple commercial and open-weight LLMs across 17 multi-stage incident scenarios, demonstrating that targeted query filtering over SIEM telemetry substantially outperforms unaugmented models. Concurrent architectures investigate knowledge-graph and ontology augmentation: AgCyRAG~\cite{kurniawan2025agcyrag} integrates Neo4j graph reasoning with vector stores for security question answering, while Carvalho et al.~\cite{carvalho2025towards} structure network telemetry into entity graphs to support high-level incident summarization. Similarly, LogPrompt~\cite{liu2024logprompt} and LogLLM~\cite{guan2025logllm} explore prompt engineering and collaborative encoder-decoder architectures for zero-shot system log anomaly detection. However, these systems treat retrieval depth as fixed or query-driven; none evaluate whether upstream anomaly detector scores can condition explanation generation policies or selective verification passes.
```

#### 3.2 Proposed Research-Gap Statement Refinement (§4.1)

```latex
% PROPOSED — NOT INSERTED
Existing cybersecurity RAG architectures demonstrate the utility of retrieving SIEM telemetry and threat intelligence for incident reconstruction~\cite{cadet2026ragllm,kurniawan2025agcyrag}. Furthermore, recent frameworks validate that claims generated by LLMs in SOC settings require explicit factual verification against underlying evidence~\cite{taysi2026efir}, and that generation uncertainty can guide verification passes in general QA~\cite{stephen2026uncertainty}. However, prior art evaluates these components in isolation. It remains untested whether an upstream detector-risk signal can effectively condition downstream retrieval depth, verification passes, and selective abstention, and whether such a risk-conditioned policy produces measurable improvements in claim-level explanation reliability compared to retrieval-quality or generator-uncertainty baselines when evaluated at matched inference cost under human-adjudicated evidence standards.
```

#### 3.3 Suggested BibTeX Entries

```bibtex
@inproceedings{kurniawan2025agcyrag,
  author    = {Kurniawan, Kabul and Ardian, Rayhan Firdaus and Kiesling, Elmar and Ekelhart, Andreas},
  title     = {{AgCyRAG}: An Agentic Knowledge Graph based {RAG} Framework for Automated Security Analysis},
  booktitle = {Proceedings of the Workshop on Retrieval-Augmented Generation with Knowledge Graphs (RAGE-KG)},
  year      = {2025}
}

@article{carvalho2025towards,
  author    = {Carvalho, Marco and Nembhard, Fitzroy and Mehta, Dhanish},
  title     = {Towards the Application of {GraphRAG} to Network Security},
  journal   = {Florida Online Journals (FLAIRS 38)},
  year      = {2025},
  doi       = {10.32473/flairs.38.1.138895}
}

@article{li2025rlfe,
  author    = {Li, Xuewei and Zheng, Zengyang and Zhao, Mankun and Zhao, Yue and Shi, Lifeng and Wang, Baoliang},
  title     = {{RLFE-IDS}: A framework of Intrusion Detection System based on Retrieval Augmented Generation and Large Language Model},
  journal   = {Computer Networks},
  volume    = {268},
  pages     = {111341},
  year      = {2025},
  doi       = {10.1016/j.comnet.2025.111341}
}
```

---

### 4. Search Coverage Limitations and Preregistration Boundaries

1. **Screening Coverage:** The audited corpus comprises 15 local PDFs, Cadet et al. (2026), and its targeted reference subgraph (AgCyRAG, GraphRAG in NetSec, LogLLM, LogPrompt). This is an informative citation-tracing and convenience sample, **not a systematic literature review**.
2. **Approval Boundaries:** In accordance with `DECISIONS_AND_GATES.md`, no systematic database search (e.g., IEEE Xplore, ACM DL, Scopus, Google Scholar) was executed, as systematic search protocols require explicit mentor/owner preregistration approval.
3. **Implementation Status:** No code, models, or evaluation runs were conducted. ThreatWeave's recorded experimental status remains: lexical verifier baseline; 0/42 human annotations; real-LLM Track B gated.
