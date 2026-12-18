"""Run a public invented-person-only six-key comparison, not an empirical test."""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path
from datetime import timedelta

import numpy as np

from .lilly_key_comparison import CANDIDATES, activation_curve, rate_candidates, compare_charts

ROOT = Path(__file__).resolve().parent
SEED = 1000
DECOYS = 16


def main():
    # Always use the repository's explicitly invented person; reject inherited
    # cache and natal coordinates. ASTRO_EPHE remains an external dependency.
    fixture = ROOT / "example_person.json"
    person = json.loads(fixture.read_text())
    os.environ.update(ASTRO_PERSON=str(fixture), ASTRO_LAT=str(person["lat"]),
                      ASTRO_LON=str(person["lon"]), ASTRO_TZ=person["tz"])
    sys.path.insert(0, str(ROOT))
    with tempfile.TemporaryDirectory(prefix="public-key-pilot-") as cache:
        os.environ["ASTRO_CACHE"] = cache
        from base import JD, REF, IDX, ND
        from techniques import chart_of, pd_arcs, pd_ptolemy, pd_naibod, swe, FL
        from intervals import normalize_windows

        rng = np.random.default_rng(SEED)
        times = [REF] + [REF + timedelta(days=float(rng.uniform(-730.5, 730.5)),
                                          minutes=float(rng.uniform(0, 1440)))
                         for _ in range(DECOYS)]
        rows = []
        parity = {}
        for i, moment in enumerate(times):
            chart = chart_of(moment)
            bj, arcs = chart["bj"], pd_arcs(chart)
            # Same elapsed UT hour on the following day; modern apparent
            # equatorial RA, not a reconstruction of Maginus's ephemeris.
            ra_next = swe.calc_ut(bj + 1, swe.SUN, FL | swe.FLG_EQUATORIAL)[0][0]
            rates = rate_candidates(chart["pts"]["Sun"], chart["ra"][0], ra_next)
            row = {key: activation_curve(arcs, bj, JD, rates[key]) for key in CANDIDATES}
            rows.append(row)
            if i == 0:
                parity = {CANDIDATES[0]: float(np.max(np.abs(row[CANDIDATES[0]] - pd_ptolemy(chart)))),
                          CANDIDATES[1]: float(np.max(np.abs(row[CANDIDATES[1]] - pd_naibod(chart))))}
                if max(parity.values()) > 1e-12:
                    raise RuntimeError("legacy baseline parity failed")
        windows = normalize_windows(person["events"], IDX, ND)
        shifts = np.arange(1, ND)
        result = compare_charts(rows, windows, shifts)
        # Only counts/status and a synthetic sensitivity, no chart/person
        # coordinates or event dates need to be returned or saved.
        print(json.dumps({
            "fixture": "repository-invented-not-observations",
            "charts": len(rows), "daily_samples": ND, "shifts": len(shifts),
            "candidate_ids": list(CANDIDATES), "baseline_max_abs_difference": parity,
            "eligible_for_rectangular_comparison": result["eligible"],
            "source_complete": result["source_complete"],
            "standardized_status": result["standardized_status"],
            "reference_max_excess_shift_exceedance": result.get("reference_max_excess_shift_exceedance"),
            "decoy_max_excess_at_least_reference": result.get("decoy_max_excess_at_least_reference"),
            "counts_by_candidate": {key: {
                state: sum(row[key]["status"] == state for row in result["scores"])
                for state in sorted({row[key]["status"] for row in result["scores"]})
            } for key in CANDIDATES},
            "reference_max_shift_exceedance": result.get("reference_max_shift_exceedance"),
            "decoy_max_at_least_reference": result.get("decoy_max_at_least_reference"),
            "status": result["status"],
        }, indent=2))


if __name__ == "__main__":
    main()
