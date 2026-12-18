"""Run frozen 60-arm primary-direction timing-only discovery experiment.

Choose either the repository's explicitly invented fixture (--smoke) or
an authorized external person file (--person); all outputs are external.
"""
from __future__ import annotations

import argparse
from datetime import timedelta
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

import numpy as np

from .lilly_geometry_key_experiment import GEOMETRIES, EXPECTED, MISSING, geometry_arcs, score_geometry_chart, summarize_crossed
from .lilly_key_comparison import rate_candidates, activation_curve, CANDIDATES
from .run_lilly_key_comparison import DECOYS, DECOY_SEED, SHIFT_COUNT, SHIFT_SEED

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    inp = parser.add_mutually_exclusive_group(required=True)
    inp.add_argument("--person", type=Path)
    inp.add_argument("--smoke", action="store_true")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    source = (HERE / "example_person.json" if args.smoke else args.person).resolve(strict=True)
    output = args.output.resolve()
    if output.is_relative_to(ROOT) or output.exists() or source == output:
        parser.error("new output path outside public repository required")
    raw = source.read_bytes()
    person = json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source), ASTRO_LAT=str(person["lat"]),
                      ASTRO_LON=str(person["lon"]), ASTRO_TZ=person["tz"])
    sys.path.insert(0, str(HERE))
    with tempfile.TemporaryDirectory(prefix="geometry-keys-") as cache:
        os.environ["ASTRO_CACHE"] = cache
        from base import JD, REF, IDX, ND
        from techniques import chart_of, pd_arcs, pd_ptolemy, pd_naibod, swe, FL
        from intervals import normalize_windows

        if len(JD) != ND or not np.isfinite(JD).all() or np.any(np.diff(JD)<=0):
            raise RuntimeError("common daily grid mismatch")
        windows = normalize_windows(person.get("ranges") or person["events"], IDX, ND)
        n = 16 if args.smoke else DECOYS
        rng = np.random.default_rng(DECOY_SEED)
        times = [REF] + [REF + timedelta(days=float(rng.uniform(-730.5,730.5)),
                                         minutes=float(rng.uniform(0,1440)))
                         for _ in range(n)]
        shifts = np.sort(np.random.default_rng(SHIFT_SEED).choice(np.arange(1,ND),
                         size=min(ND-1,SHIFT_COUNT),replace=False))
        rows, coverage = [], []
        parity = {}
        for i, moment in enumerate(times):
            chart = chart_of(moment)
            bj = chart["bj"]
            g = geometry_arcs(chart["ra"], chart["dec"], chart["plon"],
                    armc=chart["armc"], geographic_latitude=chart["lat"],
                    obliquity=chart["eps"], fortune=chart["fortune"])
            np.testing.assert_allclose(g["angular_legacy10"]["arcs"], pd_arcs(chart),
                                       atol=1e-12, rtol=0)
            ra_next = swe.calc_ut(bj+1,swe.SUN,FL|swe.FLG_EQUATORIAL)[0][0]
            rates = rate_candidates(chart["pts"]["Sun"],chart["ra"][0],ra_next)
            if i == 0:
                for key,legacy in zip(CANDIDATES[:2],(pd_ptolemy,pd_naibod)):
                    a = activation_curve(g["angular_legacy10"]["arcs"],bj,JD,rates[key])
                    parity[key] = float(np.max(np.abs(a-legacy(chart))))
                    if parity[key] > 1e-10:
                        raise RuntimeError("legacy activation parity failed")
            coverage.append({key:{q:val for q,val in data.items() if q!="arcs"} for key,data in g.items()})
            rows.append(score_geometry_chart(g,rates,bj,JD,windows,shifts,keep_null=i==0))

        summary = summarize_crossed(rows)
        record = {"protocol":"geometry-six-key-cross-v1",
                  "fixture":"invented_smoke" if args.smoke else "authorized_external_input",
                  "source_sha256":hashlib.sha256(raw).hexdigest(),
                  "n_decoys":n,"n_events":len(windows),"n_days":ND,
                  "n_shifts":len(shifts),"decoy_seed":DECOY_SEED,"shift_seed":SHIFT_SEED,
                  "shift_indices":shifts.tolist(),"roster_counts":EXPECTED,
                  "legacy_parity":parity,"geometry_coverage":coverage,
                  "summary":summary,"rows":rows}
        with output.open("x") as stream:
            json.dump(record,stream,indent=2)
            stream.write("\n")
        print(json.dumps({"completed":True,"n_charts":len(rows),
                          "n_arms":len(rows[0]),
                          "source_complete":len(summary["source_complete"]),
                          "rankable_complete":len(summary["rankable_complete"]),
                          "legacy_parity":parity},indent=2))


if __name__ == "__main__":
    main()
