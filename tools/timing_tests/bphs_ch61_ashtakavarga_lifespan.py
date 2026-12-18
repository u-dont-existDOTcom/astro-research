"""Source-bounded registry for BPHS Chapter 61 Ashtakavarga Daya.

The fourfold Ashtakavarga method family is NOT the same thing as the four
Bhinna/Samudaya × Rekha/Karana output modes. The former are procedural
variants (standard/Prakramanugata × Kritavriddhi/Akritavriddhi); the latter
are data/aggregation modes specified in Chapter 61 verses 13-15.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Aggregation = Literal["bhinna", "samudaya"]
MarkKind = Literal["rekha", "karana"]
Procedure = Literal["standard", "prakramanugata"]
IncreasePolicy = Literal["kritavriddhi", "akritavriddhi"]


@dataclass(frozen=True)
class AshtakavargaDayaOutputMode:
    mode_id: str
    aggregation: Aggregation
    mark_kind: MarkKind
    divisor: int
    source_verses: str
    status: str
    notes: str


@dataclass(frozen=True)
class AshtakavargaProcedureVariant:
    variant_id: str
    procedure: Procedure
    increase_policy: IncreasePolicy
    source: str
    status: str
    notes: str


OUTPUT_MODES: tuple[AshtakavargaDayaOutputMode, ...] = (
    AshtakavargaDayaOutputMode(
        mode_id="bhinna_rekha_div30",
        aggregation="bhinna",
        mark_kind="rekha",
        divisor=30,
        source_verses="BPHS Ch.61 v.13-14",
        status="source_defined",
        notes="Separate planetary Ashtakavarga (Bhinna) Rekha/Sthana values, after the stated purification and Gunakara steps, divided by 30.",
    ),
    AshtakavargaDayaOutputMode(
        mode_id="samudaya_rekha_div27",
        aggregation="samudaya",
        mark_kind="rekha",
        divisor=27,
        source_verses="BPHS Ch.61 v.14",
        status="source_defined",
        notes="Combined (Samudaya) Rekha/Sthana values divided by 27.",
    ),
    AshtakavargaDayaOutputMode(
        mode_id="bhinna_karana_div30",
        aggregation="bhinna",
        mark_kind="karana",
        divisor=30,
        source_verses="BPHS Ch.61 v.15; Ch.66 v.72 for mark semantics",
        status="source_defined",
        notes="Separate planetary Ashtakavarga Karana/Bindu counts; v.15 says to repeat the preceding Daya procedure with Karanas.",
    ),
    AshtakavargaDayaOutputMode(
        mode_id="samudaya_karana_div27",
        aggregation="samudaya",
        mark_kind="karana",
        divisor=27,
        source_verses="BPHS Ch.61 v.15; Ch.66 v.72 for mark semantics",
        status="source_defined",
        notes="Combined Samudaya Karana/Bindu counts; v.15 says to repeat the preceding Daya procedure with Karanas.",
    ),
)

PROCEDURE_VARIANTS: tuple[AshtakavargaProcedureVariant, ...] = (
    AshtakavargaProcedureVariant(
        variant_id="standard_kritavriddhi",
        procedure="standard",
        increase_policy="kritavriddhi",
        source="Bṛhat Jātaka IX, Iyer 1885, p.111 commentary on Parashara",
        status="commentarial_classification",
        notes="Standard process with the increase rule applied.",
    ),
    AshtakavargaProcedureVariant(
        variant_id="standard_akritavriddhi",
        procedure="standard",
        increase_policy="akritavriddhi",
        source="Bṛhat Jātaka IX, Iyer 1885, p.111 commentary on Parashara",
        status="commentarial_classification",
        notes="Standard process without the increase rule.",
    ),
    AshtakavargaProcedureVariant(
        variant_id="prakramanugata_kritavriddhi",
        procedure="prakramanugata",
        increase_policy="kritavriddhi",
        source="Bṛhat Jātaka IX, Iyer 1885, p.111 commentary on Parashara",
        status="commentarial_classification",
        notes="Prakramanugata process with the increase rule applied.",
    ),
    AshtakavargaProcedureVariant(
        variant_id="prakramanugata_akritavriddhi",
        procedure="prakramanugata",
        increase_policy="akritavriddhi",
        source="Bṛhat Jātaka IX, Iyer 1885, p.111 commentary on Parashara",
        status="commentarial_classification",
        notes="Prakramanugata process without the increase rule.",
    ),
)

# BPHS Ch.66 v.69 defines Karana as Bindu (dot) and Sthana as Rekha (line);
# vv.70-72 describe the grid construction and placement of these marks.
# Under Parashara nomenclature, Karana/Bindu is inauspicious and Sthana/Rekha
# auspicious; some later regional/software conventions reverse the labels.
# With eight contributors placing mutually exclusive marks, the complement
# applies to raw counts before Trikona Shodhana, not to the purified values.
KARANA_MARK = {
    "sanskrit_term": "karaṇa",
    "mark": "bindu",
    "meaning": "dot/point",
    "interpretation": "inauspicious",
    "paired_sthana_mark": "rekha",
    "paired_sthana_meaning": "line",
    "paired_sthana_interpretation": "auspicious",
    "contributors_per_sign": 8,
    "derived_count_formula": "karana_count = 8 - rekha_count",
    "formula_status": "derived_from_eight_mutually_exclusive_marks",
    "formula_stage": "raw_marks_before_trikona_shodhana",
    "nomenclature_note": (
        "Parashara convention: karana/bindu is the inauspicious dot and "
        "sthana/rekha is the auspicious line; some later regional conventions reverse them."
    ),
    "source": "BPHS Ch.66 v.69 (definition); vv.70-72 (grid construction and mark placement)",
}

# The BPHS Ch.61 v.13 says to multiply by Gunas but does not print the factors
# in that verse. Iyer's 1885 Bṛhat Jātaka IX Ashtakavarga commentary supplies
# the Rasi and Graha Gunakara tables used for this source interpretation.
GUNAKARA = {
    "provenance": "Bṛhat Jātaka IX, N. Chidambaram Iyer translation (1885), pp.111-112",
    "rasi": {
        "Aries": 7, "Taurus": 10, "Gemini": 8, "Cancer": 4,
        "Leo": 10, "Virgo": 5, "Libra": 7, "Scorpio": 8,
        "Sagittarius": 9, "Capricorn": 5, "Aquarius": 11, "Pisces": 12,
    },
    "graha": {
        "Sun": 5, "Moon": 5, "Mars": 8, "Mercury": 5,
        "Jupiter": 10, "Venus": 7, "Saturn": 5,
    },
    "status": "commentarially_supplied_for_the_ch61_guna_reference",
}


def get_output_mode(mode_id: str) -> AshtakavargaDayaOutputMode:
    for mode in OUTPUT_MODES:
        if mode.mode_id == mode_id:
            return mode
    raise KeyError(mode_id)


def get_procedure_variant(variant_id: str) -> AshtakavargaProcedureVariant:
    for variant in PROCEDURE_VARIANTS:
        if variant.variant_id == variant_id:
            return variant
    raise KeyError(variant_id)


def validate_registry() -> None:
    mode_ids = [mode.mode_id for mode in OUTPUT_MODES]
    if len(mode_ids) != len(set(mode_ids)):
        raise ValueError("Ashtakavarga Daya output mode IDs must be unique")
    variant_ids = [variant.variant_id for variant in PROCEDURE_VARIANTS]
    if len(variant_ids) != len(set(variant_ids)):
        raise ValueError("Ashtakavarga procedure variant IDs must be unique")
    for mode in OUTPUT_MODES:
        expected = 30 if mode.aggregation == "bhinna" else 27
        if mode.divisor != expected:
            raise ValueError(f"wrong divisor for {mode.mode_id}")
    if len(PROCEDURE_VARIANTS) != 4:
        raise ValueError("Ashtakavargayurdaya has four commentarial procedure variants")
    if sum(GUNAKARA["rasi"].values()) != 96:
        raise ValueError("unexpected Rasi Gunakara total")
    if sum(GUNAKARA["graha"].values()) != 45:
        raise ValueError("unexpected Graha Gunakara total")


validate_registry()
