"""Lilly 1647 ch. CLXVI: distinct primary-direction time keys.

Public printed arithmetic, not a full historical chart or a predictive model.
Time-key construction (equatorial arc per year), literal tabular ages and
calendar-date realization are deliberately separate.
"""
from fractions import Fraction

CIRCLE_ARCSECONDS = 360 * 3600
NAIBOD_ARCSECONDS = 59 * 60 + 8
# p713, rows 1–90, years/days/hours. Retain literal 24h at row 80.
DEGREE_YDH = ((0, 0, 0),
    (1, 5, 8),  # 1
    (2, 10, 17),  # 2
    (3, 16, 1),  # 3
    (4, 21, 10),  # 4
    (5, 26, 18),  # 5
    (6, 32, 3),  # 6
    (7, 37, 11),  # 7
    (8, 42, 20),  # 8
    (9, 48, 4),  # 9
    (10, 53, 13),  # 10
    (11, 58, 21),  # 11
    (12, 64, 6),  # 12
    (13, 69, 14),  # 13
    (14, 74, 23),  # 14
    (15, 80, 7),  # 15
    (16, 85, 16),  # 16
    (17, 91, 0),  # 17
    (18, 96, 8),  # 18
    (19, 101, 17),  # 19
    (20, 107, 1),  # 20
    (21, 112, 10),  # 21
    (22, 117, 18),  # 22
    (23, 123, 3),  # 23
    (24, 128, 11),  # 24
    (25, 133, 20),  # 25
    (26, 139, 4),  # 26
    (27, 144, 13),  # 27
    (28, 149, 21),  # 28
    (29, 155, 6),  # 29
    (30, 160, 14),  # 30
    (31, 165, 23),  # 31
    (32, 171, 7),  # 32
    (33, 176, 16),  # 33
    (34, 182, 0),  # 34
    (35, 187, 8),  # 35
    (36, 192, 17),  # 36
    (37, 198, 1),  # 37
    (38, 203, 9),  # 38
    (39, 208, 18),  # 39
    (40, 214, 3),  # 40
    (41, 219, 11),  # 41
    (42, 224, 20),  # 42
    (43, 230, 4),  # 43
    (44, 235, 13),  # 44
    (45, 240, 21),  # 45
    (46, 246, 6),  # 46
    (47, 251, 14),  # 47
    (48, 256, 23),  # 48
    (49, 262, 7),  # 49
    (50, 267, 16),  # 50
    (51, 273, 0),  # 51
    (52, 278, 8),  # 52
    (53, 283, 17),  # 53
    (54, 289, 1),  # 54
    (55, 294, 10),  # 55
    (56, 299, 18),  # 56
    (57, 305, 3),  # 57
    (58, 310, 11),  # 58
    (59, 315, 20),  # 59
    (60, 321, 4),  # 60
    (61, 326, 13),  # 61
    (62, 331, 21),  # 62
    (63, 337, 6),  # 63
    (64, 342, 14),  # 64
    (65, 347, 23),  # 65
    (66, 353, 7),  # 66
    (67, 358, 16),  # 67
    (68, 364, 0),  # 68
    (70, 4, 3),  # 69
    (71, 9, 11),  # 70
    (72, 14, 20),  # 71
    (73, 20, 4),  # 72
    (74, 25, 13),  # 73
    (75, 30, 21),  # 74
    (76, 36, 5),  # 75
    (77, 41, 14),  # 76
    (78, 46, 22),  # 77
    (79, 52, 7),  # 78
    (80, 57, 15),  # 79
    (81, 62, 24),  # 80
    (82, 68, 8),  # 81
    (83, 73, 17),  # 82
    (84, 79, 1),  # 83
    (85, 84, 10),  # 84
    (86, 89, 19),  # 85
    (87, 95, 3),  # 86
    (88, 100, 11),  # 87
    (89, 105, 20),  # 88
    (90, 111, 4),  # 89
    (91, 116, 13),  # 90
)
# p714, two scans. Row 39 has unreadable middle day digit, not interpolated.
# Wellcome's bottom left labels/row are worn; EEBO supplies rows 27–30.
MINUTE_DH = ((0, 0),
    (6, 4),  # 1
    (12, 8),  # 2
    (18, 13),  # 3
    (24, 17),  # 4
    (30, 21),  # 5
    (37, 1),  # 6
    (43, 6),  # 7
    (44, 10),  # 8
    (55, 14),  # 9
    (61, 18),  # 10
    (67, 23),  # 11
    (74, 3),  # 12
    (80, 7),  # 13
    (86, 11),  # 14
    (92, 16),  # 15
    (98, 20),  # 16
    (105, 0),  # 17
    (111, 4),  # 18
    (117, 9),  # 19
    (123, 13),  # 20
    (129, 17),  # 21
    (135, 21),  # 22
    (142, 1),  # 23
    (148, 6),  # 24
    (154, 10),  # 25
    (160, 14),  # 26
    (166, 18),  # 27
    (172, 23),  # 28
    (179, 3),  # 29
    (185, 4),  # 30
    (191, 11),  # 31
    (197, 16),  # 32
    (203, 20),  # 33
    (210, 0),  # 34
    (216, 4),  # 35
    (222, 9),  # 36
    (228, 13),  # 37
    (234, 17),  # 38
    None,  # 39
    (247, 2),  # 40
    (253, 6),  # 41
    (259, 10),  # 42
    (265, 14),  # 43
    (271, 18),  # 44
    (277, 23),  # 45
    (284, 3),  # 46
    (290, 7),  # 47
    (296, 11),  # 48
    (302, 16),  # 49
    (308, 20),  # 50
    (315, 0),  # 51
    (321, 4),  # 52
    (327, 9),  # 53
    (333, 13),  # 54
    (339, 17),  # 55
    (345, 21),  # 56
    (352, 2),  # 57
    (358, 6),  # 58
    (364, 10),  # 59
    (374, 14),  # 60
)
# Source public worked example, arc + printed age only (no birth coordinates).
# p767: Ascendant, p780: Fortune. Order is literal row order.
P767_ARC_YDH = (
    (39, 30, 40, 28, 22),  # 1
    (39, 31, 40, 35, 5),  # 2
    (41, 57, 42, 206, 13),  # 3
    (42, 19, 42, 342, 5),  # 4
    (43, 26, 44, 25, 18),  # 5
    (43, 32, 44, 62, 20),  # 6
    (44, 20, 44, 359, 2),  # 7
    (44, 42, 45, 129, 23),  # 8
    (45, 9, 45, 296, 11),  # 9
    (45, 16, 45, 339, 17),  # 10
    (45, 32, 46, 73, 13),  # 11
    (46, 28, 47, 54, 5),  # 12
    (46, 41, 47, 134, 12),  # 13
    (47, 50, 48, 195, 10),  # 14
    (48, 10, 48, 318, 17),  # 15
    (48, 27, 49, 58, 17),  # 16
    (48, 30, 49, 77, 6),  # 17
    (48, 55, 49, 231, 16),  # 18
    (49, 0, 49, 262, 7),  # 19
    (49, 12, 49, 331, 2),  # 20
    (50, 24, 51, 50, 22),  # 21
    (50, 30, 51, 87, 23),  # 22
    (50, 33, 51, 106, 12),  # 23
    (51, 21, 52, 37, 17),  # 24
    (51, 42, 52, 167, 10),  # 25
    (52, 7, 52, 321, 19),  # 26
)
P780_ARC_YDH = (
    (53, 19, 54, 56, 2),  # 1
    (53, 33, 54, 122, 13),  # 2
    (54, 28, 55, 97, 0),  # 3
    (55, 20, 56, 52, 23),  # 4
    (57, 2, 57, 317, 11),  # 5
    (59, 38, 60, 185, 13),  # 6
    (60, 23, 61, 98, 5),  # 7
    (60, 35, 61, 172, 8),  # 8
    (61, 4, 61, 351, 6),  # 9
    (61, 22, 62, 97, 10),  # 10
    (63, 55, 64, 311, 23),  # 11
    (64, 11, 65, 45, 11),  # 12
    (64, 14, 65, 64, 1),  # 13
    (66, 13, 66, 333, 20),  # 14
    (67, 7, 68, 36, 22),  # 15
    (69, 15, 70, 96, 19),  # 16
    (70, 9, 71, 65, 1),  # 17
    (70, 15, 71, 102, 3),  # 18
)
# p711 Wellcome literal minutes/seconds as four digits per cell, rows 0–30
# (NOT decimal minutes). Question mark = unresolved visual reading. Independent
# EEBO leaf 742 aids selected collation; no model-fitted replacements.
_MAGINUS_PRINTED_COLUMNS = (
    "5426 5424 5422 5420 5419 5418 5418 5419 5420 5421 5422 5423 5425 5427 5429 5431 5434 5437 5441 5445 5449 5453 5457 5501 5506 5511 5516 5522 5528 5534 5540",  # Aries
    "5540 5547 5554 5601 5608 5616 5624 5632 5641 5650 5659 5707 5716 5724 5733 5742 5750 5759 5808 5816 5825 5834 5843 5852 5901 5910 5919 5948 5936 5944 5952",  # Taurus
    "5952 6000 6008 6016 6023 6032 6040 6048 6056 6104 6111 6118 6124 6130 6135 6140 6145 6150 6154 6158 6202 6205 6208 6211 6213 6215 6216 6217 6218 6218 6218",  # Gemini
    "6218 6217 6216 6214 6212 6209 6206 6203 6200 6156 6152 6148 6143 6138 6133 6128 6122 6116 6110 6103 6056 6049 6041 6033 6025 6017 6009 6001 5952 5943 5934",  # Cancer
    "5934 5926 5917 5908 5859 5850 5840 5830 5820 5810 5801 5752 5742 5732 5722 5713 5704 5655 5646 5638 5630 5622 5614 5606 5558 5550 5543 5536 5529 5522 5516",  # Leo
    "5516 5510 5504 5458 5452 5446 5441 5436 5431 5426 5422 5418 5415 5411 5408 5405 5402 5400 5358 5356 5355 5354 5354 5354 5355 5356 5357 5358 5400 5402 5404",  # Virgo
    "5404 5406 5408 5411 5414 5417 5421 5425 5429 5434 5439 5445 5451 5457 5504 5511 5518 5525 5532 5539 5547 5555 5632 5611 5602 5631 5641 5651 5702 5713 5724",  # Libra
    "5724 ? 5746 5757 5808 5820 5832 5844 5856 5909 5921 5933 5946 5958 6011 6024 6037 6049 6102 6114 6126 6139 6152 6205 6218 6231 6243 6256 6308 6320 6332",  # Scorpio
    "6332 6344 6355 6406 6417 6427 6427 6447 6456 6507 6516 6525 6534 6542 6550 6558 6605 6611 6617 6622 6627 6632 6630 6640 6644 6647 6649 6651 6652 6652 6653",  # Sagittarius
    "6653 6653 6652 6651 6649 6647 6644 6641 6637 ? 6627 6622 6616 6610 6604 ? 6551 ? 6536 6528 6519 6510 6501 6451 6441 6430 6419 6408 6357 6345 6333",  # Capricorn
    "6333 6321 6309 ? ? ? ? ? 6158 6145 6134 6121 6109 6056 6043 6031 6018 6006 5953 5941 5929 5917 5905 5854 5842 5831 5820 5808 5757 5746 5735",  # Aquarius
    "5735 5725 5715 5705 5655 ? 5637 5629 5621 5613 5605 5557 5549 5542 5535 5528 5522 5516 5510 5504 5459 5454 ? 5336 5343 5440 5437 5434 5431 5428 5426",  # Pisces
)

