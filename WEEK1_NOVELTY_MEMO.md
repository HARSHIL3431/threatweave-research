# Week 1 Novelty Memo — ThreatWeave

**Status: PROVISIONAL — narrow research gap; no broad novelty claim.**
**Evidence audit: OPEN (not closed).**
**Reconstructed: 2026-11-06.**

> **Provenance note.** The original Week 1 novelty memo was unavailable, so this memo
> was reconstructed from the discussion and from available repository records.
> **Reconstruction date: 2026-11-06.** Bibliography numbers for the five cited
> manuscript works are reconciled to the manuscript PDF (§8); any numbering beyond
> those, and all section wording outside the recorded corrections, remains
> provisional and must be reconciled if the original memo is recovered.

---

## 1. Scope

Documentation-only memo. It records the prior-art evidence relevant to the ThreatWeave
research gap, the source corrections (some from primary documents, some from
user-supplied reading marked as not independently verified), the screening
classifications, and the stop rule. It does not change approval records, experiment
status, or research gates, and it makes no performance or priority claim.

## 2. Novelty assessment (provisional, narrow)

The gap is stated **narrowly and provisionally**:

> No work in the reviewed material conditions individual-claim verification,
> acceptance, repair or abstention on a network-detector score.

The evaluation conditions are stated separately, as the proposed evaluation design:

> The proposed evaluation will compare the mechanism at matched inference cost using
> human-adjudicated claim-support labels.

This wording is **provisional**. The underlying search is keyword-based and
non-systematic; absence from the reviewed material is **not** absence from the field.
No claim of priority, novelty or superiority is made anywhere in this memo. Every
component class involved (retrieval grounding, claim verification and repair,
uncertainty-guided verification/abstention, detector-gated triage, risk-gated action
selection) has identified precedent; only the specific combination above is asserted
to be unaddressed, and only provisionally.

## 3. Stop rule

**If prior work is found that conditions individual-claim verification, acceptance,
repair or abstention on a network-detector score, reassess the novelty claim and
consider shifting to verifier validation.**

This stop rule is active and unmodified.

## 4. Source evidence (corrected)

### 4.1 EFIR — Taysi et al. (2026) [17]

**Primary source for the reported table values: Table VII, PDF page 7.**

| Reported quantity | Value (Table VII, PDF p. 7) |
|---|---|
| Inter-rater agreement | **0.703** |
| Cohen's κ, four-class | **0.604** |
| Cohen's κ, binary | **0.689** |
| Checker accuracy | **0.910** |

**Source-discrepancy note.** The paper is internally inconsistent: the **abstract
reports κ = 0.692**, while the **running text reports four-class κ = 0.606**.
**Table VII reports 0.604 (four-class) and 0.689 (binary).** This memo cites Table VII
for all table values. **0.692 is an abstract value and is not reported as a Table VII
value.** Where an older project document quotes `κ=0.692`, that quotation traces to the
abstract, not to Table VII.

EFIR remains an **uploaded-paper audit result** (local PDF). Screening status: partial
extraction including Table VII — **screened, not fully read**.

### 4.2 CyberFluxAI — Albeez et al. (2026) [13]

**Corrected source references (printed pages):**

| Item | Printed page(s) |
|---|---|
| Algorithm 2 and the risk-gated **block / approval / no-action** logic | **71542–71543** |
| Faithfulness-verifier description | **71533–71534** |
| Faithfulness Score definition and reported result | **71546** |

**Reported definition (p. 71546):**

> **Fs = 1 − (unsupported statements ÷ total statements)**

**Reported result (p. 71546):** mean Faithfulness Score **0.97**, range **0.93–1.00**.

**Characterisation of the verifier (precise).** The paper describes **validation
scripts that compare numeric and categorical statements against ground-truth fields**.
The verifier's **tolerance limit is fixed (printed page 71534); no risk-dependent
tolerance was identified.** This mechanism is **not** semantic entailment verification
and must not be described as such.

**Central distinction (preserved).** CyberFluxAI has **both** a composite risk score
**and** a separate faithfulness verifier — but **the published description reviewed does
not establish that the risk score controls claim-level verification or abstention.**
The risk score feeds the risk-gated action block (block / approve / no-action,
pp. 71542–71543); the verifier's tolerance is fixed (p. 71534).

