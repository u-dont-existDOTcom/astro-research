"""Civil instants to Zi Wei year and virtual-age coordinates.

Keep the nominal-age and Gan-Zhi year-boundary choices independent.
No ephemeris, personal record, calendar extrapolation or event score here.
Use explicit boundary records or load both pinned calendar witnesses.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone, tzinfo
from importlib.metadata import version
from typing import Literal, Mapping

from ziwei_classical_cycles import ZiWeiCycleInput, calculate_cycles
from ziwei_annual_families import annual_families, families_to_palaces
from ziwei_annual_stars import calculate_annual_star_branches, branch_positions_to_palaces

BEIJING = timezone(timedelta(hours=8))
BoundaryMode = Literal["lunar_new_year", "li_chun"]
PINS = {"sxtwl": "2.0.7", "lunar-python": "1.4.8"}


def _aware(value: datetime) -> datetime:
    if not isinstance(value, datetime) or value.utcoffset() is None:
        raise ValueError("an offset-aware instant is required")
    return value.astimezone(timezone.utc)


@dataclass(frozen=True)
class YearBoundary:
    year: int
    lunar_new_year: date
    li_chun: datetime
    witness: str

    def __post_init__(self):
        if (type(self.year) is not int or not 1901 <= self.year <= 2100
            or type(self.lunar_new_year) is not date
            or self.lunar_new_year.year != self.year
            or self.lunar_new_year.month not in (1, 2)
            or _aware(self.li_chun).astimezone(BEIJING).year != self.year
            or self.li_chun.astimezone(BEIJING).month != 2
            or not isinstance(self.witness, str) or not self.witness.strip()):
            raise ValueError("invalid boundary record for 1901..2100")


def year_label(instant: datetime, boundaries: Mapping[int, YearBoundary],
               *, mode: BoundaryMode, civil_zone: tzinfo) -> int:
    """Year label of one instant; lunar dates compare at chosen civil midnight.

    Li Chun is an absolute instant, not the midnight of the solar-term date.
    A local civil zone shifts the reference lunar *date* to local midnight;
    this is a convention sensitivity, not a local astronomical lunar calendar.
    """
    utc = _aware(instant)
    if not isinstance(civil_zone, tzinfo):
        raise ValueError("civil_zone must be explicit")
    if mode not in ("lunar_new_year", "li_chun"):
        raise ValueError("unknown boundary mode")
    wall = utc.astimezone(civil_zone if mode == "lunar_new_year" else BEIJING)
    record = boundaries.get(wall.year)
    if record is None or record.year != wall.year:
        raise ValueError("missing boundary for civil year")
    before = (wall.date() < record.lunar_new_year if mode == "lunar_new_year"
              else utc < _aware(record.li_chun))
    return wall.year - int(before)


def civil_day_year_labels(day: date, boundaries: Mapping[int, YearBoundary],
                          *, mode: BoundaryMode, civil_zone: tzinfo) -> tuple[int, ...]:
    """Possible year labels for a date with unknown time in the declared zone.

    Reject nonexistent or ambiguous midnights rather than assuming a 24h day.
    """
    if type(day) is not date or not isinstance(civil_zone, tzinfo):
        raise ValueError("a civil date and explicit zone are required")
    endpoints = []
    for d in (day, day + timedelta(days=1)):
        wall = datetime.combine(d, datetime.min.time(), civil_zone)
        other_fold = wall.replace(fold=1)
        utc = _aware(wall)
        if (utc.astimezone(civil_zone).replace(tzinfo=None) != wall.replace(tzinfo=None)
            or _aware(other_fold) != utc):
            raise ValueError("nonexistent or ambiguous civil midnight")
        endpoints.append(utc)
    if endpoints[1] <= endpoints[0]:
        raise ValueError("invalid civil day")
    labels = (year_label(endpoints[0], boundaries, mode=mode, civil_zone=civil_zone),
              year_label(endpoints[1] - timedelta(microseconds=1), boundaries,
                         mode=mode, civil_zone=civil_zone))
    return tuple(sorted(set(labels)))


def ganzhi(year_label: int) -> tuple[int, int]:
    """1984 Jia-Zi is cycle index zero; returns stem, branch in Rat=0 order."""
    if type(year_label) is not int:
        raise ValueError("integer year label required")
    return (year_label - 1984) % 10, (year_label - 1984) % 12


@dataclass(frozen=True)
class CalendarCoordinates:
    birth_age_year: int
    target_age_year: int
    birth_ganzhi_year: int
    target_ganzhi_year: int
    virtual_age: int
    birth_stem: int
    birth_branch: int
    current_stem: int
    current_branch: int
    age_mode: BoundaryMode
    birth_ganzhi_mode: BoundaryMode
    annual_ganzhi_mode: BoundaryMode
    witness: str
    civil_zone: str


def calendar_coordinates(birth: datetime, target: datetime,
                         boundaries: Mapping[int, YearBoundary], *,
                         age_mode: BoundaryMode, birth_ganzhi_mode: BoundaryMode,
                         annual_ganzhi_mode: BoundaryMode,
                         civil_zone: tzinfo) -> CalendarCoordinates:
    if _aware(target) < _aware(birth):
        raise ValueError("target predates birth")
    witnesses = {r.witness for r in boundaries.values()}
    if len(witnesses) != 1:
        raise ValueError("use one labeled witness per calculation")
    by, ty, bg, tg = (
        year_label(instant, boundaries, mode=mode, civil_zone=civil_zone)
        for instant, mode in ((birth, age_mode), (target, age_mode),
                              (birth, birth_ganzhi_mode), (target, annual_ganzhi_mode))
    )
    age = ty - by + 1
    if age < 1:
        raise ValueError("inconsistent calendar boundaries")
    bs, bb = ganzhi(bg)
    ts, tb = ganzhi(tg)
    return CalendarCoordinates(by, ty, bg, tg, age, bs, bb, ts, tb,
                               age_mode, birth_ganzhi_mode, annual_ganzhi_mode,
                               next(iter(witnesses)),
                               str(civil_zone))


def calendar_snapshot(coords: CalendarCoordinates, *, natal_palace_branches,
                      gender, five_element_bureau, decade_start_variant,
                      decade_progression="branch_order",
                      birth_lunar_month=None, birth_hour_branch=None):
    """Bind one declared coordinate arm to existing cycle and star calculators.

    Birth-month/hour, palace permutation and bureau are upstream chart facts.
    Changing the birth-year rule may require rebuilding those facts upstream.
    No scoring and no assertion that independently supplied facts are coherent.
    """
    cycles = calculate_cycles(ZiWeiCycleInput(
        natal_palace_branches=natal_palace_branches,
        gender=gender,
        birth_year_polarity="yang" if coords.birth_stem % 2 == 0 else "yin",
        five_element_bureau=five_element_bureau,
        birth_year_branch=coords.birth_branch,
        current_nominal_age=coords.virtual_age,
        current_year_branch=coords.current_branch,
        decade_start_variant=decade_start_variant,
        decade_progression=decade_progression,
    ))
    stars = calculate_annual_star_branches(
        coords.current_branch, coords.birth_branch,
        birth_lunar_month=birth_lunar_month, birth_hour_branch=birth_hour_branch,
        current_year_stem=coords.current_stem,
    )
    families = annual_families(coords.current_branch)
    return (cycles, stars, branch_positions_to_palaces(stars, natal_palace_branches),
            families, families_to_palaces(families, natal_palace_branches))


def pinned_year_boundaries(year: int) -> tuple[YearBoundary, YearBoundary]:
    """Two independent software witnesses, retained separately (not averaged).

    Both libraries use a UTC+8 reference. The near-boundary result must be
    inspected across both records; disagreement is not silently reconciled.
    """
    if type(year) is not int or not 1901 <= year <= 2100:
        raise ValueError("supported year range is 1901..2100")
    for package, expected in PINS.items():
        if version(package) != expected:
            raise ValueError("calendar dependency version drift: " + package)
    import sxtwl
    from lunar_python import Lunar, Solar

    a = sxtwl.fromLunar(year, 1, 1, False)
    a_new = date(a.getSolarYear(), a.getSolarMonth(), a.getSolarDay())
    # Li Chun has JieQi index 3 in sxtwl; inspect the independent civil dates.
    terms = []
    for day in range(2, 7):
        a = sxtwl.fromSolar(year, 2, day)
        if a.hasJieQi() and a.getJieQi() == 3:
            t = sxtwl.JD2DD(a.getJieQiJD())
            terms.append(datetime(int(t.Y), int(t.M), int(t.D),
                                  int(t.h), int(t.m), tzinfo=BEIJING)
                         + timedelta(seconds=float(t.s)))
    if len(terms) != 1:
        raise ValueError("missing or ambiguous sxtwl Li Chun")
    b = Lunar.fromYmd(year, 1, 1).getSolar()
    b_new = date(b.getYear(), b.getMonth(), b.getDay())
    q = Solar.fromYmd(year, 1, 1).getLunar().getJieQiTable()["立春"]
    b_term = datetime(q.getYear(), q.getMonth(), q.getDay(),
                      q.getHour(), q.getMinute(), q.getSecond(), tzinfo=BEIJING)
    return (YearBoundary(year, a_new, terms[0], "sxtwl==2.0.7"),
            YearBoundary(year, b_new, b_term, "lunar-python==1.4.8"))
