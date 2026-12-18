"""External-only printed direction-age support comparison; frozen discovery controls."""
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

from .lilly_geometry_key_experiment import geometry_arcs
from .lilly_key_comparison import activation_curve, score_curve
from .lilly_printed_age_support import N, contrast_weights, evaluate_chart, summarize
from .run_lilly_key_comparison import DECOYS, DECOY_SEED, SHIFT_COUNT, SHIFT_SEED

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    input_group=parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument("--person",type=Path)
    input_group.add_argument("--smoke",action="store_true")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    source=(HERE/"example_person.json" if args.smoke else args.person).resolve(strict=True)
    output=args.output.resolve()
    if output.is_relative_to(ROOT) or output.exists() or output==source:
        parser.error("new output path outside public repository required")
    raw=source.read_bytes()
    person=json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source),ASTRO_LAT=str(person["lat"]),
                      ASTRO_LON=str(person["lon"]),ASTRO_TZ=person["tz"])
    sys.path.insert(0,str(HERE))
    with tempfile.TemporaryDirectory(prefix="printed-age-support-") as cache:
        os.environ["ASTRO_CACHE"]=cache
        from base import JD,REF,IDX,ND
        from techniques import chart_of
        from intervals import normalize_windows
        windows=normalize_windows(person.get("ranges") or person["events"],IDX,ND)
        n=16 if args.smoke else DECOYS
        rng=np.random.default_rng(DECOY_SEED)
        times=[REF]+[REF+timedelta(days=float(rng.uniform(-730.5,730.5)),
                                  minutes=float(rng.uniform(0,1440))) for _ in range(n)]
        shifts=np.sort(np.random.default_rng(SHIFT_SEED).choice(np.arange(1,ND),
                         size=min(ND-1,SHIFT_COUNT),replace=False))
        weights=contrast_weights(ND,windows,shifts)
        rows=[]
        parity=0.
        for moment in times:
            chart=chart_of(moment)
            geom=geometry_arcs(chart["ra"],chart["dec"],chart["plon"],armc=chart["armc"],
                    geographic_latitude=chart["lat"],obliquity=chart["eps"],fortune=chart["fortune"])
            arcs=geom["angular_strict7"]["arcs"]
            row=evaluate_chart(arcs,moment,chart["bj"],JD,weights)
            if arcs is not None:
                old=score_curve(activation_curve(arcs,chart["bj"],JD,1.0)/N,windows,shifts)
                error=abs(row["exact_control"]["known_excess"]-old["excess_mean"])
                parity=max(parity,error)
                if error>1e-10:
                    raise RuntimeError("exact unquantized Ptolemy control parity failed")
            rows.append(row)
        summary=summarize(rows)
        record={"protocol":"printed-age-support-v1","fixture":"invented_smoke" if args.smoke else "authorized_external_input",
                "source_sha256":hashlib.sha256(raw).hexdigest(),"n_decoys":n,"n_events":len(windows),
                "n_days":ND,"n_shifts":len(shifts),"decoy_seed":DECOY_SEED,"shift_seed":SHIFT_SEED,
                "shift_indices":shifts.tolist(),"contrast_tv":weights["tv"],
                "exact_control_max_abs_error":parity,"summary":summary,"rows":rows}
        with output.open("x") as stream:
            json.dump(record,stream,indent=2,allow_nan=False)
            stream.write("\n")
        print(json.dumps({"completed":True,"charts":len(rows),
                          "reference_status":summary["reference_status"],
                          "geometry_available_decoys":summary["geometry_available_decoys"],
                          "exact_control_max_abs_error":parity},indent=2))


if __name__=="__main__":
    main()
