"""Lilly 1647 Book III pp738–741: directional annual and transit atoms.

Source labels describe historical claims, not predictions or event scores.
Positions are whole zodiac arcminutes; no implicit orb or supplied chart engine.
"""
from dataclasses import dataclass
from types import MappingProxyType

PLANETS = ("saturn", "jupiter", "mars", "sun", "venus", "mercury", "moon")
RETURN_ACTORS = tuple(p for p in PLANETS if p != "sun")
CIRCLE = 21600


@dataclass(frozen=True)
class Clause:
    page: int
    domains: tuple[str, ...]
    conditions: tuple[str, ...] = ()


# One entry per printed directional pair. Domain tags are editorial,
# intentionally broad where the prose makes historical health/moral claims.
_ROWS = {
    "saturn": (
        (738, "status wealth inheritance", "return_saturn_well_affected return_saturn_at_mc"),
        (738, "wellbeing assets", ""),
        (738, "travel communication siblings", ""),
        (738, "authority_conflict property historical_health", ""),
        (738, "sexual_relationships", ""),
        (738, "cognition communication children", ""),
        (738, "historical_health mood partnership", ""),
    ),
    "jupiter": (
        (738, "natal_promise_modification", "natal_saturn_promised_good natal_saturn_promised_ill"),
        (738, "children wealth wellbeing reputation", ""),
        (738, "travel commerce military_contacts kin", ""),
        (738, "historical_health reputation status", ""),
        (738, "conduct reputation assets social_contacts", ""),
        (738, "study religion conduct social_contacts", ""),
        (739, "wellbeing patrimony children reputation kin travel social_contacts", "married"),
    ),
    "mars": (
        (739, "short_travel business_conflict father historical_health", ""),
        (739, "kin clergy livestock_gain", ""),
        (739, "hazard military_contacts friendship", ""),
        (739, "authority_conflict restriction anger military_contacts", ""),
        (739, "sexual_relationships reputation historical_health", ""),
        (739, "communication_conflict", ""),
        (739, "drinking travel reputation", ""),
    ),
    "venus": (
        (739, "sexual_relationships historical_health", "return_venus_not_combust return_venus_unfortunate"),
        (739, "friendship inheritance kin", ""),
        (739, "marriage sexual_relationships recreation", ""),
        (739, "worry partnership status reputation", "sun_dignified_scope_unspecified"),
        (739, "general_fortune music wellbeing", ""),
        (740, "learning reputation learned_contacts", "return_venus_well_affected"),
        (740, "general_condition new_social_contacts", ""),
    ),
    "mercury": (
        (740, "agriculture assets older_contacts", ""),
        (740, "office trade employment", ""),
        (740, "conduct conflict military_contacts anger", ""),
        (740, "disputes clerical_work reputation", ""),
        (740, "poetry recreation social_contacts courtship", ""),
        (740, "advancement effort recommendations", ""),
        (740, "friendship work_benefit", ""),
    ),
    "moon": (
        (740, "older_contacts inheritance_dispute social_news", ""),
        (740, "travel gain children", "married"),
        (740, "historical_health anger travel kin_conflict", ""),
        (740, "hazard relocation historical_health", ""),
        (740, "recreation wellbeing contentment", ""),
        (740, "relocation commerce gain", ""),
        (741, "natal_signification_modification", "natal_moon_fortunate natal_moon_weak"),
    ),
}
RETURN_CLAUSES = MappingProxyType({
    (actor, target): Clause(page, tuple(domains.split()), tuple(conditions.split()))
    for actor, rows in _ROWS.items()
    for target, (page, domains, conditions) in zip(PLANETS, rows, strict=True)
})
CONDITION_NAMES = frozenset(c for row in RETURN_CLAUSES.values() for c in row.conditions)


def _longitude(value):
    if value is not None and (type(value) is not int or not 0 <= value < CIRCLE):
        raise ValueError("expected normalized integer arcminutes or None")
    return value


def _positions(values, names):
    if set(values) - set(names):
        raise ValueError("unknown actor/target")
    return {name: _longitude(values.get(name)) for name in names}


def _orb(value):
    if value is not None and (type(value) is not int or not 0 <= value < 1800):
        raise ValueError("optional diagnostic orb must be 0–1799 arcminutes")
    return value


