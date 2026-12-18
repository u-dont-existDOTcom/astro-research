"""Common-scale retrospective ranks: original 90 columns + 60 direction arms."""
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

from .cross_family_shift_rank import rank_curve, compare_ranks
from .lilly_geometry_key_experiment import GEOMETRIES, EXPECTED, geometry_arcs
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
    with tempfile.TemporaryDirectory(prefix="cross-family-rank-") as cache:
        os.environ["ASTRO_CACHE"] = cache
        from base import JD, REF, IDX, ND
        from techniques import chart_of, swe, FL
        from range_alerts import all_methods
        from intervals import normalize_windows
        if len(JD) != ND or not np.isfinite(JD).all() or np.any(np.diff(JD)<=0):
            raise RuntimeError("common daily grid mismatch")
        windows = normalize_windows(person.get("ranges") or person["events"], IDX, ND)
        registry = all_methods()
        if len(registry)!=90 or len({name for name,*_ in registry})!=90:
            raise RuntimeError("legacy roster mismatch")
        legacy = ["legacy/"+name for name,family,_,_ in registry if family not in ("controls","sky only")]
        # Three original controls depend on the birth date. Keep these
        # separate from eight sky/calendar columns and from astrology.
        chart_controls = ["legacy/"+name for name,family,_,_ in registry
                          if family=="controls" and name!="Control: weekend"]
        controls = ["legacy/"+name for name,family,_,_ in registry
                    if family=="sky only" or name=="Control: weekend"]
        if (len(legacy),len(chart_controls),len(controls))!=(79,3,8):
            raise RuntimeError("legacy family/control partition mismatch")
        directions = [f"geometry/{g}/{k}" for g in GEOMETRIES for k in CANDIDATES]
        groups = {"legacy_astrology":legacy,"direction_geometry":directions,
                  "joint_astrology":legacy+directions,"sky_calendar_controls":controls,
                  "birth_date_controls":chart_controls}
        for family in sorted({family for _,family,_,_ in registry}-{"controls","sky only"}):
            groups["legacy_family/"+family] = ["legacy/"+name for name,f,_,_ in registry if f==family]
        n = 2 if args.smoke else DECOYS
        rng = np.random.default_rng(DECOY_SEED)
        times = [REF] + [REF + timedelta(days=float(rng.uniform(-730.5,730.5)),
                                         minutes=float(rng.uniform(0,1440))) for _ in range(n)]
        shifts = np.sort(np.random.default_rng(SHIFT_SEED).choice(np.arange(1,ND),
                         size=min(ND-1,SHIFT_COUNT),replace=False))
        rows = []
        for i,moment in enumerate(times):
            chart = chart_of(moment)
            row = {}
            def add(name,curve):
                cell = rank_curve(curve,windows,shifts)
                if i:
                    cell.pop("shift_ranks",None)
                row[name]=cell
            for name,family,_,fn in registry:
                add("legacy/"+name,fn(chart))
            g = geometry_arcs(chart["ra"],chart["dec"],chart["plon"],
                              armc=chart["armc"],geographic_latitude=chart["lat"],
                              obliquity=chart["eps"],fortune=chart["fortune"])
            bj=chart["bj"]
            ra_next=swe.calc_ut(bj+1,swe.SUN,FL|swe.FLG_EQUATORIAL)[0][0]
            rates=rate_candidates(chart["pts"]["Sun"],chart["ra"][0],ra_next)
            for geom in GEOMETRIES:
                arcs=g[geom]["arcs"]
                for key in CANDIDATES:
                    rate=rates[key]
                    add(f"geometry/{geom}/{key}",None if arcs is None or rate is None
                        else activation_curve(arcs,bj,JD,rate)/EXPECTED[geom])
            rows.append(row)
        summary=compare_ranks(rows,groups)
        record={"protocol":"cross-family-shift-rank-v1",
                "fixture":"invented_smoke" if args.smoke else "authorized_external_input",
                "source_sha256":hashlib.sha256(raw).hexdigest(),"n_decoys":n,
                "n_events":len(windows),"n_days":ND,"n_shifts":len(shifts),
                "decoy_seed":DECOY_SEED,"shift_seed":SHIFT_SEED,
                "shift_indices":shifts.tolist(),"groups":groups,"summary":summary,"rows":rows}
        with output.open("x") as stream:
            json.dump(record,stream,indent=2,sort_keys=True,allow_nan=False)
            stream.write("\n")
        print(json.dumps({"completed":True,"n_charts":len(rows),"n_arms":len(rows[0]),
                          "groups":{k:{"declared":v["declared"],"complete":len(v["complete"])}
                                    for k,v in summary["groups"].items()}},indent=2))


if __name__=="__main__":
    main()