CyberFluxAI remains an **uploaded-paper audit result**. Screening status: partial
extraction — **screened, not fully read**.

### 4.3 VICTOR — Stephen and Vignesh R (2026) [18]

**Author attribution corrected.** The byline reads **"Samuel Stephen, Vignesh R"**; the
running head reads **"S. Stephen and V. R."** The citation form used throughout this
memo, in text and in the bibliography, is **"Stephen and Vignesh R"**; the earlier
abbreviated surname-with-ampersand form is not used anywhere in this memo. The
manuscript reference number is **[18]**.

VICTOR remains an **uploaded-paper audit result**. Screening status: partial extraction
— **screened, not fully read**.

### 4.4 Fernández Saura et al. (2026) — detector-gated triage

Uploaded-paper audit result (local PDF). Screening status: partial extraction —
**screened, not fully read**. The section and journal-page references below are
**user-supplied reading, not independently verified in this handoff**; they must not
be described as independently checked.

User-supplied references (manuscript ref **[10]**):

- **§3.3, p. 3** — alert triage by detector confidence.
- **§4.4.1, p. 5** — the 85% experimental threshold and the LLM-confidence
  retraining gate.
- **§6.2.2, p. 12** — automated fact-checking identified as future work.

What the source supports: alerts whose detector confidence falls **below a
pre-established threshold (85% in their experiments)** are routed to a local LLM for
**re-evaluation of the alert (triage)**. What it does **not** support: any
claim-level verification, acceptance, repair or abstention. Fernández Saura et al.
must not be represented as performing claim-level verification.

### 4.5 CyberRAG — Blefari et al. (2026)

Uploaded-paper audit result (local PDF). Screening status: partial extraction —
**screened, not fully read**. Metadata collision retained: the
local `CyberRAG.pdf` (Blefari) is a different work from the same-titled
`zhao2024cyberrag` preprint (arXiv:2412.14191); the two must not be conflated.

The section and journal-page references and reported figures below are **user-supplied
reading, not independently verified in this handoff**; they must not be described as
independently checked. Author form: **Blefari et al.**; manuscript reference number
**[12]**.

User-supplied references:

- **§3.1, p. 6** — classifier-confidence selection.
- **§5.2, p. 9** — 0.5 confidence cutoff; reported accuracy change from **84.75% to
  94.92%**.

**Distinction preserved.** These passages concern **classifier-confidence selection**
over candidate routing; they are **not** evidence of claim-level verification. CyberRAG
must not be described as demonstrating claim-level verification unless its source
explicitly supports that claim.

### 4.6 External sources — SURE-RAG, D2R-RAG

**SURE-RAG** and **D2R-RAG** are **external sources — keyword-level identification only.
They are not uploaded-paper audit results** and no claim about their contents beyond the
identification is made here. Screening status for both: **screened, not fully read**.

Secondary-reference details recorded from the user's reading, **not verified against
primary records**:

- **SURE-RAG** — arXiv:2605.03534; Qiu, Han, Huang.
- **D2R-RAG** — PMLR, vol. 318, pp. 924–931; Hashemifar et al.

Both remain **provisional** and must be verified against primary records before either
is cited in a manuscript bibliography. This secondary metadata is **not** promoted to a
verified bibliography entry.

## 5. Screening classifications (retained)

| Source | Set | Screening status |
|---|---|---|
| EFIR (Taysi et al.) [17] | uploaded PDF | screened, not fully read (Table VII, PDF p. 7 read) |
| CyberFluxAI (Albeez et al.) [13] | uploaded PDF | screened, not fully read |
| VICTOR (Stephen and Vignesh R) [18] | uploaded PDF | screened, not fully read |
| Fernández Saura et al. [10] | uploaded PDF | screened, not fully read — section/page refs user-supplied, not independently verified |
| CyberRAG (Blefari et al.) [12] | uploaded PDF | screened, not fully read — section/page refs user-supplied, not independently verified |
| SURE-RAG | **external source** | **screened, not fully read** (keyword-only) |
| D2R-RAG | **external source** | **screened, not fully read** (keyword-only) |

Keyword-only screened papers remain marked **"screened, not fully read."** No entry in
this table is treated as fully read, and no missing page number has been supplied.

## 6. Related-work discussion (revised)

**Paragraph 1 — component precedents.**

