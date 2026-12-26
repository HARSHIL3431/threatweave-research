# Local PDF Literature Screening — ThreatWeave (2026-10-17)

Documentation-only screening of all 15 PDFs in `C:\Users\Admin\Desktop\Refernce Papers\`.
Text extracted locally with `pypdf` (Python 3.12.4, already installed; no downloads,
no network). Extraction covered the first 3 pages (title/authors/abstract) and last
2 pages (references/declarations) of each PDF; the middle body pages were not
extracted, so method details beyond the abstract may be missing ("not visible in
extraction" is recorded where that matters).

Every metadata field below was recovered from the extracted local full text, not
from the filename. Where the extraction could not confirm a field, it is marked
"not visible". No content was inferred from filenames.

Screening questions (per paper):
- (a) upstream detector risk/confidence score conditions retrieval or explanation generation?
- (b) claim-level verification or claim repair?
- (c) uncertainty guides retrieval or abstention?
- (d) explanation reliability/faithfulness/grounding evaluated as an outcome?
- (e) cybersecurity domain?

ThreatWeave's differentiator under test: conditioning the *explanation policy* on a
*calibrated detector-risk signal*, with explanation reliability (human-adjudicated
claim–evidence labels) as the measured outcome, compared against retrieval-quality
and answer-uncertainty policies.

---

## Summary table

| PDF filename | Verified title | Research focus | Methods/evaluation | Relationship to ThreatWeave | Implication for gap claim | Metadata confidence |
|---|---|---|---|---|---|---|
| `3_RAG-Driven+Cybersecurity+Intelligence+...pdf` | RAG-Driven Cybersecurity Intelligence: Leveraging Semantic Search for Improved Threat Detection | Dense retrieval + KG + RAG for CTI ingestion and threat detection | Prototype on 2,400 CTI reports + synthetic alerts; P/R/F1, triage time; +25.7% detection F1 vs keyword baseline | (a) NO (b) NO (c) NO (future work) (d) YES (advisory hallucination rate) (e) YES | Grounding-in-CTI overlap only; no detector-signal conditioning | HIGH |
| `A Hybrid Machine Learning Framework for Security Intrusion Detection.pdf` | A Hybrid Machine Learning Framework for Security Intrusion Detection | FSVM (fuzzy-set SVM) + feature ranking for IDS | Kaggle binary dataset; compared vs 4 models; results not in extracted pages | (a) NO (b/c/d not visible) (e) YES | Detector-side baseline; no explanation component | HIGH |
| `A cases and clusters framework for recording...pdf` | A cases and clusters framework for recording, retrieving, and reusing response plans in structured cybersecurity incident management | CBR + clustering + ontology for retrieving/reusing IR plans | Cross-validation + real-world IR testing; ~10% precision gain from cluster-based query refinement | (a) NO (b) NO (c) NO (d) NO (qualitative XAI argument only) (e) YES | Retrieval-interpretability overlap; no detector signal, no grounding metric | HIGH |
| `Advancing Autonomous Incident Response.pdf` | Advancing Autonomous Incident Response: Leveraging LLMs and Cyber Threat Intelligence | RAG framework enriching SIEM alerts with CTI | Hybrid retrieval (VirusTotal + vector); LLM-as-judge cross-validated by experts on real+simulated alerts | (a) NO (b) NO (c) UNCLEAR — abstention instruction, no uncertainty signal (d) YES — groundedness scored (e) YES | Closest grounding-analogue; signal is retrieved CTI quality, not detector risk | MEDIUM (arXiv preprint, no venue/DOI beyond arXiv:2508.10677) |
| `Advancing Cyber Incident Timeline Analysis...pdf` | Advancing Cyber Incident Timeline Analysis Through Retrieval-Augmented Generation and Large Language Models | LLM+RAG for DFIR timeline reconstruction (GenDFIR) | Llama 3.1 8B + RAG on synthetic incident events; DFIR metrics + human evaluation | (a) NO (b/c not visible) (d) YES — reliability/robustness + human eval (e) YES | Reliability-of-LLM-explanations overlap; synthetic ground truth, no detector signal | HIGH (Computers 2025, 14, 67; DOI 10.3390/computers14020067) |
| `CyberFluxAI.pdf` | CyberFluxAI: A GenAI-Powered System for Rapid and Explainable Cybersecurity Incident Response | End-to-end alert-to-action IR with guarded autonomy | ELK + ATT&CK + RAG over playbooks; CIDDS/FluxSim/ACTION-Bench; MTTD 1.43 s, MTTR 3.30 s; faithfulness score reported | (a) NO in visible text — anomaly scoring feeds policy-as-code action gating (b) YES (verification-style narratives, no repair) (c) NO (d) YES (e) YES | **Strongest overlap**: pairs anomaly scoring with faithfulness-scored explanations, but score gates *actions*, not explanation policy; prototype, not live-SOC validated | HIGH (IEEE Access 14, 2026, p. 71525; DOI 10.1109/ACCESS.2026.3688669) |
| `CyberRAG.pdf` | CyberRAG: An agentic RAG cyber attack classification and reporting tool | Agentic RAG for real-time attack classification + reporting | SQLi/XSS/SSTI; >94% per-class accuracy (final 94.92%); explanations 0.94 BERTScore, 4.9/5 GPT-4 expert eval | (a) NO — conditioned on classifier labels (b) NO — iterative consistency loop, no claim decomposition (c) NO (d) YES (e) YES | Explanation-*quality* evaluation overlap, not risk-conditioned policy. **Note: distinct work from the same-titled preprint cited as `zhao2024cyberrag`** (different authors, venue, DOI) | HIGH (FGCS 176 (2026) 108186; DOI 10.1016/j.future.2025.108186) |
| `Enhancing federated intrusion detection...pdf` | Enhancing federated intrusion detection through LLM-Driven alert enrichment and collaborative threat information sharing | Federated IDS whose low-confidence alerts are re-evaluated by LLM + Federated RAG | Non-IID CICIDS2017; 4 LLMs; recall 75.85→91.47%, F1 86.27→95.54%; ~100–250 ms inference | (a) **YES** — "alerts with a confidence below a pre-established threshold are sent to a local LLM" (b) NO — alert-level, not claim-level (c) YES (confidence drives retrieval+LLM analysis; no abstention) (d) NO — detection metrics only, explanation reliability never measured (e) YES | **Closest architectural precedent** for detector-signal-conditioned LLM+RAG, but signal conditions *triage/retrieval*, not explanation policy; reliability outcome unmeasured — differentiator survives | HIGH (FGCS 178 (2026) 108319; DOI 10.1016/j.future.2025.108319) |
| `Evidence-First_Retrieval_Augmented_Generation...pdf` | Evidence-First Retrieval Augmented Generation with Claim Repair for Security Operations Center Workflows | SOC RAG trustworthiness pipeline (EFIR): routing, gap-fill, structured generation, claim verification, relinking, repair | 240-query open-retrieval benchmark + 3,060-query ablation on KEV/NVD/ATT&CK corpus (22,884 docs); 300-claim human annotation: checker accuracy 0.91, κ=0.692 | (a) NO — routing by attack context, not detector score (b) **YES** — four-verdict claim verification + repair (c) NO (d) YES — reliability/coverage/verified-actionability metrics (e) YES | **Most relevant to propositions (b)/(d)**: adjudicated claim-level verification in SOC domain; no detector signal involved. Raises the annotation standard ThreatWeave (0/42) has not met | HIGH (ICHORA 2026; DOI 10.1109/ICHORA69329.2026.11537178) |
| `Explainable Deep Learning-Based Feature Selection...pdf` | Explainable Deep Learning-Based Feature Selection and Intrusion Detection Method on the Internet of Things | SHAP-based interpretable feature selection for encrypted-traffic NIDS | CICIDS2017 + NSL-KDD; CNN + random forest; vs information gain and RFE | (a) NO (b/c not visible) (d) NO — interpretability as design input, not evaluated outcome (e) YES | Detector-side XAI baseline; zero overlap with explanation-policy conditioning | HIGH (Sensors 24, 5223 (2024); DOI 10.3390/s24165223) |
| `RLFE-IDE.pdf` | RLFE-IDS: A framework of Intrusion Detection System based on Retrieval Augmented Generation and Large Language Model | RAG-augmented IDS: LLM classifies flows from retrieved similar flows (FE-Net embedder) | 4 datasets + real-network deployment; ChatGLM3-6B; 98.56% vs 99.36% LLM-IDS accuracy, 1 GPU | (a) NO — similarity-driven retrieval (b) NO (c) NO (d) NO — accuracy only (e) YES | Retrieval-quality-policy baseline in cyber IDS; no explanation component | HIGH (Computer Networks 268 (2025) 111341; DOI 10.1016/j.comnet.2025.111341) |
| `Retrieval-Augmented Large Language Model for AWS...pdf` | Retrieval-Augmented Large Language Model for AWS Cloud Threat Detection and Modelling: CloudTrail Mitre ATT&CK Mapping | Two-step RAG (Gemini 2.5 Pro) mapping CloudTrail events to ATT&CK | 200 CloudTrail events (122 malicious/78 benign, Stratus Red Team); 78% acc/85% prec/79% F1 vs 46%/45% baseline; expert annotation, 90% IAA | (a) NO — RAG performs detection itself (b) NO (c) NO (d) NO/UNCLEAR — retrieval-vs-generation error taxonomy, not explanation faithfulness (e) YES | Represents the retrieval-quality arm; its error analysis (retrieval-generation gaps 60%, KB gaps 20%) motivates detector-risk signaling as the untested third policy | MEDIUM (CMC 87(2):100 (2026); DOI 10.32604/cmc.2026.077606; venue line run-together in extraction) |
| `Security Information Event Management data acquisition...pdf` | Security Information Event Management data acquisition and analysis methods with machine learning principles | SIEM-based intrusion detection via ML (log clustering + RF) | TF-IDF + K-means + Random Forest; SIEM data + CICIDS2017 web-attack logs (~15k rows); RF effectiveness 0.97 | (a) NO (no LLM/retrieval stage) (b/c/d not visible) (e) YES | Data-engineering/detector baseline; cannot threaten the differentiator | HIGH (Results in Engineering 22 (2024) 102254; DOI 10.1016/j.rineng.2024.102254) |
| `The Grounded-but-Wrong Gap in Cybersecurity RAG...pdf` | The Grounded-but-Wrong Gap in Cybersecurity RAG: Evidence from a Bilingual Benchmark and Multi-Judge Evaluation | SENTINEL-QA: grounding vs factual correctness decoupling in cybersecurity QA | 70 bilingual (EN/MK) items, 146 sources; 4 pipelines × 3 generators × k∈{1,3,5}; 4-model judge panel; 7,280 judge records | (a) NO (b) per-claim verification as measurement, not repair (c) NO (d) **YES** — grounding/correctness as separate outcomes (e) YES | Directly supports the *evaluation-design premise* of ThreatWeave: grounding alone is an insufficient reliability target → justifies adjudicated claim–evidence labels | HIGH (Information 2026, 17, 790; DOI 10.3390/info17080790) |
| `Uncertainty-guided claim-level verification...pdf` | Uncertainty-guided claim-level verification with adaptive retrieval for hallucination mitigation in LLMs | VICTOR: token-entropy-guided claim verification + BM25 retrieval + revision + abstention | FEVER/HaluEval/TruthfulQA; gemma3:1b via Ollama (CPU); 500 samples/dataset; ablations + GPU comparison vs CoVe/SH2/CEDA | (a) NO — generator-side entropy, not external detector (b) **YES** (c) **YES** — uncertainty-driven verification depth + abstention (d) YES — precision/recall of verification (e) NO — general-domain hallucination mitigation | Establishes uncertainty-guided verification+abstention as an *evaluated comparator class* (proposition c); its signal is the generator's own uncertainty, not a detector risk | HIGH (Computers and Electrical Engineering 140 (2026) 111514; DOI 10.1016/j.compeleceng.2026.111514) |

---

## Per-paper screening notes (evidence quotes and gaps)

### 1. RAG-Driven Cybersecurity Intelligence (Gandhi, 2023)
- Title/venue/DOI from p.1: "International Journal of Research and Applied Innovations (IJRAI)", "Volume 6, Issue 3, May-June 2023", "DOI:10.15662/IJRAI.2023.0603003". Single author: Sahaj Tushar Gandhi.
- Findings quoted: "25.7% increase in detection F1 over keyword/TTP-matching based baseline"; "lowered hallucination rate on generated advisories by 45%".
- Limitations stated: "indexing corpus quality reliance and possible privacy leakage in retrieval".
- Screening caveat: claimed effect sizes are self-reported on synthetic ground truth; treated as descriptive only. Not cited in the manuscript (low venue tier, no bearing on the detector-signal proposition).

### 2. Hybrid ML Framework for Intrusion Detection (Alanazi et al., 2024)
- "CSSE, 2024, vol.48, no.3"; "DOI: 10.32604/csse.2024.042401"; published 20 May 2024.
- Dataset: "a publicly available dataset from Kaggle" (binary labels) — not CICIDS2017.
- Results section not in extracted pages (1–3, 16–17 only): numerical findings "not visible in extraction".

### 3. Cases-and-clusters response-plan framework (Guerra et al., 2025)
- "Engineering Applications of Artificial Intelligence 160 (2025) 111831"; DOI 10.1016/j.engappai.2025.111831.
- Framed as XAI decision support: "effective incident response demands explainable outputs from AI-based decision-support systems".
- Limitations: "the combined reuse of multiple response plans is still developed manually".

### 4. Advancing Autonomous Incident Response (Tellache et al., 2025)
- arXiv:2508.10677v1 [cs.CR], 14 Aug 2025. No venue/DOI beyond arXiv visible.
- Abstention instruction present in prompt ("If the answer cannot be deduced from the context, do not give an answer") but no uncertainty signal → (c) UNCLEAR.
- Numeric results not visible in extracted pages; cited in manuscript only for the groundedness-scoring practice.

### 5. Cyber Incident Timeline Analysis (Loumachi et al., 2025)
- "Computers 2025, 14, 67" (MDPI, published 13 February 2025); DOI 10.3390/computers14020067.
- Synthetic ground truth ("tested on synthetic cyber incident events in a controlled environment"); human evaluation supports but does not adjudicate claims.

### 6. CyberFluxAI (Albeez et al., 2026)
- "VOLUME 14, 2026", p. 71525; "Digital Object Identifier 10.1109/ACCESS.2026.3688669". End page not visible in the local copy — recorded in the bibitem.
- Strongest overlap found: anomaly scoring + evidence-grounded narratives + explicit faithfulness score. Screening judgment: the anomaly signal "triggers guardrailed actions"; no visible link from the score to conditioning retrieval or explanation generation in the extracted pages (body pages beyond 3 not extracted — this is an extraction limitation, flagged).
- Limitation stated: "the system is currently a research prototype and has not yet been validated in a live SOC or production environment."

### 7. CyberRAG (Blefari et al., 2026)
- FGCS 176 (2026) 108186; DOI 10.1016/j.future.2025.108186. Authors: Blefari, Cosentino, Pironti, Furfaro, Marozzo (Universita della Calabria).
- **Metadata collision warning**: the repository's cited `zhao2024cyberrag` (arXiv:2412.14191, ontology-KG CyberRAG) is a *different paper with the same name*. The manuscript now disambiguates them explicitly.

### 8. Federated IDS + LLM alert enrichment (Fernandez Saura et al., 2026)
- FGCS 178 (2026) 108319; DOI 10.1016/j.future.2025.108319.
- The single most important screening result for the gap: detector-confidence-gated LLM+RAG exists, on the same dataset (CICIDS2017) — but conditions triage, measures detection metrics, and never measures explanation reliability.
- Limitations stated: "potential model poisoning and deployment complexity"; inference "orders of magnitude slower than the base model".

### 9. EFIR (Taysi et al., 2026)
- ICHORA 2026 (IEEE); DOI 10.1109/ICHORA69329.2026.11537178. Authors from MDP Group (Istanbul) + Istanbul Technical University.
- Verified-quote highlights: verifier verdicts "supported / insufficient / unsupported / contradicted"; "checker accuracy of 0.91 and inter-rater κ = 0.692" (300 claims); "96.8% of queries are already clean" in the 3,060-query ablation (verify-repair effect concentrated on 98 affected queries).
- Limitations stated: KEV-seeded corpus; "metric comparability is only partial"; annotation on 300 claims "sampled from explicit CVE control queries"; baselines are "mechanism-faithful in-stack implementations rather than official reproductions".
- Relevance: adjudicated claim-level verification is feasible in the SOC domain — this is the standard ThreatWeave's 0/42 status has not met. Cited in manuscript.

### 10. Explainable feature selection for IoT NIDS (Chen et al., 2024)
- Sensors 24, 5223 (2024); DOI 10.3390/s24165223. Uses CICIDS2017 + NSL-KDD but detector-side only.

### 11. RLFE-IDS (Li et al., 2025)
- Computer Networks 268 (2025) 111341; DOI 10.1016/j.comnet.2025.111341.
- Limitations stated: "performance of RLFE-IDS on other test sets was not satisfactory"; prompt token limits.

### 12. AWS CloudTrail RAG (Adediran et al., 2026)
- CMC 87(2):100 (2026); DOI 10.32604/cmc.2026.077606. Authors: Goodness Adediran, Kenny Awuson-David, Yussuf Ahmed.
- Error taxonomy quoted: "retrieval-generation gaps (60%), knowledge base gaps (20%), and ambiguous ground truth (20%)".
- Limitations stated: results rest on "200-event dataset"; 2.3× cost, 2.7× latency.

### 13. SIEM data acquisition/analysis (Tendikov et al., 2024)
- Results in Engineering 22 (2024) 102254; DOI 10.1016/j.rineng.2024.102254. Detector/data-engineering only.

### 14. SENTINEL-QA / Grounded-but-Wrong (Pandilova et al., 2026)
- Information 2026, 17, 790; DOI 10.3390/info17080790 (MDPI, published 17 August 2026).
- Key finding quoted: "The two metrics decouple under graph-based retrieval augmentation ... it can even degrade factual correctness while grounding holds steady." Retriever coverage: "a relevant passage within its top five for 63% of questions".
- Directly supports ThreatWeave's evaluation-design premise (grounding-only is insufficient; adjudicated claim–evidence labels needed). Cited in manuscript.

### 15. VICTOR (Stephen & Vignesh, 2026)
- Computers and Electrical Engineering 140 (2026) 111514; DOI 10.1016/j.compeleceng.2026.111514.
- Uncertainty-guided verification + abstention + revision, general domain (FEVER/HaluEval/TruthfulQA), CPU, gemma3:1b. Establishes proposition (c) as evaluated; signal is generator-side entropy, not a detector risk. Cited in manuscript.

---

## Screening outcome for the research-gap claim

Five propositions were separated (and are now separated in the manuscript §4.1):

1. **Retrieval grounds cybersecurity explanations** — SUPPORTED by the screened set (papers 1, 4, 5, 6, 7, 9, 12, 14).
2. **Claims can be verified/repaired** — SUPPORTED (papers 9, 15).
3. **Uncertainty guides retrieval/abstention** — SUPPORTED for generator-side signals (paper 15).
4. **Detector confidence conditions downstream LLM analysis** — PARTIALLY SUPPORTED: triage/retrieval conditioning exists (paper 8), action gating exists (paper 6); neither measures explanation reliability.
5. **A calibrated detector-risk signal improves explanation reliability (tested)** — NOT evaluated in any of the 15 screened papers; untested in ThreatWeave.

The gap statement therefore becomes *narrower and better supported*, but stays
**PRELIMINARY**: this is a convenience sample of 15 locally held papers, not a
systematic search; absence from this sample is not absence from the field.

## Extraction failures and limitations
- All 15 PDFs extracted successfully with `pypdf` (no failures). Character counts 17k–40k per file.
- Limitation: only pages 1–3 and the last 2 pages were extracted; body sections (full methods, results tables, threats-to-validity) were read only where the abstract or extracted pages exposed them. Fields not visible are recorded as such.
- Limitation: PDF contents were read via local text extraction, not visually; figures/tables rendered as images were not interpreted.
- No network access was used; no DOI resolution was performed online (DOIs recorded as printed in the local copies).