MAGINUS_CELLS = {
    (sign, degree): 60 * int(token[:2]) + int(token[2:])
    for sign, column in enumerate(_MAGINUS_PRINTED_COLUMNS)
    for degree, token in enumerate(column.split())
    if token != "?"
}
MAGINUS_UNRESOLVED = frozenset(
    (sign, degree)
    for sign, column in enumerate(_MAGINUS_PRINTED_COLUMNS)
    for degree, token in enumerate(column.split())
    if token == "?"
)


def maginus_table_second_differences():
    """Local numerical irregularities (not source emendations or an orbit fit).

    Each result is the change between adjacent one-degree increments in
    arcseconds. Missing neighbors are not bridged or interpolated.
    """
    return {
        (sign, degree): (
            MAGINUS_CELLS[sign, degree + 1]
            - 2 * MAGINUS_CELLS[sign, degree]
            + MAGINUS_CELLS[sign, degree - 1]
        )
        for sign in range(12)
        for degree in range(1, 30)
        if all((sign, i) in MAGINUS_CELLS for i in (degree - 1, degree, degree + 1))
    }


def _int(value, lower, upper):
    if type(value) is not int or not lower <= value <= upper:
        raise ValueError("explicit integer coordinate outside supported range")
    return value


def directional_arc(significator, promittor, *, coordinate, direction):
    """p709 RA/OA, p767 forward wrap; p780 converse subtraction.

    Inputs are supplied equatorial arcseconds from the SAME applicable
    system; no computation from ecliptic longitude or natal data.
    """
    if coordinate not in ("ra", "oa", "od"):
        raise ValueError("explicit equatorial coordinate family required")
    if direction not in ("forward", "converse"):
        raise ValueError("explicit direction required")
    s = _int(significator, 0, CIRCLE_ARCSECONDS - 1)
    p = _int(promittor, 0, CIRCLE_ARCSECONDS - 1)
    return ((p-s) if direction == "forward" else (s-p)) % CIRCLE_ARCSECONDS


