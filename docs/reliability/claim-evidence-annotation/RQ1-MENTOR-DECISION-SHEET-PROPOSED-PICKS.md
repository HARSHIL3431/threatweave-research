# RQ1 Mentor Decision Sheet — Proposed Picks (for review, not approval)

**Status: EVERY ITEM BELOW IS PROPOSED — NOT APPROVED.** This one-page sheet
summarizes researcher recommendations for mentor review. It decides nothing,
approves nothing, and changes no status. It accompanies
`RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md` (documentation-only pass, 2026-11-07).

## Proposed decision picks

| Item | Recommendation for mentor review | Status |
|---|---|---|
| **D-34** | Adopt Cohen (1960) *EPM* 20(1), 37–46 for κ and Gwet (2008) *BJMSP* 61(1), 29–48 for AC1 as the calculation method / authoritative reference for each statistic (per-axis, unweighted, claim-level, A5 applied per reviewer) | **PROPOSED — NOT APPROVED** (D-34 stays RD; no repository record specifies a formula, citation, or implementation; candidates recorded only) |
| **D-14** | Per-axis κ as primary; binary κ reported alongside (side by side, per `DRAFT-B` B4 vs protocol §6/§8 conflict) | **PROPOSED — NOT APPROVED** (D-14 stays RD) |
| **D-13** | Two-layer AUROC criterion: **point estimate ≥ 0.70 AND lower 95% confidence bound > 0.5** | **PROPOSED — NOT APPROVED** (D-13 stays RD; LCB layer consistent with register row #8 "AUROC CI > 0.5"; the 0.70 layer is unusable until the mentor decides and the register is amended) |
| **D-02** | Report `B`, `B_defined`, and `B_undefined` always; any interval computed on defined replicates only is labelled explicitly **conditional**, with the conditioning disclosed; the 5% undefined-replicate proportion is a **reporting flag**, not an automatic interval-suppression rule; undefined replicates never silently discarded | **PROPOSED — NOT APPROVED** (D-02 stays RD; this is a proposed reporting decision, not an approved statistical procedure; no bootstrap may run until an explicit undefined-replicate treatment decision is recorded) |
| **D-15** | Proposed reallocation **within the 60-window frame**: approximately **20 calibration windows, including the 10-window pilot, and 40 test windows** (alternative A — extend the frame — remains the other open option) | **PROPOSED — NOT APPROVED** (D-15 stays RD; requires a register row #6 amendment; neither option chosen) |
| **D-35** | Accept the four-population missing-score reporting (full adjudicated / policy-excluded `Unverifiable` / AUROC-eligible scored / missing-score, with counts, denominators, and adjudicated-class breakdown, policy exclusion kept separate from missing scores); the missing-score sensitivity analysis remains **out of scope — proposed, unapproved, not run** | **PROPOSED — NOT APPROVED** (D-35 stays RD; the approved `Unverifiable` exclusion (D-12) is unchanged — widening it requires a register amendment) |

**D-15 yield caveat (mandatory reading):** the estimated yield of **roughly 300
claims is a planning estimate only** — it is **not a guaranteed yield** and is **not
evidence that the 30+30 per-class screen (register row #8) has been or will be
met**. **No windows have been allocated or sampled, and no annotation is
authorized.** The exact claim count remains fixed only after pilot yield
(`DRAFT-C` C4; D-08 RES), and the pilot itself is not authorized (D-26/D-28).

## Additional mentor decisions

- **D-05 / Reviewer decision #5:** whether a qualified second reviewer may
  double-annotate **100% of labeled claims** instead of the at-least-20% minimum;
  the second reviewer must **not be an author of the controlled cases**. Deadline
  13 Nov 2026 = researcher-supplied instruction dated 6 Nov 2026 (not missing
  evidence). **Status remains PENDING** (register row #5) — no response recorded,
  fallback not activated; 100% overlap is requested, not approved.
- **D-09 / NLI acquisition request (bundle Request 4):** acquisition remains
  **NOT AUTHORIZED**. Requested model: `cross-encoder/nli-deberta-v3-base`
  (candidate only). Outstanding prerequisites: an **unnamed lawful source**, a
  **pinned Hub revision**, a recorded **sha256**, a retained **license record**, the
  **`sentencepiece` dependency flag**, and `MODEL-ACQUISITION-CHECKLIST.md`
  **§§2–6**. Approval of this sheet must **not be inferred** from any decision on
  it — Request 4 is a separate, still-closed authorization (register #10 (a)(d);
  D-09 SA).
- **D-18 / designated manuscript baseline:** the designated dated baseline is
  **`Harshil_Thakkar_24aiml068.pdf`**, SHA-256
  **`32489b5a5813ac4b1eb3720005856c8214f5ce24e731e073831e43460bf3d976`**
  (8 pages; pdfTeX build 2026-10-27 06:18 UTC). It is **distinct from the current
  manuscript and from any mentor-reviewed version** — a post-R4 manuscript baseline
  is **not established** (D-33). **Mentor receipt remains unconfirmed** (D-31), and
  the corresponding **`.tex` source remains unlocated** (D-32).

## Status footer

- This decision sheet is **for mentor review, not approval**; every item is
  **PROPOSED — NOT APPROVED**.
- **Existing approval gates remain unchanged** (register rows #1–#10; reviewer
  decision #5 still PENDING; Requests 3 and 4 still NOT AUTHORIZED).
- **No experiments, acquisition, annotation, calibration, threshold activation, or
  verifier integration are authorized by this document.** No windows sampled, no
  bootstrap run, no statistic computed, no commit made.

*Documentation-only pass, 2026-11-07. Prepared from
`RQ1-PROTOCOL-PATCH-PROPOSAL-R4-REVIEW.md`; no protocol, register, DRAFT, audit,
manuscript, code, or experiment artifact was modified.*
