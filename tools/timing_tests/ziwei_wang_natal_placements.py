"""Limited Wang Caisan source-specific natal placement witnesses.

The recovered publisher erratum leaf provides only the Shenzichen Fire/Bell
origins, not the other three groups. Q18 is a later transcription, not a scan.
Do not use these auxiliary coordinates as an outcome or clock-policy default.
"""
from __future__ import annotations

ERRATUM_PAGE = "https://www.xinyi.hk/article-167.html"
ERRATUM_IMAGE = "https://www.xinyi.hk/images/upload/Image/doushuxuanwei10.png"
Q_AND_A = "https://qqqtseng.pixnet.net/blog/posts/9436885099"


def _idx(value: int, n: int) -> int:
    if type(value) is not int or not 0 <= value < n:
        raise ValueError(f"coordinate must be an integer 0..{n-1}")
    return value


def scanned_natal_auxiliary_positions(*, birth_year_branch: int,
                                      effective_natal_month: int,
                                      birth_hour_branch: int) -> dict:
    """Direct page-10 rules; branch order Zi=0, Chou=1, ... Hai=11.

    Month coordinate must already have been established by caller. For Fire/
    Bell only the Shenzichen group origin and forward hour count are visible.
    """
    y=_idx(birth_year_branch,12)
    h=_idx(birth_hour_branch,12)
    if type(effective_natal_month) is not int or not 1<=effective_natal_month<=12:
        raise ValueError("supply effective natal lunar month 1..12")
    m=effective_natal_month-1
    horse=(2,11,8,5)[y%4]
    luan=(3-y)%12
    fire=(2+h)%12 if y%4==0 else None
    bell=(10+h)%12 if y%4==0 else None
    return {
        "placements":{"Tian Ma":horse,"Hong Luan":luan,"Tian Xi":(luan+6)%12,
                      "Tian Yao":(1+m)%12,"Tian Xing":(9+m)%12,
                      "Huo Xing":fire,"Ling Xing":bell},
        "scope":"natal only; Fire/Bell partial year group",
        "source_page":ERRATUM_PAGE,"source_image":ERRATUM_IMAGE,
        "calendar_or_leap_policy":None,"event_outcome":None,"score":None,
    }


def tian_shang_shi_direction_hypotheses(*, life_branch: int,
                                       major_limit_forward: bool) -> dict:
    """Q18 direction follows major-limit direction; count convention unresolved.

    Counting Life as the first of six gives five moves. Six moves in both
    directions coincide opposite Life and thus cannot distinguish the pair.
    Both candidate counts are retained as a diagnostic, not a source choice.
    """
    life=_idx(life_branch,12)
    if type(major_limit_forward) is not bool:
        raise ValueError("explicit major-limit direction required")
    d=1 if major_limit_forward else -1
    arms={name:{"Tian Shang":(life+d*n)%12,"Tian Shi":(life-d*n)%12}
          for name,n in (("inclusive_six_positions",5),("exclusive_six_moves",6))}
    return {"candidates":arms,"source":Q_AND_A,"source_question":18,
            "source_status":"attributed modern transcription; original page uninspected",
            "selected_arm":None,"event_outcome":None,"score":None}


NATAL_LEAP_SCAN = "https://www.xinyi.hk/images/202106/goods_img/8799_P_1624588992740.jpg"


def scanned_life_body_leap_candidates(*, signed_natal_month: int, lunar_day: int,
                                      birth_hour_branch: int) -> dict:
    """安身命例: two natal leap treatments, with explicit day-15 sensitivity.

    Negative month denotes an intercalary month. The scan permits splitting at
    the fifteenth or treating the whole leap month as the following month.
    Inclusive/exclusive day-15 split boundary is not resolved. The source
    gives no authority to use these rules in the Q21 continuous transit cursor.
    """
    if type(signed_natal_month) is not int or not 1<=abs(signed_natal_month)<=12:
        raise ValueError("signed natal lunar month must be +/-1..12")
    if type(lunar_day) is not int or not 1<=lunar_day<=30:
        raise ValueError("lunar day must be 1..30")
    h=_idx(birth_hour_branch,12)
    m=abs(signed_natal_month)
    nxt=m%12+1
    arms={
        "whole_following_month": nxt if signed_natal_month<0 else m,
        "split_day15_in_earlier_month": nxt if signed_natal_month<0 and lunar_day>15 else m,
        "split_day15_in_later_month": nxt if signed_natal_month<0 and lunar_day>=15 else m,
    }
    return {"candidates":{name:{"effective_month":month,
                                "life_branch":(month+1-h)%12,
                                "body_branch":(month+1+h)%12}
                           for name,month in arms.items()},
            "source_image":NATAL_LEAP_SCAN,"scope":"natal Life/Body, not Q21 transient month/day",
            "selected_arm":None,"calendar_meridian":None,"event_outcome":None,"score":None}


# Original printed p5 金四局 table, separate public preview image.
METAL_FOUR_TABLE_IMAGE = "https://www.xinyi.hk/images/202106/goods_img/8799_P_1624588992586.jpg"
METAL_FOUR_ZIWEI = (11,4,1,2,0,5,2,3,1,6,3,4,2,7,4,5,3,8,5,6,4,9,6,7,5,10,7,8,6,11)


Q3_Q4_AND_ANNUAL_HORSE_SCAN = "https://www.xinyi.hk/images/201005/goods_img/3344_P_1275160139952.jpg"


def scanned_annual_horse(*, current_year_branch: int) -> dict:
    """Page 15 expressly uses the moving year branch, not natal year branch."""
    y=_idx(current_year_branch,12)
    return {"annual_tian_ma_branch":(2,11,8,5)[y%4],
            "source_image":Q3_Q4_AND_ANNUAL_HORSE_SCAN,"source_page":15,
            "scope":"annual current-year only","event_outcome":None,"score":None}