> Recent work establishes several components of the proposed design separately.
> Evidence-first retrieval with claim repair for security-operations workflows is
> reported by EFIR [17], which also provides the human-annotation reference;
> uncertainty-guided claim-level verification with abstention is evaluated by VICTOR
> [18]; and CyberFluxAI [13] pairs a composite anomaly-risk score with a separate
> faithfulness verifier whose reported score is defined as
> Fs = 1 − (unsupported statements ÷ total statements) (mean 0.97, range 0.93–1.00,
> printed p. 71546) and whose validation scripts compare numeric and categorical
> statements against ground-truth fields under a fixed tolerance limit (printed
> p. 71534) — a field-comparison check rather than semantic entailment verification.
> **In the published description reviewed**, CyberFluxAI's risk score governs the
> risk-gated action block (block / approval / no-action, printed pp. 71542–71543) and
> does not control claim-level verification or abstention, and no risk-dependent
> verifier tolerance was identified.

**Paragraph 2 — detector routing, classifier-confidence selection, and the candidate
gap.**

> Detector-gated LLM triage also exists: in Fernández Saura et al. [10], detector
> confidence below a pre-established threshold (85% in their experiments) routes
> alerts to LLM re-evaluation — a routing decision over **alerts**, not over
> individual claims (user-supplied refs §3.3, p. 3; §4.4.1, p. 5; §6.2.2, p. 12).
> CyberRAG (Blefari et al. [12]) selects candidates by classifier confidence
> (user-supplied refs §3.1, p. 6; §5.2, p. 9, with a 0.5 cutoff and a reported
> accuracy change from 84.75% to 94.92%) — a **classifier-confidence selection** over
> candidates, not claim-level verification. What remains untested — and what this
> project therefore retains as a **provisional, narrow** candidate gap — is the
> mechanism-only statement of §2: **No work in the reviewed material conditions
> individual-claim verification, acceptance, repair or abstention on a network-detector
> score.** The proposed evaluation will compare the mechanism at matched inference cost
> using human-adjudicated claim-support labels.

*Editorial constraints observed in this discussion: Fernández Saura et al. is cited
only for alert-level triage routing (no claim-level verification is implied) and its
threshold wording is "below a pre-established threshold (85% in their experiments)";
the CyberRAG sentence is kept at the level of classifier-confidence selection; the
CyberFluxAI coupling statement uses "in the published description reviewed"; the
section and page references for Fernández Saura et al. and CyberRAG are **user-supplied
reading, not independently verified in this handoff**; the novelty wording stays
provisional and narrow, with no priority, established-novelty or superiority claim.*

## 7. Evidence-audit status

**OPEN — not closed.** The audit is not independently verified or closed while primary
metadata remains unresolved (items 4–5 below). The novelty assessment stays
**provisional**.

Items resolved in this round, **without independent verification here**:

1. **Fernández Saura et al. section/page references** — **CLOSED** on the basis of the
   user's supplied reading (§3.3, p. 3; §4.4.1, p. 5; §6.2.2, p. 12; manuscript ref
   [10]). Independent verification **not** performed in this handoff.
2. **Fernández Saura et al. 85% threshold wording/reference** — **CORRECTED** to
   "below a pre-established threshold (85% in their experiments)" on the basis of the
   user's supplied reading (§4.4.1, p. 5). Independent verification **not** performed
   in this handoff.
3. **CyberRAG section/page references** — **CLOSED** on the basis of the user's
   supplied reading (§3.1, p. 6; §5.2, p. 9; Blefari et al.; manuscript ref [12]).
   Independent verification **not** performed in this handoff.

Open items that must be resolved before the evidence audit can be closed:

4. **SURE-RAG / D2R-RAG primary metadata** — not yet confirmed against primary records
   (arXiv:2605.03534; PMLR vol. 318, pp. 924–931 are secondary details only). **This is
   the remaining open evidence-audit item.**

*Caveat on items 1–3: they are closed **on the basis of the user's supplied reading**;
independent verification of those readings against the documents has not been performed
in this handoff, so they are recorded as supplied, not as independently verified.*

Untouched by this memo: **approval records, experiment status, and research gates**
(all remain as recorded in `DECISIONS_AND_GATES.md`,
`docs/reliability/claim-evidence-annotation/APPROVAL-REGISTER.md`, `EXPERIMENTS.md`).
No change is made to NLI model acquisition status or to annotation, calibration,
threshold, or confirmatory-analysis authorization.

