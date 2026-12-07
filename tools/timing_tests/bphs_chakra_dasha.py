"""BPHS Ch.46 vv.50-51 Chakra Dasha start-sign and period sequence.

The source defines the start sign from the birth phase and states that each
Rashi receives ten years. The cited verses do not unambiguously state the
direction of the twelve-sign sequence, so forward and reverse are explicit
operational variants rather than silently selecting one.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


BirthPhase = Literal["day", "night", "sandhya"]
Direction = Literal["forward", "reverse"]


@dataclass(frozen=True)
class ChakraPeriod:
    sequence_index: int
    sign_index: int
    years: int
    start_age_years: int
    end_age_years: int


def start_sign_for_birth_phase(
    birth_phase: BirthPhase,
    *,
    lagna_sign: int,
    lagna_lord_sign: int,
    second_house_sign: int,
) -> int:
    """Select the source-defined starting Rashi."""
    for name, value in (
        ("lagna_sign", lagna_sign),
        ("lagna_lord_sign", lagna_lord_sign),
        ("second_house_sign", second_house_sign),
    ):
        if not isinstance(value, int) or isinstance(value, bool) or value not in range(12):
            raise ValueError(f"{name} must be an integer sign index in 0..11")
    if birth_phase == "night":
        return lagna_sign
    if birth_phase == "day":
        return lagna_lord_sign
    if birth_phase == "sandhya":
        return second_house_sign
    raise ValueError("birth_phase must be day, night or sandhya")


def build_chakra_dasha(
    start_sign: int,
    *,
    direction: Direction,
) -> tuple[ChakraPeriod, ...]:
    """Return the twelve 10-year Rashi periods under an explicit direction."""
    if not isinstance(start_sign, int) or isinstance(start_sign, bool) or start_sign not in range(12):
        raise ValueError("start_sign must be an integer sign index in 0..11")
    if direction not in {"forward", "reverse"}:
        raise ValueError("direction must be forward or reverse")
    step = 1 if direction == "forward" else -1
    return tuple(
        ChakraPeriod(
            sequence_index=index,
            sign_index=(start_sign + step * index) % 12,
            years=10,
            start_age_years=index * 10,
            end_age_years=(index + 1) * 10,
        )
        for index in range(12)
    )

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]