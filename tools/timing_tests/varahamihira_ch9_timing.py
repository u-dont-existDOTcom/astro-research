"""Source registry for Varahamihira's Brihat Jataka, Chapter IX timing rules.

Source: N. Chidambaram Iyer, trans., The Brihat Jataka (1885), Chapter IX,
printed pp.92-105. This is a source-indexed registry, not a chart calculator.
It deliberately separates raw BAV house values, reduced BAV totals, SAV values,
transit triggers, temporal resolution and unresolved conventions.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Mapping, Sequence

from bphs_ashtakavarga import GRAHA_MULTIPLIERS, PLANETS, RASHI_MULTIPLIERS

Planet = Literal["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"]
ValueLayer = Literal["raw_bav", "reduced_bav", "sav", "weighted_bav", "occupied_sign_sav"]
TimingUnit = Literal[
    "nakshatra_remainder",
    "rashi_remainder",
    "sign_transit",
    "age_year",
    "month_in_death_year",
    "life_section",
    "non_temporal_count",
    "qualitative",
]
DashaGate = Literal[
    "none_stated",
    "malefic_dasha",
    "malefic_dasha_for_death",
    "not_applicable",
]
RuleStatus = Literal["source_defined", "partial", "contextual"]


@dataclass(frozen=True)
class VarahamihiraRule:
    rule_id: str
    passage: str
    event_domain: str
    source_bav_planet: Planet | None
    house_from_source: int | None
    value_layer: ValueLayer
    total_layer: ValueLayer | None
    calculation: str
    divisor: int | None
    transit_body: Planet | None
    transit_condition: str
    trines_included: bool
    dasha_gate: DashaGate
    timing_unit: TimingUnit
    status: RuleStatus
    notes: str


RULES: tuple[VarahamihiraRule, ...] = (
    VarahamihiraRule(
        rule_id="sun_father_saturn_nakshatra",
        passage="Brihat Jataka IX, uses of Sun BAV, Iyer 1885 pp.100-101",
        event_domain="father and paternal uncle distress/death",
        source_bav_planet="Sun",
        house_from_source=9,
        value_layer="raw_bav",
        total_layer="reduced_bav",
        calculation="Sum the Sun BAV after Trikona and Ekadhipatya reductions; multiply by the raw Sun-BAV value in the 9th from Sun; divide by 27.",
        divisor=27,
        transit_body="Saturn",
        transit_condition="Saturn through the remainder Nakshatra",
        trines_included=True,
        dasha_gate="malefic_dasha",
        timing_unit="nakshatra_remainder",
        status="source_defined",
        notes="The translator's footnote explicitly defines a planet's A.V. house figure as the pre-reduction table, while the multiplier total is the post-reduction total. A malefic Dasha is a condition for the strongest father/paternal-uncle result.",
    ),
    VarahamihiraRule(
        rule_id="sun_no_work_zero_rekha",
        passage="Brihat Jataka IX, Sun BAV uses, Iyer 1885 p.101",
        event_domain="avoid commencing work",
        source_bav_planet="Sun",
        house_from_source=None,
        value_layer="raw_bav",
        total_layer=None,
        calculation="Avoid commencing work when Sun transits a sign with no Rekhas in the Sun BAV.",
        divisor=None,
        transit_body="Sun",
        transit_condition="Sun through a zero-Rekha sign in its own BAV",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="sign_transit",
        status="source_defined",
        notes="The source gives zero-Rekha signs, not a general low-score threshold.",
    ),
    VarahamihiraRule(
        rule_id="sun_death_month_remainder",
        passage="Brihat Jataka IX, Sun BAV uses, Iyer 1885 p.101",
        event_domain="month of death within the already identified death year",
        source_bav_planet="Sun",
        house_from_source=8,
        value_layer="raw_bav",
        total_layer="reduced_bav",
        calculation="Multiply the reduced Sun-BAV total by the raw Sun-BAV value in the 8th from Sun; divide by 12. The remainder gives a sign/month from Aries.",
        divisor=12,
        transit_body="Sun",
        transit_condition="Sun through the remainder sign or one of its trines",
        trines_included=True,
        dasha_gate="none_stated",
        timing_unit="month_in_death_year",
        status="source_defined",
        notes="This is the month within an already identified death year; it is not a standalone prediction of which year death occurs.",
    ),
    VarahamihiraRule(
        rule_id="moon_mother_saturn_nakshatra",
        passage="Brihat Jataka IX, Moon BAV uses, Iyer 1885 p.101",
        event_domain="mother distress/death",
        source_bav_planet="Moon",
        house_from_source=4,
        value_layer="raw_bav",
        total_layer="reduced_bav",
        calculation="Multiply the reduced Moon-BAV total by the raw Moon-BAV value in the 4th from Moon; divide by 27.",
        divisor=27,
        transit_body="Saturn",
        transit_condition="Saturn through the remainder Nakshatra",
        trines_included=True,
        dasha_gate="malefic_dasha",
        timing_unit="nakshatra_remainder",
        status="source_defined",
        notes="The source says mother may die or suffer when Saturn transits the Nakshatra or its trines, if the planetary Dasha is malefic.",
    ),
    VarahamihiraRule(
        rule_id="moon_quarrel_moon_nakshatra",
        passage="Brihat Jataka IX, Moon BAV uses, Iyer 1885 p.101",
        event_domain="quarrel, anger and grief",
        source_bav_planet="Moon",
        house_from_source=8,
        value_layer="raw_bav",
        total_layer="reduced_bav",
        calculation="Multiply the reduced Moon-BAV total by the raw Moon-BAV value in the 8th from Moon; divide by 27.",
        divisor=27,
        transit_body="Moon",
        transit_condition="Moon through the remainder Nakshatra",
        trines_included=True,
        dasha_gate="none_stated",
        timing_unit="nakshatra_remainder",
        status="source_defined",
        notes="This is distinct from the fourth-from-Moon maternal rule: the trigger is Moon, and the stated effects are quarrel, anger and grief.",
    ),
    VarahamihiraRule(
        rule_id="moon_no_work_zero_rekha",
        passage="Brihat Jataka IX, Moon BAV uses, Iyer 1885 p.101",
        event_domain="avoid commencing work",
        source_bav_planet="Moon",
        house_from_source=None,
        value_layer="raw_bav",
        total_layer=None,
        calculation="Avoid commencing work when Moon transits a sign with no figures in the Moon BAV.",
        divisor=None,
        transit_body="Moon",
        transit_condition="Moon through a zero-Rekha sign in its own BAV",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="sign_transit",
        status="source_defined",
        notes="The printed translation says no figures; retain the literal zero-sign condition rather than inventing a low-score threshold.",
    ),
    VarahamihiraRule(
        rule_id="mars_saturn_zero_rekha",
        passage="Brihat Jataka IX, Mars BAV uses, Iyer 1885 p.102",
        event_domain="disease or death risk to native",
        source_bav_planet="Mars",
        house_from_source=None,
        value_layer="raw_bav",
        total_layer=None,
        calculation="Observe Saturn's transit through signs with no figures in Mars's BAV.",
        divisor=None,
        transit_body="Saturn",
        transit_condition="Saturn through a zero-Rekha sign in Mars BAV",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="sign_transit",
        status="partial",
        notes="The result is conditional: disease if Mars is powerful; death if Mars is weak and is not the Ascendant lord. The source does not give a quantitative strength threshold here.",
    ),
    VarahamihiraRule(
        rule_id="mercury_saturn_zero_rekha",
        passage="Brihat Jataka IX, Mercury BAV uses, Iyer 1885 p.102",
        event_domain="son or friends death",
        source_bav_planet="Mercury",
        house_from_source=None,
        value_layer="raw_bav",
        total_layer=None,
        calculation="Observe Saturn's transit through signs with no figures in Mercury's BAV.",
        divisor=None,
        transit_body="Saturn",
        transit_condition="Saturn through a zero-Rekha sign in Mercury BAV",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="sign_transit",
        status="source_defined",
        notes="The source gives a zero-sign trigger and son/friends domain; it does not state a Dasha gate or exact temporal tolerance.",
    ),
    VarahamihiraRule(
        rule_id="jupiter_fifth_son_count",
        passage="Brihat Jataka IX, Jupiter BAV uses, Iyer 1885 p.102",
        event_domain="number of sons and early mortality",
        source_bav_planet="Jupiter",
        house_from_source=5,
        value_layer="raw_bav",
        total_layer=None,
        calculation="The raw Jupiter-BAV figure in the 5th from Jupiter gives the number of sons; the number of planets in inimical or debilitation signs gives the number of early deaths.",
        divisor=None,
        transit_body=None,
        transit_condition="none",
        trines_included=False,
        dasha_gate="not_applicable",
        timing_unit="non_temporal_count",
        status="source_defined",
        notes="This is a natal count rule, not an event-timing window. Preserve it in the source map but do not score it as a dated event predictor.",
    ),
    VarahamihiraRule(
        rule_id="venus_transit_largest_rekha",
        passage="Brihat Jataka IX, Venus BAV uses, Iyer 1885 p.102",
        event_domain="wife, land and wealth",
        source_bav_planet="Venus",
        house_from_source=None,
        value_layer="reduced_bav",
        total_layer=None,
        calculation="Identify the sign or signs with the largest Venus-BAV value after reduction.",
        divisor=None,
        transit_body="Venus",
        transit_condition="Venus through a sign with the largest reduced Venus-BAV value",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="sign_transit",
        status="source_defined",
        notes="This is a maximum-sign rule, not a fixed threshold. Preserve ties between equally largest signs.",
    ),
    VarahamihiraRule(
        rule_id="saturn_age_years",
        passage="Brihat Jataka IX, Saturn BAV uses, Iyer 1885 p.102",
        event_domain="disease, grief and danger to life",
        source_bav_planet="Saturn",
        house_from_source=None,
        value_layer="raw_bav",
        total_layer=None,
        calculation="Sum Saturn-BAV figures from Ascendant up to Saturn and from Saturn up to Ascendant; the two totals give separate disease/grief years, and their sum gives the danger year.",
        divisor=None,
        transit_body=None,
        transit_condition="none; the totals directly identify age-years",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="age_year",
        status="partial",
        notes="The source does not specify whether each endpoint sign is included in both directional sums. A similar remark is explicitly extended to Mars BAV. Preserve the inclusive/exclusive path-count alternatives until resolved.",
    ),
    VarahamihiraRule(
        rule_id="mars_age_years",
        passage="Brihat Jataka IX, Mars BAV uses, Iyer 1885 p.102",
        event_domain="disease, grief and danger to life",
        source_bav_planet="Mars",
        house_from_source=None,
        value_layer="raw_bav",
        total_layer=None,
        calculation="Apply the immediately preceding Saturn-BAV directional path-sum rule to Mars BAV.",
        divisor=None,
        transit_body=None,
        transit_condition="none; the totals directly identify age-years",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="age_year",
        status="partial",
        notes="The source says the same remark applies to Mars A.V.; exact inclusive/exclusive sign-count semantics remain open.",
    ),
    VarahamihiraRule(
        rule_id="saturn_least_rekha_sun_moon_transit",
        passage="Brihat Jataka IX, Saturn BAV uses, Iyer 1885 p.103",
        event_domain="death timing within the death year",
        source_bav_planet="Saturn",
        house_from_source=None,
        value_layer="raw_bav",
        total_layer=None,
        calculation="Identify the sign or signs with the least Saturn-BAV figure.",
        divisor=None,
        transit_body=None,
        transit_condition="Sun or Moon through a least-Rekha sign in Saturn BAV",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="sign_transit",
        status="partial",
        notes="The text says death occurs when Sun or Moon passes through the least-value signs, in the person's year of death. It is not a standalone year-of-death rule.",
    ),
    VarahamihiraRule(
        rule_id="sav_transit_threshold",
        passage="Brihat Jataka IX, Sarvashtakavarga uses, Iyer 1885 pp.103-104",
        event_domain="general benefic/malefic transit quality",
        source_bav_planet=None,
        house_from_source=None,
        value_layer="sav",
        total_layer=None,
        calculation="For a sign: more than 30 Rekhas is favourable; 25–30 is neutral; fewer than 25 is adverse.",
        divisor=None,
        transit_body=None,
        transit_condition="planets transiting the sign inherit the sign's SAV quality",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="sign_transit",
        status="source_defined",
        notes="The printed threshold is explicit. Keep it separate from later traditions that use other SAV cut-offs.",
    ),
    VarahamihiraRule(
        rule_id="sav_ascendant_maximum_muhurta",
        passage="Brihat Jataka IX, Sarvashtakavarga uses, Iyer 1885 pp.103-104",
        event_domain="commencing good works, marriage and connections",
        source_bav_planet=None,
        house_from_source=None,
        value_layer="sav",
        total_layer=None,
        calculation="Choose the rising sign with the largest SAV figure for good works; marriage/connections are associated with persons whose star is in that sign.",
        divisor=None,
        transit_body=None,
        transit_condition="Ascendant in a maximum-SAV sign",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="qualitative",
        status="source_defined",
        notes="This is an electional/sign-selection rule; preserve ties for the maximum rather than selecting one after outcomes.",
    ),
    VarahamihiraRule(
        rule_id="sav_three_life_sections",
        passage="Brihat Jataka IX, Sarvashtakavarga uses, Iyer 1885 p.104",
        event_domain="prosperity or misery across three life sections",
        source_bav_planet=None,
        house_from_source=None,
        value_layer="sav",
        total_layer=None,
        calculation="Sum SAV in Pisces–Gemini, Cancer–Libra and Scorpio–Aquarius; the largest sum identifies the prosperous section.",
        divisor=None,
        transit_body=None,
        transit_condition="life-section comparison; no exact age boundaries stated",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="life_section",
        status="partial",
        notes="The text describes three sections of life but does not supply their age boundaries. Malefic occupancy in a section adds misery testimony; benefic occupancy adds happiness testimony.",
    ),
    VarahamihiraRule(
        rule_id="sav_year_disease_saturn_lagna_mars",
        passage="Brihat Jataka IX, Sarvashtakavarga uses, Iyer 1885 p.104",
        event_domain="disease and other miseries",
        source_bav_planet=None,
        house_from_source=None,
        value_layer="occupied_sign_sav",
        total_layer=None,
        calculation="Add SAV figures in the signs occupied by Saturn, Lagna and Mars; the sum gives the year of disease and other miseries.",
        divisor=None,
        transit_body=None,
        transit_condition="none; occupied-sign SAV sum gives an age-year",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="age_year",
        status="source_defined",
        notes="The source gives the sum rule but does not clarify inclusive sign counting because the occupied positions are discrete sign indexes.",
    ),
    VarahamihiraRule(
        rule_id="sav_year_poison_rahu_mars_saturn",
        passage="Brihat Jataka IX, Sarvashtakavarga uses, Iyer 1885 p.104",
        event_domain="poison, weapons and wounds",
        source_bav_planet=None,
        house_from_source=None,
        value_layer="occupied_sign_sav",
        total_layer=None,
        calculation="Add SAV figures in the signs occupied by Rahu, Mars and Saturn; the sum gives the year of poison, weapons and wounds.",
        divisor=None,
        transit_body=None,
        transit_condition="none; occupied-sign SAV sum gives an age-year",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="age_year",
        status="source_defined",
        notes="A separate domain rule from the Saturn/Lagna/Mars disease-year sum.",
    ),
    VarahamihiraRule(
        rule_id="sav_year_benefic_occupants",
        passage="Brihat Jataka IX, Sarvashtakavarga uses, Iyer 1885 p.104",
        event_domain="son, wealth and similar gains",
        source_bav_planet=None,
        house_from_source=None,
        value_layer="occupied_sign_sav",
        total_layer=None,
        calculation="Add SAV figures in signs occupied by benefic planets; the sum gives the year of son, wealth and similar gains.",
        divisor=None,
        transit_body=None,
        transit_condition="none; occupied-sign SAV sum gives an age-year",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="age_year",
        status="source_defined",
        notes="The text does not enumerate the benefic set in this passage; keep the tradition's benefic classification as an explicit input.",
    ),
    VarahamihiraRule(
        rule_id="sav_death_month",
        passage="Brihat Jataka IX, Sarvashtakavarga uses, Iyer 1885 p.105",
        event_domain="month of death within the already identified death year",
        source_bav_planet=None,
        house_from_source=None,
        value_layer="sav",
        total_layer="raw_bav",
        calculation="Multiply the total of the BAV of the 8th lord by the 8th-house-from-Lagna SAV value; divide by 12. The remainder gives the month from Aries. Repeat with the 9th house for father and 4th for mother.",
        divisor=12,
        transit_body=None,
        transit_condition="calendar month remainder; no transit body stated",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="month_in_death_year",
        status="partial",
        notes="This is explicitly the month in the already identified death year. The translation says total of the lord's A.V. but does not state raw/reduced layer; the multiplier is the 8th house from Lagna in SAV. Father and mother use the 9th and 4th houses from Lagna respectively.",
    ),
    VarahamihiraRule(
        rule_id="ashtakavarga_planetary_lifespan",
        passage="Brihat Jataka IX, Ashtakavargayurdaya notes, Iyer 1885 pp.103-106",
        event_domain="overall lifespan estimate",
        source_bav_planet=None,
        house_from_source=None,
        value_layer="raw_bav",
        total_layer="weighted_bav",
        calculation="For each planet, weight the raw BAV values by the Rashi Gunakara and Graha Gunakara tables, sum both products, multiply by 7 and divide by 27; quotient gives years and successive remainders give months, days and smaller units. Apply the source-listed planetary reductions, sum the resulting planetary years, multiply by 3/4 and divide by 365.",
        divisor=27,
        transit_body=None,
        transit_condition="not a transit trigger; arithmetic lifespan estimator",
        trines_included=False,
        dasha_gate="none_stated",
        timing_unit="lifespan_estimate",
        status="partial",
        notes="The source presents this as one of four Ashtakavargayurdaya variants attributed to Parashara; other Prakramanugata/Kritavriddhi/Akritavriddhi branches are not all reproduced here. The translation's conversion and reductions need a verse/table collation before implementation. Do not merge with BPHS Ch.71's Rekha-to-duration table.",
    ),
    VarahamihiraRule(
        rule_id="ashtakavarga_saturn_specific_lifespan",
        passage="Brihat Jataka IX, Ashtakavargayurdaya notes, Iyer 1885 pp.106-107",
        event_domain="overall lifespan estimate",
        source_bav_planet="Saturn",
        house_from_source=None,
        value_layer="raw_bav",
        total_layer="weighted_bav",
        calculation="Compute the weighted Saturn-BAV total; add the sum remaining after Trikona and Ekadhipatya reductions; multiply by the Saturn-BAV value in the 8th from Lagna; divide by 27. Adjust the quotient by −27 for ages 1–33, no adjustment for 34–66, and +27 for 67–100.",
        divisor=27,
        transit_body=None,
        transit_condition="not a transit trigger; arithmetic lifespan estimator",
        trines_included=False,
        dasha_gate="malefic_dasha_for_death",
        timing_unit="lifespan_estimate",
        status="partial",
        notes="The text says death may occur if the Dasha is malefic. The 8th-house multiplier is explicitly 8th from Lagna in Saturn BAV, not 8th from Saturn. Exact implementation of the age-class adjustment and weighting needs separate tests.",
    ),
)


def get_rule(rule_id: str) -> VarahamihiraRule:
    for rule in RULES:
        if rule.rule_id == rule_id:
            return rule
    raise KeyError(rule_id)


def validate_registry() -> None:
    ids = [rule.rule_id for rule in RULES]
    if len(ids) != len(set(ids)):
        raise ValueError("Varahamihira rule identifiers must be unique")
    for rule in RULES:
        if rule.house_from_source is not None and not 1 <= rule.house_from_source <= 12:
            raise ValueError(f"invalid source house for {rule.rule_id}")
        if rule.divisor is not None and rule.divisor not in {12, 27}:
            raise ValueError(f"unsupported divisor for {rule.rule_id}")
        if rule.timing_unit == "nakshatra_remainder" and rule.divisor != 27:
            raise ValueError(f"Nakshatra remainder needs divisor 27: {rule.rule_id}")
        if rule.timing_unit in {"rashi_remainder", "month_in_death_year"} and rule.divisor != 12:
            raise ValueError(f"Rashi/month remainder needs divisor 12: {rule.rule_id}")



@dataclass(frozen=True)
class VarahamiharaAVYearsResult:
    planet: str
    rashi_weighted_total: int
    graha_weighted_total: int
    weighted_total: int
    years: int
    months: int
    days: int
    subday_remainder_numerator: int


@dataclass(frozen=True)
class VarahamiharaSaturnLifespanResult:
    weighted_total: int
    reduced_bav_total: int
    eighth_from_lagna_sign: int
    eighth_house_raw_rekhas: int
    product: int
    unadjusted_quotient: int
    age_band: str
    adjusted_lifespan: int


def _validate_raw_bav_row(row: Sequence[int]) -> tuple[int, ...]:
    if len(row) != 12:
        raise ValueError("BAV row must contain exactly 12 signs")
    values = tuple(row)
    if any(not isinstance(value, int) or isinstance(value, bool) or not 0 <= value <= 8
           for value in values):
        raise ValueError("raw BAV values must be integers in 0..8")
    return values


def _validate_planet_signs(planet_signs: Mapping[str, int]) -> None:
    if set(planet_signs) != set(PLANETS):
        raise ValueError("planet_signs must contain exactly the seven classical planets")
    for planet, sign in planet_signs.items():
        if not isinstance(sign, int) or isinstance(sign, bool) or not 0 <= sign < 12:
            raise ValueError(f"{planet} sign must be an integer in 0..11")


def calculate_planet_av_years(
    planet: str,
    raw_bav_row: Sequence[int],
    planet_signs: Mapping[str, int],
) -> VarahamiharaAVYearsResult:
    """Apply Chapter IX Rasi/Graha Gunakara and 7/27 remainder steps.

    The BAV row is raw (pre-reduction), as the source footnote defines a
    planet's A.V. house figures. Planetary reductions and final aggregation
    are separate operations and are not silently applied here.
    """
    if planet not in PLANETS:
        raise ValueError(f"planet must be one of {PLANETS}")
    row = _validate_raw_bav_row(raw_bav_row)
    _validate_planet_signs(planet_signs)

    rashi_factors = RASHI_MULTIPLIERS["varahamihira_ch9"]
    graha_factors = GRAHA_MULTIPLIERS["varahamihira_ch9"]
    rashi_total = sum(row[index] * rashi_factors[index] for index in range(12))
    graha_total = sum(
        row[planet_signs[occupant]] * graha_factors[occupant]
        for occupant in PLANETS
    )
    weighted_total = rashi_total + graha_total

    years, remainder = divmod(weighted_total * 7, 27)
    months, remainder = divmod(remainder * 12, 27)
    days, remainder = divmod(remainder * 30, 27)
    return VarahamiharaAVYearsResult(
        planet=planet,
        rashi_weighted_total=rashi_total,
        graha_weighted_total=graha_total,
        weighted_total=weighted_total,
        years=years,
        months=months,
        days=days,
        subday_remainder_numerator=remainder,
    )


def calculate_saturn_specific_lifespan(
    raw_saturn_bav_row: Sequence[int],
    reduced_saturn_bav_row: Sequence[int],
    ascendant_sign: int,
    planet_signs: Mapping[str, int],
    age_band: Literal["1_33", "34_66", "67_100"],
) -> VarahamiharaSaturnLifespanResult:
    """Implement the separate Saturn-specific Chapter IX lifespan quotient.

    age_band is an external prior classification required by the source;
    this formula does not determine the band itself. The 8th-house multiplier
    is the 8th from Lagna in Saturn BAV, not the 8th from Saturn.
    """
    if not isinstance(ascendant_sign, int) or isinstance(ascendant_sign, bool) or not 0 <= ascendant_sign < 12:
        raise ValueError("ascendant_sign must be an integer in 0..11")
    if age_band not in {"1_33", "34_66", "67_100"}:
        raise ValueError("age_band must be 1_33, 34_66 or 67_100")
    raw_row = _validate_raw_bav_row(raw_saturn_bav_row)
    reduced_row = _validate_raw_bav_row(reduced_saturn_bav_row)
    weighted = calculate_planet_av_years("Saturn", raw_row, planet_signs).weighted_total
    eighth_sign = (ascendant_sign + 7) % 12
    eighth_rekhas = raw_row[eighth_sign]
    product = (weighted + sum(reduced_row)) * eighth_rekhas
    quotient = product // 27
    adjustment = {"1_33": -27, "34_66": 0, "67_100": 27}[age_band]
    return VarahamiharaSaturnLifespanResult(
        weighted_total=weighted,
        reduced_bav_total=sum(reduced_row),
        eighth_from_lagna_sign=eighth_sign,
        eighth_house_raw_rekhas=eighth_rekhas,
        product=product,
        unadjusted_quotient=quotient,
        age_band=age_band,
        adjusted_lifespan=quotient + adjustment,
    )


validate_registry()
