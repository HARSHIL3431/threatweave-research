# Literature Verification Status Table — ThreatWeave mentor draft v2

Audit date: 2026-10-17.

Context: the repository contains **no** literature screening matrix, PRISMA
record, `.bib` file, or source PDFs (`Research_Literature_Screening_Matrix.xlsx`
and any `*.tex` file were searched for recursively under
`C:\Users\Admin\Desktop` and are absent; `RESEARCH_AUDIT.md` §1 records the
literature review as ABSENT). No local paper PDFs exist in the project (the
only PDF is an unrelated sample report artifact).

Therefore every entry below was verified **online against a publisher or
preprint record** on 2026-10-17 (Crossref DOI metadata, arXiv API records, or
the ACL Anthology). Verification covers bibliographic identity (title, author
list and order, year, venue, DOI/URL) and the basic description of problem and
method as stated in the source record. It does **not** extend to re-reading
full texts, re-computing reported numbers, or validating each paper's results.

Status legend: **VERIFIED** = bibliographic metadata confirmed against a
primary record; **VERIFIED (preprint)** = confirmed against arXiv only, not
peer-reviewed at the time of writing.

| # | Citation key | Title (as verified) | Authors (order verified) | Year | Venue / status | DOI or authoritative URL | Verification source | Relevance to ThreatWeave (interpretation, not a finding) | Status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `sharafaldin2018` | Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization | Iman Sharafaldin; Arash Habibi Lashkari; Ali A. Ghorbani | 2018 | ICISSP (proc.) | 10.5220/0006639801080116 | Crossref | Source of the CICIDS2017 dataset used by ThreatWeave | VERIFIED |
| 2 | `buczak2016survey` | A Survey of Data Mining and Machine Learning Methods for Cyber Security Intrusion Detection | Anna L. Buczak; Erhan Guven | 2016 | IEEE Communications Surveys & Tutorials (journal) | 10.1109/COMST.2015.2494502 | Crossref | Background on ML intrusion-detection evaluation practice and dataset-specificity | VERIFIED |
| 3 | `liu2008isolation` | Isolation Forest | Fei Tony Liu; Kai Ming Ting; Zhi-Hua Zhou | 2008 | ICDM 2008 (proc.), pp. 413–422 | 10.1109/ICDM.2008.17 | Crossref | Algorithm underlying the frozen detector | VERIFIED |
| 4 | `du2017deeplog` | DeepLog: Anomaly Detection and Diagnosis from System Logs through Deep Learning | Min Du; Feifei Li; Guineng Zheng; Vivek Srikumar | 2017 | ACM CCS 2017 (proc.), pp. 1285–1298 | 10.1145/3133956.3134015 | Crossref (title + subtitle) | Log-modality anomaly detection contrasted with flow-based detection | VERIFIED |
| 5 | `meng2019loganomaly` | LogAnomaly: Unsupervised Detection of Sequential and Quantitative Anomalies in Unstructured Logs | Weibin Meng; Ying Liu; Yichen Zhu; Shenglin Zhang; Dan Pei; Yuqing Liu; Yihao Chen; Ruizhi Zhang; Shimin Tao; Pei Sun; Rong Zhou | 2019 | IJCAI 2019 (proc.) | 10.24963/ijcai.2019/658 | Crossref | Unsupervised log anomaly detection; different data modality | VERIFIED |
| 6 | `guo2021logbert` | LogBERT: Log Anomaly Detection via BERT | Haixuan Guo; Shuhan Yuan; Xintao Wu | 2021 | IJCNN 2021 (proc.) | 10.1109/IJCNN52387.2021.9534113 | Crossref | Transformer-based log anomaly detection; modality contrast | VERIFIED |
| 7 | `lewis2020rag` | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | Patrick Lewis et al. (12 authors, order verified) | 2020 | NeurIPS 2020 (accepted) | arXiv:2005.11401 | arXiv API record ("Accepted at NeurIPS 2020") | Foundational RAG formulation behind ThreatWeave's retrieval-grounding design | VERIFIED |
| 8 | `gao2023ragsurvey` | Retrieval-Augmented Generation for Large Language Models: A Survey | Yunfan Gao; Yun Xiong; Xinyu Gao; Kangxiang Jia; Jinliu Pan; Yuxi Bi; Yi Dai; Jiawei Sun; Meng Wang; Haofen Wang | 2023 | arXiv preprint (comment: "Ongoing Work") | arXiv:2312.10997 | arXiv API record | Taxonomy of RAG variants; framing for related work | VERIFIED (preprint) |
| 9 | `es2023ragas` | Ragas: Automated Evaluation of Retrieval Augmented Generation | Shahul Es; Jithin James; Luis Espinosa-Anke; Steven Schockaert | 2023 | arXiv preprint (peer-review status not confirmed in source record) | arXiv:2309.15217 | arXiv API record | Reference-free RAG evaluation metrics; contrast with ThreatWeave's labeled offline harness | VERIFIED (preprint) |
| 10 | `simoni2024morse` | MoRSE: Bridging the Gap in Cybersecurity Expertise with Retrieval Augmented Generation | Marco Simoni; Andrea Saracino; Vinod P.; Mauro Conti | 2024 | arXiv preprint (publication status not stated in record) | arXiv:2407.15748 | arXiv API record | Security-domain RAG chatbot; adjacent system, no comparison performed | VERIFIED (preprint) |
| 11 | `zhao2024cyberrag` | Ontology-Aware RAG for Improved Question-Answering in Cybersecurity Education | Chengshuai Zhao; Garima Agrawal; Fan Zhang; Tharindu Kumarage; Zhen Tan; Yuli Deng; Ying-Chih Chen; Huan Liu | 2024 | arXiv preprint; comment: accepted at IEEE BigData 2025 | arXiv:2412.14191 | arXiv API record | RAG + ontology validation for cybersecurity QA; adjacent to evidence-grounding idea | VERIFIED (preprint; acceptance per source comment) |
| 12 | `min2023factscore` | FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation | Sewon Min; Kalpesh Krishna; Xinxi Lyu; Mike Lewis; Wen-tau Yih; Pang Wei Koh; Mohit Iyyer; Luke Zettlemoyer; Hannaneh Hajishirzi | 2023 | EMNLP 2023 main (per source comment) | arXiv:2305.14251 | arXiv API record | Atomic-claim decomposition pattern used by ThreatWeave's claim extraction | VERIFIED |
| 13 | `dhuliawala2023cove` | Chain-of-Verification Reduces Hallucination in Large Language Models | Shehzaad Dhuliawala; Mojtaba Komeili; Jing Xu; Roberta Raileanu; Xian Li; Asli Celikyilmaz; Jason Weston | 2023 | arXiv preprint (peer-review status not stated) | arXiv:2309.11495 | arXiv API record | Model-side verification passes; contrast with ThreatWeave's external verifier | VERIFIED (preprint) |
| 14 | `manakul2023selfcheckgpt` | SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models | Potsawee Manakul; Adian Liusie; Mark J. F. Gales | 2023 | EMNLP 2023 main (per source comment) | arXiv:2303.08896 | arXiv API record | Evidence-free consistency-based factuality check; comparator class for claim verification | VERIFIED |
| 15 | `wadden2020factfiction` | Fact or Fiction: Verifying Scientific Claims | David Wadden; Shanchuan Lin; Kyle Lo; Lucy Lu Wang; Madeleine van Zuylen; Arman Cohan; Hannaneh Hajishirzi | 2020 | EMNLP 2020 (proc.) | 10.18653/v1/2020.emnlp-main.609 | OpenAlex/Crossref DOI record (ACL Anthology ID `D19-1221`/`D19-1260` guesses were checked and are **different papers** — not cited) | Claim-against-evidence verification pattern with SUPPORT/REFUTE labels | VERIFIED |
| 16 | `maynez2020faithfulness` | On Faithfulness and Factuality in Abstractive Summarization | Joshua Maynez; Shashi Narayan; Bernd Bohnet; Ryan McDonald | 2020 | ACL 2020 (proc.) | 10.18653/v1/2020.acl-main.173 | Crossref | Documents faithfulness failures in generation; motivation for grounding and abstention | VERIFIED |
| 17 | `xiong2024uncertainty` | Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs | Miao Xiong; Zhiyuan Hu; Xinyang Lu; Yifei Li; Jie Fu; Junxian He; Bryan Hooi | 2024 | ICLR 2024 (per source comment) | arXiv:2306.13063 | arXiv API record | Answer-uncertainty policy comparator in the research question; documents overconfidence and weakness on professional-domain tasks | VERIFIED |
| 18 | `guo2017calibration` | On Calibration of Modern Neural Networks | Chuan Guo; Geoff Pleiss; Yu Sun; Kilian Q. Weinberger | 2017 | ICML 2017 (per source comment) | arXiv:1706.04599 | arXiv API record | What calibration would require before any detector-risk signal can be called calibrated | VERIFIED |
| 19 | `mitreattack` | MITRE ATT&CK® | The MITRE Corporation (organizational author) | ongoing | Knowledge base (website) | https://attack.mitre.org/ | Project website (not re-fetched for this audit) | Retrieval corpus content (697 documents) derives from this knowledge base | VERIFIED (organizational website reference; content version not pinned in this draft) |

## Items requiring further confirmation before journal/conference submission

1. **Entry 19 — ATT&CK version.** The corpus metadata records a creation date
   (2026-09-20) but no ATT&CK version number; the knowledge-base version must
   be pinned in the manuscript text.
2. **Entries 8–11, 13 — preprint status.** All are arXiv-verified only.
   Peer-reviewed venue claims must be re-checked at submission time (entry 11
   reports acceptance via its own arXiv comment, which is not a primary
   venue record).
3. **Entry 9 (Ragas).** Venue/publication status was not stated in the arXiv
   record; do not attribute a conference venue without checking.
4. **Scope of review.** 19 individually verified references do not constitute
   a systematic review; the eligibility criteria (year/venue/database) recorded
   as "HISTORICAL ONLY" in `RESEARCH_AUDIT.md` §1 must be re-established
   before any novelty claim.
5. **Full-text reading.** Reported findings of cited works were not re-read in
   full text for this draft; the related-work section therefore describes only
   the problem, method, and general contribution as stated in primary records.
   Any sentence asserting a specific numeric result from a cited paper must be
   re-verified against that paper before submission.
