"""Source-indexed registry for the BPHS Chapter 61 32-method Ayurdaya taxonomy.

Primary witness: VedicReader, BPHS Chapter 61, Uttara Ayurdayakathane,
verses 1-23. Cross-check for the seven-family count and fourfold subfamilies:
N. Chidambaram Iyer, trans., Brihat Jataka (1885), Chapter IX, pp.110-112.
The latter is a secondary commentary/witness about Parashara's taxonomy,
not a substitute for the Chapter 61 primary passage.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Specification = Literal["specified_in_ch61", "named_only_in_ch61", "commentarial_classification"]
FamilyStatus = Literal["partly_specified", "named_only", "cross_referenced"]


@dataclass(frozen=True)
class AyurdayaMethod:
    method_id: str
    family_id: str
    family_name: str
    variant_name: str
    specification: Specification
    source_reference: str
    notes: str


@dataclass(frozen=True)
class AyurdayaFamily:
    family_id: str
    name: str
    count: int
    methods: tuple[str, ...]
    ch61_reference: str
    status: FamilyStatus
    notes: str


REDUCTION_POLICIES = (
    "neechardhaharana",
    "neechabhava",
    "kritaharana",
    "akritaharana",
)

PINDAYURDAYA_SCHOOLS = (
    "yavanacharya",
    "jeevasarma",
    "badarayana",
)

AMSAKAYURDAYA_PROCEDURES = (
    "standard",
    "prakramanugata",
)

INCREASE_POLICIES = (
    "kritavriddhi",
    "akritavriddhi",
)

METHODS: tuple[AyurdayaMethod, ...] = tuple(
    AyurdayaMethod(
        method_id=f"pinda_{school}_{reduction}",
        family_id="pinda",
        family_name="Pindayurdaya",
        variant_name=f"{school} / {reduction}",
        specification="commentarial_classification",
        source_reference="Bṛhat Jātaka IX, Iyer 1885, pp.110-111; BPHS Ch.61 v.3-5 gives one Pinda value schedule",
        notes="The three schools are Yavanacharya (BPHS Ch.7 v.1), Jeevasarma (Ch.7 v.9) and Badarayana. Each is combined with one of four reduction policies. Ch.61 v.3-5 does not explicitly map its own schedule to one of these schools.",
    )
    for school in PINDAYURDAYA_SCHOOLS
    for reduction in REDUCTION_POLICIES
) + tuple(
    AyurdayaMethod(
        method_id=f"dhruva_{reduction}",
        family_id="dhruva",
        family_name="Dhruvayurdaya / Naisargikayurdaya",
        variant_name=reduction,
        specification="commentarial_classification",
        source_reference="Bṛhat Jātaka IX, Iyer 1885, p.111; BPHS Ch.61 v.6 gives Naisargika base years",
        notes="The four reductions are inherited from the four policies listed under Pinda; the Chapter 61 verse gives the seven planetary base values.",
    )
    for reduction in REDUCTION_POLICIES
) + tuple(
    AyurdayaMethod(
        method_id=f"rashmi_{reduction}",
        family_id="rashmi",
        family_name="Rasmikayurdaya",
        variant_name=reduction,
        specification="commentarial_classification",
        source_reference="Bṛhat Jātaka IX, Iyer 1885, p.111; BPHS Ch.61 v.7 gives Rashmi base years",
        notes="The four reductions are inherited from the Pinda policies. BPHS Ch.61 v.7 and Iyer 1885 give materially different planetary sequences; retain both source readings separately.",
    )
    for reduction in REDUCTION_POLICIES
) + tuple(
    AyurdayaMethod(
        method_id=f"amsaka_{procedure}_{increase}",
        family_id="amsaka",
        family_name="Amsakayurdaya",
        variant_name=f"{procedure} / {increase}",
        specification="commentarial_classification",
        source_reference="Bṛhat Jātaka IX, Iyer 1885, p.111; BPHS Ch.61 v.8-12 gives Navamsa/Amsa arithmetic and adjustment clauses",
        notes="Two procedures (standard/Satyacharya and Prakramanugata), each with Kritavriddhi or Akritavriddhi. The exact mapping of every Ch.61 v.12 half/double clause to these four labels still requires collation.",
    )
    for procedure in AMSAKAYURDAYA_PROCEDURES
    for increase in INCREASE_POLICIES
) + tuple(
    AyurdayaMethod(
        method_id=f"ashtakavarga_{procedure}_{increase}",
        family_id="ashtakavarga",
        family_name="Ashtakavargayurdaya",
        variant_name=f"{procedure} / {increase}",
        specification="commentarial_classification",
        source_reference="Bṛhat Jātaka IX, Iyer 1885, p.111; BPHS Ch.61 v.13-15 gives the Bhinna/Samudaya Rekha/Karana procedure",
        notes="The commentary says the standard and Prakramanugata procedures each divide into Kritavriddhi and Akritavriddhi. Ch.61 v.13-15 gives a base procedure and four aggregation/mark output modes, but does not operationally spell out all four procedural variants.",
    )
    for procedure in AMSAKAYURDAYA_PROCEDURES
    for increase in INCREASE_POLICIES
) + (
    AyurdayaMethod(
        method_id="vishaya_parashara",
        family_id="vishaya",
        family_name="Vishayayurdaya",
        variant_name="Parashara",
        specification="named_only_in_ch61",
        source_reference="BPHS Ch.61 v.2; Bṛhat Jātaka IX, Iyer 1885, p.112",
        notes="The commentary identifies one method as Parashara's; the detailed formula is not supplied in the Chapter 61 passage audited here.",
    ),
    AyurdayaMethod(
        method_id="vishaya_prakriyamala",
        family_id="vishaya",
        family_name="Vishayayurdaya",
        variant_name="Prakriyamala",
        specification="named_only_in_ch61",
        source_reference="BPHS Ch.61 v.2; Bṛhat Jātaka IX, Iyer 1885, p.112",
        notes="The commentary identifies the second method as belonging to Prakriyamala. The exact work/witness and calculation remain to be acquired.",
    ),
    AyurdayaMethod(
        method_id="nakshatramsaka_kalachakra",
        family_id="nakshatramsaka",
        family_name="Nakshatramsakayurdaya",
        variant_name="Kalachakra",
        specification="named_only_in_ch61",
        source_reference="BPHS Ch.61 v.2; BPHS Ch.65 Kalachakra Dasha; Bṛhat Jātaka IX, Iyer 1885, p.112",
        notes="The commentary names Kalachakra as one of the two Nakshatramsaka methods. Its procedure is cross-referenced to the separate Kalachakra chapter, not rederived in Ch.61 v.17-19.",
    ),
    AyurdayaMethod(
        method_id="nakshatramsaka_nakshatradasha",
        family_id="nakshatramsaka",
        family_name="Nakshatramsakayurdaya",
        variant_name="Nakshatradasha",
        specification="specified_in_ch61",
        source_reference="BPHS Ch.61 v.17-19; Bṛhat Jātaka IX, Iyer 1885, p.112",
        notes="Chapter 61 v.17-19 gives the nakshatra lords, year values, exaltation/debility treatment and a concluding untimely-death condition. This is the Nakshatradasha member of the twofold family.",
    ),
)

FAMILIES: tuple[AyurdayaFamily, ...] = (
    AyurdayaFamily(
        family_id="pinda",
        name="Pindayurdaya",
        count=12,
        methods=tuple(m.method_id for m in METHODS if m.family_id == "pinda"),
        ch61_reference="verses 1, 3-5",
        status="partly_specified",
        notes="Three schools × four reduction policies. Ch.61 v.3-5 gives one planetary value schedule, half at debility and proportion in between; it does not identify which of the three schools the schedule represents.",
    ),
    AyurdayaFamily(
        family_id="dhruva",
        name="Dhruvayurdaya / Naisargikayurdaya",
        count=4,
        methods=tuple(m.method_id for m in METHODS if m.family_id == "dhruva"),
        ch61_reference="verses 1, 6",
        status="partly_specified",
        notes="Ch.61 v.6 gives the seven Naisargika planetary base values; four reduction policies are supplied by the Iyer commentary.",
    ),
    AyurdayaFamily(
        family_id="rashmi",
        name="Rasmikayurdaya",
        count=4,
        methods=tuple(m.method_id for m in METHODS if m.family_id == "rashmi"),
        ch61_reference="verses 1, 7",
        status="partly_specified",
        notes="Ch.61 v.7 gives base values, half at debility and proportion in between. Iyer commentary supplies the four reduction policies. The planetary base sequence differs between the two witnesses.",
    ),
    AyurdayaFamily(
        family_id="amsaka",
        name="Amsakayurdaya",
        count=4,
        methods=tuple(m.method_id for m in METHODS if m.family_id == "amsaka"),
        ch61_reference="verses 2, 8-12",
        status="partly_specified",
        notes="Two procedures (standard/Satyacharya and Prakramanugata) × Kritavriddhi/Akritavriddhi. Chapter 61 supplies Navamsa arithmetic and half/double clauses, but the complete four-way operational mapping remains open.",
    ),
    AyurdayaFamily(
        family_id="ashtakavarga",
        name="Ashtakavargayurdaya",
        count=4,
        methods=tuple(m.method_id for m in METHODS if m.family_id == "ashtakavarga"),
        ch61_reference="verses 2, 13-15",
        status="partly_specified",
        notes="The fourfold family is standard vs Prakramanugata, each with Kritavriddhi vs Akritavriddhi. Separately, v.14-15 specifies Bhinna/Samudaya and Rekha/Karana output modes with divisors 30/27.",
    ),
    AyurdayaFamily(
        family_id="vishaya",
        name="Vishayayurdaya",
        count=2,
        methods=tuple(m.method_id for m in METHODS if m.family_id == "vishaya"),
        ch61_reference="verse 2",
        status="named_only",
        notes="The commentary names Parashara and Prakriyamala versions; the detailed formulas are not present in the Chapter 61 passage audited.",
    ),
    AyurdayaFamily(
        family_id="nakshatramsaka",
        name="Nakshatramsakayurdaya",
        count=2,
        methods=tuple(m.method_id for m in METHODS if m.family_id == "nakshatramsaka"),
        ch61_reference="verses 2, 17-19; Kalachakra cross-reference Ch.65",
        status="partly_specified",
        notes="The two variants are Kalachakra and Nakshatradasha. Ch.61 v.17-19 details the latter; Kalachakra is covered separately in Ch.65.",
    ),
)

SOURCE_STATED_TOTAL_TYPES = 32
SOURCE_STATED_ASHTAKAVARGA_DAYA_COUNT = 30

# Plausible arithmetic reconciliation only: seven planetary Bhinna series ×
# four procedural variants = 28, plus two combined Samudaya mark modes = 30.
# The source does not explicitly spell out this exact enumeration.
ASHTAKAVARGA_30_COUNT_DECOMPOSITION = {
    "planetary_bhinna_variants": 7 * 4,
    "combined_samudaya_modes": 2,
    "total": 30,
    "status": "plausible_not_proven",
}

RASHMI_VALUES = {
    "vedicreader_ch61_v7": {
        "Sun": 16, "Moon": 20, "Mars": 1, "Mercury": 9,
        "Jupiter": 8, "Venus": 9, "Saturn": 25,
        "Saturn_alternative": 26,
    },
    "iyer_1885_brihat_jataka_ix": {
        "Sun": 16, "Moon": 20, "Mars": 9, "Mercury": 8,
        "Jupiter": 9, "Venus": 25, "Saturn": 26,
    },
}

# The Iyer commentary's Ashtakavarga tables use these Gunakara factors.
# They match the existing source-verse factor set but have their own provenance.
IYER_1885_RASI_GUNAKARA = (7, 10, 8, 4, 10, 5, 7, 8, 9, 5, 11, 12)
IYER_1885_GRAHA_GUNAKARA = {
    "Sun": 5, "Moon": 5, "Mars": 8, "Mercury": 5,
    "Jupiter": 10, "Venus": 7, "Saturn": 5,
}


def family_count(family_id: str) -> int:
    for family in FAMILIES:
        if family.family_id == family_id:
            return family.count
    raise KeyError(family_id)


def get_method(method_id: str) -> AyurdayaMethod:
    for method in METHODS:
        if method.method_id == method_id:
            return method
    raise KeyError(method_id)


def validate_taxonomy() -> None:
    ids = [method.method_id for method in METHODS]
    if len(ids) != len(set(ids)):
        raise ValueError("Ayurdaya method identifiers must be unique")
    family_ids = [family.family_id for family in FAMILIES]
    if len(family_ids) != len(set(family_ids)):
        raise ValueError("Ayurdaya family identifiers must be unique")
    if sum(family.count for family in FAMILIES) != SOURCE_STATED_TOTAL_TYPES:
        raise ValueError("family counts must sum to the source-stated 32")
    for family in FAMILIES:
        members = [m for m in METHODS if m.family_id == family.family_id]
        if len(members) != family.count:
            raise ValueError(f"wrong method count for {family.family_id}")
        if set(family.methods) != {m.method_id for m in members}:
            raise ValueError(f"family method list mismatch for {family.family_id}")
    if ASHTAKAVARGA_30_COUNT_DECOMPOSITION["total"] != SOURCE_STATED_ASHTAKAVARGA_DAYA_COUNT:
        raise ValueError("the provisional 30-count arithmetic does not sum")
    if ASHTAKAVARGA_30_COUNT_DECOMPOSITION["status"] != "plausible_not_proven":
        raise ValueError("the 30-count decomposition must remain provisional")


validate_taxonomy()
