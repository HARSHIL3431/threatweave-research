# Draft D — Verifier-Score Validation Plan

**Status: DECISION #8 APPROVED; DECISION #7 CANDIDATE SELECTED with smoke
test BLOCKED (weights absent — verified this session, see D5). No verifier
trained, calibrated, or validated; no thresholds activated.**

## D1. Current limitations (verified)

- Deterministic lexical baseline: categorical verdicts only, **no
  support score**; heuristic, not semantic verification.
- MiniLM embeddings (cached): cosine similarity measures retrieval
  relevance, **not entailment**; must never be presented as support.
- No NLI weights offline (HF cache: whisper + MiniLM only); torch +
  transformers installed but idle for this purpose.
- LLM self-reported confidence is uncalibrated (DI-007); generation
  exposes no log-probabilities.

## D2. Candidate approaches (conceptual; nothing installed/downloaded)

1. Future approved NLI model with verified entailment/contradiction/
   neutral label mapping (e.g., DeBERTa-class cross-encoder — candidate
   only, weights absent, mapping unapproved).
2. Separately approved alternative verifier with documented
   score semantics.
3. Lexical baseline retained as heuristic comparator only.

## D3. Validation plan for any future score-producing verifier

- **Discrimination (approved binary gate, #8):** AUROC on SUPPORTED (1)
  vs NOT SUPPORTED (0), where NOT SUPPORTED combines CONTRADICTED and
  INSUFFICIENT_EVIDENCE **for this binary analysis only**.
  `UNVERIFIABLE` is kept separate and excluded. All four gold-verdict
  counts are always reported; contradicted claims are reported
  descriptively even when too rare to reach 30. The 30-per-class minimum
  is a feasibility screen, not a power guarantee; examples must never be
  manufactured and the gate must not be relaxed after seeing results.
- **Clustering:** CIs must account for claims clustered within windows
  (cluster bootstrap at window/file level); effective-n reported.
- **Balance/ambiguity:** class prevalence reported; missing/ambiguous
  labels handled per pre-registered inclusion rules with sensitivity
  analyses; never silently dropped or merged.
- **Weak classes:** INSUFFICIENT_EVIDENCE/UNVERIFIABLE analyzed
  separately for abstention utility and coverage, excluded from AUROC.
- **Agreement effects:** primary metrics computed on adjudicated labels;
  sensitivity on single-reviewer labels; adjudication rate reported.
- **Order sensitivity & leakage:** evidence-order permutation checks;
  calibration↔test disjointness verified at row level; any leakage
  invalidates the validation.
- **Abstention utility/coverage:** selective risk/coverage curves on the
  binary subset plus coverage accounting for weak classes.
- **Probability calibration (Brier, reliability diagrams) ONLY if** the
  score is explicitly defined as a probability with a valid calibration
  procedure on separate calibration data. Otherwise prohibited.

## D5. Smoke-test protocol — cross-encoder/nli-deberta-v3-base (candidate selected, NOT validated)

**Gate status: BLOCKED — required weights absent.** Local HF cache
(`%USERPROFILE%\.cache\huggingface\hub`) verified this session to contain
only `faster-whisper-large-v3-turbo` and `all-MiniLM-L6-v2`; no DeBERTa,
cross-encoder, NLI, or MNLI files exist anywhere under the cache. No
download attempted (prohibited without authorization). **If the smoke test
fails or cannot run, the pilot must not start on this verifier.**

When weights are lawfully available locally, the smoke test (~20
hand-written claim–passage pairs: entailment/support, contradiction,
neutral/irrelevant, mixed evidence, long passages) must verify:

1. Offline execution: network disabled; all model/tokenizer files present
   locally (record file list + sha256).
2. True label mapping: inspect actual `id2label`/`label2id` config and
   raw logits; map entailment/neutral/contradiction indices from verified
   config + hand-written test behavior — never assume index order.
3. 512-token behavior: long-passage chunking strategy documented (chunk
   size, overlap, claim preservation per chunk, chunk-score aggregation,
   conflicting-chunk handling) and exercised by the long-passage cases.
4. Provenance recorded: model/tokenizer revisions + hashes, runtime,
   dependency versions, all test cases with expected vs observed outcomes
   and failures.
5. No dependency changes, production-code changes, or network downloads
   without separate explicit authorization.

Machine artifacts location (outside repo):
`%TEMP%\opencode\nli_smoke\` (scripts, cases, logits, logs). A results
memo (`SMOKE-RESULTS.md` in this directory) may be created **only after**
execution, recording pass/fail per requirement above. Acquisition
prerequisite: `MODEL-ACQUISITION-CHECKLIST.md` (same directory) — smoke
test stays BLOCKED until its §6 acceptance is met.

A passing smoke test establishes basic implementation feasibility ONLY —
not calibration, semantic validity, or research effectiveness.

## D4. Threshold gate (unchanged, still blocked)

Thresholds 0.70, 0.80, 0.90 (hence A3 and policy-D minima) **cannot be
activated** until the score, its interpretation, and its calibration
(if probabilistic) are approved AND validated on calibration data
separate from held-out evaluation. Validation failure or
unsuitability (AUROC CI overlapping 0.5, failed calibration,
instability, leakage) keeps A3/D blocked.
