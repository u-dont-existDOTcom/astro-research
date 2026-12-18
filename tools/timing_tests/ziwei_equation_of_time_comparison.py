#!/usr/bin/env python3
"""Compare the NOAA fractional-year equation-of-time approximation with Swiss Ephemeris.

The sample is 12 noon-UTC dates per year from 1901 through 2100. It is a
designed algorithm comparison, not a population sample or an error bound for
all dates/times.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
import json
import math

from ziwei_clock_bases import equation_of_time_minutes


def noaa_equation_of_time_minutes(day_of_year: int, hour: float = 12.0) -> float:
    gamma = 2 * math.pi / 365 * (day_of_year - 1 + (hour - 12) / 24)
    return 229.18 * (
        0.000075 + 0.001868 * math.cos(gamma)
        - 0.032077 * math.sin(gamma)
        - 0.014615 * math.cos(2 * gamma)
        - 0.040849 * math.sin(2 * gamma)
    )


def run() -> dict:
    rows = []
    for year in range(1901, 2101):
        for day_of_year in (1, 32, 60, 91, 121, 152, 182, 213, 244, 274, 305, 335):
            day = date(year, 1, 1) + timedelta(days=day_of_year - 1)
            if day.year != year:
                continue
            instant = datetime(day.year, day.month, day.day, 12, tzinfo=timezone.utc)
            noaa = noaa_equation_of_time_minutes(day.timetuple().tm_yday)
            scale = "UT1" if year < 1972 else "UTC"
            swiss = equation_of_time_minutes(instant, instant_time_scale=scale)
            rows.append((abs(noaa - swiss), noaa - swiss, instant.isoformat()))
    worst = max(rows)
    return {
        "samples": len(rows),
        "max_absolute_difference_seconds": worst[0] * 60,
        "mean_absolute_difference_seconds": sum(x[0] for x in rows) / len(rows) * 60,
        "worst_signed_difference_seconds": worst[1] * 60,
        "worst_sample_utc": worst[2],
        "comparison": "NOAA fractional-year noon approximation minus Swiss Ephemeris time_equ",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
