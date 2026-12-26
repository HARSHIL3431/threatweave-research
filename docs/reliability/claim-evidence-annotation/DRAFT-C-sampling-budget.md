# Draft C — Sampling Plan and Annotation Budget

**Status: DECISION #6 APPROVED FOR PLANNING by researcher (this session).
Budget figures are planning allocations only. No windows sampled; no
annotations created; pilot NOT started.**

## C1. Proposed budget

- Calibration: up to **40 windows**, including a **10-window pilot**.
- Held-out test: up to **80 windows**.
- No window overlap between calibration and test (enforced §C3).
- Second annotation: ≥20% if a qualified second reviewer is available.

## C2. Verified sampling frame (provenance audit, bounded)

- Three verified head slices (saved positions 0–1999): Friday-Morning,
  Friday-DDoS, Thursday-Afternoon — 6000 rows with established
  source-row mappings, float32-exact rescoring, 77/77 spot-checks.
- At window length 100 with minimum 20 valid flows: **60 candidate
  windows** (20/slice, single-file, remainder-free).
- These 60 are order-proxies, NOT independent incidents,
  chronologically verified windows, or a representative CICIDS2017
  sample. Do not describe them as such.

## C3. Sampling rules (proposed)

1. **Fixed-seed draw without label access.** Pre-register seed, stratum
   definitions (file × risk-tercile from saved scores only), and
   per-stratum quotas; draw with a seeded RNG; record seed, positions,
   source keys. Labels must not influence selection or quotas.
2. **Disjointness.** Enforced at source-row level (verified ranks) and
   window level: calibration and test windows share no rows; file-day
   membership logged per window; overlap check re-run before analysis.
3. **Risk-stratified distortion.** Stratifying by detector-risk tercile
   equalizes bands by construction and distorts natural prevalence.
   Report stratum prevalence separately; never present stratified
   accuracy as population accuracy.
4. **Weights/reporting.** If stratified sampling is approved, pre-register
   either inverse-prevalence weights or stratum-specific reporting (not
   both post hoc); unweighted pooled metrics on stratified samples are
   misleading and prohibited without a weighting plan.
5. **Unmapped positions excluded.** Only verified-rank positions may be
   sampled; deep/unmapped positions stay excluded until provenance is
   established per-window. No silent substitution.
6. **Extension prerequisites.** Sampling beyond the three slices requires:
   per-window mapping proofs of the same standard (survival + rank +
   spot-check), disjointness re-verification, and researcher sign-off.

## C4. Pilot specification (proposed)

- 10 windows from the 60 verified candidates, fixed-seed, stratum-spread
  across the three files where feasible; counts toward the 40-window
  calibration allocation (not additional).
- Pilot objectives: estimate claims-per-window yield, pair-stance
  prevalence (esp. CONTRADICTED rate), reviewer throughput, and agreement;
  re-assess the 30+30 feasibility floor before full calibration.
