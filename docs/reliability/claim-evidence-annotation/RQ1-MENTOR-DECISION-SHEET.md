# RQ1 Mentor Decision Sheet (from R4 protocol)

**Purpose: discussion aid for a researcher–mentor meeting. This is NOT an
approval record, preregistration, or authorization to execute. It grants
nothing and changes no status.** Created 2026-10-30 from the R4
`RQ1-VERIFIER-VALIDATION-PROTOCOL-R2.md` and
`RQ1-APPROVAL-REQUEST-BUNDLE-R2.md` (same directory). Do not edit the R4
documents, `APPROVAL-REGISTER.md`, `DRAFT-A`–`E`, or any audit file on the
basis of this sheet — recorded decisions flow through the owner's
authorized process.

**Standing context for every item:** #5 PENDING; annotation not authorized;
NLI acquisition not authorized; weights absent; smoke blocked; thresholds/
calibration not authorized; confirmatory inference blocked (3 day-clusters <
8 — all analyses EXPLORATORY). Nothing has been executed.

---

## A. Authoritative manuscript designation

**Current state (source-backed):** The mentor-reviewed PDF is **not present
in the environment** (re-verified 2026-10-30: repo `*.pdf`, Desktop,
`MENTOR_REVIEW_PACKAGE/` + `.zip`; only the unrelated
`frontend/docs/sample-incident-report.pdf` exists). The latest manuscript
on record is `ThreatWeave_Mentor_Draft_v4.tex` — **UNCOMPILED, no rendered
PDF ever produced** (`MENTOR_REVIEW_PACKAGE/02_Main_Paper/manuscript_status.md`).
**RQ-numbering difference:** v4 §4.2 (L382–397) defines RQ1 =
*anomaly-score-to-risk-mapping feasibility* and RQ2 = policy comparison
under adjudicated labels; the R4 protocol (researcher decision D6) adopts
RQ1 = *verifier-versus-human-label validation* and RQ2 = policy comparison
/ unsafe acceptance. The v4 manuscript file has not been synchronized.

**Options:**
1. Researcher provides the mentor-reviewed PDF; designate it authoritative.
2. Designate `ThreatWeave_Mentor_Draft_v4.tex` authoritative (with its
   risk-mapping RQ1).
3. Ratify the protocol's numbering (D6) and later amend the manuscript
   (a separate, explicitly authorized manuscript edit).

**Recommendation (process only, labeled as such — no version preference):**
the designation should be made **before any manuscript text cites this
protocol or its criteria**, per R4 protocol §1.

**Consequences:** (1) any PDF-vs-`.tex` divergence must then be documented,
not silently merged; (2) the protocol's adopted RQ1/RQ2 labels would
diverge from the authoritative manuscript and need reconciliation notes in
both directions; (3) numbering ratification makes protocol and manuscript
consistent but requires a future authorized manuscript revision.

**Register/approval update required:** designation recorded by the owner
(register note or audit entry); any manuscript edit separately authorized.

**Ask the mentor:** *"Which manuscript is authoritative for RQ numbering
and acceptance criteria — the mentor-reviewed PDF (to be provided), v4
`.tex`, or the protocol's adopted numbering with a future manuscript
amendment? And please note the RQ1 definition differs between them."*

---

## B. Sampling allocation (60-window frame vs 120-window allocation)

**Current state (source-backed):** verified frame = **60 candidate
windows** (3 head slices × 20, window length 100; `DRAFT-C` C2 —
order-proxies, not independent incidents, not representative). Approved
allocation (register #6, `DRAFT-C` C1) = **40 calibration (incl. 10 pilot)
+ 80 test = 120 windows — 2× the frame.** No allocation has been chosen
(R4 protocol §3, M4).

**Options:**
1. **Extend the frame** with per-window mapping evidence to the C2/C3.6
   standard (survival + rank + spot-check), disjointness
   re-verification, and researcher sign-off.
2. **Reallocate within 60**, e.g., **20 calibration (incl. 10 pilot) +
   40 test**.

**Tradeoffs:** (1) preserves the approved 120 volumes (more claims → better
chance at the 30+30 feasibility screen and narrower intervals) at the cost
of provenance work, verification latency, and an approval step; deep/
unmapped positions stay excluded — no silent substitution (`DRAFT-C` C3.5).
(2) fits the already-verified frame immediately, but halves volumes: fewer
claims per window-batch widen every interval and raise the risk of missing
the 30+30 screen after the pilot; also requires an explicit #6 amendment.

**Register/approval update required:** either way, #6 (approved-for-
planning) must be amended via an explicit owner/researcher approval —
option 1 additionally requires the C3.6 extension sign-off.

**Ask the mentor:** *"Do we invest in extending the sampling frame to
preserve the 120-window allocation, or reallocate within the verified
60-window frame (e.g., 20+40), accepting wider intervals? Note the pilot's
claims-per-window yield (C4) will sharpen this tradeoff — decide now or
after the (separately authorized) pilot?"*

---

## C. AUROC ≥ 0.70 criterion — which form?

**Current state (source-backed):** AUROC ≥ 0.70 is a **researcher-proposed,
unapproved** criterion (R4 §11, D4/M7). The register's governing record is
#8: 30+30 floor with **AUROC CI > 0.5** feasibility screen — unchanged. No
AUROC floor of either form exists in the register. The criterion applies to
**RQ1-NLI only** (RQ1-Lex has no support score and reports its overall
acceptance rate instead).

