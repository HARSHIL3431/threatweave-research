# Draft B — Reviewer Guide and Blinding Procedure

**Status: DECISIONS #3 AND #4 APPROVED by researcher (this session).
Decision #5 PENDING — peer/supervisor availability question recorded
below, fallback pre-specified but NOT activated. No reviewers designated;
no identities invented. No annotation conducted.**

## B1. Qualification requirements (proposed)

- Primary reviewer: cybersecurity analyst familiar with network-flow data
  and MITRE ATT&CK technique definitions.
- Taxonomy disputes (technique-vs-technique, tactic-family questions):
  ATT&CK-qualified reviewer or countersignature required.
- Disputed domain labels escalate per B3; never resolved by guessing.

## B2. Independent annotation before adjudication

1. Each reviewer judges every assigned pair independently, without seeing
   other reviewers' judgments or any model-generated verdicts.
2. Original judgments are preserved verbatim alongside the adjudicated
   result; adjudication adds a record, never overwrites.
3. Disagreements are recorded with positions and missing evidence named;
   irreconcilable cases stay explicitly unresolved.

## B3. Disagreements and escalation

- Passage-level disagreements: re-examine passage text + provenance;
  majority does not overrule a cited definitional conflict — escalate.
- Claim-level disagreements: apply aggregation rule A5 to each
  reviewer's pair judgments separately, then compare.
- Domain-specific escalation: taxonomy, intent, and impact disputes go
  to the qualified reviewer; rationale must state the exact question.

## B4. Second reviewer and agreement

- **PENDING — researcher action required first:** ask a peer or
  supervisor whether they can independently annotate the designated
  ≥20% subset. Record the answer here before proceeding; until then
  second-reviewer availability is unconfirmed.
- **Pre-specified fallback (NOT activated):** if no independent second
  reviewer is available, randomly select 20% of items, wait at least
  seven days, relabel without viewing original decisions, and report
  intra-annotator agreement explicitly as a limitation. This must never
  be described as inter-annotator agreement.
- Proposed statistic (when a second reviewer exists): Cohen's kappa on
  pair stances and on binary claim verdicts (SUPPORTED vs CONTRADICTED),
  with confidence intervals; raw agreement rates and adjudication rate
  reported alongside.
- Limitations: kappa is chance-adjusted, not truth-certified; low
  prevalence of CONTRADICTED deflates kappa — report prevalence with it.

## B5. Blinding procedure (proposed, feasibility-noted)

Blind reviewers to detector risk scores, model verdicts, retrieval
ranks/scores, and generated explanations wherever feasible:

- Present claim text + passages + provenance (source ID, corpus version)
  with ranks/scores redacted at presentation time.
- **Must remain visible:** full passage text, source identity, technique
  definitions, flow-record values under judgment. Redacting these would
  prevent fair judgment.
- Model-answer shielding: reviewers must not see the generated
  explanation or any automated verdict before recording judgments;
  agreement with a known model output is a new independent judgment only
  after unblinded review, never a confirmation.
- Feasibility limits: rank blinding is procedural (presentation layer),
  not cryptographic; small-team settings must document who prepared
  materials vs who judged. Residual leakage paths must be logged.
