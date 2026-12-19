"""Bounded annual Tai Sui household and official-conflict candidates.

The source's explicit outcome domains are separate; source silence is not
an absence of an outcome. These historical claims are not forecasts.
"""

from ziwei_quanshu_annual_financial_candidate import (
    WITNESS, CONTACT_HYPOTHESIS, evaluate_annual_financial_candidate,
    evaluate_partition as encounter_partition, evaluate_window as encounter_window,
)

# Clause heading-specific domain inventory, Wikisource Vol III. Each
# mapping names only the group that actually states the endpoint.
DOMAINS = {
    "marriage_related_celebration": ("favorable", frozenset((3, 4, 6, 7))),
    "household_addition": ("favorable", frozenset((4,))),
    "childbirth_related_celebration": ("favorable", frozenset((7,))),
    "official_conflict": ("adverse", frozenset(range(1, 11))),
}


def _domains(row):
    branch = row["annual_branch"]
    arms = row["arms"]
    if branch is not None and len(arms) != 2:
        raise ValueError("two encounter groups required")
    result = {}
    for domain, (role, branches) in DOMAINS.items():
        g = arms[0 if role == "favorable" else 1] if arms else None
        admitted = branch in branches
        # Ignore financial-domain classification: only the literal
        # encounter atoms, already checked for the named source, transfer.
        if branch is None:
            state, status = None, "UNKNOWN_ANNUAL_BRANCH"
        elif not admitted:
            state, status = None, "SOURCE_SILENT_ON_ENDPOINT"
        elif g["encountered_source_tokens"]:
            state, status = True, "BOUNDED_CANDIDATE_EXPOSED"
        elif g["missing_placement_tokens"]:
            state, status = None, "UNKNOWN_PRINCIPAL_STAR_PLACEMENT"
        else:
            state, status = False, "NO_BOUNDED_ENCOUNTER"
        result[domain] = {
            "source_group_id": g["source_group_id"] if admitted else None,
            "source_explicit": admitted,
            "condition": state, "status": status,
            "encountered_source_tokens": g["encountered_source_tokens"] if admitted else (),
            "missing_placement_tokens": g["missing_placement_tokens"] if admitted else (),
            "excluded_source_tokens": g["excluded_source_tokens"] if admitted else (),
        }
    return dict(witness=row["witness"], contact_hypothesis=row["contact_hypothesis"],
                source_scope=row["source_scope"], annual_branch=branch,
                source_locator=row["source_locator"], source_url=row["source_url"],
                witness_variants=row["witness_variants"], domains=result,
                event_outcome=None, score=None)


def evaluate_annual_candidate(*, witness, contact_hypothesis, annual_branch, natal_star_branches):
    return _domains(evaluate_annual_financial_candidate(
        witness=witness, contact_hypothesis=contact_hypothesis,
        annual_branch=annual_branch, natal_star_branches=natal_star_branches))


def _partition(checked):
    # The established encounter adapter has validated the full contiguous
    # calendar partition and supplies the same bounded principal-star atoms.
    segments = []
    duration = {d: {s: 0.0 for s in (
        "BOUNDED_CANDIDATE_EXPOSED", "NO_BOUNDED_ENCOUNTER",
        "UNKNOWN_PRINCIPAL_STAR_PLACEMENT", "SOURCE_SILENT_ON_ENDPOINT",
        "UNKNOWN_ANNUAL_BRANCH")} for d in DOMAINS}
    for seg in checked["segments"]:
        row = _domains(seg["result"])
        seconds = (seg["end_utc"] - seg["start_utc"]).total_seconds()
        for domain, v in row["domains"].items():
            duration[domain][v["status"]] += seconds
        segments.append(dict(seg, result=row))
    return dict(start_utc=checked["start_utc"], end_utc=checked["end_utc"],
                calendar_arm=checked["calendar_arm"], segments=tuple(segments),
                endpoint_duration_seconds=duration,
                event_outcome=None, score=None)


