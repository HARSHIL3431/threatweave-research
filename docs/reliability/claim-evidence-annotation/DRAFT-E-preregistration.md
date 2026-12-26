# Draft E — Experimental Pre-registration

**Status: DECISION #9 APPROVED by researcher (this session). Stop rules
and cluster rule frozen as written. NOT REGISTERED externally; no
policies evaluated; no confirmatory test run.**

## E1. Research question

Does incorporating a calibrated ML detection-risk signal into an
evidence-acquisition and claim-verification policy improve the
reliability of cybersecurity incident explanations beyond policies
driven by retrieval quality and answer uncertainty alone?

## E2. Frozen policies

- **A1:** fixed retrieval k=5. Open.
- **A2:** fixed two verification passes. Open.
- **A3:** fixed support threshold 0.80. **Blocked** (needs validated score).
- **C:** entropy-driven adaptive comparator. **Blocked** (no usable
  generation log-probabilities; cost-matching unestablished).
- **D:** detector-risk-conditioned policy. **Blocked** (needs risk
  calibration + validated support score).
- **Placebo:** 100 fixed-seed global risk-assignment shuffles. Defined;
  not run here.

## E3. Comparisons and metrics

- Primary: D vs budget-matched C (comparison executable only when both
  unblocked; currently neither is).
- Secondary: A1/A2 baselines; placebo risk-attribution check.
- Metrics: unsupported-claim rate (factual claims denominator),
  evidence-support/coverage on annotated pairs, selective risk and
  abstention correctness, verification coverage, contradiction rate,
  retrieval/verifier-call counts, tokens, latency; stratified by attack
  class and source file where meaningful; exclusions and verifier
  failures always reported.

## E4. Stop conditions (any one halts confirmatory progress)

1. Missing or invalid support scores. 2. Insufficient class counts
   (<30+30 floor). 3. Material annotation disagreement (kappa below the
   pre-registered floor or unresolved escalations). 4. Evidence-order
   sensitivity beyond tolerance. 5. Calibration↔test leakage.
6. Unestablished mapping for sampled windows. 7. No usable
   entropy/log-probability signal. 8. Cluster requirement unmet.

## E5. Cluster rule (frozen, unchanged)

Confirmatory inference requires ≥8 independent clusters. The current
design has **6 held-out file partitions across 3 held-out calendar-day
clusters** (Wednesday, Thursday, Friday) and does not meet that rule. CSV files must not be reclassified as
independent incidents to bypass this gate. Under current data the
confirmatory analysis is not executable; pilot/descriptive work does
not change this.
