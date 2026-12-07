"""Source-defined Zi Wei Dou Shu annual auxiliary-star branch placements.

Implemented from the Complete Book of Zi Wei Dou Shu, Volume 2 rules for
Sangmen/Baihu/Diaoke/Guanfu, Tian De/Yue De/Jie Shen, Flying Three Killers,
and Dou Jun. The module returns branch positions only. It does not assign
auspiciousness, interpret events, or score chart testimony.

Branch indexes: Rat=0, Ox=1, Tiger=2, Rabbit=3, Dragon=4, Snake=5,
Horse=6, Goat=7, Monkey=8, Rooster=9, Dog=10, Pig=11.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AnnualStarBranches:
    tai_sui: int
    sangmen: int
    diaoke: int
    baihu: int
    guanfu: int
    tian_de: int
    yue_de: int
    jie_shen: int
    flying_three_killers: tuple[int, int, int]
    dou_jun: int | None
    liu_lu: int | None
    liu_yang: int | None
    liu_tuo: int | None


# Lu Cun branch by Heavenly Stem: Jia, Yi, Bing, Ding, Wu, Ji, Geng,
# Xin, Ren, Gui. Annual Yang Ren is one branch after Lu Cun; Tuo Luo one
# branch before it. The Volume 2 Ji-Chou example (Horse/Goat/Snake) agrees.
LU_CUN_BRANCH_BY_STEM = (2, 3, 5, 6, 5, 6, 8, 9, 11, 0)


FLYING_THREE_KILLERS_BY_YEAR_GROUP = {
    # Birth/current-year branch trine group -> branches where the three stars fly.
    2: (11, 3, 7), 6: (11, 3, 7), 10: (11, 3, 7),  # Tiger/Horse/Dog -> Pig/Rabbit/Goat
    8: (5, 9, 1), 0: (5, 9, 1), 4: (5, 9, 1),     # Monkey/Rat/Dragon -> Snake/Rooster/Ox
    11: (8, 0, 4), 3: (8, 0, 4), 7: (8, 0, 4),   # Pig/Rabbit/Goat -> Monkey/Rat/Dragon
    5: (2, 6, 10), 9: (2, 6, 10), 1: (2, 6, 10),  # Snake/Rooster/Ox -> Tiger/Horse/Dog
}


def _check_branch(branch: int, name: str) -> None:
    if not isinstance(branch, int) or isinstance(branch, bool) or branch not in range(12):
        raise ValueError(f"{name} must be an integer branch index in 0..11")


def calculate_annual_star_branches(
    current_year_branch: int,
    birth_year_branch: int,
    *,
    birth_lunar_month: int | None = None,
    birth_hour_branch: int | None = None,
    current_year_stem: int | None = None,
) -> AnnualStarBranches:
    """Calculate source-defined annual auxiliary-star branch positions.

    The current-year branch is the annual Tai Sui branch. Birth year branch
    is used only for Jie Shen. Dou Jun is returned only when birth lunar month
    and birth hour branch are supplied.
    """
    _check_branch(current_year_branch, "current_year_branch")
    _check_branch(birth_year_branch, "birth_year_branch")

    if birth_lunar_month is not None and (
        not isinstance(birth_lunar_month, int)
        or isinstance(birth_lunar_month, bool)
        or birth_lunar_month not in range(1, 13)
    ):
        raise ValueError("birth_lunar_month must be an integer in 1..12")
    if birth_hour_branch is not None:
        _check_branch(birth_hour_branch, "birth_hour_branch")
    if current_year_stem is not None and (
        not isinstance(current_year_stem, int)
        or isinstance(current_year_stem, bool)
        or current_year_stem not in range(10)
    ):
        raise ValueError("current_year_stem must be an integer stem index in 0..9")
    if (birth_lunar_month is None) != (birth_hour_branch is None):
        raise ValueError("birth_lunar_month and birth_hour_branch must be supplied together")

    # Annual Tai Sui and its four associated stars.
    tai_sui = current_year_branch
    sangmen = (tai_sui + 2) % 12
    diaoke = (tai_sui - 2) % 12
    baihu = (sangmen + 6) % 12
    guanfu = (diaoke + 6) % 12

    # From the source's annual placement verse:
    # Tian De: Rooster at Rat year, then forward with the annual branch.
    # Yue De: Rat at Rat year, then forward with the annual branch.
    # Jie Shen: Dog at Rat year, then backward to the natal birth-year branch.
    tian_de = (9 + current_year_branch) % 12
    yue_de = current_year_branch
    jie_shen = (10 - birth_year_branch) % 12

    flying_three_killers = FLYING_THREE_KILLERS_BY_YEAR_GROUP[current_year_branch]

    if current_year_stem is None:
        liu_lu = liu_yang = liu_tuo = None
    else:
        liu_lu = LU_CUN_BRANCH_BY_STEM[current_year_stem]
        liu_yang = (liu_lu + 1) % 12
        liu_tuo = (liu_lu - 1) % 12

    # Dou Jun: start at annual Tai Sui for the first lunar month, count
    # backward to the natal lunar month, then count forward from Zi hour
    # to the natal hour branch.
    if birth_lunar_month is None:
        dou_jun = None
    else:
        month_position = (tai_sui - (birth_lunar_month - 1)) % 12
        dou_jun = (month_position + birth_hour_branch) % 12

    return AnnualStarBranches(
        tai_sui=tai_sui,
        sangmen=sangmen,
        diaoke=diaoke,
        baihu=baihu,
        guanfu=guanfu,
        tian_de=tian_de,
        yue_de=yue_de,
        jie_shen=jie_shen,
        flying_three_killers=tuple(flying_three_killers),
        dou_jun=dou_jun,
        liu_lu=liu_lu,
        liu_yang=liu_yang,
        liu_tuo=liu_tuo,
    )


def branch_positions_to_palaces(
    annual_stars: AnnualStarBranches,
    natal_palace_branches: tuple[int, ...],
) -> dict[str, int | tuple[int, int, int] | None]:
    """Map annual star branches to their natal palace indexes.

    Palace indexes follow Life, Siblings, Spouse, Children, Wealth, Health,
    Travel, Servants, Career, Property, Fortune, Parents. Branches are
    distinct chart positions and must be supplied as a full permutation.
    """
    if (
        len(natal_palace_branches) != 12
        or any(
            not isinstance(branch, int) or isinstance(branch, bool) or branch not in range(12)
            for branch in natal_palace_branches
        )
        or set(natal_palace_branches) != set(range(12))
    ):
        raise ValueError("natal_palace_branches must be a permutation of integer indexes 0..11")
    branch_to_palace = {
        branch: palace_index
        for palace_index, branch in enumerate(natal_palace_branches)
    }
    result: dict[str, int | tuple[int, int, int] | None] = {}
    for name in (
        "tai_sui", "sangmen", "diaoke", "baihu", "guanfu",
        "tian_de", "yue_de", "jie_shen",
    ):
        result[name] = branch_to_palace[getattr(annual_stars, name)]
    for name in ("liu_lu", "liu_yang", "liu_tuo"):
        branch = getattr(annual_stars, name)
        result[name] = None if branch is None else branch_to_palace[branch]
    result["flying_three_killers"] = tuple(
        branch_to_palace[branch]
        for branch in annual_stars.flying_three_killers
    )
    result["dou_jun"] = (
        None if annual_stars.dou_jun is None
        else branch_to_palace[annual_stars.dou_jun]
    )
    return result

[executed on device: joel-HP-ProBook-430-G5 (cf376439-4f04-4ddd-aeab-1a1c826fe34c)]