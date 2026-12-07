"""Source-bounded registry for BPHS Chapter 61 Ashtakavarga Daya variants.

This is a separate chapter-numbering/edition witness from the 97-chapter
VedicPupil/Santhanam source map. It is metadata only: the meaning of Karana
values and the exact Gunakara multiplier mapping are not yet frozen, so no
personal or synthetic lifespan calculation is performed here.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Aggregation = Literal["bhinna", "samudaya"]
ValueKind = Literal["rekha", "karana"]
RuleStatus = Literal["source_defined", "partial"]

# Chapter 61 v.3 says 32 total longevity types; v.15 says 30 Daya types.
# Preserve the source's unresolved arithmetic discrepancy.
SOURCE_STATED_TOTAL_LIFESPAN_TYPES = 32
SOURCE_STATED_DAYA_TYPES = 30


@dataclass(frozen=True)
class AshtakavargaDayaVariant:
    rule_id: str
    chapter: str
    verses: str
    aggregation: Aggregation
    value_kind: ValueKind
    divisor: int
    preprocessing: str
    calculation: str
    status: RuleStatus
    notes: str


VARIANTS: tuple[AshtakavargaDayaVariant, ...] = (
    AshtakavargaDayaVariant(
        rule_id="bhinna_rekha_div30",
        chapter="61",
        verses="13-15",
        aggregation="bhinna",
        value_kind="rekha",
        divisor=30,
        preprocessing="Trikona and Ekadhipatya Shodhana, then multiply by the source-stated Gunas",
        calculation="Each separate planetary Ashtakavarga's Rekha-derived value divided by 30 gives the corresponding planetary lifespan contribution.",
        status="source_defined",
        notes="Verse 14 explicitly states the Bhinna (separate) Ashtakavarga and divisor 30. Exact Gunakara mapping is referred to as 'Gunas' and requires collation with the source's preceding tables.",
    ),
    AshtakavargaDayaVariant(
        rule_id="samudaya_rekha_div27",
        chapter="61",
        verses="13-15",
        aggregation="samudaya",
        value_kind="rekha",
        divisor=27,
        preprocessing="Trikona and Ekadhipatya Shodhana, then multiply by the source-stated Gunas",
        calculation="The combined Ashtakavarga's Rekha-derived value divided by 27 gives the combined lifespan contribution.",
        status="source_defined",
        notes="Verse 14 explicitly distinguishes the combined (Samudaya) Ashtakavarga from the separate Bhinna calculation. The exact Gunakara mapping is not yet frozen.",
    ),
    AshtakavargaDayaVariant(
        rule_id="bhinna_karana_div30",
        chapter="61",
        verses="15",
        aggregation="bhinna",
        value_kind="karana",
        divisor=30,
        preprocessing="Same preceding Ashtakavarga placement, Shodhana and Guna steps",
        calculation="Apply the same Daya calculation to Karana values for the separate planetary Ashtakavargas; divisor 30.",
        status="partial",
        notes="Verse 15 explicitly introduces Karana-derived Daya alongside Rekha-derived Daya, but the meaning and construction of the Karana values are not defined in this passage. Do not assume they mean bindu/dot counts without a second witness.",
    ),
    AshtakavargaDayaVariant(
        rule_id="samudaya_karana_div27",
        chapter="61",
        verses="15",
        aggregation="samudaya",
        value_kind="karana",
        divisor=27,
        preprocessing="Same preceding Ashtakavarga placement, Shodhana and Guna steps",
        calculation="Apply the same Daya calculation to Karana values for the combined Ashtakavarga; divisor 27.",
        status="partial",
        notes="Verse 15 introduces the combined Karana-derived Daya but does not define the Karana value construction. Keep it separate from the Rekha/Samudaya arm.",
    ),
)


def get_variant(rule_id: str) -> AshtakavargaDayaVariant:
    for variant in VARIANTS:
        if variant.rule_id == rule_id:
            return variant
    raise KeyError(rule_id)


def validate_registry() -> None:
    ids = [variant.rule_id for variant in VARIANTS]
    if len(ids) != len(set(ids)):
        raise ValueError("Chapter 61 Ashtakavarga Daya IDs must be unique")
    for variant in VARIANTS:
        expected = 30 if variant.aggregation == "bhinna" else 27
        if variant.divisor != expected:
            raise ValueError(f"wrong divisor for {variant.rule_id}")


validate_registry()
