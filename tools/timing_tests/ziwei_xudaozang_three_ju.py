"""Source-local diagnostics of 1607 Xudaozang Vol II pp18–24.

Only explicit caller-supplied evidence is evaluated. These functions neither
classify an entire natal 局 nor predict outcomes. No default geometry,
dignity table, polarity assignment, time scale, or empirical weight.
"""
from collections.abc import Mapping
from dataclasses import dataclass

Tri = bool | None
# Source shorthands, kept in the order printed on p23.
COMPLETENESS_ACTORS = ("虛", "哭", "刑", "刃")


def _tri(value: Tri) -> Tri:
    if value is not None and type(value) is not bool:
        raise ValueError("evidence must be True, False, or None")
    return value


def _all(values) -> Tri:
    values = tuple(_tri(value) for value in values)
    if False in values:
        return False
    return None if None in values else True


def _any(values) -> Tri:
    values = tuple(_tri(value) for value in values)
    if True in values:
        return True
    return None if None in values else False


def _not(value: Tri) -> Tri:
    return None if value is None else not _tri(value)


def _label(value: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("explicit nonempty scope label required")
    return value


@dataclass(frozen=True)
class MiddleJuStar:
    """One star under an explicitly specified candidate interpretation.

    Both fields concern the same candidate actor. 廟旺 and the illumination
    of a high/strong location are supplied, not inferred from branches.
    """
    miao_wang: Tri
    illuminates_high_strong_place: Tri

    def __post_init__(self):
        _tri(self.miao_wang)
        _tri(self.illuminates_high_strong_place)


def middle_ju_one_star_candidates(
    *, scope_label: str, actors: Mapping[str, MiddleJuStar],
    complete_roster: bool,
) -> dict[str, object]:
    """p18: 但得一星廟旺 [照?] 一高強之位. Compare two local readings.

    The roster scope (including which stars and targets are eligible) must
    be chosen explicitly; absent actors cannot count as demonstrated false.
    Neither candidate determines overall 中局. The linking glyph is damaged.
    """
    _label(scope_label)
    if type(complete_roster) is not bool:
        raise ValueError("complete_roster must be explicitly True or False")
    for key, item in actors.items():
        _label(key)
        if type(item) is not MiddleJuStar:
            raise ValueError("actor evidence must be MiddleJuStar")

    def exists(values):
        return _any((*values, *(() if complete_roster else (None,))))

    dignity = exists(item.miao_wang for item in actors.values())
    illumination = exists(item.illuminates_high_strong_place for item in actors.values())
    same_actor = exists(_all((item.miao_wang, item.illuminates_high_strong_place))
                        for item in actors.values())
    return {
        "source": "1607 NLC 168 p18; raw 1747",
        "scope_label": scope_label,
        "at_least_one_miao_wang": dignity,
        "at_least_one_illuminating_high_strong_place": illumination,
        "independent_actor_candidate": _all((dignity, illumination)),
        "same_actor_candidate": same_actor,
        "selected_rule": None,
    }


def three_talents_contact_candidates(
    *, scope_label: str, illumination: Mapping[str, Tri],
    destructive_illumination: Mapping[str, Tri],
) -> dict[str, object]:
    """p23: 虛哭刑刃不照者為全; 照破者為之不全.

    The exact target and meaning of 照 versus 照破 remain unresolved.
    Missing actor evidence is unknown; destructive contact is not silently
    substituted for illumination or vice versa. Any/all disruptive actor
    scope is compared; no classifying rule or precedence is selected.
    """
    _label(scope_label)
    for mapping in (illumination, destructive_illumination):
        if set(mapping) - set(COMPLETENESS_ACTORS):
            raise ValueError("unexpected actor key; use 虛, 哭, 刑, 刃")
        for value in mapping.values():
            _tri(value)
    ordinary = tuple(illumination.get(actor) for actor in COMPLETENESS_ACTORS)
    destructive = tuple(destructive_illumination.get(actor)
                        for actor in COMPLETENESS_ACTORS)
    return {
        "source": "1607 NLC 168 p23; raw 1765",
        "scope_label": scope_label,
        "ordinary_illumination": dict(zip(COMPLETENESS_ACTORS, ordinary)),
        "destructive_illumination": dict(zip(COMPLETENESS_ACTORS, destructive)),
        "complete_no_illumination_candidate": _all(_not(v) for v in ordinary),
        "incomplete_any_destructive_candidate": _any(destructive),
        "incomplete_all_destructive_candidate": _all(destructive),
        "selected_rule": None,
    }


def period_ju_conditions(
    *, scope_label: str, palace_polarity: str | None,
    encountered_star_polarity: str | None,
    avoided_year: Tri, crying_star_encountered: Tri,
    tian_yin_enters_limit: Tri, tian_yin_high_strong_place: Tri,
    tian_yin_miao: Tri, natal_in_ju: Tri,
) -> dict[str, object]:
    """pp23–24: separate temporal diagnostics, without outcome predictions.

    The explicit 天印 enhanced-place conjunction is not gated by natal 局
    membership. 雖不入局 positively mentions circumstances outside it.
    The lesser/general auspicious clause's scope is not settled.
    """
    _label(scope_label)
    for polarity in (palace_polarity, encountered_star_polarity):
        if polarity not in ("陰", "陽", None):
            raise ValueError("polarity must be 陰, 陽, or None")
    for value in (avoided_year, crying_star_encountered, tian_yin_enters_limit,
                  tian_yin_high_strong_place, tian_yin_miao, natal_in_ju):
        _tri(value)
    authority_candidate = _all((tian_yin_enters_limit,
                                tian_yin_high_strong_place, tian_yin_miao))
    return {
        "source": "1607 NLC 168 pp23–24; raw 1765, 1769",
        "scope_label": scope_label,
        "same_polarity_encounter": (
            None if palace_polarity is None or encountered_star_polarity is None
            else palace_polarity == encountered_star_polarity
        ),
        "avoided_year_crying_star_encounter": _all((avoided_year, crying_star_encountered)),
        "tian_yin_enhanced_place_conjunction": authority_candidate,
        "natal_in_ju": natal_in_ju,
        "enhanced_place_conjunction_outside_ju": _all((authority_candidate, _not(natal_in_ju))),
        "outside_ju_auspicious_scope_unresolved": True,
        "selected_rule": None,
    }
