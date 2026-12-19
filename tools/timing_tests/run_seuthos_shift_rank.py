"""Separate exploratory Seuthos/Hermes sampled coordinate rank runner."""
from __future__ import annotations
import argparse,hashlib,json,os,sys,tempfile
from datetime import timedelta
from pathlib import Path
import numpy as np
from .cross_family_shift_rank import rank_curve,compare_ranks
from .valens_seuthos_grid import sampled_chart_curves,coordinate_roster,SIGNALS,phase_sequence,phase_offset_entries
from .run_lilly_key_comparison import DECOYS,DECOY_SEED,SHIFT_COUNT,SHIFT_SEED
from .valens_annual_distribution import distribution_curves,distribution_roster
from .valens_time_lords import PLANETS

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PHASE_IDS=("seuthos/phase/lag_after_phase","seuthos/phase/lead_before_phase")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    inp=parser.add_mutually_exclusive_group(required=True)
    inp.add_argument("--smoke",action="store_true")
    inp.add_argument("--person",type=Path)
    parser.add_argument("--output",required=True,type=Path)
    parser.add_argument("--include-iv30",action="store_true",help="explicit expanded v2 roster; leave v1 unchanged")
    args=parser.parse_args()
    source=(HERE/"example_person.json" if args.smoke else args.person).resolve(strict=True)
    out=args.output.resolve()
    if out.exists() or out.is_relative_to(ROOT) or source==out or (not args.smoke and source.is_relative_to(ROOT)):
        parser.error("distinct external input/output paths required")
    raw=source.read_bytes();p=json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source),ASTRO_LAT=str(p["lat"]),ASTRO_LON=str(p["lon"]),ASTRO_TZ=p["tz"])
    sys.path.insert(0,str(HERE))
    with tempfile.TemporaryDirectory(prefix="seuthos-rank-") as cache:
        os.environ["ASTRO_CACHE"]=cache
        from base import DAYS,JD,REF,IDX,ND,POS,BODY,jd_of
        from techniques import chart_of,rawlon,swe
        from range_alerts import all_methods
        from intervals import normalize_windows
        windows=normalize_windows(p.get("ranges") or p["events"],IDX,ND)
        civil=[d.replace(hour=0,minute=0,second=0,microsecond=0) for d in DAYS]
        civil.append(civil[-1]+timedelta(days=1))
        edges=np.array([jd_of(d) for d in civil])
        if ND<3 or not np.isfinite(edges).all() or np.any(np.diff(edges)<=0):
            raise RuntimeError("invalid civil bins")
        n=2 if args.smoke else DECOYS
        rng=np.random.default_rng(DECOY_SEED)
        times=[REF]+[REF+timedelta(days=float(rng.uniform(-730.5,730.5)),
                          minutes=float(rng.uniform(0,1440))) for _ in range(n)]
        births=[jd_of(t) for t in times]
        shifts=np.sort(np.random.default_rng(SHIFT_SEED).choice(np.arange(1,ND),
                              size=min(ND-1,SHIFT_COUNT),replace=False))
        phases=phase_sequence(min(edges[0],min(births))-40,edges[-1]+40,
                             lambda jd:(rawlon(jd,swe.SUN),rawlon(jd,swe.MOON)))
        roots=np.array([t for t,_ in phases])
        controls={};sky=[];chartctrl=[]
        for name,family,_,fn in all_methods():
            key="legacy/"+name
            if family=="sky only" or name=="Control: weekend":sky.append(key);controls[key]=fn
            elif family=="controls":chartctrl.append(key);controls[key]=fn
        if (len(chartctrl),len(sky))!=(3,8):raise RuntimeError("control mismatch")
        ids=[f"{x}/{s}" for x in coordinate_roster() for s in SIGNALS]
        groups={"sampled_coordinates":ids,"annual":[k for k in ids if "/annual/" in k],
                "monthly":[k for k in ids if "/monthly/" in k],"daily":[k for k in ids if "/daily/" in k],
                "phase_offsets":list(PHASE_IDS),"all_seuthos":ids+list(PHASE_IDS),
                "birth_date_controls":chartctrl,"sky_calendar_controls":sky}
        allids=ids+list(PHASE_IDS)
        if args.include_iv30:
            groups["iv30_annual_distribution"]=distribution_roster()
            allids=allids+distribution_roster()
            groups["expanded_seuthos_iv30"]=allids
        rows=[]
        for i,t in enumerate(times):
            c=chart_of(t);bj=c["bj"]
            if edges[0]<bj:curves=dict.fromkeys(ids+list(PHASE_IDS))
            else:
                curves=sampled_chart_curves(JD-bj,POS[:,BODY.index("Sun")],POS[:,BODY.index("Moon")],
                    day_birth=not bool(c["night"]),sun=c["pts"]["Sun"],moon=c["pts"]["Moon"],
                    asc=c["asc"],mc=c["mc"],fortune=c["fortune"])
                before=roots[np.searchsorted(roots,bj,side="right")-1]
                after=roots[np.searchsorted(roots,bj,side="left")]
                phase=phase_offset_entries(edges,roots,birth_day=bj,anchor_before=before,anchor_after=after)
                curves.update({"seuthos/phase/"+k:v for k,v in phase.items()})
            if args.include_iv30:
                curves.update(distribution_curves({k:c["pts"][k] for k in PLANETS},c["asc"],edges-bj))
            if set(curves)!=set(allids):raise RuntimeError("roster mismatch")
            curves.update({k:fn(c) for k,fn in controls.items()})
            row={k:rank_curve(v,windows,shifts) for k,v in curves.items()}
            if i:
                for v in row.values():v.pop("shift_ranks",None)
            rows.append(row)
        summary=compare_ranks(rows,groups)
        record={"protocol":"seuthos-sampled-shift-rank-v2-iv30" if args.include_iv30 else "seuthos-sampled-shift-rank-v1","fixture":"invented_smoke" if args.smoke else "authorized_external_input",
                "source_sha256":hashlib.sha256(raw).hexdigest(),"n_decoys":n,"n_events":len(windows),"n_days":ND,
                "n_shifts":len(shifts),"decoy_seed":DECOY_SEED,"shift_seed":SHIFT_SEED,"shift_indices":shifts.tolist(),
                "groups":groups,"rows":rows,"summary":summary}
        with out.open("x") as f:json.dump(record,f,indent=2,sort_keys=True,allow_nan=False);f.write("\n")
        print(json.dumps({"charts":len(rows),"columns":len(rows[0]),"groups":{k:len(v["complete"]) for k,v in summary["groups"].items()}},indent=2))

if __name__=="__main__":main()