**Options:**
1. **Point estimate ≥ 0.70.**
2. **Lower cluster-bootstrap CI bound ≥ 0.70.**

**Difference and feasibility (at the currently planned scale — ~60 windows;
illustration ≈ 62 effectively independent accepted claims):** the expected
bootstrap interval is **wide**. (1) is operationally permissive — a pass is
possible while substantially lower true discrimination remains plausible
(weaker validation claim). (2) is a strong claim but **likely infeasible
at this scale** — an adequately discriminating verifier may fail on
interval width alone (false-negative validation failure), and passing it
would likely require the larger volumes from decision B. The two decisions
therefore interact.

**Recommendation (process only, labeled as such):** decide **B before or
together with C**, because the interval width — and thus the practical
meaning of either form — is driven by the sample size (protocol §9/§11
math). No criterion form is recommended on scientific grounds here.

**Register/approval update required:** whichever form is chosen becomes a
**new register entry** on approval; #8 stays as the feasibility screen;
nothing is gated until then.

**Ask the mentor:** *"For the proposed AUROC ≥ 0.70: point estimate or
lower CI bound? At ~60 windows the interval will be wide — the point
estimate is permissive; the lower bound may be unpassable. If the lower
bound is desired, does that change your decision on the sampling
allocation?"*

---

## D. Remaining metric defaults (confirm or amend)

| # | Default as written in R4 (source) | Exact decision needed | Where it must be recorded |
|---|---|---|---|
| D1 | **Miss-rate denominator** = all Axis-1-unsafe claims: `|accepted ∧ Axis-1 ≠ Supported| / |Axis-1 ≠ Supported|` (protocol §5.1) | Confirm or amend the denominator (e.g., exclusion rules for errored/abstained items in the denominator's construction) | Register note on adoption; annotation guide (DRAFT-B supplement) |
| D2 | **Benign-rejection rate** = `|rejected ∧ Axis-1 = Supported| / |Axis-1 = Supported|`, reported per perturbation type and on controls (protocol §8) | Confirm or amend; confirm "rejected" = any non-`SUPPORTED` verdict or abstention | Same as D1 |
| D3 | **Gwet's AC1** reported alongside Cohen's κ per axis, each with prevalence (protocol §6, M6) | Confirm AC1 as standard reporting (it is a reporting statistic, not a pass/fail criterion) | Register note on adoption (no new gate) |
| D4 | **100% overlap scope** — Requested under #5; scale ≈ 100 claims total (100% ≈ 100 double-labeled; 20% ≈ 20); mentor rationale: ~20 insufficient for stable κ (bundle Request 1, M6) | Two answers: (a) peer/supervisor **availability** for 100% (the #5 question itself); (b) researcher confirmation that "100%" covers **all items of the Route T benchmark and any subsequent real-data annotation** in the six-week scope | (a) `DRAFT-B` B4 answer + register row #5 update by owner; (b) register note / Request 3 materials |
| D5 | **< 5 clusters → inconclusive** for cross-cluster claims (protocol §10.3) — researcher-stated; **no source artifact records it** | Register the rule (new register/DRAFT-E note) or identify the record that already contains it | Register entry or DRAFT-E amendment via owner; until then it stays flagged as researcher-stated |

**Ask the mentor (rapid confirmation):** *"Can you confirm the five
defaults above — miss-rate denominator, benign-rejection definition, AC1
reporting, the 100%-overlap scope once availability is answered, and
registering the < 5-cluster inconclusive rule — or flag any you want
changed?"*

---

## Meeting agenda (10–15 min)

| Time | Item | Goal |
|---|---|---|
| 0:00–1:30 | Status recap | Gates unchanged; R4 applied; nothing executed; four decisions block Week-1 execution paths |
| 1:30–4:30 | **A — Manuscript authority** | Designate version; note RQ1 divergence; assign who records it |
| 4:30–8:00 | **B — Sampling allocation** | Choose extension vs reallocation (or defer to post-pilot yield, explicitly) |
| 8:00–11:00 | **C — AUROC form** | Point estimate vs lower bound; reconcile with B's volume implication |
| 11:00–13:30 | **D — Five defaults** | Confirm or amend D1–D5; flag D5 registration |
| 13:30–15:00 | Recording actions | Owner lists: register updates to make, #5 message to send, Request 4 lawful source to name; confirm no execution begins before grants |

**After the meeting (owner actions, not performed by this sheet):** record
decisions in the register via the authorized process; answer #5 with the
100%-overlap ask; keep Requests 1 and 4 as the Week-1 submissions
(submission timing ≠ execution). All gates remain as listed until each is
separately granted.

---

*Sources for this sheet: R4 protocol + bundle (this directory),
`APPROVAL-REGISTER.md` (#5, #6, #7, #8, #10), `DRAFT-A`–`E` (esp. C1/C2/
C3.5/C3.6/C4, D3/D4/D5, E4/E5), `MODEL-ACQUISITION-CHECKLIST.md`,
`CLAIM_VERIFICATION.md` §4, `support_score.py`,
`ThreatWeave_Mentor_Draft_v4.tex` L382–397,
`MENTOR_REVIEW_PACKAGE/02_Main_Paper/manuscript_status.md`, and the five
audit files (unchanged since `e3f4225`). The mentor-reviewed PDF remains
absent and was not reviewed.*
