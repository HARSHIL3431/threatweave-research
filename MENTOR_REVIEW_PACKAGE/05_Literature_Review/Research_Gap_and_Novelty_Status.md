# Research Gap and Novelty Status — ThreatWeave (mentor package, 2026-10-17)

**Headline statuses (unchanged, deliberately):**

| Item | Status | Where recorded |
|---|---|---|
| Literature gap | **PRELIMINARY** | manuscript §4.1 (`sec:gap`); screening report §"outcome" |
| Novelty claim | **UNVERIFIED — none is made anywhere** | `RESEARCH_AUDIT.md` §1; manuscript §4.1 closing sentence |
| Systematic literature review | **ABSENT** (no database search, no PRISMA, no eligibility record) | `RESEARCH_AUDIT.md` §1 |
| Preregistration | **NOT externally registered** | `RESEARCH_AUDIT.md` header |

---

## 1. The gap as the manuscript states it (§4.1, condensed)

After screening, the honest gap statement is *narrower* than the project's
original framing and is expressed as five separated propositions (see
`Literature_Review_Summary.md` §2). The surviving differentiator under test is:

> Condition the **explanation policy itself** on a **calibrated**
> detector-risk signal, and measure **human-adjudicated claim-level
> explanation reliability** as the outcome — compared against
> retrieval-quality and answer-uncertainty policy families.

Evidence for propositions P1–P4 (all partially or fully present in prior work)
**does not establish P5** (the calibrated-risk→reliability claim). The
manuscript states this rule explicitly.

## 2. Why no novelty claim is permitted

1. **No prior-art record exists to compare against** — the literature review
   is otherwise ABSENT in the authoritative audit; the 15-paper screening is
   a convenience sample, not a defensible novelty search.
2. **Title/architecture difference is not novelty** — "combining an Isolation
   Forest with RAG and an LLM" is not novel per se; each component class has
   clear precedent (EFIR, CyberFluxAI, CyberRAG, federated-IDS triage, VICTOR).
3. **Closest precedents are close** — detector-confidence-gated LLM triage
   exists on the same dataset (Fernandez Saura 2026); anomaly-gated action
   selection with faithfulness-scored narratives exists (CyberFluxAI 2026).
   Any novelty discussion must start from these, not from a claim that "nobody
   connects detectors to LLMs".
4. **The differentiator is currently untested in-house** — a proposed
   difference with no executed comparison cannot be advertised as a
   contribution (P5 = `BLOCKED`).

## 3. What would upgrade the gap from PRELIMINARY

All of the following are *requirements*, not predictions:

| Requirement | Current state | Gate |
|---|---|---|
| Systematic search (databases, queries, dates, eligibility criteria, PRISMA flow) | absent | mentor decision on scope/venue filters |
| Full-text review of candidate close work (not pages 1–3 + last 2) | partial extraction only | time/authorization; no automation used |
| A calibrated risk-signal definition (RQ1) | no definition exists | `BLOCKED` — calibration gated |
| At least one executed policy comparison under adjudicated labels (RQ2) | 0/42 labels; policies gated | approval #5 `PENDING` |
| Preregistered analysis plan with the 8-cluster rule met | 3 day-clusters; no registration | dataset expansion + registration decision |

Until then, every document in this package — and the manuscript — must keep
the gap labelled **PRELIMINARY** and must state that absence from the screened
sample is not absence from the field.

## 4. Competing explanations a mentor should press on

Even if P5 were eventually supported, alternative explanations must be ruled
out by design (recorded in `DRAFT-E:37-39` and the manuscript limitations):

- gains from **more computation/retrieval** rather than from the risk signal
  (placebo policy C is the control);
- gains from **answer-uncertainty alone** (that is why uncertainty policies
  are comparators, not the proposal);
- the **port-shortcut/spurious-feature** nature of the current detector
  score (L11 in `Results_Limitations.md`) — a calibrated signal built on a
  spurious feature may not transfer;
- **annotation artefacts** (single-reviewer labels; #5 pending; κ unmeasured).
