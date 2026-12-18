"""Frozen within-family discovery run; inputs and generated results stay private.

Invoke with an external authorized person JSON and an external output file.
Never treat shift exceedance or the sampled decoy set as calibrated inference.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path
from datetime import timedelta

import numpy as np

from .lilly_key_comparison import CANDIDATES, activation_curve, rate_candidates, compare_charts

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DECOYS = 300
SHIFT_COUNT = 1024
DECOY_SEED = 20261218
SHIFT_SEED = 20261219


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--person", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    source = args.person.resolve(strict=True)
    output = args.output.resolve()
    if output.is_relative_to(ROOT) or output.exists() or output == source:
        parser.error("output must be new and outside the public repository")
    raw = source.read_bytes()
    person = json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source), ASTRO_LAT=str(person["lat"]),
                      ASTRO_LON=str(person["lon"]), ASTRO_TZ=person["tz"])
    sys.path.insert(0, str(HERE))
    with tempfile.TemporaryDirectory(prefix="key-comparison-run-") as cache:
        os.environ["ASTRO_CACHE"] = cache
        from base import JD, REF, IDX, ND
        from techniques import chart_of, pd_arcs, swe, FL
        from intervals import normalize_windows

        windows = normalize_windows(person.get("ranges") or person["events"], IDX, ND)
        rng = np.random.default_rng(DECOY_SEED)
        times = [REF] + [REF + timedelta(days=float(rng.uniform(-730.5, 730.5)),
                                          minutes=float(rng.uniform(0, 1440)))
                         for _ in range(DECOYS)]
        shifts = np.sort(np.random.default_rng(SHIFT_SEED).choice(
            np.arange(1, ND), size=min(ND-1, SHIFT_COUNT), replace=False))
        rows = []
        for moment in times:
            chart = chart_of(moment)
            bj, arcs = chart["bj"], pd_arcs(chart)
            if len(arcs) != 40:
                raise RuntimeError("expected fixed 40-arc legacy geometry")
            ra_next = swe.calc_ut(bj + 1, swe.SUN, FL | swe.FLG_EQUATORIAL)[0][0]
            rates = rate_candidates(chart["pts"]["Sun"], chart["ra"][0], ra_next)
            rows.append({key: activation_curve(arcs, bj, JD, rates[key]) for key in CANDIDATES})
        result = compare_charts(rows, windows, shifts)
        # Per-candidate source-available counts preserve table arms where
        # available; never use different subsets to select the overall winner.
        result["per_candidate"] = {}
        for key in CANDIDATES:
            ref = result["scores"][0][key]
            available = [row[key] for row in result["scores"][1:]
                         if row[key]["status"] != "source_unavailable"]
            result["per_candidate"][key] = {
                "n_source_available_decoys": len(available),
                "reference_status": ref["status"],
                "reference_excess": ref.get("excess_mean"),
                "decoy_at_least_reference_excess": (
                    sum(row["excess_mean"] >= ref["excess_mean"] - 1e-10 for row in available)
                    if "excess_mean" in ref else None),
            }
        for row in result["scores"]:
            for cell in row.values():
                cell.pop("null_z", None)
                cell.pop("null_excess", None)
        record = {"protocol": "lilly-six-key-discovery-v1", "source_sha256": hashlib.sha256(raw).hexdigest(),
                  "decoy_seed": DECOY_SEED, "shift_seed": SHIFT_SEED, "n_decoys": DECOYS,
                  "n_events": len(windows), "n_shifts": len(shifts), "n_days": ND,
                  "shift_indices": shifts.tolist(), "results": result}
        with output.open("x") as stream:
            json.dump(record, stream, indent=2)
            stream.write("\n")
        print("Completed frozen within-family run; private output saved.")


if __name__ == "__main__":
    main()
