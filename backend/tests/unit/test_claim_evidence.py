"""Req 2 + 10: evidence association and duplicate handling."""
from app.schemas.verification import Claim, EvidenceItem, EvidenceKind
from app.services.claim_evidence import associate_evidence, dedupe_evidence
from app.services.claim_extraction import extract_claims
from app.services.claim_verification import build_evidence_items
from tests.unit.verification_helpers import sample_explanation, sample_technique


def _claim() -> Claim:
    return extract_claims(sample_explanation())[3]


def _item(eid: str, passage: str) -> EvidenceItem:
    return EvidenceItem(
        evidence_id=eid,
        evidence_kind=EvidenceKind.RETRIEVED_TECHNIQUE,
        source_id="T1011",
        passage=passage,
        retrieval_rank=1,
        retrieval_score=0.45,
        provenance={"technique_id": "T1011"},
    )


def test_technique_claim_associates_matching_record():
    items = build_evidence_items([sample_technique()])
    mapping, relevance = associate_evidence([_claim()], items)
    assert mapping["C4"]
    assert all(relevance[eid].directly_relevant for eid in mapping["C4"])


def test_duplicate_evidence_deduped_before_association():
    item = _item("E1", "T1011 Exfiltration Over Other Network Medium record.")
    dupes = [item, item.model_copy(update={"evidence_id": "E2"})]
    unique = dedupe_evidence(dupes)
    assert len(unique) == 1
    mapping, _ = associate_evidence([_claim()], dupes)
    assert len(mapping["C4"]) == 1


def test_source_boundaries_preserved_not_merged():
    first = _item("E1", "T1011 Exfiltration Over Other Network Medium record.")
    second = _item(
        "E2", "T1046 Network Service Discovery record.",
    ).model_copy(update={"source_id": "T1046"})
    mapping, _ = associate_evidence([_claim()], [first, second])
    assert mapping["C4"] == ["E1"]


def test_empty_retrieval_yields_empty_associations():
    mapping, relevance = associate_evidence([_claim()], [])
    assert mapping["C4"] == []
    assert relevance == {}
