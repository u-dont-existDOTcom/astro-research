"""Lilly 1647 printed-table collation and ordinal-date diagnostics.

Do not repair worn digits, table typos or source arithmetic by interpolation.
Only original public numerical cells and generic coordinate fixtures are used.
"""
from fractions import Fraction

from .lilly_profections import normalized_table_minutes

# Tuple positions are literal p.721 degree/arcminute row numbers.
# Index 0 is an arithmetic identity, not a printed row.
DEGREE_DHM = (
    (0, 0, 0),  # 0
    (12, 4, 12),  # 1
    (24, 8, 23),  # 2
    (36, 12, 35),  # 3
    (48, 16, 46),  # 4
    None,  # 5
    (73, 1, 10),  # 6
    (85, 5, 21),  # 7
    (97, 9, 33),  # 8
    (109, 13, 45),  # 9
    (121, 17, 56),  # 10
    (133, 22, 8),  # 11
    (146, 2, 19),  # 12
    (158, 6, 31),  # 13
    (170, 10, 42),  # 14
    (182, 14, 54),  # 15
    (194, 19, 6),  # 16
    (206, 23, 17),  # 17
    (219, 3, 29),  # 18
    (231, 7, 40),  # 19
    (243, 11, 52),  # 20
    (255, 16, 4),  # 21
    (267, 20, 15),  # 22
    (280, 0, 27),  # 23
    (292, 4, 38),  # 24
    (304, 8, 50),  # 25
    (316, 13, 2),  # 26
    (328, 17, 13),  # 27
    (340, 21, 25),  # 28
    (353, 1, 37),  # 29
    (365, 5, 49),  # 30
)
MINUTE_DHM = (
    (0, 0, 0),  # 0
    (0, 4, 52),  # 1
    (0, 9, 44),  # 2
    (0, 14, 37),  # 3
    (0, 19, 29),  # 4
    (1, 0, 21),  # 5
    (1, 5, 13),  # 6
    (1, 10, 5),  # 7
    (1, 14, 58),  # 8
    (1, 19, 50),  # 9
    (2, 0, 42),  # 10
    (2, 5, 34),  # 11
    (2, 10, 27),  # 12
    (2, 15, 19),  # 13
    (2, 20, 11),  # 14
    (3, 1, 3),  # 15
    (3, 5, 55),  # 16
    (3, 10, 48),  # 17
    (3, 15, 40),  # 18
    (3, 20, 32),  # 19
    (4, 1, 24),  # 20
    (4, 6, 16),  # 21
    (4, 11, 9),  # 22
    (4, 16, 1),  # 23
    (4, 20, 53),  # 24
    (5, 1, 45),  # 25
    (5, 6, 37),  # 26
    (5, 11, 30),  # 27
    (5, 16, 22),  # 28
    (5, 21, 14),  # 29
    (6, 2, 6),  # 30
    (6, 6, 58),  # 31
    (6, 11, 50),  # 32
    (6, 16, 43),  # 33
    (6, 21, 35),  # 34
    (7, 2, 27),  # 35; corroborated by second microfilm copy
    (7, 7, 19),  # 36
    (7, 12, 11),  # 37
    (7, 17, 4),  # 38
    (7, 21, 56),  # 39; corroborated by high-resolution microfilm
    (8, 2, 48),  # 40
    (8, 7, 40),  # 41
    (8, 12, 33),  # 42
    (8, 17, 25),  # 43
    (8, 22, 17),  # 44
    (9, 3, 9),  # 45
    (9, 8, 1),  # 46
    (9, 12, 53),  # 47
    (9, 17, 46),  # 48
    (9, 22, 38),  # 49
    None,  # 50
    (10, 8, 22),  # 51
    (10, 13, 14),  # 52
    (10, 18, 7),  # 53
    (10, 22, 59),  # 54
    (11, 3, 51),  # 55
    (11, 8, 43),  # 56; faint leading 4 corroborated in microfilm
    (11, 13, 35),  # 57
    (11, 18, 28),  # 58; corroborated by second microfilm copy
    (11, 23, 20),  # 59
    (12, 4, 12),  # 60
)
UNCERTAIN_CELLS = {
    ("degree", 5): "60d20h5?m",
    ("minute", 50): "10d3h3 or 30m (incomplete trailing glyph)",
}
# Selected raw p.722 cells, NOT a corrected calendar table.
SEPTEMBER_TABLE_ANCHORS = {
    (9, 19): 1, (10, 6): 18, (10, 17): 29,
    (12, 7): 80, (2, 16): 151, (2, 28): 163, (2, 29): 164,
    (3, 1): 164, (3, 2): 165, (4, 30): 224,
    (5, 19): 243, (5, 20): 444, (5, 21): 245,
    (6, 9): 264, (6, 28): 283, (6, 29): 284,
    (7, 10): 295, (7, 21): 306, (8, 12): 328, (9, 18): 365,
}
# p.723 ten visible contacts, represented only by relative target degrees
# (the next sign begins at 30), target minutes and printed date ordinal.
CONTACT_ROWS = ((8, 5, 18), (9, 2, 29), (13, 0, 80), (20, 0, 151),
                (26, 0, 224), (28, 16, 264), (30, 0, 284), (30, 54, 295),
                (31, 44, 306), (33, 34, 328))


def _integer(x, low, high):
    if type(x) is not int or not low <= x <= high:
        raise ValueError("integer outside source coordinate domain")
    return x


