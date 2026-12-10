"""Reproducible third-model new-moon timing diagnostic.

Uses Swiss Ephemeris' built-in Moshier ephemeris, not the sxtwl or
lunar-python calendar tables. It is a sensitivity calculation, not an
authoritative Chinese calendar or a correction to either pinned library.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from importlib.metadata import version

import swisseph as swe
from scipy.optimize import brentq

UTC = timezone.utc
EXPECTED_PYSWISSEPH = "2.10.3.2"


def _elongation(jd_ut: float) -> float:
    flags = swe.FLG_MOSEPH
    moon = swe.calc_ut(jd_ut, swe.MOON, flags)[0][0]
    sun = swe.calc_ut(jd_ut, swe.SUN, flags)[0][0]
    return (moon - sun + 180.0) % 360.0 - 180.0


def new_moon_utc(year: int, month: int, day: int) -> datetime:
    if version("pyswisseph") != EXPECTED_PYSWISSEPH:
        raise ValueError("pyswisseph version drift")
    if (type(year) is not int or type(month) is not int or type(day) is not int
        or not 1901 <= year <= 2100):
        raise ValueError("invalid date")
    jd0 = swe.julday(year, month, day, 0.0, swe.GREG_CAL)
    grid = [jd0 - 1.0 + i / 24.0 for i in range(73)]
    brackets = [(a, b) for a, b in zip(grid, grid[1:])
                if _elongation(a) * _elongation(b) < 0]
    roots = [brentq(_elongation, a, b, xtol=1e-12) for a, b in brackets]
    if len(roots) != 1:
        raise ValueError("date does not uniquely bracket one new moon")
    y, m, d, hour = swe.revjul(roots[0], swe.GREG_CAL)
    return datetime(y, m, d, tzinfo=UTC) + timedelta(hours=hour)


if __name__ == "__main__":
    print(new_moon_utc(2057, 9, 28).isoformat())
