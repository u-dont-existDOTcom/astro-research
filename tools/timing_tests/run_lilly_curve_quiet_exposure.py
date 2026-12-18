"""Frozen event-vs-confirmed-quiet discovery sensitivity for sixty direction arms.

The output remains external; an invented smoke run has no confirmed quiet,
so the contrast must abstain. Existing dated quiet inputs need confirmation.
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

from .lilly_geometry_key_experiment import GEOMETRIES,EXPECTED,ARMS,geometry_arcs
from .lilly_key_comparison import CANDIDATES,rate_candidates,activation_curve
from .lilly_curve_quiet_exposure import curve_quiet_exposure
from .intervals import normalize_windows,validate_quiet_windows
from .run_lilly_key_comparison import DECOYS,DECOY_SEED

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
METRIC="event_equal_window_minus_quiet_day_mean"


def summarize(rows):
    if len(rows)<2 or any(set(r)!=set(ARMS) for r in rows):
        raise ValueError("frozen full arm roster required")
    ref=rows[0]
    complete=[a for a in ARMS if all(r[a].get(METRIC) is not None for r in rows)]
    out={"complete_arms":complete,"per_arm":{}}
    for a in ARMS:
        v=ref[a].get(METRIC)
        vals=[r[a][METRIC] for r in rows[1:] if r[a].get(METRIC) is not None]
        out["per_arm"][a]={"reference_contrast":v,"available_decoys":len(vals),
                            "decoys_at_least_reference":sum(x>=v-1e-12 for x in vals) if v is not None else None}
    if complete:
        ref_max=max(ref[a][METRIC] for a in complete)
        out["complete_max"]={"reference_max":ref_max,
                            "reference_maximizers":[a for a in complete if ref[a][METRIC]>=ref_max-1e-12],
                            "decoys_at_least_reference":sum(max(r[a][METRIC] for a in complete)>=ref_max-1e-12 for r in rows[1:]),
                            "n_decoys":len(rows)-1}
    else:
        out["complete_max"]=None
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    inp=parser.add_mutually_exclusive_group(required=True)
    inp.add_argument("--person",type=Path)
    inp.add_argument("--smoke",action="store_true")
    parser.add_argument("--output",required=True,type=Path)
    args=parser.parse_args()
    source=(HERE/"example_person.json" if args.smoke else args.person).resolve(strict=True)
    output=args.output.resolve()
    if output.is_relative_to(ROOT) or output.exists() or source==output:
        parser.error("new output path outside public repository required")
    raw=source.read_bytes()
    person=json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source),ASTRO_LAT=str(person["lat"]),
                      ASTRO_LON=str(person["lon"]),ASTRO_TZ=person["tz"])
    sys.path.insert(0,str(HERE))
    with tempfile.TemporaryDirectory(prefix="lilly-quiet-curve-") as cache:
        os.environ["ASTRO_CACHE"]=cache
        from base import JD,REF,IDX,ND
        from techniques import chart_of,swe,FL
        windows=normalize_windows(person.get("ranges") or person["events"],IDX,ND)
        quiet=validate_quiet_windows(person.get("quiet_intervals",[]),IDX,ND,windows)
        uncertain=[(a,a+k-1) for a,k in normalize_windows(
            person.get("uncertain_intervals"),IDX,ND)] if person.get("uncertain_intervals") else []
        n=16 if args.smoke else DECOYS
        rng=np.random.default_rng(DECOY_SEED)
        times=[REF]+[REF+timedelta(days=float(rng.uniform(-730.5,730.5)),
                       minutes=float(rng.uniform(0,1440))) for _ in range(n)]
        rows=[]
        for i,moment in enumerate(times):
            chart=chart_of(moment)
            geoms=geometry_arcs(chart["ra"],chart["dec"],chart["plon"],armc=chart["armc"],
                    geographic_latitude=chart["lat"],obliquity=chart["eps"],fortune=chart["fortune"])
            ra_next=swe.calc_ut(chart["bj"]+1,swe.SUN,FL|swe.FLG_EQUATORIAL)[0][0]
            rates=rate_candidates(chart["pts"]["Sun"],chart["ra"][0],ra_next)
            row={}
            for g in GEOMETRIES:
                arcs=geoms[g]["arcs"]
                for k in CANDIDATES:
                    a=f"{g}/{k}"
                    if arcs is None or rates[k] is None:
                        row[a]={"status":"geometry_or_clock_unavailable",METRIC:None}
                        continue
                    curve=activation_curve(arcs,chart["bj"],JD,rates[k])/EXPECTED[g]
                    # Gaussian sum / count is mathematically bounded [0,1].
                    # Fail real violations; remove only final floating-point ULP.
                    if np.max(curve)>1+1e-12 or np.min(curve)<-1e-12:
                        raise RuntimeError("activation normalization failed")
                    diag=curve_quiet_exposure(np.clip(curve,0,1),windows,quiet,uncertain,
                                              quantiles=(.95,.99) if i==0 else ())
                    row[a]={"status":"ok" if quiet else "confirmed_quiet_unavailable",**diag} if i==0 else {
                        "status":"ok" if quiet else "confirmed_quiet_unavailable",
                        METRIC:diag[METRIC]}
            rows.append(row)
        summary=summarize(rows)
        record={"protocol":"lilly-curve-quiet-v1","fixture":"invented_smoke" if args.smoke else "authorized_external_input",
                "source_sha256":hashlib.sha256(raw).hexdigest(),"decoy_seed":DECOY_SEED,"n_decoys":n,
                "n_days":ND,"n_events":len(windows),"n_confirmed_quiet_intervals":len(quiet),
                "n_confirmed_quiet_days":sum(b-a+1 for a,b in quiet),"primary_metric":METRIC,
                "summary":summary,"rows":rows}
        with output.open("x") as stream:
            json.dump(record,stream,indent=2,allow_nan=False)
            stream.write("\n")
        print(json.dumps({"completed":True,"charts":len(rows),"arms":len(ARMS),
                          "complete_arms":len(summary["complete_arms"]),
                          "confirmed_quiet_intervals":len(quiet)},indent=2))


if __name__=="__main__":
    main()
