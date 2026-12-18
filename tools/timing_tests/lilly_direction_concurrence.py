"""Lilly 1647 ch. CLXVII, pp719–720: qualitative concurrence diagnostics.

Caller-supplied source facts only; no event prediction, orb, direction key,
calendar default or force-decay rate.
"""
from dataclasses import dataclass
from fractions import Fraction

from .lilly_revolution_conditions import _and, _or, _tri


@dataclass(frozen=True)
class Direction:
    significator: str
    promittor: str
    relation: str
    instant: Fraction

    def __post_init__(self):
        if any(not isinstance(v, str) or not v.strip() for v in
               (self.significator, self.promittor, self.relation)):
            raise ValueError("explicit direction identity required")
        if type(self.instant) not in (int, Fraction):
            raise ValueError("explicit common time coordinate required")


def direction_span(direction, schedule, *, observed_through=None):
    """Same significator, another promittor: candidate span until next contact.

    Exact simultaneous competing contacts stay ambiguous. Schedule completeness
    is explicit: absence of a later contact is not infinite persistence.
    """
    if not isinstance(direction, Direction):
        raise ValueError("direction required")
    schedule = tuple(schedule)
    if any(not isinstance(d, Direction) for d in schedule):
        raise ValueError("direction schedule required")
    if observed_through is not None and type(observed_through) not in (int, Fraction):
        raise ValueError("explicit common time coordinate required")
    if observed_through is not None and (
        observed_through < direction.instant
        or any(d.instant > observed_through for d in schedule)
    ):
        raise ValueError("schedule exceeds declared observation horizon")
    competitors = tuple(d for d in schedule if d.significator == direction.significator
                        and d.promittor != direction.promittor)
    simultaneous = any(d.instant == direction.instant for d in competitors)
    later = [d.instant for d in competitors if d.instant > direction.instant]
    return {"start": direction.instant, "next_other_promittor": min(later, default=None),
            "simultaneous_competitor": simultaneous,
            "observed_through": observed_through, "selected_decay": None}


def direction_in_force(direction, schedule, *, at, observed_through=None):
    """Half-open span candidate, not a uniquely prescribed historical endpoint."""
    if type(at) not in (int, Fraction):
        raise ValueError("explicit common time coordinate required")
    span = direction_span(direction, schedule, observed_through=observed_through)
    if at < span["start"]:
        return False
    if span["next_other_promittor"] is not None and at >= span["next_other_promittor"]:
        return False
    if span["simultaneous_competitor"]:
        return None
    if at == span["start"]:
        return True
    # A known later contact is not proof that no unlisted earlier contact exists.
    if observed_through is not None and at <= observed_through:
        return True
    return None


def concurrence_atoms(*, direction, active, polarity, significator_favorable,
                      promittor_favorable, significator_adverse, promittor_adverse,
                      profections_contradict, transits_contradict,
                      annual_profections_agree, weak_direction,
                      revolution_confirms, earlier_disagreement, earlier_direction):
    """Preserve both actor clauses, competing scopes and incomplete evidence.

    Later agreement is bound to the exact earlier direction, not another
    current direction with superficially similar topic or contact.
    """
    if not isinstance(direction, Direction):
        raise ValueError("direction identity required")
    if earlier_direction is not None and not isinstance(earlier_direction, Direction):
        raise ValueError("earlier direction identity required")
    if polarity not in ("favorable", "adverse", None):
        raise ValueError("source polarity required or unknown")
    active, sf, pf, sa, pa, pc, tc, agree, weak, rc, earlier = map(_tri, (
        active, significator_favorable, promittor_favorable, significator_adverse,
        promittor_adverse, profections_contradict, transits_contradict,
        annual_profections_agree, weak_direction, revolution_confirms,
        earlier_disagreement))
    favorable = None if polarity is None else polarity == "favorable"
    adverse = None if polarity is None else polarity == "adverse"
    disagrees = None if agree is None else not agree
    no_return_confirmation = None if rc is None else not rc
    same_direction = None if earlier_direction is None else earlier_direction == direction
    corresponding_profections = _or(_and(favorable, sf, pf), _and(adverse, sa, pa))
    return {
        "both_directed_actor_profections_favorable": _and(active, favorable, sf, pf),
        "both_directed_actor_profections_adverse": _and(active, adverse, sa, pa),
        "profection_and_transit_contradiction": _and(active, pc, tc),
        "profection_or_transit_contradiction_candidate": _and(active, _or(pc, tc)),
        "annual_disagreement_weaker_obscure_or_deferred": _and(active, disagrees),
        "weak_direction_without_return_confirmation": _and(active, weak, no_return_confirmation),
        "later_concurrence_same_direction_candidate":
            _and(active, same_direction, earlier, agree, corresponding_profections),
        "no_active_direction_context": None if active is None else not active,
        "selected_contradiction_scope": None, "selected_effect": None,
        "selected_decay": None, "score": None, "event_outcome": None,
    }