def ptolemy_nominal_age(arcminutes):
    """p709 uses 5 equatorial minutes/month, 6 days/minute, not actual dates."""
    _int(arcminutes, 0, 21600)
    years, remainder = divmod(arcminutes, 60)
    months, minutes = divmod(remainder, 5)
    return years, months, 6 * minutes


def key_age_years(arcseconds, *, key_arcseconds):
    """Exact dimensionless year count; caller chooses key and calendar separately."""
    _int(arcseconds, 0, CIRCLE_ARCSECONDS)
    _int(key_arcseconds, 1, CIRCLE_ARCSECONDS - 1)
    return Fraction(arcseconds, key_arcseconds)


def maginus_annual_key(sun_ra_at_birth, sun_ra_next_day_same_hour):
    """p710 direct RA displacement, not ecliptic longitude or OA.

    Short forward wrap extension explicitly allowed. Reject zero or >180°
    as an invalid daily displacement, not an astronomically solved key.
    """
    value = directional_arc(sun_ra_at_birth, sun_ra_next_day_same_hour,
                            coordinate="ra", direction="forward")
    if not 0 < value < CIRCLE_ARCSECONDS // 2:
        raise ValueError("positive short daily RA advance required")
    return value


def maginus_table_key(sign, longitude_arcminutes_in_sign, *, omit_seconds):
    """p711 >30′ rounds up only; source preserves 30° row in same sign.

    Only the directly collated subset is available. No interpolation or
    substituted solar orbit formula. Optional truncation is source explicit.
    """
    _int(sign, 0, 11)
    _int(longitude_arcminutes_in_sign, 0, 1799)
    if type(omit_seconds) is not bool:
        raise ValueError("explicit seconds policy required")
    degrees, minutes = divmod(longitude_arcminutes_in_sign, 60)
    row = degrees + (minutes > 30)
    if (sign, row) not in MAGINUS_CELLS:
        raise ValueError("unresolved p711 cell")
    result = MAGINUS_CELLS[(sign, row)]
    return (result // 60) * 60 if omit_seconds else result


def printed_minute_cell(index):
    """Raw p714 cell; 60 is intentionally not replaced by degree 1."""
    return MINUTE_DH[_int(index, 0, 60)]


def printed_naibod_age(arcminutes):
    """p714–715 add separate printed columns then carry at 24h and 365d.

    Max 90°59′ (table domain), no replacement for unresolved minute cell.
    Literal raw components are not a calendar-date interval.
    """
    _int(arcminutes, 0, 90 * 60 + 59)
    degrees, minutes = divmod(arcminutes, 60)
    y, d, h = DEGREE_YDH[degrees]
    cell = printed_minute_cell(minutes)
    if cell is None:
        raise ValueError("uncertain p714 minute row")
    md, mh = cell
    age_hours = (y * 365 + d + md) * 24 + h + mh
    y, hours = divmod(age_hours, 365 * 24)
    d, h = divmod(hours, 24)
    return y, d, h


def _round_hour(value):
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def ideal_naibod_hours(arcminutes, *, year_hours):
    """Exact modernized constant-key baseline, nearest-hour candidate separate."""
    _int(arcminutes, 0, 21600)
    if type(year_hours) is not int or year_hours not in (8760, 8766):
        raise ValueError("select nominal 365d or 365.25d year for audit")
    return Fraction(arcminutes * 60 * year_hours, NAIBOD_ARCSECONDS)


def degree_construction_residuals(*, year_hours):
    """Compare raw printed rows interpreted in specified year units."""
    return tuple((y*year_hours+d*24+h)-_round_hour(
        ideal_naibod_hours(n*60, year_hours=year_hours))
        for n, (y,d,h) in enumerate(DEGREE_YDH) if n)


def minute_construction_residuals(*, year_hours):
    """Preserve None for the unresolved glyph rather than fitting it."""
    return {n: None if row is None else row[0]*24+row[1]-_round_hour(
        ideal_naibod_hours(n, year_hours=year_hours))
        for n, row in enumerate(MINUTE_DH) if n}


def degree_nearest_hour_rate_intersection(*, year_hours):
    """All constraints for one exact linear hours/degree slope.

    Nearest-hour half-up implies lower inclusive / upper exclusive.
    Empty intersection refutes one exact slope under the chosen units.
    """
    if type(year_hours) is not int or year_hours not in (8760, 8766):
        raise ValueError("explicit year-hour convention required")
    limits = []
    for n,(y,d,h) in enumerate(DEGREE_YDH):
        if not n:
            continue
        obs = y*year_hours+d*24+h
        limits.append((Fraction(2*obs-1,2*n), Fraction(2*obs+1,2*n)))
    low = max(l for l, _ in limits)
    high = min(h for _, h in limits)
    return {"lower_inclusive": low, "upper_exclusive": high, "possible": low < high}


def _age_hours(age):
    y,d,h = age
    return (365*y+d)*24+h


def worked_table_residuals(page):
    """Printed YDH less literal table sum, in nominal hours; not event evidence."""
    if page not in (767,780):
        raise ValueError("only two collated worked pages")
    rows = P767_ARC_YDH if page == 767 else P780_ARC_YDH
    return tuple((i, deg, minute, (y,d,h),
                  printed_naibod_age(deg*60+minute),
                  _age_hours((y,d,h))-_age_hours(printed_naibod_age(deg*60+minute)))
                 for i, (deg,minute,y,d,h) in enumerate(rows,1))


def maginus_printed_example_diagnostic(arcminutes):
    """p712 example uses whole-minute key 54 and 6d18h per remainder minute.

    Keep reported intermediate numbers: 42/48 are total accumulated
    minute remainders in the full-year table, not the residual to target.
    No auto-repair of source report; corrected arithmetic is comparison only.
    """
    if type(arcminutes) is not int or arcminutes not in (11*60+55,19*60+52):
        raise ValueError("only the two printed example arcs")
    full, actual_remainder = divmod(arcminutes,54)
    printed_remainder = (full * 54) % 60
    return {"full_years": full, "actual_remaining_arcminutes": actual_remainder,
            "printed_table_minute_component": printed_remainder,
            "printed_remainder_multiplier_hours": printed_remainder*162,
            "corrected_same_multiplier_hours": actual_remainder*162,
            "exact_fractional_years": Fraction(arcminutes,54),
            "selected_method": None}
