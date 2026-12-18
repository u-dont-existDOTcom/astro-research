"""Source-local North/South Dipper classifications and ordinal timing.

A Dipper association is not a prediction or a claim that a dual-labelled star
belongs to both time halves. These comparisons require supplied period phase.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Literal

Family = Literal["north", "south", "joint", "central"]
Classification = Literal["wikisource_vol1_numbered", "wikisource_vol1_explicit",
                         "wikisource_vol2_summary", "wikisource_vol2_individual",
                         "shidian_vol3_summary", "nanyang_vol3_summary"]
# The source's seven and six numbered stars, not the modern 14-star set.
NORTH_NUMBERED = ("Tan Lang", "Ju Men", "Lu Cun", "Wen Qu", "Lian Zhen", "Wu Qu", "Po Jun")
SOUTH_NUMBERED = ("Tian Fu", "Tian Liang", "Tian Ji", "Tian Tong", "Tian Xiang", "Qi Sha")
NORTH_AUX = ("Qing Yang", "Tuo Luo")
SOUTH_AUX = ("Huo Xing", "Ling Xing")
JOINT_CORE = ("Zi Wei", "Tai Yang", "Tai Yin", "Wen Chang")
ASSISTANTS = ("Zuo Fu", "You Bi")
SOURCE_LOCATORS = {
    "wikisource_vol1_numbered": ("https://zh.wikisource.org/zh-hant/紫微斗數全書/卷一", "星曜問答, lines 408–560"),
    "wikisource_vol1_explicit": ("https://zh.wikisource.org/zh-hant/紫微斗數全書/卷一", "星曜問答, lines 392–645"),
    "wikisource_vol2_summary": ("https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二", "論諸星分屬南北斗, lines 345–371"),
    "wikisource_vol2_individual": ("https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二", "individual star introductions, lines 680–1158"),
    "shidian_vol3_summary": ("https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzooy7dkbhh", "lines 192–238"),
    "nanyang_vol3_summary": ("https://www.chenshupaipan.com/books/1/3238.html", "section 23, original line 8"),
}
TIMING_LOCATORS = {
    "wikisource_vol3": ("https://zh.wikisource.org/zh-hant/紫微斗數全書/卷三", "論行限分南北斗, lines 269–273"),
    "shidian_vol5": ("https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm", "lines 60–62"),
    "nanyang_vol5": ("https://www.chenshupaipan.com/books/1/3282.html", "section 51, original line 9"),
}

def _families(north, south, joint=(), central=()) -> dict[str, Family]:
    return {star: family for family, group in (("north", north), ("south", south),
            ("joint", joint), ("central", central)) for star in group}

CLASSIFICATIONS = {
    "wikisource_vol1_numbered": _families(NORTH_NUMBERED, SOUTH_NUMBERED),
    "wikisource_vol1_explicit": _families(NORTH_NUMBERED+NORTH_AUX, SOUTH_NUMBERED+SOUTH_AUX,
                                          central=("Zi Wei",)),
    "wikisource_vol2_summary": _families(NORTH_NUMBERED+NORTH_AUX+ASSISTANTS, SOUTH_NUMBERED+SOUTH_AUX,
                                         JOINT_CORE),
    # Individual Tan Lang opening does not supply a Dipper token, despite Vol I and summary.
    "wikisource_vol2_individual": _families(tuple(s for s in NORTH_NUMBERED if s!="Tan Lang")+NORTH_AUX,
                                            SOUTH_NUMBERED+SOUTH_AUX, JOINT_CORE+ASSISTANTS),
    "shidian_vol3_summary": _families(NORTH_NUMBERED+NORTH_AUX, SOUTH_NUMBERED+SOUTH_AUX,
                                       JOINT_CORE+ASSISTANTS),
    "nanyang_vol3_summary": _families(NORTH_NUMBERED+NORTH_AUX, SOUTH_NUMBERED+SOUTH_AUX,
                                       JOINT_CORE+ASSISTANTS),
}

@dataclass(frozen=True)
class DipperComparison:
    star: str
    classification: str
    timing_witness: str
    family: Family | None
    central_role_explicit: bool
    favorable_family: Literal["north", "south"]
    major_half_family: Literal["north", "south"] | None
    minor_half_family: Literal["north", "south"] | None
    major_family_match: bool | None
    minor_family_match: bool | None
    favorable_family_match: bool | None
    event_outcome: None = None
    score: None = None


def compare_dipper_periods(*, star: str, classification: Classification,
                           timing_witness: str, gender: Literal["male", "female"],
                           year_polarity: Literal["yin", "yang"],
                           major_year_ordinal: int | None = None,
                           minor_half: Literal["first", "second"] | None = None) -> DipperComparison:
    """Compare supplied ordinal coordinates only; no clock or month conversion.

    Major ordinal is 1..10, not absolute age or year label. Minor half is
    explicitly supplied; the text does not settle a leap-month/civil cutoff.
    A joint/central/missing classification never yields a boolean match.
    """
    if classification not in CLASSIFICATIONS or timing_witness not in TIMING_LOCATORS:
        raise ValueError("explicit known classification and timing witnesses required")
    if not isinstance(star,str) or not star.strip():
        raise ValueError("nonempty exact star token required")
    if gender not in ("male","female") or year_polarity not in ("yin","yang"):
        raise ValueError("explicit source gender/polarity required")
    if major_year_ordinal is not None and (type(major_year_ordinal) is not int or
                                           not 1<=major_year_ordinal<=10):
        raise ValueError("major_year_ordinal must be 1..10 or None")
    if minor_half not in (None,"first","second"):
        raise ValueError("minor_half must be first, second or None")
    favor = "south" if (gender,year_polarity) in (("male","yang"),("female","yin")) else "north"
    major = None if major_year_ordinal is None else "north" if major_year_ordinal<=5 else "south"
    minor = None if minor_half is None else "north" if minor_half=="first" else "south"
    family = CLASSIFICATIONS[classification].get(star)
    central = star=="Zi Wei" and classification in ("wikisource_vol1_explicit",
                     "wikisource_vol2_summary","shidian_vol3_summary","nanyang_vol3_summary")
    def match(target):
        return family==target if family in ("north","south") and target is not None else None
    return DipperComparison(star,classification,timing_witness,family,central,favor,major,minor,
                            match(major),match(minor),match(favor))
