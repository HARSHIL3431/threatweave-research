# Model-Acquisition Checklist — cross-encoder/nli-deberta-v3-base

**Status: PREREQUISITE DOCUMENT. Weights absent as of this session; smoke
test BLOCKED. No downloads performed or authorized here. Candidate pinned —
MiniLM cosine similarity or any other verifier must not be silently
substituted.**

## 1. Candidate pinning

- Model: `cross-encoder/nli-deberta-v3-base`, used as a sequence-level
  NLI scorer (premise/candidate-passage, hypothesis/claim).
- Expected label set: entailment / neutral / contradiction (exact index
  mapping established only from inspected config + smoke behavior, D5.2).

## 2. Required files (all must be present locally before the smoke test)

| File | Purpose | Notes |
|---|---|---|
| `config.json` | Architecture + `id2label`/`label2id` | Mandatory; mapping source of truth |
| `tokenizer.json` | Fast tokenizer | Mandatory; avoids sentencepiece dependency |
| `tokenizer_config.json` | Tokenizer settings | Mandatory |
| `special_tokens_map.json` | Special tokens | Required if referenced by config |
| `spm.model` | SentencePiece model (DeBERTa-v3 slow path) | Only if slow tokenizer used — **not preferred**: `sentencepiece` is NOT installed; using it needs separate dependency authorization |
| `pytorch_model.bin` and/or `model.safetensors` (+ sharded index/metadata if sharded) | Weights | At least one complete weight format; `safetensors` 0.6.2 present, torch 2.10.0 present |
| Hub revision (commit hash) | Exact version identity | Recorded at acquisition; weights stored under `snapshots/<rev>/` |

Informational only (not integrity-gating): `.gitattributes`, `README.md`.

## 3. Revision identification

- Researcher records the Hub commit hash at acquisition time.
- Files placed in standard cache layout
  `models--cross-encoder--nli-deberta-v3-base/{blobs,snapshots/<rev>/,refs}/`
  or a plain versioned directory; either way the smoke test loads via an
  **explicit local path**, never a bare Hub ID.

## 4. Integrity verification (before smoke test)

1. Researcher records sha256 per file at acquisition (outside repo).
2. Re-verify locally, e.g. `Get-FileHash -Algorithm SHA256`, before any
   smoke execution; any mismatch aborts the smoke test.
3. Record verification output with the smoke artifacts.

## 5. Offline loading verification

1. Set `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1`.
2. Load with `local_files_only=True` (or equivalent) from the explicit
   local path; any network fetch attempt fails the check.
3. Confirm model class resolves to a DeBERTa-v3 sequence-classification
   head; print and record `id2label`/`label2id` verbatim.
4. Tokenizer check: `tokenizer.json` fast path loads without
   `sentencepiece`; if only the slow path works, stop — dependency
   change requires separate authorization.
5. Installed stack at checklist time (read-only): torch 2.10.0,
   transformers 4.57.1, safetensors 0.6.2, sentence-transformers 5.1.2;
   `sentencepiece` absent.

## 6. Acceptance to proceed

Smoke test may proceed only when: all §2 files present + §4 hashes match
+ §5 offline load succeeds with inspected label mapping. Otherwise the
gate stays BLOCKED and the pilot must not start on this verifier.