def evaluate_partition(start, end, natal, segments, *, witness, contact_hypothesis):
    return _partition(encounter_partition(start, end, natal, segments,
        witness=witness, contact_hypothesis=contact_hypothesis))


def evaluate_window(start, end, natal, *, witness, contact_hypothesis, **axes):
    return _partition(encounter_window(start, end, natal,
        witness=witness, contact_hypothesis=contact_hypothesis, **axes))


def score_endpoint_exposure(evaluated, *, endpoint, event_windows, quiet_windows):
    """One frozen endpoint, one calendar arm, explicit quiet denominator.

    Windows use offsets from the exact UTC partition start. Source-silent
    intervals and unresolved contacts contribute to bounds, not zero exposure.
    The shared-shift comparison conditions on complete event-window support;
    it remains descriptive, never a calibrated p-value.
    """
    from math import isfinite
    from kalachakra_event_scoring import quiet_burden
    from ziwei_quanshu_financial_exposure import _direction_events

    if endpoint not in DOMAINS:
        raise ValueError("explicit source-bound endpoint required")
    start, end = evaluated["start_utc"], evaluated["end_utc"]
    span = (end - start).total_seconds()
    if span <= 0 or span % 86400:
        raise ValueError("whole positive UTC day horizon required")
    days = int(span // 86400)
    active, silence, unknown = [], [], []
    cursor = start
    for segment in evaluated["segments"]:
        left, right, row = segment["start_utc"], segment["end_utc"], segment["result"]
        if left != cursor or right <= left or right > end:
            raise ValueError("invalid exact partition")
        if (row["witness"] != WITNESS or row["contact_hypothesis"] != CONTACT_HYPOTHESIS
                or row["source_scope"] != "annual_tai_sui_branch_only"):
            raise ValueError("different source arm")
        condition = row["domains"][endpoint]
        interval = ((left-start).total_seconds()/86400, (right-start).total_seconds()/86400)
        state = condition["condition"]
        status = condition["status"]
        if state is True and status == "BOUNDED_CANDIDATE_EXPOSED":
            active.append(interval)
        elif state is None and status == "SOURCE_SILENT_ON_ENDPOINT":
            silence.append(interval)
        elif state is None and status in ("UNKNOWN_PRINCIPAL_STAR_PLACEMENT","UNKNOWN_ANNUAL_BRANCH"):
            unknown.append(interval)
        elif not (state is False and status == "NO_BOUNDED_ENCOUNTER"):
            raise ValueError("inconsistent endpoint condition")
        cursor = right
    if cursor != end:
        raise ValueError("incomplete horizon")
    events = tuple(event_windows)
    quiet = tuple(quiet_windows)
    for a, n in events:
        if type(a) is not int or type(n) is not int or a < 0 or n < 1 or a+n > days:
            raise ValueError("invalid event window")
    previous = 0
    for a, b in quiet:
        if not isfinite(a) or not isfinite(b) or not 0 <= a < b <= days or a < previous:
            raise ValueError("invalid confirmed quiet window")
        if any(a < e+n and b > e for e,n in events):
            raise ValueError("same-endpoint event and quiet windows overlap")
        previous = b
    missing = silence + unknown
    scored = _direction_events(active, missing, events, days)
    # Only duration is bounded: merging unknown intervals can decrease
    # episode count, so a union episode count is not an upper bound.
    def quiet_duration(intervals):
        b = quiet_burden(intervals, quiet, days)
        return None if b is None else {k:b[k] for k in ("quiet_days","active_days","active_fraction")}
    lower = quiet_duration(active)
    upper = quiet_duration(active + missing)
    return dict(endpoint=endpoint, status="DESCRIPTIVE_ENDPOINT_DIAGNOSTIC",
                event_diagnostic=scored,
                horizon_source_silent_fraction=sum(b-a for a,b in silence)/days,
                horizon_unknown_contact_fraction=sum(b-a for a,b in unknown)/days,
                quiet_lower=lower, quiet_upper=upper,
                quiet_source_silent=quiet_duration(silence),
                quiet_unknown_contact=quiet_duration(unknown),
                calibrated_inference=False)
