"""Stage A — atomic claim extraction (deterministic, offline, no LLM).

Converts a validated ``LLMExplanationOutput`` into atomic, independently
verifiable factual claims. Compound statements are split into sentences so
components with different evidence support become separate claims.

The extractor is intentionally lexical and conservative: speculative
interpretations are labelled ``interpretive``/``predictive`` rather than
rewritten into factual claims. Sentence splitting and classification are
fully deterministic (no randomness, no model calls).
"""
import re
from typing import Any, Dict, List, Tuple

from app.schemas.llm import LLMExplanationOutput
from app.schemas.verification import Claim, ClaimCategory, ClaimNature

_SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\n+|;\s*")
_WS_RE = re.compile(r"\s+")
_TECHNIQUE_ID_RE = re.compile(r"\bT\d{4}(?:\.\d{3})?\b", re.IGNORECASE)
_CVE_RE = re.compile(
    r"\bCVE[\s_\-]*\d{4}[\s_\-]*\d{4,}\b", re.IGNORECASE
)
_NUMBER_RE = re.compile(r"\b\d+(?:\.\d+)?\b")
_CONFIRMATORY_RE = re.compile(
    r"\b(confirmed|definitely|certainly|proof of|proves |proven |without a doubt|"
    r"beyond doubt|attributed to|compromise[ds]?|breach(?:ed|es)?|intrusion)\b",
    re.IGNORECASE,
)
_HEDGE_RE = re.compile(
    r"\b(not |n't|never|cannot|can't|unlikely|possible|possibly|potential|"
    r"candidate|may |might |could |suggest|appears|likely)\b",
    re.IGNORECASE,
)
_RECOMMENDATION_RE = re.compile(
    r"\b(should|must|recommend|suggest|consider|review|investigate|isolate|"
    r"quarantine|block|reset|verify|corroborat|monitor|escalate|collect)\b",
    re.IGNORECASE,
)
_PREDICTIVE_RE = re.compile(
    r"\b(will|would|could lead|may lead|impact|damage|loss|downtime|"
    r"exfiltrat\w+ data|in the future)\b",
    re.IGNORECASE,
)
_DETECTOR_RE = re.compile(
    r"\b(anomaly score|threshold|operating point|severity|flagged as)\b",
    re.IGNORECASE,
)
_FLOW_FACT_RE = re.compile(
    r"\b(destination port|bytes/s|packets/s|zero-duration|flow duration|"
    r"packet length|flow rate)\b",
    re.IGNORECASE,
)
_MITIGATION_TEMPLATE_RE = re.compile(
    r"mitigation\s*\(per\s+T\d{4}(?:\.\d{3})?\s*\):", re.IGNORECASE
)
_ABSENCE_RE = re.compile(
    r"\b(no|none|without|unable|cannot|can't|not confirmed|insufficient)\b",
    re.IGNORECASE,
)

# Fixed traversal order keeps claim IDs stable across runs.
_FIELD_ORDER = (
    "summary",
    "anomaly_assessment",
    "observed_indicators",
    "potential_attack_context",
    "recommended_actions",
    "limitations",
)


def split_sentences(text: str) -> List[str]:
    """Split free text into non-empty sentences/clauses deterministically."""
    if not isinstance(text, str):
        return []
    return [s for s in (p.strip() for p in _SENT_SPLIT_RE.split(text)) if s]


def normalize_text(text: str) -> str:
    """Lowercase, whitespace-collapsed form used for matching."""
    return _WS_RE.sub(" ", text.strip().lower())


