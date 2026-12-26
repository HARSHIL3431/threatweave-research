# Draft A — Claim–Evidence Annotation Protocol

**Status: DECISIONS #1 AND #2 APPROVED by researcher (this session).
Aggregation rule below as approved supersedes the earlier draft
contradiction-wins rule. Protocol NOT YET EXECUTED — no annotation conducted.**

Research question: does incorporating a calibrated ML detection-risk signal
into evidence-acquisition and claim-verification policy improve the
reliability of cybersecurity incident explanations beyond policies driven
by retrieval quality and answer uncertainty alone?

## A1. Annotation unit

One **atomic factual claim** paired with one **evidence passage**.

- *Atomic factual claim*: a single verifiable assertion with one subject,
  one predicate, and one effective evidence need (e.g., "Flow X targeted
  destination port 443", "T1011 describes data theft via C2 web traffic").
- *Evidence passage*: one retrieved chunk (MITRE technique text, flow-fact
  record, or detector-context record) with preserved provenance
  (source ID, retrieval rank at collection time, corpus version).

## A2. Passage-level stance labels

| Stance | Meaning | Example |
|---|---|---|
| `SUPPORTS` | The passage directly entails or confirms the claim. | Claim "T1041 is exfiltration over C2" + T1041 definition passage. |
| `CONTRADICTS` | The passage directly conflicts with the claim. | Claim "T1011 means data destruction" + T1011 exfiltration definition. |
| `IRRELEVANT` | The passage neither supports nor contradicts the claim. | Unrelated technique text; score-only context for a factual claim. |

## A3. Claim-level gold verdicts

| Verdict | Meaning (approved operational definitions) |
|---|---|
| `SUPPORTED` | ≥1 passage SUPPORTS and none CONTRADICTS the claim. |
| `CONTRADICTED` | ≥1 passage directly CONTRADICTS the claim and none SUPPORTS it. |
| `INSUFFICIENT_EVIDENCE` | Relevant corpus evidence exists, but it does not establish the claim (including mixed support + contradiction, flagged separately). |
| `UNVERIFIABLE` | The claim cannot be checked from this corpus at all, including unsupported attribution or intent claims and claims requiring unavailable incident facts. |

## A4. Annotator instructions

1. **Segmentation.** Split compound claims so each unit has one evidence
   need. Preserve exact claim text and passage text verbatim; record
   character spans where tooling permits.
2. **Provenance.** Record source ID, corpus version, and retrieval rank for
   every passage. Never merge passages across sources.
3. **Direct vs indirect support.** Only direct entailment counts as
   `SUPPORTS`. Topical relatedness without entailment is `IRRELEVANT`;
   related-but-inconclusive material yields claim-level
   `INSUFFICIENT_EVIDENCE`.
4. **Contradiction vs absence.** `CONTRADICTS` requires a direct conflict.
   Missing evidence must never become `CONTRADICTS`; absence of support
   must never become `SUPPORTED`.
5. **Conflicting evidence.** Record each passage stance independently. A
   claim with both SUPPORTS and CONTRADICTS passages keeps both findings
   and resolves per the aggregation rule (A5) — conflicts are never
   hidden in a single verdict.
6. **Multiple passages.** Judge each pair independently, then aggregate.
7. **External knowledge.** Claims requiring knowledge outside the supplied
   passages are marked `UNVERIFIABLE` unless the protocol extension for
   named authoritative sources is approved; cite any admitted source.
8. **Dataset facts vs inference.** Flow-feature restatements are judged
   against flow records; behavioral interpretations against ATT&CK text;
   the two must not be conflated.
9. **ATT&CK mappings.** A technique ID is SUPPORTED only when the passage
   definition entails the claimed behavior; candidacy language ("possible",
   "candidate") caps at `INSUFFICIENT_EVIDENCE` for confirmation claims.
10. **Intent, causality, compromise, impact.** CICIDS2017 records flow
    features, not attacker intent, successful compromise, causality, or
    business impact. Do not infer intent, attribution, causality,
    successful compromise, or impact from CICIDS2017 flow features and
    labels alone. Claims asserting these are `UNVERIFIABLE` on dataset
    evidence alone; reviewers must not infer them from anomaly scores.
11. **Missing/ambiguous/out-of-scope evidence.** Thin queries, degenerate
    inputs, and out-of-corpus claims resolve to `INSUFFICIENT_EVIDENCE`
    (evidence exists but inconclusive) or `UNVERIFIABLE` (no assessable
    evidence), with the gap named.

## A5. Claim-level aggregation rule — **APPROVED (#2), deterministic**

1. At least one `SUPPORTS` passage and no `CONTRADICTS` passages → `SUPPORTED`.
2. At least one `CONTRADICTS` passage and no `SUPPORTS` passages → `CONTRADICTED`.
3. Both supporting and contradicting passages → `INSUFFICIENT_EVIDENCE`
   with a separate `conflict_flag=true`. Mixed-evidence cases and conflict
   rates are reported separately; contradictory passages are never
   silently discarded.
4. Neither supporting nor contradicting passage → distinguish
   `INSUFFICIENT_EVIDENCE` from `UNVERIFIABLE` using the approved
   definitions in #1/A3 and the annotation guide.
5. Predictive/impact claims about the future are `UNVERIFIABLE` by rule
   (no retrieval evidence can settle them).
6. All passage-level judgments are preserved alongside the gold label.

## A6. Record fields (approved)

Each annotated pair records: claim text, passage text, passage provenance
(source ID, corpus version, retrieval rank at collection), stance, and
reviewer rationale. Each claim record adds: the gold verdict, the list of
contributing passage IDs, `conflict_flag` (true when both SUPPORTS and
CONTRADICTS passages exist), preserved original judgments, and the
adjudicated result. Uncertainty is preserved, not averaged away.

*Amendment note: the A5 rule above replaces the earlier draft rule under
which any direct contradiction forced `CONTRADICTED`. Rationale:
mixed-evidence claims carry both signals and must remain analyzable as
conflict cases rather than being collapsed into contradiction.*
