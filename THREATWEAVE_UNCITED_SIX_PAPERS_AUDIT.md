# THREATWEAVE_UNCITED_SIX_PAPERS_AUDIT.md
## Technical Audit of Six Screened but Uncited Literature Papers

**Audit Scope:** Documentation-only literature audit of the six papers screened during the 15-PDF local review (`C:\Users\Admin\Desktop\Refernce Papers\`) but excluded from citation in `ThreatWeave_Mentor_Draft_v4.tex`.
**Audit Date:** 2026-10-26.
**Authoritative Reference Sources:** `local_pdf_literature_screening.md`, `Relevant_Papers_Index.md`, `Literature_Review_Summary.md`, `ThreatWeave_Mentor_Draft_v4.tex`, and full text of the local PDFs.

---

### 1. Paper Identification and Disambiguation Table

| ID | Exact Title | Full Author List | Year | Venue / Status | DOI / Identifier | Local Filename | Previous Screening Decision | Full-Text Verification Status |
|---|---|---|---|---|---|---|---|---|
| **S1** | *RAG-Driven Cybersecurity Intelligence: Leveraging Semantic Search for Improved Threat Detection* | Sahaj Tushar Gandhi | 2023 | International Journal of Research and Applied Innovations (IJRAI), Vol. 6, Issue 3, pp. 8889–8897 | DOI: 10.15662/IJRAI.2023.0603003 | `3_RAG-Driven+Cybersecurity+Intelligence+...pdf` | Screened, un-cited: low venue tier; synthetic ground truth; no detector conditioning | **Verified** |
| **S2** | *A Hybrid Machine Learning Framework for Security Intrusion Detection* | Fatimah Mudhhi Alanazi, Bothina Abdelmeneem Elsobky, Shaimaa Aly Elmorsy | 2024 | Computer Systems Science and Engineering (CSSE), Vol. 48, No. 3, pp. 785–801 | DOI: 10.32604/csse.2024.042401 | `A Hybrid Machine Learning Framework for Security Intrusion Detection.pdf` | Screened, un-cited: detector baseline; non-CICIDS2017 dataset; results omitted from early pages | **Verified** |
| **S3** | *A cases and clusters framework for recording, retrieving, and reusing response plans in structured cybersecurity incident management* | Patrick Andrei Caron Guerra, Raul Ceretta Nunes, Luis Alvaro de Lima Silva | 2025 | Engineering Applications of Artificial Intelligence (EAAI), Vol. 160, 111831 | DOI: 10.1016/j.engappai.2025.111831 | `A cases and clusters framework for recording...pdf` | Screened, un-cited: CBR + ontology response reuse; qualitative XAI only; no detector conditioning | **Verified** |
| **S4** | *Explainable Deep Learning-Based Feature Selection and Intrusion Detection Method on the Internet of Things* | Xinjie Chen, Mengmeng Liu, Zhiping Wang, Yan Wang | 2024 | Sensors (MDPI), Vol. 24, No. 16, 5223 | DOI: 10.3390/s24165223 | `Explainable Deep Learning-Based Feature Selection...pdf` | Screened, un-cited: detector-side SHAP feature selection; zero explanation-policy overlap | **Verified** |
| **S5** | *RLFE-IDS: A framework of Intrusion Detection System based on Retrieval Augmented Generation and Large Language Model* | Xuewei Li, Zengyang Zheng, Mankun Zhao, Yue Zhao, Lifeng Shi, Baoliang Wang | 2025 | Computer Networks, Vol. 268, 111341 | DOI: 10.1016/j.comnet.2025.111341 | `RLFE-IDE.pdf` | Screened, un-cited: RAG-based flow classification; accuracy-only; poor generalization on other sets | **Verified** |
| **S6** | *Security Information Event Management data acquisition and analysis methods with machine learning principles* | Maksim Tendikov, Daniil Batin, Ivan Malygin, Aleksandr Ometov | 2024 | Results in Engineering (RINENG), Vol. 22, 102254 | DOI: 10.1016/j.rineng.2024.102254 | `Security Information Event Management data acquisition...pdf` | Screened, un-cited: SIEM/ML data engineering; random forest; no LLM/RAG/explanation layer | **Verified** |

---

### 2. Full-Text Technical Audits

#### 2.1 S1 — Gandhi (2023)
- **Problem & Setting:** Ingesting heterogeneous Cyber Threat Intelligence (CTI) reports, OSINT feeds, and vendor alerts into dense vector indices and knowledge graphs to aid threat detection and mitigate analyst alert triage overload.
- **Architecture & Control Flow:** Dense vector retrieval (all-mpnet-base-v2) combined with a Neo4j knowledge graph (entities: threat actor, TTP, malware, indicator) querying structured CTI feeds. LLM produces natural-language detection advisories.
- **Detector Risk / Uncertainty / Claim Verification:**
  - Detector risk conditioning: **None**. The system does not take scores from upstream anomaly detectors; it generates threat advisories from raw CTI documents.
  - Claim verification: **None**. No claim decomposition or entailment checker.
  - Uncertainty / Abstention: **None** (flagged as future work).
- **Datasets, Metrics & Results:** Evaluated on 2,400 CTI reports + synthetic alert scenarios. Reports a self-claimed +25.7% F1 gain over keyword/regex matching, 31% reduction in triage time, and 45% reduction in advisory hallucinations.
- **Limitations & Threats to Validity:** Low-tier regional venue (IJRAI). Ground truth is synthetic; metrics are self-reported without inter-rater agreement or open code/data; no statistical significance tests.
- **Screening Reconciliation & Citation Recommendation:** **Remain Uncited**. The paper offers no defensible methodological precedent for detector-risk conditioning, claim verification, or calibrated confidence.

---

#### 2.2 S2 — Alanazi et al. (2024)
- **Problem & Setting:** Network intrusion detection for enterprise environments using feature selection and fuzzy classification to handle noisy boundary data.
- **Architecture & Control Flow:** Fuzzy Support Vector Machine (FSVM) paired with information-gain feature weighting. No LLM, retrieval, or incident-explanation component exists.
- **Datasets, Metrics & Results:** Evaluated on a Kaggle binary intrusion dataset (not CICIDS2017). Reports classification accuracy improvements of ~3% over vanilla SVM and standard decision trees.
- **Detector Risk / Uncertainty / Claim Verification:** Not applicable. Anomaly scores are internal hyperplane distance margins used purely for threshold classification.
- **Limitations:** No connection to RAG, incident explanations, or post-detection verification.
- **Screening Reconciliation & Citation Recommendation:** **Remain Uncited**. Belongs strictly to traditional supervised tabular IDS baselines. ThreatWeave already cites canonical IDS baselines (e.g., Sharafaldin et al. 2018 for CICIDS2017; Liu et al. 2008 for Isolation Forest).

---

#### 2.3 S3 — Guerra et al. (2025)
- **Problem & Setting:** Structured cybersecurity incident management in Computer Security Incident Response Teams (CSIRTs), focusing on retrieving and adapting previously executed Incident Response (IR) plans.
- **Architecture & Control Flow:** Case-Based Reasoning (CBR) integrated with hierarchical clustering and an incident ontology (UCO/STIX). Matches incoming incident features against a case base of historical playbooks.
- **Detector Risk / Uncertainty / Claim Verification:**
  - Qualitative explainability (XAI) argument: provides the rationale for why an IR plan was retrieved based on attribute distance.
  - No detector-risk conditioning: uses static incident categorical fields.
  - No claim-level verification or factual grounding evaluation.
- **Datasets, Metrics & Results:** Evaluated on synthetic and historical CSIRT incident tickets; reports ~10% precision improvement in response plan retrieval via cluster-guided indexing.
- **Limitations:** Focuses on human IR playbook reuse, not automated flow-level alert explanation or LLM narrative generation.
- **Screening Reconciliation & Citation Recommendation:** **Remain Uncited** (or cite only in background if discussing playbook CBR). Has no overlap with ThreatWeave's core claims.

---

#### 2.4 S4 — Chen et al. (2024)
- **Problem & Setting:** Internet of Things (IoT) network intrusion detection, focusing on high-throughput traffic and encrypted flows where feature dimensionality causes severe inference latency.
- **Architecture & Control Flow:** 1D-CNN combined with Random Forest; feature selection driven by SHAP (SHapley Additive exPlanations) values to identify the top predictive features.
- **Datasets, Metrics & Results:** Evaluated on CICIDS2017 and NSL-KDD. Demonstrates that reducing feature dimensions via SHAP preserves >98.5% detection accuracy while reducing detection latency.
- **Detector Risk / Uncertainty / Claim Verification:** Evaluates SHAP purely as a feature-importance ranking method for model compression, not for conditioning downstream explanation generation or evaluating explanation truthfulness.
- **Limitations:** Purely detector-side machine learning. No generative LLM or claim verification.
- **Screening Reconciliation & Citation Recommendation:** **Remain Uncited**. Does not alter the research gap. (ThreatWeave already uses a frozen 60-feature E2 Isolation Forest).

---

#### 2.5 S5 — Li et al. (2025) — RLFE-IDS
- **Problem & Setting:** Intrusion detection in high-speed enterprise networks using Large Language Models to classify raw network flow attributes without relying on brittle fixed rules.
- **Architecture & Control Flow:** RLFE-IDS (*Retrieval-Augmented and Flow-Embedding Intrusion Detection System*):
  - Introduces **FE-Net**, a domain-specific metric-learning embedding network that encodes raw flow statistics into dense vector representations.
  - Uses vector similarity retrieval (FAISS) to fetch the top-k nearest historical labelled flows.
  - Feeds the target flow and retrieved exemplar flows into ChatGLM3-6B / Llama to generate the classification verdict.
- **Detector Risk / Uncertainty / Claim Verification:**
  - Detector risk conditioning: **None**. The LLM itself acts as the primary detector (using flow exemplars as in-context demonstrations).
  - Retrieval adaptation: Fixed top-k exemplar retrieval.
  - Claim verification / Faithfulness: **None**. The LLM output is a categorical classification label; no natural-language incident explanations or claim assertions are evaluated.
- **Datasets, Metrics & Results:** Evaluated across 4 benchmarks (CICIDS2017, NSL-KDD, UNSW-NB15, and campus live traffic). Reports 98.56% to 99.36% classification accuracy. Authors explicitly note: *"performance of RLFE-IDS on other test sets was not satisfactory without fine-tuning."*
- **Screening Reconciliation & Citation Recommendation:** **Candidate for Citation in §3 (Related Work: RAG in Intrusion Detection)** as a representative of *retrieval-augmented classification* (contrasting with ThreatWeave's decoupled detector-to-explanation architecture). Does not threaten the novelty of detector-risk-conditioned explanation policies.

---

#### 2.6 S6 — Tendikov et al. (2024)
- **Problem & Setting:** Practical SIEM log ingestion, normalization, and alert triage pipelines using classical machine learning to aggregate high-volume telemetry.
- **Architecture & Control Flow:** Log parsing via regular expressions, TF-IDF feature extraction on message strings, K-Means clustering for event grouping, and Random Forest classification for alert severity assignment.
- **Datasets, Metrics & Results:** Evaluated on real-world enterprise SIEM event logs and CICIDS2017 web-attack subsets (~15k events). Reports 97% classification effectiveness.
- **Detector Risk / Uncertainty / Claim Verification:** Not applicable. Classical log clustering and supervised classification; no generative models or claim-level metrics.
- **Limitations:** Engineering-centric telemetry pipeline.
- **Screening Reconciliation & Citation Recommendation:** **Remain Uncited**. Belongs to standard data-engineering and SIEM preprocessing literature.

---

### 3. Claim Evidence Ledgers for Consequential Statements

| Paper ID | Candidate Claim | Exact Source / Version | Section / Page | Evidence | Status | Safe Manuscript Wording |
|---|---|---|---|---|---|---|
| **S1** | Gandhi claims RAG reduces threat triage time by 31% | Gandhi (2023) IJRAI 6(3) | Abstract, p. 8889 | Self-reported on 2,400 synthetic CTI alert records | **Partially verified** (unvalidated venue/data) | "Gandhi (2023) explored dense retrieval over CTI reports on synthetic scenarios." |
| **S4** | Chen et al. use SHAP for feature selection on CICIDS2017 | Chen et al. (2024) Sensors 24(16) | Section 3.2, p. 7 | Evaluated CNN+RF on CICIDS2017 using SHAP importance ranking | **Verified** | "Feature-attribution methods have been applied to select tabular IDS features on CICIDS2017 (Chen et al., 2024)." |
| **S5** | RLFE-IDS performs flow-level intrusion detection via RAG | Li et al. (2025) Comput. Netw. 268 | Abstract & Section 4, pp. 1–6 | ChatGLM3-6B + FE-Net retrieves nearest flows to predict attack class | **Verified** | "Recent systems evaluate retrieval-augmented LLMs for direct flow classification (Li et al., 2025), whereas ThreatWeave decouples anomaly detection from explanation generation." |
| **S5** | Li et al. condition retrieval on upstream detector anomaly scores | Li et al. (2025) Comput. Netw. 268 | Section 3 | Flow retrieval is driven entirely by FE-Net metric embedding distance; no external detector score exists | **Contradicted** | "Li et al. retrieve flows based on embedding similarity rather than upstream detector risk signals." |

---

### 4. Summary of Audit A Decisions

1. **S1, S2, S3, S4, S6** must **remain uncited**. They neither challenge nor support ThreatWeave's specific research propositions regarding detector-risk-conditioned explanation policies, claim verification, or human-adjudicated explanation reliability.
2. **S5 (Li et al., 2025 - RLFE-IDS)** is the sole paper among the six that is technically recommended for optional inclusion in the related-work discussion of RAG in IDS, specifically to contrast *RAG-for-classification* against ThreatWeave's *RAG-for-explanation*.
3. **Research-Gap Implication:** None of the six papers evaluates detector-risk conditioning of explanation policies, claim-level evidence verification, or uncertainty-guided abstention. The preliminary research-gap statement remains intact.