## 8. Bibliography (manuscript reference numbers)

Cited works carry the manuscript PDF's reference numbers. SURE-RAG and D2R-RAG are
listed unnumbered and provisional, as external keyword-level identifications.

[10] Fernández Saura et al. (2026). *Enhancing federated intrusion detection through
LLM-driven alert enrichment and collaborative threat information sharing*. Future
Generation Computer Systems 178, 108319. DOI 10.1016/j.future.2025.108319.
**Section/page references (§3.3, p. 3; §4.4.1, p. 5; §6.2.2, p. 12) are user-supplied
reading — not independently verified in this handoff.**

[12] **Blefari et al.** (2026). *CyberRAG* (local PDF; distinct from
`zhao2024cyberrag`, arXiv:2412.14191). **Section/page references (§3.1, p. 6; §5.2,
p. 9) and the 0.5 / 84.75% → 94.92% figures are user-supplied reading — not
independently verified in this handoff.**

[13] S. O. Albeez et al. (2026). *CyberFluxAI: A GenAI-Powered System for Rapid and
Explainable Cybersecurity Incident Response*. IEEE Access, vol. 14, p. 71525.
DOI 10.1109/ACCESS.2026.3688669. — printed pp. 71533–71534, 71542–71543, 71546.

[17] Taysi et al. (2026). *Evidence-First Retrieval Augmented Generation with Claim
Repair for Security Operations Center Workflows* (EFIR). ICHORA 2026 (IEEE).
DOI 10.1109/ICHORA69329.2026.11537178. — table values cited from **Table VII, PDF p. 7**.

[18] **Stephen and Vignesh R** (2026). *Uncertainty-guided claim-level verification with
adaptive retrieval for hallucination mitigation in LLMs* (VICTOR). Computers and
Electrical Engineering 140, 111514. DOI 10.1016/j.compeleceng.2026.111514.
Byline "Samuel Stephen, Vignesh R"; running head "S. Stephen and V. R."
**Manuscript reference number [18].**

*External sources — unnumbered, provisional; not promoted to verified bibliography
entries:*

- **SURE-RAG** — secondary details recorded (arXiv:2605.03534; Qiu, Han, Huang).
  **External source, not an uploaded-paper audit result.** Verify against the primary
  record before citing; do not cite as verified.
- **D2R-RAG** — secondary details recorded (PMLR, vol. 318, pp. 924–931; Hashemifar
  et al.). **External source, not an uploaded-paper audit result.** Verify against the
  primary record before citing; do not cite as verified.

## 9. Unresolved citation and formatting issues

1. **Original memo not recovered** — section numbering and any wording outside the
   recorded corrections are reconstructed (reconstructed 2026-11-06); reconcile when
   the original is supplied. Bibliography numbers for the five cited manuscript works
   are reconciled to the manuscript PDF ([10], [12], [13], [17], [18]).
2. **Independent verification of the user-supplied references not performed** —
   Fernández Saura et al. [10] and CyberRAG (Blefari et al.) [12] section/page
   references, the "(85% in their experiments)" wording, and the CyberRAG 0.5 /
   84.75% → 94.92% figures are recorded as supplied reading; the evidence audit cannot
   be called independently verified on that basis.
3. **SURE-RAG / D2R-RAG metadata** — unverified against primary records; both remain
   external, keyword-only sources marked "screened, not fully read." **This is the
   remaining open evidence-audit item.**
4. **Consistency follow-up outside this memo** (not changed here, flagged only): several
   project documents still use the abbreviated two-author form with an ampersand instead
   of the required form "Stephen and Vignesh R" —
   `MENTOR_REVIEW_PACKAGE/05_Literature_Review/Literature_Review_Summary.md`,
   `MENTOR_REVIEW_PACKAGE/05_Literature_Review/Relevant_Papers_Index.md`,
   `THREATWEAVE_COMBINED_GAP_MATRIX_AND_RECOMMENDATION.md`,
   `paper_audit_2026-10-17/refinement_round/local_pdf_literature_screening.md`,
   `paper_audit_2026-10-17/refinement_round/chatgpt_handoff_report.md`.
5. **Legacy κ = 0.692 quotations** elsewhere in the project trace to the EFIR abstract,
   not to Table VII; they are outside this memo's scope and are listed here so they are
   not mistaken for Table VII values.
