"""Transfer a predeclared subset of existing timing candidates to another record.

Manifest, person and results stay outside the public repository. Reuse exact
legacy and crossed geometry curves; no new method, fitting or selection.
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

from .cross_family_shift_rank import rank_curve, compare_ranks
from .lilly_geometry_key_experiment import GEOMETRIES, EXPECTED, geometry_arcs
from .lilly_key_comparison import rate_candidates, activation_curve, CANDIDATES
from .run_lilly_key_comparison import DECOYS, DECOY_SEED, SHIFT_COUNT, SHIFT_SEED

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def select_groups(registry, requested):
    """Immutable exact IDs, rejecting controls, duplicates and unknown labels."""
    legacy = {"legacy/"+name: (family, fn) for name,family,_,fn in registry}
    if len(registry) != 90 or len(legacy) != 90:
        raise ValueError("legacy roster changed")
    sky = [key for key,(family,_) in legacy.items()
           if family == "sky only" or key == "legacy/Control: weekend"]
    birth = [key for key,(family,_) in legacy.items()
             if family == "controls" and key != "legacy/Control: weekend"]
    if len(sky) != 8 or len(birth) != 3:
        raise ValueError("control roster changed")
    astrology = set(legacy)-set(sky)-set(birth)
    geometry = {f"geometry/{g}/{k}" for g in GEOMETRIES for k in CANDIDATES}
    if (not isinstance(requested,list) or not requested
            or any(not isinstance(x,str) for x in requested)
            or len(set(requested)) != len(requested)
            or not set(requested) <= astrology|geometry):
        raise ValueError("manifest must select distinct exact astrological arm IDs")
    return {"selected_astrology":requested.copy(),
            "birth_date_controls":birth,"sky_calendar_controls":sky}, legacy


def main():
    p = argparse.ArgumentParser(description=__doc__)
    inp = p.add_mutually_exclusive_group(required=True)
    inp.add_argument("--person",type=Path)
    inp.add_argument("--smoke",action="store_true")
    p.add_argument("--manifest",required=True,type=Path)
    p.add_argument("--output",required=True,type=Path)
    a=p.parse_args()
    source=(HERE/"example_person.json" if a.smoke else a.person).resolve(strict=True)
    manifest=a.manifest.resolve(strict=True)
    output=a.output.resolve()
    if (output.exists() or output.is_relative_to(ROOT)
        or manifest.is_relative_to(ROOT) or (not a.smoke and source.is_relative_to(ROOT))
        or len({source,manifest,output})!=3):
        p.error("distinct external manifest, authorized input and new output required")
    mraw=manifest.read_bytes()
    spec=json.loads(mraw)
    if not isinstance(spec,dict) or set(spec)!={"selected_astrology"}:
        p.error("manifest must contain only selected_astrology")
    raw=source.read_bytes()
    person=json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source), ASTRO_LAT=str(person["lat"]),
                      ASTRO_LON=str(person["lon"]), ASTRO_TZ=person["tz"])
    sys.path.insert(0,str(HERE))
    with tempfile.TemporaryDirectory(prefix="frozen-transfer-") as cache:
        os.environ["ASTRO_CACHE"]=cache
        from base import JD, REF, IDX, ND
        from techniques import chart_of, swe, FL
        from range_alerts import all_methods
        from intervals import normalize_windows
        if len(JD)!=ND or not np.isfinite(JD).all() or np.any(np.diff(JD)<=0):
            raise RuntimeError("common daily grid mismatch")
        if ND<3:
            raise ValueError("at least three horizon days required")
        windows=normalize_windows(person.get("ranges") or person["events"],IDX,ND)
        groups, legacy=select_groups(all_methods(),spec["selected_astrology"])
        roster=[name for names in groups.values() for name in names]
        n=2 if a.smoke else DECOYS
        rng=np.random.default_rng(DECOY_SEED)
        times=[REF]+[REF+timedelta(days=float(rng.uniform(-730.5,730.5)),
                                  minutes=float(rng.uniform(0,1440))) for _ in range(n)]
        shifts=np.sort(np.random.default_rng(SHIFT_SEED).choice(np.arange(1,ND),
                      size=min(ND-1,SHIFT_COUNT),replace=False))
        rows=[]
        for i,moment in enumerate(times):
            chart=chart_of(moment)
            row={}
            g=rates=None
            for name in roster:
                if name in legacy:
                    curve=legacy[name][1](chart)
                else:
                    if g is None:
                        g=geometry_arcs(chart["ra"],chart["dec"],chart["plon"],
                            armc=chart["armc"],geographic_latitude=chart["lat"],
                            obliquity=chart["eps"],fortune=chart["fortune"])
                        bj=chart["bj"]
                        ra_next=swe.calc_ut(bj+1,swe.SUN,FL|swe.FLG_EQUATORIAL)[0][0]
                        rates=rate_candidates(chart["pts"]["Sun"],chart["ra"][0],ra_next)
                    _,geom,key=name.split("/")
                    arcs=g[geom]["arcs"]
                    rate=rates[key]
                    curve=None if arcs is None or rate is None else activation_curve(arcs,bj,JD,rate)/EXPECTED[geom]
                cell=rank_curve(curve,windows,shifts)
                if i:
                    cell.pop("shift_ranks",None)
                row[name]=cell
            rows.append(row)
            if i and i%50==0:
                print(f"Processed {i+1} chart rows",flush=True)
        record={"protocol":"frozen-cross-person-transfer-rank-v1",
                "fixture":"invented_smoke" if a.smoke else "authorized_external_input",
                "source_sha256":hashlib.sha256(raw).hexdigest(),
                "manifest_sha256":hashlib.sha256(mraw).hexdigest(),
                "n_decoys":n,"n_events":len(windows),"n_days":ND,
                "n_shifts":len(shifts),"decoy_seed":DECOY_SEED,"shift_seed":SHIFT_SEED,
                "shift_indices":shifts.tolist(),"groups":groups,
                "summary":compare_ranks(rows,groups),"rows":rows}
        with output.open("x") as stream:
            json.dump(record,stream,indent=2,sort_keys=True,allow_nan=False)
            stream.write("\n")
        print(f"Completed {len(rows)} chart rows × {len(roster)} arms; output saved.",flush=True)


if __name__=="__main__":
    main()
