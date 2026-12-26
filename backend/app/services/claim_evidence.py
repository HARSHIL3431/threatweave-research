"""Stage B — evidence association (deterministic, provenance-preserving).

Maps each claim to the specific evidence items that could support or
contradict it. Source boundaries are preserved: evidence from different
sources is never merged, and duplicate evidence items are de-duplicated
before association so repeated chunks cannot inflate support.
"""
import re
from typing import Dict, List, Tuple

from app.schemas.verification import Claim, EvidenceItem

_TOKEN_RE = re.compile(r"[a-z0-9]+")
_STOPWORDS = frozenset(
    {
        "the", "and", "with", "from", "that", "this", "for", "are",
        "was", "were", "has", "have", "not", "but", "you", "your",
        "which", "such", "into", "over", "under", "between", "per",
    }
)
_TECHNIQUE_ID_RE = re.compile(r"\bT\d{4}(?:\.\d{3})?\b", re.IGNORECASE)
_MIN_TOKEN_OVERLAP = 2


def content_tokens(text: str) -> frozenset:
    """Lowercase alphanumeric tokens minus stopwords (deterministic)."""
    return frozenset(
        t for t in _TOKEN_RE.findall((text or "").lower())
        if len(t) > 2 and t not in _STOPWORDS
    )


def dedupe_evidence(items: List[EvidenceItem]) -> List[EvidenceItem]:
    """Remove exact duplicate evidence, preserving first-seen order."""
    seen = set()
    unique: List[EvidenceItem] = []
    for item in items:
        key = (item.evidence_kind.value, item.source_id, item.passage)
        if key in seen:
            continue
        seen.add(key)
        unique.append(item)
    return unique


def _technique_ids(text: str) -> frozenset:
    return frozenset(m.upper() for m in _TECHNIQUE_ID_RE.findall(text or ""))


def _association(
    claim: Claim, item: EvidenceItem
) -> Tuple[bool, bool]:
    """Return (associated, directly_relevant) for one claim/evidence pair."""
    claim_ids = {
        str(t).upper() for t in (claim.entities.get("technique_ids") or [])
    }
    item_ids = _technique_ids(item.source_id) | _technique_ids(item.passage)
    if claim_ids and (claim_ids & item_ids):
        return True, True
    kind = item.evidence_kind.value
    overlap = content_tokens(claim.normalized_text) & content_tokens(
        item.passage
    )
    token_match = len(overlap) >= _MIN_TOKEN_OVERLAP
    if kind == "retrieved_technique":
        # Technique records associate by ID match (direct) or substantive
        # token overlap; the kind alone is not enough, so rival records
        # without any link stay unassociated and sources stay separate.
        return (True, False) if token_match else (False, False)
    if kind in (claim.required_evidence_kinds or []):
        return True, True
    if token_match:
        return True, False
    return False, False


def associate_evidence(
    claims: List[Claim], evidence: List[EvidenceItem]
) -> Tuple[Dict[str, List[str]], Dict[str, EvidenceItem]]:
    """Associate claims with evidence IDs; returns (mapping, relevance).

    The second return value maps evidence ID -> a copy of the item with the
    ``directly_relevant`` flag resolved for the claim that associated it
    most strongly (ID/type match wins over token overlap).
    """
    unique = dedupe_evidence(evidence)
    mapping: Dict[str, List[str]] = {}
    relevance: Dict[str, EvidenceItem] = {}
    for claim in claims:
        associated: List[str] = []
        for item in unique:
            ok, direct = _association(claim, item)
            if not ok:
                continue
            associated.append(item.evidence_id)
            resolved = relevance.get(item.evidence_id)
            flagged = item.model_copy(update={"directly_relevant": direct})
            if resolved is None or (direct and not resolved.directly_relevant):
                relevance[item.evidence_id] = flagged
        mapping[claim.claim_id] = associated
    return mapping, relevance
