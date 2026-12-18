"""Compare two source-attributed Dou Jun daily cursors on regular lunar months.

Wang Q21 is recovered from two modern transcriptions attributed to the 1935
work; the original printed page is not inspected. No leap/calendar or outcome
policy is inferred, and the input annual Dou Jun is supplied, not calculated.
"""
from __future__ import annotations

WANG_WITNESSES = (
    "https://qqqtseng.pixnet.net/blog/posts/9436885099",
    "https://abcetgtv.pixnet.net/blog/posts/6001099278",
)
JIELAN_WITNESS = "https://shixingji.club/public/ziweidoushujielan#zwjl-6-55"


def compare_regular_month_day_cursors(
    dou_jun_branch: int, *, completed_month_lengths: tuple[int, ...],
    current_month_length: int, lunar_day: int,
) -> dict:
    """Explicit no-leap, 12-regular-month arithmetic; 0=Zi, ..., 11=Hai.

    Wang counts continuously from first lunar day, through each real month
    length. The Jielan/iztro reset arm advances the month anchor one branch
    and counts days from that anchor. Require actual supplied month lengths;
    neither candidate fixes an intercalary-month policy.
    """
    if type(dou_jun_branch) is not int or not 0 <= dou_jun_branch < 12:
        raise ValueError("annual Dou Jun branch must be 0..11")
    if not isinstance(completed_month_lengths, tuple) or len(completed_month_lengths) > 11:
        raise ValueError("supply a tuple of 0..11 completed regular lunar months")
    if any(type(length) is not int or length not in (29, 30)
           for length in (*completed_month_lengths, current_month_length)):
        raise ValueError("lunar month lengths must be 29 or 30")
    if type(lunar_day) is not int or not 1 <= lunar_day <= current_month_length:
        raise ValueError("lunar day must lie within the supplied current month")
    completed_days = sum(completed_month_lengths)
    ordinal_month = len(completed_month_lengths) + 1
    continuous = (dou_jun_branch + completed_days + lunar_day - 1) % 12
    reset_month = (dou_jun_branch + ordinal_month - 1) % 12
    reset = (reset_month + lunar_day - 1) % 12
    return {
        "input_scope": "regular non-intercalary lunar months only",
        "annual_dou_jun_branch": dou_jun_branch,
        "ordinal_month": ordinal_month,
        "completed_lunar_days": completed_days,
        "lunar_day": lunar_day,
        "wang_continuous_day_branch": continuous,
        "jielan_reset_month_branch": reset_month,
        "jielan_reset_day_branch": reset,
        "agreement": continuous == reset,
        "wang_month_life_branch": None,
        "wang_hour_branch": None,
        "wang_source_status": "1935 attribution, Q21 modern transcriptions; original page unverified",
        "wang_witnesses": WANG_WITNESSES,
        "jielan_witness": JIELAN_WITNESS,
        "calendar_or_leap_policy": None,
        "selected_method": None,
        "event_outcome": None,
        "score": None,
    }