def adverse_target_atoms(*, natal_cusp_sign_house, pernicious_place, malefic_sign):
    """p719 names signs of natal cusps 6, 8, 12, 4; not house occupancy."""
    house = natal_cusp_sign_house
    if house is not None and (type(house) is not int or not 1 <= house <= 12):
        raise ValueError("house must be 1–12 or unknown")
    house_match = None if house is None else house in (4, 6, 8, 12)
    return {"named_house": house_match, "pernicious_place": _tri(pernicious_place),
            "malefic_sign": _tri(malefic_sign),
            "any_named_adverse_target_candidate": _or(house_match, pernicious_place, malefic_sign)}


def cusp_atoms(*, profected_cusp_number, profected_cusp, natal_asc, natal_mc,
               natal_asc_fortified, natal_asc_fortunate,
               natal_mc_fortified, natal_mc_fortunate):
    """p720 first/tenth cusp rays to natal ASC/MC; exact and sign candidates."""
    if type(profected_cusp_number) is not int or profected_cusp_number not in (1, 10):
        raise ValueError("source names first and tenth profected cusps")
    for v in (profected_cusp, natal_asc, natal_mc):
        if v is not None and (type(v) is not int or not 0 <= v < 21600):
            raise ValueError("normalized integer arcminutes or unknown")
    result = {}
    for name, target, fortified, fortunate in (
        ("asc", natal_asc, _tri(natal_asc_fortified), _tri(natal_asc_fortunate)),
        ("mc", natal_mc, _tri(natal_mc_fortified), _tri(natal_mc_fortunate))):
        exact = None if target is None or profected_cusp is None else (profected_cusp-target) % 21600
        sign = None if target is None or profected_cusp is None else (
            profected_cusp // 1800 - target // 1800) % 12
        for mode, delta, good, bad in (
            ("exact", exact, (3600, 7200, 14400, 18000), (5400, 10800, 16200)),
            ("sign", sign, (2, 4, 8, 10), (3, 6, 9))):
            supported = None if delta is None else delta in good
            result[(name, mode)] = {
                "favorable_ray": supported,
                "favorable_ray_with_natal_qualifiers": _and(supported, fortified, fortunate),
                "adverse_ray": None if delta is None else delta in bad}
    return result


def civil_year_label_candidates(year, month, day, *, calendar):
    """Label normalization only, no Julian/Gregorian conversion.

    Calendar chosen explicitly solely to validate day/month; year start
    alternatives unselected. March 25 begins the latter year label.
    """
    if type(year) is not int or year < 1 or type(month) is not int or not 1 <= month <= 12:
        raise ValueError("year/month out of range")
    if calendar not in ("julian", "gregorian"):
        raise ValueError("explicit calendar required")
    def validate(y):
        leap = y % 4 == 0 and (calendar == "julian" or y % 100 != 0 or y % 400 == 0)
        limits = (31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
        return type(day) is int and 1 <= day <= limits[month-1]
    label_years = {"january_1": year, "march_25": year + ((month, day) < (3, 25))
                   } if type(day) is int else {}
    if not label_years:
        raise ValueError("integer day required")
    return {k: (y, month, day) if validate(y) else None for k, y in label_years.items()}


def date_span_candidates(year, month, day, *, calendar, start, end):
    """Start/end are explicit January-1-style calendar coordinates."""
    if not start < end:
        raise ValueError("increasing span required")
    return {k: None if date is None else start <= date < end
            for k, date in civil_year_label_candidates(year, month, day,
                                                         calendar=calendar).items()}
