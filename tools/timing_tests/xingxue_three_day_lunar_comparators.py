"""Separate seven-planet Three-Day Palace coordinate candidates (not Zi Wei)."""
from fractions import Fraction

LODGE_ORDER = tuple("角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫")
SOURCE_TAIL_EXAMPLE = {"moon": "尾", "front": "斗", "back": "房"}


def _rational(x: int | Fraction, name: str) -> Fraction:
    if type(x) not in (int, Fraction):
        raise ValueError(f"{name} must be an exact int or Fraction")
    return Fraction(x)


def yuheng_lunar_region(*, moon: int | Fraction, actor: int | Fraction,
                        full_circle: int | Fraction) -> dict:
    """45 source degrees on each side, without selecting full-circle units.

    Return both possible boundary conventions. The input coordinates are
    already in the same source units as the printed 45; no ephemeris is solved.
    """
    circle = _rational(full_circle, "full_circle")
    m, a = _rational(moon, "moon"), _rational(actor, "actor")
    if circle <= 90 or not (0 <= m < circle and 0 <= a < circle):
        raise ValueError("circle must exceed 90, coordinates must be in-circle")
    forward = (a - m) % circle
    backward = (m - a) % circle
    distance = min(forward, backward)
    return {"distance_source_units": distance,
            "strict_45_candidate": distance < 45,
            "inclusive_45_candidate": distance <= 45,
            "endpoint_policy_selected": None,
            "xudaozang_binding_selected": None}


def xingxue_lodge_step_comparators(moon_lodge: str) -> dict:
    """Compare count-three inclusive with three transitions, both orientations.

    Only Tail is a printed example. These are symbolic lodge-index tests,
    not three actual days of lunar motion or a generic mansion algorithm.
    """
    if moon_lodge not in LODGE_ORDER:
        raise ValueError("explicit conventional lunar mansion required")
    k = LODGE_ORDER.index(moon_lodge)
    rows = {}
    for name, step in (("inclusive_three_lodges", 2), ("three_transitions", 3)):
        for orient, sign in (("front_increasing", 1), ("front_decreasing", -1)):
            front = LODGE_ORDER[(k + sign * step) % 28]
            back = LODGE_ORDER[(k - sign * step) % 28]
            rows[f"{name}_{orient}"] = {
                "front": front, "back": back,
                "matches_printed_tail_example": (
                    front == SOURCE_TAIL_EXAMPLE["front"] and
                    back == SOURCE_TAIL_EXAMPLE["back"]
                    if moon_lodge == "尾" else None),
            }
    return {"rows": rows, "printed_example": dict(SOURCE_TAIL_EXAMPLE),
            "lodge_count_policy_selected": None,
            "chronological_direction_selected": None,
            "xudaozang_binding_selected": None}