def _and(*vs):
    return False if False in vs else None if None in vs else True


def return_geometry(current, natal, *, orb_arcminutes=None):
    """Two source-place readings plus an optional explicit closed-orb arm."""
    current, natal, orb = _longitude(current), _longitude(natal), _orb(orb_arcminutes)
    if current is None or natal is None:
        return dict(distance=None, exact=None, same_sign=None, explicit_orb=None)
    delta = (current - natal) % CIRCLE
    distance = min(delta, CIRCLE - delta)
    return dict(distance=distance, exact=distance == 0,
                same_sign=current // 1800 == natal // 1800,
                explicit_orb=None if orb is None else distance <= orb)


def annual_contact_atoms(natal, revolution, *, condition_facts=None, orb_arcminutes=None):
    """Return only the 42 printed pairs; evaluate independent qualifier arms.

    'At MC' strengthens Saturn's gated own-place claim; marriage gates the
    child clause only. Sun dignity's natal/revolution scope is not resolved.
    No inference that one qualifier negates another, or that all clauses
    require a global favorable condition.
    """
    natal = _positions(natal, PLANETS)
    revolution = _positions(revolution, PLANETS)
    orb = _orb(orb_arcminutes)
    facts = {} if condition_facts is None else dict(condition_facts)
    if set(facts) - CONDITION_NAMES:
        raise ValueError("unknown source condition")
    if any(v is not None and type(v) is not bool for v in facts.values()):
        raise ValueError("condition facts must be bool or None")
    rows = {}
    for (actor, target), clause in RETURN_CLAUSES.items():
        geometry = return_geometry(revolution[actor], natal[target], orb_arcminutes=orb)
        conditions = {name: facts.get(name) for name in clause.conditions}
        # Report gating per geometry without selecting a geometry or score.
        gated = {}
        for arm in ("exact", "same_sign", "explicit_orb"):
            base = geometry[arm]
            flags = {name: _and(base, value) for name, value in conditions.items()}
            if (actor, target) == ("saturn", "saturn"):
                flags["well_affected_and_at_mc"] = _and(
                    base, conditions["return_saturn_well_affected"],
                    conditions["return_saturn_at_mc"])
            gated[arm] = {k: None for k in flags} if arm == "explicit_orb" and orb is None else flags
        rows[(actor, target)] = dict(source=clause, geometry=geometry,
                                     conditions=conditions, qualified=gated)
    return dict(rows=rows, sun_anchor=return_geometry(revolution["sun"], natal["sun"],
                orb_arcminutes=orb), selected_geometry=None, score=None, event_outcome=None)


# Chapter 174: transit actors are ALL seven. Named bodies and cusps are
# distinct even when two have the same input longitude.
CUSPS = tuple(f"cusp_{n}" for n in range(1, 13))
TRANSIT_TARGETS = PLANETS + CUSPS + ("north_node", "south_node", "fortune")
# Both signed rays are retained without imposing historical dexter/sinister naming.
ASPECTS = MappingProxyType({
    "body": 0, "sextile_plus": 3600, "sextile_minus": 18000,
    "square_plus": 5400, "square_minus": 16200,
    "trine_plus": 7200, "trine_minus": 14400, "opposition": 10800,
})
GOOD_RAYS = frozenset(("sextile_plus", "sextile_minus", "trine_plus", "trine_minus"))
HARD_RAYS = frozenset(("body", "square_plus", "square_minus", "opposition"))
BENEFICS = frozenset(("jupiter", "venus"))
GENERAL_GOOD = BENEFICS | {"sun", "moon"}
GENERAL_HARD_TARGETS = GENERAL_GOOD | {"cusp_1", "cusp_10", "south_node"}