def _dhm_minutes(row):
    if row is None:
        raise ValueError("uncertain printed cell; no automatic repair")
    d, h, m = row
    return d * 1440 + h * 60 + m


def collated_table_minutes(arcminutes):
    """Literal verified rows; refuse every unresolved component."""
    _integer(arcminutes, 0, 1800)
    degrees, minutes = divmod(arcminutes, 60)
    return _dhm_minutes(DEGREE_DHM[degrees]) + _dhm_minutes(MINUTE_DHM[minutes])


def cell_comparison():
    """Finite per-cell comparison to prior endpoint-normalized reconstruction."""
    return tuple((kind, i, None if row is None else _dhm_minutes(row),
                  normalized_table_minutes(i * 60 if kind == "degree" else i))
                 for kind, rows in (("degree", DEGREE_DHM),
                                    ("minute", MINUTE_DHM))
                 for i, row in enumerate(rows) if i)


def calendar_labels(start_month, start_day, *, february_days):
    """Reconstruct p.723 one-based sequence, explicit traversed February length.

    Only cyclic month/day labels; not an implicit Julian/Gregorian date or
    astronomical return instant. Birth-year vs traversed-year ambiguity is
    not resolved by this helper. The chosen February length is mandatory.
    """
    _integer(february_days, 28, 29)
    month_lengths = (31, february_days, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    _integer(start_month, 1, 12)
    _integer(start_day, 1, month_lengths[start_month - 1])
    cycle = tuple((m, d) for m, length in enumerate(month_lengths, 1)
                  for d in range(1, length + 1))
    start = cycle.index((start_month, start_day))
    return cycle[start:] + cycle[:start]


def ordinal_date(ordinal, start_month, start_day, *, february_days):
    labels = calendar_labels(start_month, start_day, february_days=february_days)
    _integer(ordinal, 1, len(labels))
    return labels[ordinal - 1]


def literal_selected_dates(ordinal):
    """Return all matches in the selected raw p.722 anchors, not full table."""
    _integer(ordinal, 1, 444)
    return tuple(date for date, raw in SEPTEMBER_TABLE_ANCHORS.items() if raw == ordinal)


def rounding_candidates(elapsed_minutes):
    """Compare truncation and nearest-day half-up; no historic default."""
    _integer(elapsed_minutes, 0, 366 * 1440)
    whole, rem = divmod(elapsed_minutes, 1440)
    return {"truncate": whole, "nearest_half_up": whole + (rem >= 720),
            "minute_remainder": rem}


def contact_audit():
    """p.723 reported contact dates versus literal arithmetic; no scores."""
    rows = []
    for degrees, arcmin, ordinal in CONTACT_ROWS:
        arc = degrees * 60 + arcmin - (6 * 60 + 37)
        try:
            elapsed_options = (collated_table_minutes(arc),)
            source_cell_uncertain = False
        except ValueError:
            elapsed_options = ()
            source_cell_uncertain = True
        rows.append({"arcminutes": arc, "printed_ordinal": ordinal,
                     "printed_calendar_date": literal_selected_dates(ordinal),
                     "collated_elapsed_minute_candidates": elapsed_options,
                     "source_cell_uncertain": source_cell_uncertain,
                     "rounding_candidates": tuple(rounding_candidates(t)
                                                  for t in elapsed_options)})
    return tuple(rows)


def threshold_intersection():
    """Test a single integer minute remainder cutoff across exact contact rows.

    A threshold T means round up if remainder >= T; include 1440 (always
    truncate) and 0 (always add one). No claims about the author's intent.
    """
    all_rows = contact_audit()
    accepted = tuple(t for t in range(1441) if all(
        any(value // 1440 + (value % 1440 >= t) == row["printed_ordinal"]
            for value in row["collated_elapsed_minute_candidates"])
        for row in all_rows))
    # Even two rows alone conflict: 263d14h rounded up, 284d16h28 kept.
    selected = (all_rows[5], all_rows[6])
    two = tuple(t for t in range(1441) if all(
        any(value // 1440 + (value % 1440 >= t) == row["printed_ordinal"]
            for value in row["collated_elapsed_minute_candidates"]) for row in selected))
    return {"all_rows": accepted, "two_row_subset": two}


def exact_daily_return_minutes(natal_arcseconds, before_arcseconds, motion_arcseconds):
    """p.734 linear daily interpolation with an already supplied positive motion.

    Half-open 24h interval, explicit absolute zodiacal arcseconds. Caller
    supplies the ephemeris/reference time, not a birthplace or modern instant.
    """
    circle = 360 * 3600
    _integer(natal_arcseconds, 0, circle - 1)
    _integer(before_arcseconds, 0, circle - 1)
    _integer(motion_arcseconds, 1, circle - 1)
    gap = (natal_arcseconds - before_arcseconds) % circle
    if gap >= motion_arcseconds:
        raise ValueError("natal longitude not within supplied daily interval")
    return Fraction(1440 * gap, motion_arcseconds)


def revolution_fortune(natal_sun, natal_moon, return_ascendant):
    """p.736 natal Moon minus natal Sun plus revolution Ascendant (arcseconds).

    No sect reversal or return-Moon substitution in this source-specific arm.
    """
    circle = 360 * 3600
    for p in (natal_sun, natal_moon, return_ascendant):
        _integer(p, 0, circle - 1)
    return (return_ascendant + natal_moon - natal_sun) % circle
