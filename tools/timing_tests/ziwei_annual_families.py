"""Separate Year-front and General-front placement witnesses (not outcomes).

Branch indexes use Rat=0; names use traditional Chinese to preserve
the distinction between 官符 and the earlier four-star witness's 官府.
Modern placement manuals, not a critical historical edition.
"""
from __future__ import annotations

from dataclasses import dataclass

YEAR_FRONT = (
    "歲建", "晦氣", "喪門", "貫索", "官符", "小耗",
    "大耗", "龍德", "白虎", "天德", "吊客", "病符",
)
GENERAL_FRONT = (
    "將星", "攀鞍", "歲驛", "息神", "華蓋", "劫煞",
    "災煞", "天煞", "指背", "咸池", "月煞", "亡神",
)
GENERAL_ANCHOR = (0, 9, 6, 3, 0, 9, 6, 3, 0, 9, 6, 3)
Placement = tuple[tuple[str, int], ...]


@dataclass(frozen=True)
class AnnualFamilies:
    year_front: Placement
    general_front: Placement


def annual_families(current_year_branch: int) -> AnnualFamilies:
    """Both sequences advance one branch per named star, with distinct seeds."""
    if type(current_year_branch) is not int or not 0 <= current_year_branch < 12:
        raise ValueError("current_year_branch must be an integer in 0..11")
    def place(names, seed):
        return tuple((name, (seed + offset) % 12)
                     for offset, name in enumerate(names))
    return AnnualFamilies(
        place(YEAR_FRONT, current_year_branch),
        place(GENERAL_FRONT, GENERAL_ANCHOR[current_year_branch]),
    )


def families_to_palaces(families: AnnualFamilies,
                        natal_palace_branches: tuple[int, ...]) -> AnnualFamilies:
    """Map each family separately through an explicit natal palace permutation."""
    if (len(natal_palace_branches) != 12
        or any(type(b) is not int for b in natal_palace_branches)
        or set(natal_palace_branches) != set(range(12))):
        raise ValueError("expected a permutation of 0..11")
    inverse = {branch: palace for palace, branch in enumerate(natal_palace_branches)}
    return AnnualFamilies(
        tuple((name, inverse[branch]) for name, branch in families.year_front),
        tuple((name, inverse[branch]) for name, branch in families.general_front),
    )


# Modern pre-major childhood-limit witness. The separate extended classical
# age-15 mnemonic is not reconstructed by extrapolating these six assignments.
CHILDHOOD_PALACES = (0, 4, 5, 2, 10, 8)


def pre_major_childhood_palace(virtual_age: int, bureau: int) -> int | None:
    """Modern bounded childhood convention, ends before the first major limit."""
    if type(virtual_age) is not int or virtual_age < 1:
        raise ValueError("virtual_age must be a positive integer")
    if type(bureau) is not int or not 2 <= bureau <= 6:
        raise ValueError("bureau must be in 2..6")
    return CHILDHOOD_PALACES[virtual_age - 1] if virtual_age < bureau else None
