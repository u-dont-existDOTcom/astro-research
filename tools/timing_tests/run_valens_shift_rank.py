"""Run the additional Valens roster against the same alternative-chart/shift controls.

Never replaces the historical 150-column benchmark. Private inputs and output
must be outside this public repository. Synthetic smoke uses 16 alternatives.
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
from .valens_exposure import (chart_curves, roster, groups, previous_syzygy,
                               critodemus_curves,critodemus_roster)
from .valens_time_lords import PLANETS
from .run_lilly_key_comparison import DECOYS, DECOY_SEED, SHIFT_COUNT, SHIFT_SEED

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    inp=p.add_mutually_exclusive_group(required=True)
    inp.add_argument("--person",type=Path)
    inp.add_argument("--smoke",action="store_true")
    p.add_argument("--output",required=True,type=Path)
    p.add_argument("--include-critodemus",action="store_true",
                   help="explicit expanded v2 roster; frozen v1 is unchanged")
    a=p.parse_args()
    source=(HERE/"example_person.json" if a.smoke else a.person).resolve(strict=True)
    output=a.output.resolve()
    if (output.exists() or output.is_relative_to(ROOT) or source==output
            or (not a.smoke and source.is_relative_to(ROOT))):
        p.error("authorized external input and distinct new output outside public repository required")
    raw=source.read_bytes()
    person=json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source),ASTRO_LAT=str(person["lat"]),
                      ASTRO_LON=str(person["lon"]),ASTRO_TZ=person["tz"])
    sys.path.insert(0,str(HERE))
    with tempfile.TemporaryDirectory(prefix="valens-rank-") as cache:
        os.environ["ASTRO_CACHE"]=cache
        from base import DAYS, REF, IDX, ND, jd_of
        from techniques import chart_of, rawlon, swe
        from range_alerts import all_methods
        from intervals import normalize_windows
        # Local day bins use actual elapsed UTC lengths rather than assuming
        # every civil day has exactly 24 hours at a DST transition.
        civil=[d.replace(hour=0,minute=0,second=0,microsecond=0) for d in DAYS]
        civil.append(civil[-1]+timedelta(days=1))
        edges=np.asarray([jd_of(d) for d in civil],dtype=float)
        if len(edges)!=ND+1 or ND<3 or not np.isfinite(edges).all() or np.any(np.diff(edges)<=0):
            raise ValueError("invalid civil-day grid")
        windows=normalize_windows(person.get("ranges") or person["events"],IDX,ND)
        control={}
        chart_ids=[]
        sky_ids=[]
        registry=all_methods()
        for name,family,_,fn in registry:
            key="legacy/"+name
            if family=="sky only" or name=="Control: weekend":
                sky_ids.append(key);control[key]=fn
            elif family=="controls":
                chart_ids.append(key);control[key]=fn
        if (len(chart_ids),len(sky_ids))!=(3,8):
            raise RuntimeError("legacy controls differ from frozen roster")
        allgroups=groups()|{"birth_date_controls":chart_ids,"sky_calendar_controls":sky_ids}
        if a.include_critodemus:
            allgroups["critodemus"]=critodemus_roster()
            allgroups["expanded_valens_and_critodemus"]=roster()+critodemus_roster()
        n=16 if a.smoke else DECOYS
        rng=np.random.default_rng(DECOY_SEED)
        times=[REF]+[REF+timedelta(days=float(rng.uniform(-730.5,730.5)),
                                  minutes=float(rng.uniform(0,1440))) for _ in range(n)]
        shifts=np.sort(np.random.default_rng(SHIFT_SEED).choice(np.arange(1,ND),
                         size=min(ND-1,SHIFT_COUNT),replace=False))
        rows=[]
        phase_unavailable=0
        for i,t in enumerate(times):
            chart=chart_of(t)
            try:
                phase=previous_syzygy(chart["bj"],lambda jd:(rawlon(jd,swe.SUN),rawlon(jd,swe.MOON)))
            except ValueError:
                phase=None
                phase_unavailable+=1
            curves=chart_curves({p:chart["pts"][p] for p in PLANETS},ascendant=chart["asc"],
                                day_birth=not bool(chart["night"]),elapsed_edges=edges-chart["bj"],
                                syzygy_longitude=None if phase is None else phase[2])
            if set(curves)!=set(roster()):
                raise RuntimeError("Valens roster mismatch")
            if a.include_critodemus:
                curves.update(critodemus_curves({p:chart["pts"][p] for p in PLANETS},edges-chart["bj"]))
            curves.update({key:fn(chart) for key,fn in control.items()})
            row={key:rank_curve(v,windows,shifts) for key,v in curves.items()}
            if i:
                for cell in row.values(): cell.pop("shift_ranks",None)
            rows.append(row)
        result=compare_ranks(rows,allgroups)
        payload={"protocol":"valens-shift-rank-v2-critodemus" if a.include_critodemus else "valens-shift-rank-v1",
                 "fixture":"invented_smoke" if a.smoke else "authorized_external_input",
                 "source_sha256":hashlib.sha256(raw).hexdigest(),
                 "n_decoys":n,"n_events":len(windows),"n_days":ND,"n_shifts":len(shifts),
                 "decoy_seed":DECOY_SEED,"shift_seed":SHIFT_SEED,"shift_indices":shifts.tolist(),
                 "phase_unavailable":phase_unavailable,"groups":allgroups,"summary":result,"rows":rows}
        with output.open("x",encoding="utf-8") as f:
            json.dump(payload,f,indent=2,sort_keys=True,allow_nan=False)
            f.write("\n")
        print(json.dumps({"completed":True,"n_charts":len(rows),"n_arms":len(rows[0]),
                          "phase_unavailable":phase_unavailable,
                          "groups":{k:{"declared":v["declared"],"complete":len(v["complete"])}
                                    for k,v in result["groups"].items()}},indent=2))

if __name__=="__main__":
    main()
