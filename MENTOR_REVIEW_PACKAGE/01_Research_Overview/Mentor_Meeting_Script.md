# Mentor Meeting Script — ThreatWeave (3–5 minutes)

**Purpose:** a spoken walk-through for the mentor. Companion files:
`Research_Overview.md` (2-minute executive summary at its top) and
`03_Presentation/Presentation_Speaker_Notes.md` (per-slide notes).

**Honesty rules baked into this script:** everything the project *has* is
labelled "implemented" or "descriptive"; everything it *proposes* is labelled
"proposed" or "blocked". No result is presented as validated.

---

## [0:00–0:40] Opening — the problem

"Thank you for the time. ThreatWeave addresses a gap between two things security
teams already use: ML anomaly detectors that raise alerts, and language models
that write incident reports. Individually, both can be wrong in silent ways — a
detector can lean on a spurious feature, and a language model can produce a
confidently worded explanation that its evidence does not actually support.
Analysts inherit both failures. Our project asks how to connect them
*honestly*: use the detector's own risk signal to decide when an explanation
should be attempted, when more evidence should be retrieved, and when the
system should abstain instead."

## [0:40–1:30] The research question — explicitly open

"The scientific question is frozen and, I want to be clear, **not answered**:

> *Does a calibrated detector-risk signal improve cybersecurity explanation
> reliability beyond retrieval-quality and answer-uncertainty policies?*

Three sub-questions: feasibility of a calibrated risk mapping (blocked — no
score definition exists), measurement of explanation reliability under
human-adjudicated labels (blocked — zero of 42 labels adjudicated), and a
descriptive characterisation of the frozen detector and offline harnesses
(answered descriptively only). We are asking you to judge the *question*, the
*method*, and the *order of operations* — not to endorse a result."

## [1:30–2:30] What exists today (engineering vs science)

"On the engineering side, the pipeline is real and audited: a frozen Isolation
Forest on CICIDS2017 — 60 features, contamination 0.10, two frozen operating
points with exact recorded thresholds — retrieval over 697 MITRE ATT&CK
documents with MiniLM embeddings and FAISS, an isolated claim-verification
endpoint that is off by default, a deterministic lexical verifier that our own
documentation calls *a baseline heuristic, not semantic proof*, six abstention
states, and a guard harness. Test batches of 92, 44 and 15 tests are recorded
as passing in earlier sessions; we did not re-run anything for this package.

On the scientific side, everything is bounded. Pooled test F1 of 0.6264 at OP-A
is **descriptive only** — one dataset, no confidence intervals, dominated by
DoS days. Two findings are worth your attention: the destination-port feature
creates a **PortScan PR-AUC shortcut** from 0.03 to 0.51, and our validation
day is degenerate. Retrieval benchmark scores run on **synthetic** labels.
Guard results are **Track A synthetic only** — Track B with a real model was
never executed."

## [2:30–3:30] Known defects and honest limitations

"We found and disclosed three things a reviewer would otherwise find: first, a
pooled report labelled 'test days' actually mixes validation and test rows —
the manuscript uses test-only figures and discloses the arithmetic; the
defective artifact is still uncorrected. Second, the E1 and E2 model columns
use *different row sets* — the port feature is removed before deduplication —
so their columns are explicitly **not a matched comparison**, and differences
cannot be attributed solely to the port feature. Third, the literature gap is
labelled **PRELIMINARY**: we screened 15 local papers (first three and last two
pages of each), found work very close to us — detector-confidence-gated LLM
triage, anomaly-gated action selection, SOC claim repair with 300 annotated
claims, uncertainty-guided abstention — and we state that evidence for all of
those does **not** establish our question. No novelty claim is made."

## [3:30–4:30] Blockers and what we need from you

"Nothing in the research pipeline is unblocked by accident. The approval
register currently stands: decisions 1–4, 6, 8, 9 approved; **#5 pending — a
second-reviewer question that blocks all annotation**; **#7 blocked** because
the NLI weights are absent and acquisition is unauthorised; **#10 conditional,
documentation-only**. There are zero of 42 claim labels, zero of 25 retrieval
labels, no calibrated support score, no real-LLM run, and the eight-cluster
rule for confirmatory statistics is unmet with only three day-clusters.

The manuscript itself is structurally complete and fully source-traced, but it
has **not been compiled** — no local LaTeX engine exists and no Overleaf
session was used; compilation instructions are in the package.

What we need from you: five decisions — is the question narrow enough; is the
contribution defensible against this related work; which methodology pieces are
missing; which approvals to unblock first; and what the next milestone should
be. `07_Mentor_Checklist/Questions_for_Mentor.md` has them written out. I've
left the answers for you to fill in."

## [4:30–5:00] Close

"In short: the infrastructure and audit trail are solid, the evidence is
descriptive and honestly labelled, the hypothesis is blocked behind decisions
that are yours to make, and the package is designed so you can verify any
number against its primary artifact. Where should we start?"

---

**Delivery notes**
- Total read time ≈ 4 min 30 s at a measured pace.
- If time is short, cut [1:30–2:30] to the two findings (port shortcut,
  degenerate validation day) and go straight to [3:30].
- Never say "validated", "significant", "calibrated", or "novel" about any
  current result. If asked, the safe formulations are: "descriptive only",
  "not tested", "no calibrated signal exists", "the gap is preliminary".