def transit_clause_tags(actor, target, ray):
    """p741 literal named arms; house 4–12 extension unselected."""
    if actor not in PLANETS or target not in TRANSIT_TARGETS or ray not in ASPECTS:
        raise ValueError("unknown transit actor, target or ray")
    tags = []
    if ray == "body":
        tags.append("observe_body")
    elif target in PLANETS or target in CUSPS:
        tags.append("observe_aspect")
    # Node/fortune aspect coverage is not explicit in the opening aspect list;
    # south node harsh aspects specifically appear in the final clause.
    if actor in BENEFICS:
        if target == "cusp_1" and ray == "body":
            tags.append("ascendant_cheerful_affairs_day")
        if target == "cusp_2" and ray == "body":
            tags.append("money_purchase_day")
        if target == "cusp_3" and (ray == "body" or ray in GOOD_RAYS):
            tags.append("kin_neighbors_journey_day")
        if target in CUSPS[3:] and (ray == "body" or ray in GOOD_RAYS):
            tags.append("other_house_analogy_candidate")
    if target == "cusp_1" and ray == "body":
        if actor == "mars":
            tags.append("anger_two_or_three_days")
        if actor == "saturn":
            tags.append("gravity_sobriety_mood")
    if actor in GENERAL_GOOD and ray in GOOD_RAYS and target in ("cusp_1", "cusp_10", actor):
        tags.append("general_favorable_day")
    if actor in ("saturn", "mars") and ray in HARD_RAYS and target in GENERAL_HARD_TARGETS:
        tags.append("general_adverse_day")
    return tuple(tags)


def transit_contact_atoms(natal, current):
    """Exact sample geometry only; not a day-crossing or ephemeris solver.

    Source date windows need explicit ephemeris search and date convention.
    Missing endpoint yields None, not a negative observation.
    """
    natal = _positions(natal, TRANSIT_TARGETS)
    current = _positions(current, PLANETS)
    rows = {}
    for actor in PLANETS:
        for target in TRANSIT_TARGETS:
            a, b = current[actor], natal[target]
            delta = None if a is None or b is None else (a - b) % CIRCLE
            for ray, arc in ASPECTS.items():
                tags = transit_clause_tags(actor, target, ray)
                if tags:
                    rows[(actor, target, ray)] = dict(
                        exact=None if delta is None else delta == arc,
                        source_tags=tags, page=741)
    return dict(rows=rows, score=None, event_outcome=None, selected_day_window=None)


def linear_passage_fraction(start, signed_motion, target):
    """Monotonic linear half-open bracket candidate, not Lilly's exact solver.

    Start is included, end excluded; adjacent brackets cannot double-count
    an exact boundary. Signed motion is explicitly supplied (never inferred
    from endpoints) to retain retrograde direction and zodiac wrap. A
    station on the target is distinguished from a unique crossing.
    """
    from fractions import Fraction
    start, target = _longitude(start), _longitude(target)
    if signed_motion is not None and (
        type(signed_motion) is not int or not -CIRCLE // 2 < signed_motion < CIRCLE // 2
    ):
        raise ValueError("signed motion must be integer arcminutes, magnitude under 180 degrees")
    if start is None or target is None or signed_motion is None:
        return ("unknown", None)
    if signed_motion == 0:
        return ("stationary_contact" if start == target else "no_crossing", None)
    gap = ((target - start) if signed_motion > 0 else (start - target)) % CIRCLE
    if gap >= abs(signed_motion):
        return ("no_crossing", None)
    return ("crossing", Fraction(gap, abs(signed_motion)))


def linear_transit_passages(natal, start, signed_motion):
    """Evaluate declared source arms over a caller-supplied linear bracket.

    Does not determine civil dates, station times, or actual ephemeris roots.
    An interval containing a reversal must be segmented before calling;
    zero net motion is not evidence of a truly stationary planet.
    """
    natal = _positions(natal, TRANSIT_TARGETS)
    start = _positions(start, PLANETS)
    if set(signed_motion) - set(PLANETS):
        raise ValueError("unknown motion actor")
    rows = {}
    for actor in PLANETS:
        for target in TRANSIT_TARGETS:
            for ray, arc in ASPECTS.items():
                tags = transit_clause_tags(actor, target, ray)
                if tags:
                    v = natal[target]
                    point = None if v is None else (v + arc) % CIRCLE
                    status, fraction = linear_passage_fraction(
                        start[actor], signed_motion.get(actor), point)
                    rows[(actor, target, ray)] = dict(status=status, fraction=fraction,
                                                        source_tags=tags, page=741)
    return dict(rows=rows, bracket_policy="linear_monotonic_half_open_candidate",
                score=None, event_outcome=None, selected_day_window=None)
