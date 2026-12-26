# Proposed Contribution and Research Questions — ThreatWeave

**Status of everything in this document:** the questions are **open**, the
contributions are **proposed**, and the evidence column says what exists today.
Nothing here is a result.

---

## 1. Central research question (verbatim from the manuscript)

> **Does a calibrated detector-risk signal improve cybersecurity explanation
> reliability beyond retrieval-quality and answer-uncertainty policies?**

Source: `ThreatWeave_Mentor_Draft_v4.tex` §4.2 (label: *framing, `BLOCKED`
for testing*); frozen at protocol `DRAFT-E:7-12` per `RESEARCH_AUDIT.md`.
Preregistration: **not externally registered**.

### Sub-questions (verbatim, with current status)

| ID | Question | Status label in manuscript | Why |
|---|---|---|---|
| RQ1 (feasibility) | Can an anomaly-score-to-risk mapping be defined, calibrated on data separate from held-out evaluation, and shown to be valid? | `BLOCKED` | No support-score definition exists; calibration is gated |
| RQ2 (measurement) | Under human-adjudicated claim–evidence labels, how reliable are explanations produced under different evidence-acquisition policies (A1, A2, A3, C, D, placebo)? | `BLOCKED` | 0 of 42 adjudications recorded; policies A3, C, D, placebo gated |
| RQ3 (descriptive) | What are the measured characteristics of the frozen detector and of the offline retrieval and guard harnesses? | `DESCRIPTIVE ONLY` | Answered descriptively in the manuscript's results section |

---

## 2. Six propositions that must not be conflated

A recurring error in this research area is treating adjacent achievements as
if they answered the central question. They are distinct propositions:

| # | Proposition | Status | Evidence |
|---|---|---|---|
| P1 | Existing work uses retrieval to ground cybersecurity explanations | **Established prior work** | Screened papers: MoRSE-style CTI RAG, CyberRAG (Blefari), EFIR, CyberFluxAI, CloudTrail RAG, timeline reconstruction |
| P2 | Existing work verifies or repairs unsupported claims | **Established prior work** | EFIR (SOC claim verification + repair, 300-claim human annotation, checker accuracy 0.91, κ=0.692); VICTOR (claim-level verification) |
| P3 | Existing work uses uncertainty to guide retrieval or abstention | **Established prior work** (generator-side signals) | VICTOR (token-entropy-guided verification depth + abstention), general domain |
| P4 | Existing work uses detector confidence/risk to condition downstream LLM analysis | **Partially established** — triage/retrieval and action gating exist | Federated-IDS pipeline gates LLM+RAG on detector confidence (on CICIDS2017) but measures detection metrics only; CyberFluxAI gates *actions* on anomaly scoring, prototype-only |
| P5 | ThreatWeave **proposes** conditioning its explanation policy on a calibrated detector-risk signal | **PROPOSED** | Design exists in protocols (DRAFT-E policies); no calibrated signal exists yet |
| P6 | Detector-risk conditioning **improves** explanation reliability (empirically demonstrated) | **BLOCKED / untested** | Requires: calibrated score + adjudicated labels + executed policy comparisons + pre-specified statistics — none exist |

**Rule stated in the manuscript (§4.1):** evidence for P1–P4 does **not**
establish P5 or P6. No novelty claim is made from title/architecture
differences; `RESEARCH_AUDIT.md` §1 records novelty as **UNVERIFIED** and the
gap statement remains **PRELIMINARY**.

---

## 3. Contribution table (what is claimed vs what is missing)

| Established prior work | ThreatWeave's implemented components | Proposed research contribution | Evidence currently available | Validation still required |
|---|---|---|---|---|
| Retrieval-augmented grounding of cybersecurity text (P1) | 697-doc ATT&CK index, MiniLM-L6-v2 384-d, FAISS top-5 retrieval, offline benchmark harness (`VERIFIED` as components) | Use retrieval as the *evidence supply* for claim-checked incident reports, not as the answer itself | Retrieval P@5 0.253/0.263, R@5 0.600/0.625, MRR@5 0.536/0.518 — **`PRELIMINARY`, synthetic labels** | Human-adjudicated retrieval labels (0/25 done); DI-001 adjudication; held-out size/acceptance criteria owner decisions |
| Claim verification and repair (P2) | `POST /verify-claims` (isolated, default-off), deterministic-lexical v1, 4-verdict vocabulary, 6 abstention states, aggregation rules (`VERIFIED` as behaviour) | Compare claim-verification *policies* (A1/A2 open; A3/C/D/placebo gated) under adjudicated labels | Verifier semantics + tests recorded (92/44/15-test batches, self-reported); no quality evaluation | NLI verifier implementation + validation (#7 blocked); 42-label adjudication (#5 pending); policy execution |
| Uncertainty-guided abstention (P3) | Abstention implementation (6 states), guard harness with documented states | Treat answer-uncertainty as a **comparator policy**, not the proposal | Guard Track A: n=55, unsafe-accept 0.0, Wilson CI [0, 0.0989] — **`DESCRIPTIVE ONLY`, synthetic** | Track B (real-LLM) execution; calibration of any uncertainty signal |
| Detector-signal-conditioned triage/action (P4) | Frozen E2 detector with exact thresholds and score semantics (`VERIFIED`); severity bands explicitly placeholders | Condition the **explanation policy itself** on a **calibrated** risk signal | Detector descriptive metrics only (pooled F1 0.6264/0.5858; port-shortcut finding; degenerate validation) — **`DESCRIPTIVE ONLY`** | Score definition + calibration on separate data (RQ1); versioned OP-B provenance record; threshold activation approval |
| — | End-to-end audited pipeline + full traceability (manuscript with 28 cited sources, every number source-traced) | An adjudicated, pre-specified test of P6 with cluster-aware statistics | Protocol stack (DRAFT-A…E) approved on paper (#1–#4, #6, #8, #9); audit trail | All of: annotations, calibration, policy runs, Track B, 8-cluster rule, preregistration |

---

## 4. What "contribution" may and may not be claimed today

**May be claimed (bounded, documented):**
- A frozen, hash-verified detector baseline with exact operating points and a
  documented port-shortcut finding (`DESCRIPTIVE ONLY`).
- An implemented, tested, isolated claim-verification surface with default-safe
  behaviour (`VERIFIED` as code/records).
- Offline evaluation harnesses usable as regression controls
  (`VERIFIED` as harnesses, `PRELIMINARY` as quality measurements).
- A fully source-traced documentation-stage manuscript and audit package.

**Must not be claimed (explicitly prohibited by the evidence labels):**
- That the central hypothesis holds, is supported, or is "promising" — it is
  `BLOCKED` and untested.
- Novelty — `UNVERIFIED`/`PRELIMINARY`; no systematic review exists.
- Calibrated probabilities, calibrated severity, or optimal thresholds — none
  exist (severity bands are documented placeholders; thresholds are
  protocol-defined).
- Semantic verification — the verifier is lexical only.
- Statistical significance, confidence intervals for detector metrics, or
  power — none computed; confirmatory analysis gated (8-cluster rule unmet).
- Production/deployment readiness — prohibited by `IMPLEMENTATION_AUDIT.md` §5.
