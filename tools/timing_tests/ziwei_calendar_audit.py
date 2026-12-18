#!/usr/bin/env python3
"""Reproduce the 1901–2100 dual Chinese calendar daily/hourly audit.

This invokes the existing source-pinned AstroHD calendar comparison, then
prints every date on which the two lunar date witnesses differ. It uses no
birth records or event labels.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "astrohd" / "scripts"))

from chinese_calendar_grid_v01 import EPOCH, calendar  # noqa: E402


def run(start_year: int = 1901, end_year: int = 2100) -> dict:
    if (type(start_year) is not int or type(end_year) is not int
        or not 1901 <= start_year <= end_year <= 2100):
        raise ValueError("audit years must be within 1901..2100")
    result = calendar(
        datetime(start_year, 1, 1, tzinfo=timezone.utc),
        datetime(end_year, 12, 31, tzinfo=timezone.utc),
    )
    first = EPOCH + timedelta(days=int(result["first"]))
    mismatches = [
        (first + timedelta(days=i)).isoformat()
        for i, same in enumerate(result["lunar_ok"]) if not bool(same)
    ]
    return {"start_year": start_year, "end_year": end_year,
            "proof": result["proof"], "lunar_date_mismatch_dates": mismatches}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-year", type=int, default=1901)
    parser.add_argument("--end-year", type=int, default=2100)
    args = parser.parse_args()
    print(json.dumps(run(args.start_year, args.end_year), indent=2, sort_keys=True))