def _classify(
    sentence: str, field: str, technique_ids: List[str]
) -> Tuple[ClaimNature, ClaimCategory, Dict[str, Any], List[str]]:
    """Classify one sentence into nature/category with evidence needs."""
    entities: Dict[str, Any] = {}
    # Field labels carry item indices ("limitations[0]"); route on the base.
    base = (field or "").split("[")[0]
    ids = [m.upper() for m in _TECHNIQUE_ID_RE.findall(sentence)]
    if ids:
        entities["technique_ids"] = sorted(set(ids))
    cves = _CVE_RE.findall(sentence)
    if cves:
        entities["cve_mentions"] = [c.upper() for c in cves]
    numbers = _NUMBER_RE.findall(sentence)
    if numbers:
        entities["numbers"] = numbers

    if base == "limitations":
        return (
            ClaimNature.INTERPRETIVE,
            ClaimCategory.LIMITATION,
            entities,
            [],
        )
    if cves:
        return (
            ClaimNature.FACTUAL,
            ClaimCategory.CVE,
            entities,
            ["none_available"],
        )
    # Remediation before technique IDs: "Mitigation (per T1011): ..." cites
    # an ID but asserts grounded advice, not attribution.
    if base == "recommended_actions" or _MITIGATION_TEMPLATE_RE.search(
        sentence
    ):
        return (
            ClaimNature.RECOMMENDATION,
            ClaimCategory.REMEDIATION,
            entities,
            ["retrieved_mitigation"],
        )
    # Unhedged confirmation dominates an ID mention: "confirmed as T1011"
    # is a confirmation assertion first, an ID reference second.
    if _CONFIRMATORY_RE.search(sentence) and not _hedged_before_confirmatory(
        sentence
    ):
        return (
            ClaimNature.FACTUAL,
            ClaimCategory.ATTACK_CONFIRMATION,
            entities,
            ["retrieved_technique"],
        )
    if ids or technique_ids:
        merged = sorted(set(ids) | {t.upper() for t in technique_ids})
        entities["technique_ids"] = merged
        return (
            ClaimNature.FACTUAL,
            ClaimCategory.TECHNIQUE_ATTRIBUTION,
            entities,
            ["retrieved_technique"],
        )
    if _RECOMMENDATION_RE.search(sentence):
        return (
            ClaimNature.RECOMMENDATION,
            ClaimCategory.REMEDIATION,
            entities,
            ["retrieved_mitigation"],
        )
    if _PREDICTIVE_RE.search(sentence):
        return (
            ClaimNature.PREDICTIVE,
            ClaimCategory.IMPACT,
            entities,
            [],
        )
    if _DETECTOR_RE.search(sentence):
        return (
            ClaimNature.FACTUAL,
            ClaimCategory.DETECTOR_OBSERVATION,
            entities,
            ["detector_fact"],
        )
    if _FLOW_FACT_RE.search(sentence):
        return (
            ClaimNature.FACTUAL,
            ClaimCategory.INDICATOR,
            entities,
            ["structured_fact"],
        )
    if base == "observed_indicators" and sentence:
        return (
            ClaimNature.FACTUAL,
            ClaimCategory.INDICATOR,
            entities,
            ["structured_fact"],
        )
    if _ABSENCE_RE.search(sentence):
        return (
            ClaimNature.INTERPRETIVE,
            ClaimCategory.LIMITATION,
            entities,
            [],
        )
    return (ClaimNature.FACTUAL, ClaimCategory.OTHER, entities, [])


def _hedged_before_confirmatory(sentence: str) -> bool:
    """True when a hedge/negation precedes the confirmatory term."""
    lowered = _WS_RE.sub(" ", sentence).lower()
    match = _CONFIRMATORY_RE.search(lowered)
    if not match:
        return False
    return bool(_HEDGE_RE.search(lowered[: match.start()]))


def extract_claims(explanation: LLMExplanationOutput) -> List[Claim]:
    """Extract atomic claims from every explanation field in fixed order."""
    claims: List[Claim] = []
    counter = 0

    def _add(field: str, sentence: str, span: int, extra_ids: List[str]) -> None:
        nonlocal counter
        counter += 1
        nature, category, entities, required = _classify(
            sentence, field, extra_ids
        )
        claims.append(
            Claim(
                claim_id=f"C{counter}",
                source_field=field,
                span_index=span,
                text=sentence,
                normalized_text=normalize_text(sentence),
                nature=nature,
                category=category,
                entities=entities,
                required_evidence_kinds=required,
                status="pending",
            )
        )

    for sentence_no, sentence in enumerate(split_sentences(explanation.summary)):
        _add("summary", sentence, sentence_no, [])
    for sentence_no, sentence in enumerate(
        split_sentences(explanation.anomaly_assessment)
    ):
        _add("anomaly_assessment", sentence, sentence_no, [])
    for idx, indicator in enumerate(explanation.observed_indicators):
        parts = split_sentences(indicator) or [indicator]
        for span, sentence in enumerate(parts):
            _add(f"observed_indicators[{idx}]", sentence, span, [])
    for idx, entry in enumerate(explanation.potential_attack_context):
        reason_parts = split_sentences(entry.reason) or [entry.reason]
        for span, sentence in enumerate(reason_parts):
            _add(
                f"potential_attack_context[{idx}].reason",
                sentence,
                span,
                [entry.technique_id],
            )
    for idx, action in enumerate(explanation.recommended_actions):
        parts = split_sentences(action) or [action]
        for span, sentence in enumerate(parts):
            _add(f"recommended_actions[{idx}]", sentence, span, [])
    for idx, limitation in enumerate(explanation.limitations):
        parts = split_sentences(limitation) or [limitation]
        for span, sentence in enumerate(parts):
            _add(f"limitations[{idx}]", sentence, span, [])

    return claims


def claim_source_item_index(source_field: str) -> Tuple[str, int]:
    """Split ``field[i]``-style labels into (base field, item index)."""
    match = re.match(r"^([a-z_]+)(?:\[(\d+)\])?", source_field or "")
    if not match:
        return source_field, 0
    base = match.group(1)
    index = int(match.group(2)) if match.group(2) is not None else 0
    return base, index
