"""Generic, outcome-blind period exposure and common-shift diagnostics.

No chart inputs or person-level data are embedded. All time intervals are
half-open and expressed in days on one fixed observation axis. A score
measures matching-clause exposure, not a probability of a human event.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import product
from typing import Iterable, Mapping
import numpy as np

from bphs_kalachakra_source import CH64_AMSA_TABLE_ROWS, ROWS, SIGN_LORDS

FAMILIES = {
    "chapter64": "chapter64_outcome_clauses",
    "goud65": "chapter65_rasi_dasha_in_amsa_outcomes",
    "vedicpupil65": "chapter65_vedicpupil_outcomes",
}


def union_intervals(intervals: Iterable[tuple[float, float]], lo: float, hi: float):
    """Clip then merge overlaps/touching intervals without double counting."""
    if not np.isfinite([lo, hi]).all() or not lo < hi:
        raise ValueError("invalid observation bounds")
    out = []
    cleaned = []
    for a, b in intervals:
        if not np.isfinite([a, b]).all() or b < a:
            raise ValueError("invalid half-open interval")
        a, b = max(a, lo), min(b, hi)
        if b > a:
            cleaned.append((a, b))
    for a, b in sorted(cleaned):
        if out and a <= out[-1][1] + 1e-9:
            out[-1] = (out[-1][0], max(b, out[-1][1]))
        else:
            out.append((a, b))
    return tuple(out)


def daily_exposure(intervals, n_days: int):
    """Exact fractional-day union exposure; an exact-day event is still a day."""
    if type(n_days) is not int or n_days < 1:
        raise ValueError("invalid day count")
    values = np.zeros(n_days, dtype=float)
    for a, b in union_intervals(intervals, 0.0, float(n_days)):
        left, right = int(np.floor(a)), int(np.ceil(b))
        days = np.arange(left, right)
        values[left:right] += np.minimum(b, days + 1) - np.maximum(a, days)
    return np.clip(values, 0.0, 1.0)


def shifted_event_scores(event_intervals, windows, n_days: int):
    """All circular offsets, applied jointly; offset zero is observed.

    Each event has its own active intervals (its own frozen domain or clause
    IDs). Equal event weighting, not equal duration weighting. Constant scores
    return no standardized rank. The fractions are diagnostic, not p-values.
    """
    if len(event_intervals) != len(windows) or not windows:
        raise ValueError("one interval set per event is required")
    shifts = np.arange(n_days, dtype=int)
    rows = []
    for intervals, (start, length) in zip(event_intervals, windows):
        if start < 0 or length < 1 or start + length > n_days:
            raise ValueError("event window outside observation horizon")
        a = daily_exposure(intervals, n_days)
        prefix = np.concatenate(([0.0], np.cumsum(np.tile(a, 2), dtype=float)))
        s = (shifts + start) % n_days
        rows.append((prefix[s + length] - prefix[s]) / length)
    by_event = np.asarray(rows)
    scores = by_event.mean(axis=0)
    mean, sd = float(scores.mean()), float(scores.std())
    z = None if sd < 1e-12 else (scores - mean) / sd
    return {
        "observed": float(scores[0]),
        "mean_exposure": mean,
        "excess": float(scores[0] - mean),
        "per_event": by_event[:, 0].tolist(),
        "shift_exceedance_fraction": None if z is None else float(np.mean(scores >= scores[0] - 1e-10)),
        "z": None if z is None else float(z[0]),
        "z_by_shift": z,
    }


def quiet_burden(intervals, quiet_windows, n_days):
    """Exposure and episodes clipped separately to confirmed quiet windows.

    Caller validates evidence and disjointness of quiet/event windows. Counts
    are conditional on these recalled windows, not lifetime false positives.
    """
    merged = union_intervals(intervals, 0.0, float(n_days))
    days = sum(b-a for a,b in quiet_windows)
    if not days:
        return None
    exposure = episodes = 0
    for a,b in quiet_windows:
        clipped = union_intervals(merged, a, b)
        exposure += sum(y-x for x,y in clipped)
        episodes += len(clipped)
    return {"quiet_days": days, "active_days": exposure,
            "active_fraction": exposure/days, "episodes": episodes,
            "episodes_per_quiet_year": episodes/(days/365.25)}


def outcome_variants():
    """All retained lexical/Amsa alternatives and Saturn assignment readings.

    The union policy keeps both possible Saturn occurrences for each clause.
    The four assignments are sensitivity arms, not claims of resolved intent.
    """
    for sun, mercury25, mercury38, saturn in product(
        ("carry_taurus", "gemini_translation"), ("literal", "mercury"),
        ("literal", "mercury"), ("both_possible", "Cp_Cp", "Cp_Aq", "Aq_Cp", "Aq_Aq"),
    ):
        yield (sun, mercury25, mercury38, saturn)


def _bare_row(row):
    return row.removeprefix("R2000/")


def amsa_for_occurrence(row_id, natal_row, natal_amsa, label_policy):
    """Return an Amsa label only on the verified row template.

    For the Rao continuous-row comparator, crossing to another row is an
    explicitly experimental adapter, not a BPHS/Rao joint source rule.
    Where two printed Amsa labels share a template, lower/upper label policies
    preserve both. This adapter currently supports Savya only.
    """
    row, natal = _bare_row(row_id), _bare_row(natal_row)
    if not row.startswith("S"):
        raise ValueError("Apsavya outcome binding is not admitted by this pilot")
    if label_policy not in ("lower", "upper"):
        raise ValueError("unknown label policy")
    if row == natal:
        if CH64_AMSA_TABLE_ROWS.get(natal_amsa) != row:
            raise ValueError("natal Amsa/template mismatch")
        return natal_amsa
    possible = [a for a, template in CH64_AMSA_TABLE_ROWS.items() if template == row]
    if not possible:
        raise ValueError("unmapped row")
    return possible[0] if label_policy == "lower" else possible[-1]


def bind_outcomes(registry: Mapping, periods, family: str, natal_row: str,
                  natal_amsa: str, label_policy="lower", variant=None):
    """Bind outcomes to exact row positions, not merely a repeated sign.

    Period dictionaries contain row_id, position (zero-based), sign, start,
    end. The supplied period level must match the selected family. Unknown
    clauses are omitted as no asserted match, not a claim of nonoccurrence.
    """
    if family not in FAMILIES:
        raise ValueError("unknown outcome family")
    records = registry[FAMILIES[family]]
    lookup = defaultdict(list)
    if family == "chapter64":
        if variant is None or variant not in tuple(outcome_variants()):
            raise ValueError("explicit registered Chapter 64 variant required")
        sun,m25,m38,sat = variant
        for c in records:
            ident = c["clause_id"]
            amsa = c["source_amsa"]
            occ = c["candidate_antardasha_occurrences_primary"]
            if ident == "64.6a" and sun == "gemini_translation":
                amsa = c["source_amsa_alternative"]
                occ = c["candidate_antardasha_occurrences_alternative"]
            if (ident == "64.25a" and m25 == "mercury") or (ident == "64.38a" and m38 == "mercury"):
                occ = c["candidate_antardasha_occurrences_alternative"]
            if ident in ("64.41a", "64.44a") and sat != "both_possible":
                chosen = sat.split("_")[0 if ident == "64.41a" else 1]
                occ = [o for o in occ if o["sign"] == chosen]
            for o in occ:
                lookup[(amsa, o["position"]-1, o["sign"])].append(c)
    else:
        for c in records:
            lookup[(c["source_amsa"],c["position_in_nine_sign_sequence"]-1,c["rasi"])].append(c)
    bound = []
    for p in periods:
        row = _bare_row(p["row_id"])
        pos = p["position"]
        if ROWS[row][pos] != p["sign"]:
            raise ValueError("period occurrence does not match source row")
        amsa = amsa_for_occurrence(row,natal_row,natal_amsa,label_policy)
        entries = lookup[(amsa,pos,p["sign"])]
        bound.append((p["start"], p["end"], tuple(entries)))
    return bound


def matching_intervals(bound, domain_tags=(), clause_ids=()):
    """Either broad domain OR strict clause-ID matching, never both."""
    tags, ids = set(domain_tags), set(clause_ids)
    if tags and ids:
        raise ValueError("broad and strict endpoints must remain separate")
    return tuple((a,b) for a,b,records in bound if any(
        bool(tags.intersection(c["event_domains"])) or
        c.get("clause_id",c.get("outcome_id")) in ids
        for c in records
    ))
