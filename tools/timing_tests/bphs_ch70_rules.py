"""Source-bounded rule registry for BPHS Chapter 70.

This registry separates event-domain indicators, transit triggers, timing units,
Dasha gates and unresolved Ashtakavarga input layers. It is metadata only:
there are no ephemerides, chart calculations, event scores or personal inputs.

Chapter 69 explicitly derives Yoga Pinda from the fully Trikona- and
Ekadhipatya-shodhita BAV. Chapter 70 does not state the house-phala input layer
consistently. Do not silently feed a fully reduced row into every rule.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

Planet = Literal["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
TimingKind = Literal[
    "nakshatra_remainder",
    "rashi_remainder",
    "sign_transit",
    "month_year",
    "age_year",
    "natal_condition",
    "qualitative",
]
PhalaLayer = Literal[
    "not_applicable",
    "source_unspecified",
    "trikona_shodhita",
    "ashtakavarga_shodhita_unspecified_method",
    "damaged_source",
]
DashaGate = Literal[
    "none_stated",
    "afflicting_dasha_for_severe_result",
    "fourth_lord_unfavourable_vs_favourable",
    "dasha_arishta_coincidence",
    "not_applicable",
]
RuleStatus = Literal["source_defined", "partial", "text_damaged"]


@dataclass(frozen=True)
class Chapter70Rule:
    rule_id: str
    verses: str
    event_domain: str
    source_bav_planet: Planet | None
    source_house_from_planet: int | None
    transit_body: Planet | None
    timing_kind: TimingKind
    divisor: int | None
    transit_trine_included: bool
    pinda_basis: str
    pinda_input_layer: str
    house_phala_layer: PhalaLayer
    dasha_gate: DashaGate
    status: RuleStatus
    notes: str


CHAPTER70_RULES: tuple[Chapter70Rule, ...] = (
    Chapter70Rule(
        rule_id="general_bhava_saturn_nakshatra",
        verses="70.5-6",
        event_domain="any specified bhava; distress/loss",
        source_bav_planet=None,
        source_house_from_planet=None,
        transit_body="Saturn",
        timing_kind="nakshatra_remainder",
        divisor=27,
        transit_trine_included=False,
        pinda_basis="Yoga Pinda multiplied by the relevant bhava phala",
        pinda_input_layer="Chapter 69: fully Trikona- and Ekadhipatya-shodhita BAV",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="source_defined",
        notes="General calculation: multiply Yoga Pinda by the relevant house's result, divide by 27, then observe Saturn at the remainder Nakshatra. Specific event clauses may add trines or Dasha gates.",
    ),
    Chapter70Rule(
        rule_id="father_saturn_nakshatra",
        verses="70.7-9",
        event_domain="father or father-like person",
        source_bav_planet="Sun",
        source_house_from_planet=9,
        transit_body="Saturn",
        timing_kind="nakshatra_remainder",
        divisor=27,
        transit_trine_included=True,
        pinda_basis="Sun Yoga Pinda multiplied by the 9th-from-Sun house phala",
        pinda_input_layer="Chapter 69: fully shodhita Sun BAV",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="source_defined",
        notes="The 9th sign from Sun is the father's house. Verses 8-9 add Saturn's remainder-Nakshatra and trine triggers. The text does not explicitly say whether the 9th-house phala multiplier is raw or reduced.",
    ),
    Chapter70Rule(
        rule_id="father_saturn_rashi",
        verses="70.10-11",
        event_domain="father or father-like person",
        source_bav_planet="Sun",
        source_house_from_planet=9,
        transit_body="Saturn",
        timing_kind="rashi_remainder",
        divisor=12,
        transit_trine_included=True,
        pinda_basis="Sun Yoga Pinda multiplied by the 9th-from-Sun house phala",
        pinda_input_layer="Chapter 69: fully shodhita Sun BAV",
        house_phala_layer="source_unspecified",
        dasha_gate="afflicting_dasha_for_severe_result",
        status="source_defined",
        notes="Saturn in the remainder sign or its trine indicates father-related distress; verse 70.11 reserves the most severe outcome for an afflicting Dasha and says otherwise to judge hardship.",
    ),
    Chapter70Rule(
        rule_id="father_natal_fourth_from_sun_malefic",
        verses="70.12",
        event_domain="father relationship/longevity",
        source_bav_planet=None,
        source_house_from_planet=None,
        transit_body=None,
        timing_kind="natal_condition",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="not_applicable",
        dasha_gate="none_stated",
        status="source_defined",
        notes="Rahu, Saturn or Mars in the 4th from Sun, without Jupiter or Venus aspect. This is a natal condition, not the BAV transit formula.",
    ),
    Chapter70Rule(
        rule_id="father_saturn_guru_sthana",
        verses="70.13",
        event_domain="father/longevity",
        source_bav_planet=None,
        source_house_from_planet=None,
        transit_body="Saturn",
        timing_kind="natal_condition",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="not_applicable",
        dasha_gate="none_stated",
        status="partial",
        notes="Saturn in 'guru-sthana' from Lagna or Moon, joined/aspected by malefics. Preserve the source phrase; the exact house/sign meaning needs a second translation witness. Do not substitute 9th or 5th by guess.",
    ),
    Chapter70Rule(
        rule_id="father_fourth_lord_dasha",
        verses="70.14",
        event_domain="father/longevity",
        source_bav_planet=None,
        source_house_from_planet=None,
        transit_body=None,
        timing_kind="natal_condition",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="not_applicable",
        dasha_gate="fourth_lord_unfavourable_vs_favourable",
        status="source_defined",
        notes="The text distinguishes an unfavourable Dasha of the 4th lord from a favourable one; do not collapse this into the separate Saturn-transit Dasha gate of verse 70.11.",
    ),
    Chapter70Rule(
        rule_id="sun_ashtakavarga_auspicious_month_year",
        verses="70.19-20",
        event_domain="electional auspicious actions",
        source_bav_planet="Sun",
        source_house_from_planet=None,
        transit_body="Sun",
        timing_kind="month_year",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="partial",
        notes="Zero Sun-BAV points: avoid marriage, vows, tonsure and other auspicious acts in that month/year. Higher Rekha counts: auspicious acts may proceed despite unfavourable Sun/Jupiter. 'Higher' threshold and exact month/year assignment are not specified.",
    ),
    Chapter70Rule(
        rule_id="moon_ashtakavarga_auspicious_actions",
        verses="70.21",
        event_domain="electional auspicious actions",
        source_bav_planet="Moon",
        source_house_from_planet=None,
        transit_body="Moon",
        timing_kind="sign_transit",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="partial",
        notes="Avoid auspicious undertakings when Moon transits signs with 'many' zero points in the Moon BAV. The threshold for 'many' is not specified.",
    ),
    Chapter70Rule(
        rule_id="mother_saturn_nakshatra",
        verses="70.22-23",
        event_domain="mother, comfort and home",
        source_bav_planet="Moon",
        source_house_from_planet=4,
        transit_body="Saturn",
        timing_kind="nakshatra_remainder",
        divisor=27,
        transit_trine_included=True,
        pinda_basis="Moon Yoga Pinda multiplied by the 4th-from-Moon house phala",
        pinda_input_layer="Chapter 69: fully shodhita Moon BAV",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="source_defined",
        notes="Verse 70.22 names the 4th from Moon and division by 27; verse 70.23 assigns the remainder Nakshatra and its trine to mother-related loss/illness. The house-phala input layer is not stated.",
    ),
    Chapter70Rule(
        rule_id="brothers_mars_domain",
        verses="70.24",
        event_domain="siblings, courage and valour",
        source_bav_planet="Mars",
        source_house_from_planet=3,
        transit_body=None,
        timing_kind="qualitative",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="source_defined",
        notes="The 3rd sign from Mars is the brothers' house. This verse establishes the domain/house mapping, not a complete time window.",
    ),
    Chapter70Rule(
        rule_id="land_wife_brothers_trikona_high",
        verses="70.25",
        event_domain="land, wife and brothers",
        source_bav_planet="Mars",
        source_house_from_planet=None,
        transit_body=None,
        timing_kind="qualitative",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="trikona_shodhita",
        dasha_gate="none_stated",
        status="source_defined",
        notes="After Trikona Shodhana, signs with greater results indicate land gain and happiness concerning wife/brothers. No calibrated threshold or transit trigger is supplied.",
    ),
    Chapter70Rule(
        rule_id="mars_transit_low_phala",
        verses="70.26",
        event_domain="loss affecting brothers/land matters",
        source_bav_planet="Mars",
        source_house_from_planet=None,
        transit_body="Mars",
        timing_kind="sign_transit",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="partial",
        notes="Where results diminish, Mars transiting there brings loss. The verse does not restate the exact reduction layer or define a low-point threshold.",
    ),
    Chapter70Rule(
        rule_id="brothers_saturn_nakshatra",
        verses="70.27",
        event_domain="brothers",
        source_bav_planet="Mars",
        source_house_from_planet=3,
        transit_body="Saturn",
        timing_kind="nakshatra_remainder",
        divisor=27,
        transit_trine_included=False,
        pinda_basis="Mars Yoga Pinda multiplied by the 3rd-from-Mars house phala",
        pinda_input_layer="Chapter 69: fully shodhita Mars BAV",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="source_defined",
        notes="The verse says to multiply the Pinda by the 3rd-sign result 'as before', then watch Saturn at the remainder Nakshatra. It does not restate the house-phala input layer.",
    ),
    Chapter70Rule(
        rule_id="family_mercury_high_phala",
        verses="70.28",
        event_domain="family, maternal uncles and friends",
        source_bav_planet="Mercury",
        source_house_from_planet=4,
        transit_body="Mercury",
        timing_kind="sign_transit",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="partial",
        notes="The 4th from Mercury identifies family/maternal uncles/friends; Mercury transiting a sign with higher results indicates their happiness. 'Higher' is not numerically defined.",
    ),
    Chapter70Rule(
        rule_id="family_saturn_nakshatra",
        verses="70.29",
        event_domain="family, maternal uncles and friends",
        source_bav_planet="Mercury",
        source_house_from_planet=4,
        transit_body="Saturn",
        timing_kind="nakshatra_remainder",
        divisor=27,
        transit_trine_included=False,
        pinda_basis="inherited Chapter 70 remainder procedure; exact pinda step not restated",
        pinda_input_layer="Chapter 69 pinda procedure is relevant, but the local wording is abbreviated",
        house_phala_layer="ashtakavarga_shodhita_unspecified_method",
        dasha_gate="none_stated",
        status="partial",
        notes="Verse 70.29 explicitly says to reduce Mercury's Ashtakavarga before observing Saturn at the remainder Nakshatra. The precise Shodhana layer and any inherited multiplication steps should be source-collated before executable admission.",
    ),
    Chapter70Rule(
        rule_id="children_jupiter_domain",
        verses="70.30-31",
        event_domain="children, learning and dharma",
        source_bav_planet="Jupiter",
        source_house_from_planet=5,
        transit_body=None,
        timing_kind="qualitative",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="partial",
        notes="The 5th from Jupiter covers knowledge/dharma/children; higher results indicate offspring happiness. Verse 70.31 links the result count to number of children after excluding enemy/debilitated planets, but the exact exclusion/count operation needs collation.",
    ),
    Chapter70Rule(
        rule_id="children_saturn_nakshatra",
        verses="70.32-33",
        event_domain="children, learning and dharma",
        source_bav_planet="Jupiter",
        source_house_from_planet=5,
        transit_body="Saturn",
        timing_kind="nakshatra_remainder",
        divisor=27,
        transit_trine_included=False,
        pinda_basis="Jupiter Yoga Pinda multiplied by the 5th-from-Jupiter house phala",
        pinda_input_layer="Chapter 69: fully shodhita Jupiter BAV",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="source_defined",
        notes="Verse 70.32 says multiply the Pinda by the 5th-house result 'as before'; verse 70.33 assigns the remainder Nakshatra to child-related distress and says to apply the method to dharma/learning too.",
    ),
    Chapter70Rule(
        rule_id="enemy_conflict_damaged_text",
        verses="70.34",
        event_domain="enemies and quarrels",
        source_bav_planet=None,
        source_house_from_planet=None,
        transit_body=None,
        timing_kind="qualitative",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not stated",
        pinda_input_layer="not stated",
        house_phala_layer="damaged_source",
        dasha_gate="none_stated",
        status="text_damaged",
        notes="The Sanskrit phrase identifying the relevant Ashtakavarga is textually damaged in the available witness. Do not invent the missing planet or table.",
    ),
    Chapter70Rule(
        rule_id="wife_saturn_remainder",
        verses="70.35-36",
        event_domain="wife, marriage, wealth and land",
        source_bav_planet="Venus",
        source_house_from_planet=7,
        transit_body="Saturn",
        timing_kind="nakshatra_remainder",
        divisor=27,
        transit_trine_included=False,
        pinda_basis="Venus Yoga Pinda multiplied by the 7th-from-Venus house phala",
        pinda_input_layer="Chapter 69: fully shodhita Venus BAV",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="partial",
        notes="Verses 35-36 identify the 7th and its trines, and say to multiply the Pinda 'as before'. The general 70.5-6 procedure suggests Saturn/Nakshatra mechanics, but verse 36 does not restate the transit trigger or divisor; keep that inheritance explicit rather than silently treating it as independently stated.",
    ),
    Chapter70Rule(
        rule_id="longevity_age_years",
        verses="70.37-40",
        event_domain="illness, enmity and longevity",
        source_bav_planet=None,
        source_house_from_planet=None,
        transit_body=None,
        timing_kind="age_year",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="source_unspecified",
        dasha_gate="dasha_arishta_coincidence",
        status="partial",
        notes="Verse 70.37 names the 8th from Saturn as the longevity sign. Verses 70.38-39 sum phala from Lagna to Saturn and Saturn to Lagna, assigning the totals to age-years; verse 70.40 adds a Dasha-arishta coincidence. The source does not identify which BAV rows or raw/reduced layer supply these phala values.",
    ),
    Chapter70Rule(
        rule_id="longevity_saturn_nakshatra",
        verses="70.41-42",
        event_domain="longevity/life-risk",
        source_bav_planet="Saturn",
        source_house_from_planet=8,
        transit_body="Saturn",
        timing_kind="nakshatra_remainder",
        divisor=27,
        transit_trine_included=True,
        pinda_basis="Pinda multiplied by the 8th-from-Saturn house phala",
        pinda_input_layer="Chapter 69 pinda procedure; exact Pinda variant not restated",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="partial",
        notes="Verses 41-42 specify the 8th from Saturn, division by 27, the remainder Nakshatra and its trine. The Pinda's exact source planet and the house-phala input layer are not fully restated.",
    ),
    Chapter70Rule(
        rule_id="longevity_saturn_rashi",
        verses="70.41-42",
        event_domain="longevity/life-risk",
        source_bav_planet="Saturn",
        source_house_from_planet=8,
        transit_body="Saturn",
        timing_kind="rashi_remainder",
        divisor=12,
        transit_trine_included=True,
        pinda_basis="Pinda multiplied by the 8th-from-Saturn house phala",
        pinda_input_layer="Chapter 69 pinda procedure; exact Pinda variant not restated",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="partial",
        notes="Verse 70.42 adds a second remainder after division by twelve: Saturn in that sign or its trine. Do not conflate it with the separate 27-Nakshatra result.",
    ),
    Chapter70Rule(
        rule_id="saturn_bav_transit_quality",
        verses="70.43-44",
        event_domain="livelihood, sorrow, grief, fear and longevity",
        source_bav_planet="Saturn",
        source_house_from_planet=None,
        transit_body="Saturn",
        timing_kind="sign_transit",
        divisor=None,
        transit_trine_included=False,
        pinda_basis="not applicable",
        pinda_input_layer="not applicable",
        house_phala_layer="source_unspecified",
        dasha_gate="none_stated",
        status="source_defined",
        notes="Saturn's own BAV: signs with more Rekhas are favourable; Bindu-marked signs are adverse when Saturn transits them. Do not invent a numerical threshold for 'more'.",
    ),
)


def get_rule(rule_id: str) -> Chapter70Rule:
    """Return one frozen rule record by its stable identifier."""
    for rule in CHAPTER70_RULES:
        if rule.rule_id == rule_id:
            return rule
    raise KeyError(rule_id)


def validate_registry() -> None:
    """Fail closed on duplicate IDs and invalid source/temporal combinations."""
    ids = [rule.rule_id for rule in CHAPTER70_RULES]
    if len(ids) != len(set(ids)):
        raise ValueError("Chapter 70 rule identifiers must be unique")
    for rule in CHAPTER70_RULES:
        if rule.source_house_from_planet is not None and not 1 <= rule.source_house_from_planet <= 12:
            raise ValueError(f"invalid source house for {rule.rule_id}")
        if rule.divisor is not None and rule.divisor not in {12, 27}:
            raise ValueError(f"unsupported divisor for {rule.rule_id}")
        if rule.timing_kind == "nakshatra_remainder" and rule.divisor != 27:
            raise ValueError(f"Nakshatra remainder rule needs divisor 27: {rule.rule_id}")
        if rule.timing_kind == "rashi_remainder" and rule.divisor != 12:
            raise ValueError(f"Rashi remainder rule needs divisor 12: {rule.rule_id}")
        if rule.status == "text_damaged" and rule.house_phala_layer != "damaged_source":
            raise ValueError(f"damaged text must be marked explicitly: {rule.rule_id}")


validate_registry()
