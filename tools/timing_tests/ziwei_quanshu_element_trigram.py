"""Source-level comparison of the Quanshu element/trigram palace verse.

Separate the literal five-element/trigram tokens, a modern branch mapping,
potential derivations of the natal element, and the distinct Vol II
Chang Sheng sequence. None is an event-prediction rule or a selected default.
"""
from __future__ import annotations

from ziwei_natal_core import element_bureau, palace_stem, validate_ganzhi, index
from ziwei_quanshu_birth_branch_taboos import BRANCHES

WITNESSES = {
    "wikisource_vol3": {
        "url": "https://zh.wikisource.org/zh-hant/紫微斗數全書/卷三",
        "locator": "論立命行限宮歌, lines 311–316",
        "element_clause_status": "EXPLICIT_FIVE_ELEMENTS",
    },
    "shidian_vol5": {
        "url": "https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm",
        "locator": "論立命行限宮歌, lines 104–108",
        "element_clause_status": "ELEMENT_CLAUSES_NOT_DISPLAYED",
    },
    "nanyang_vol5": {
        "url": "https://www.chenshupaipan.com/books/1/3287.html",
        "locator": "Vol. V 論（五）, section 52, end of original-text line 6",
        "element_clause_status": "ELEMENT_CLAUSES_NOT_DISPLAYED",
    },
}
# Independent recensions are not established by the digital witnesses.
ELEMENT_TARGETS = {
    "金": ("坎",),
    "木": ("離",),
    "水": ("艮",),
    "火": ("兌",),
    "土": ("震", "巽"),
}
TRIGRAMS = tuple("乾兌離震巽坎艮坤")
BUREAU_ELEMENTS = {2:"水", 3:"木", 4:"金", 5:"土", 6:"火"}

MODERN_BRANCH_MAPPING_URL = "https://ziwei.ist/ja/learn/classics/lun-liming-xingxian-ge"
# Explicit mapping stated at line 15, not an inferred full eight-trigram chart.
MODERN_BRANCH_TRIGRAMS = {
    0:"坎", 1:"艮", 2:"艮", 3:"震", 4:"巽", 5:"巽", 6:"離", 9:"兌",
}
STAGE_URL = "https://zh.wikisource.org/zh-hant/紫微斗數全書/卷二"
STAGE_NAMES = ("長生","沐浴","冠帶","臨官","帝旺","衰","病","死","墓","絕","胎","養")
STAGE_ANCHORS = {"火":2,"木":11,"水":8,"金":5,"土":8}
MODERN_PROPOSED_STAGE_SET = frozenset(("死","衰","病"))


def candidate_natal_elements(*, year_stem: int, year_branch: int, life_branch: int) -> dict:
    """Expose alternative element origins without selecting the verse referent.

    The Vol II Life-palace stem + Na Yin construction is source-supported
    separately. Birth-year Na Yin is an alternate candidate, not a sentence
    of the verse. The arithmetic reuses the project natal helper.
    """
    validate_ganzhi(year_stem,year_branch)
    index(life_branch,12,"life branch")
    p_stem = palace_stem(year_stem,life_branch)
    return {
        "birth_year_nayin_candidate": BUREAU_ELEMENTS[element_bureau(year_stem,year_branch)],
        "life_palace_bureau_candidate": BUREAU_ELEMENTS[element_bureau(p_stem,life_branch)],
        "life_palace_stem":p_stem,
        "source_url":STAGE_URL,
        "source_locator":"Vol. II lines 137–155: Life-palace calculation and Na Yin mnemonic",
        "selected_verse_element":None,
        "verse_element_binding":"UNRESOLVED; modern commentary proposes Life-palace bureau",
    }


def _validate_element(element: str) -> None:
    if not isinstance(element,str) or element not in ELEMENT_TARGETS:
        raise ValueError("element must be literal 金木水火土")


def compare_element_trigram(*, element: str, witness: str,
                            element_basis: str, trigram: str | None = None,
                            branch: int | None = None,
                            branch_mapping: str | None = None) -> dict:
    """Literal element + trigram matches, or explicit partial modern bridge.

    The element basis is named even when supplied directly; no automatic
    conversion from a birth year or chart. No unspecified branch mapping.
    """
    _validate_element(element)
    if not isinstance(witness,str) or witness not in WITNESSES:
        raise ValueError("explicit recognized witness required")
    if element_basis not in ("literal_supplied","birth_year_nayin_candidate","life_palace_bureau_candidate"):
        raise ValueError("explicit element basis required")
    if trigram is not None and (not isinstance(trigram,str) or trigram not in TRIGRAMS):
        raise ValueError("trigram must be one of eight named Chinese trigrams")
    if branch is not None:
        index(branch,12,"branch")
        if trigram is not None or branch_mapping != "modern_ziwei_ist_partial":
            raise ValueError("branch comparison requires explicit modern mapping and no supplied trigram")
        observed=MODERN_BRANCH_TRIGRAMS.get(branch)
    else:
        if branch_mapping is not None:
            raise ValueError("branch mapping requires a branch")
        observed=trigram
    record=WITNESSES[witness]
    clauses=ELEMENT_TARGETS[element] if witness == "wikisource_vol3" else ()
    return {
        "element":element,"element_basis":element_basis,"witness":witness,
        "source":dict(record),"supplied_branch":None if branch is None else BRANCHES[branch],
        "observed_trigram":observed,"branch_mapping":branch_mapping,
        "branch_mapping_source":MODERN_BRANCH_MAPPING_URL if branch is not None else None,
        "comparisons":[{"target_trigram":target,"match":None if observed is None else observed==target}
                       for target in clauses],
        "generic_final_warning_present":True,
        "earth_compound_condition":"東南/震巽 relationship unresolved" if element=="土" and clauses else None,
        "period_layer":None,"source_admitted_element_basis":None,
        "event_outcome":None,"score":None,
    }


def chang_sheng_stage(*, element: str, branch: int, direction: str) -> dict:
    """Vol II stage placement for supplied element, branch, and direction.

    Vol II says male forward and female reverse; no sex/yang default or age
    assumption is chosen. Used here only to compare the modern explanation
    of the separate Vol III verse with actual source geometry.
    """
    _validate_element(element)
    index(branch,12,"branch")
    if direction not in ("forward","reverse"):
        raise ValueError("explicit forward/reverse direction required")
    seed=STAGE_ANCHORS[element]
    count=(branch-seed)%12 if direction=="forward" else (seed-branch)%12
    stage=STAGE_NAMES[count]
    return {
        "element":element,"branch":BRANCHES[branch],"direction":direction,
        "anchor":BRANCHES[seed],"stage":stage,"ordinal":count,
        "source_url":STAGE_URL,"source_locator":"Vol. II lines 252–254",
        "modern_proposed_stage_set_match":stage in MODERN_PROPOSED_STAGE_SET,
        "verse_stage_binding":None,"event_outcome":None,"score":None,
    }


def verse_stage_comparisons() -> list[dict]:
    """All eight explicitly mapped branch atoms under both stage directions."""
    reports=[]
    for elem,targets in ELEMENT_TARGETS.items():
        for branch,trigram in MODERN_BRANCH_TRIGRAMS.items():
            if trigram in targets:
                for direction in ("forward","reverse"):
                    reports.append({**chang_sheng_stage(element=elem,branch=branch,direction=direction),
                                    "trigram":trigram,"modern_branch_mapping":MODERN_BRANCH_MAPPING_URL})
    return reports
