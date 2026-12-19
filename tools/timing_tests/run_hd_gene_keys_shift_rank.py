"""Separate exploratory Human Design transit mechanics and Gene Keys Pulse rank runner."""
from __future__ import annotations
import argparse,hashlib,json,os,sys,tempfile
from datetime import timedelta
from pathlib import Path
import numpy as np
from .cross_family_shift_rank import rank_curve,compare_ranks
from .run_lilly_key_comparison import DECOYS,DECOY_SEED,SHIFT_COUNT,SHIFT_SEED

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    inp=parser.add_mutually_exclusive_group(required=True)
    inp.add_argument("--smoke",action="store_true")
    inp.add_argument("--person",type=Path)
    parser.add_argument("--output",required=True,type=Path)
    args=parser.parse_args()
    source=(HERE/"example_person.json" if args.smoke else args.person).resolve(strict=True)
    out=args.output.resolve()
    if out.exists() or out.is_relative_to(ROOT) or source==out or (not args.smoke and source.is_relative_to(ROOT)):
        parser.error("distinct external input/output paths required")
    raw=source.read_bytes();p=json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source),ASTRO_LAT=str(p["lat"]),ASTRO_LON=str(p["lon"]),ASTRO_TZ=p["tz"])
    sys.path.insert(0,str(HERE))
    with tempfile.TemporaryDirectory(prefix="hd-gk-rank-") as cache:
        os.environ["ASTRO_CACHE"]=cache
        from base import DAYS,JD,REF,IDX,ND,jd_of
        from techniques import chart_of,rawlon,swe
        from .hd_gene_keys_comparison import hd_curves,pulse_curves,roster
        from techniques import TGATE,POS,bi,natal,longitude_to_gate_line
        from hdmatch.chart.bodygraph import CHANNELS,Center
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
        shifts=np.sort(np.random.default_rng(SHIFT_SEED).choice(np.arange(1,ND),
                              size=min(ND-1,SHIFT_COUNT),replace=False))
        controls={};sky=[];chartctrl=[]
        for name,family,_,fn in all_methods():
            key="legacy/"+name
            if family=="sky only" or name=="Control: weekend":sky.append(key);controls[key]=fn
            elif family=="controls":chartctrl.append(key);controls[key]=fn
        if (len(chartctrl),len(sky))!=(3,8):raise RuntimeError("control mismatch")
        centers=tuple(Center)
        channels=tuple((c.gate_a,c.gate_b,c.center_a,c.center_b) for c in CHANNELS)
        allids=roster(centers)
        groups={"hd_gene_keys_all":allids,
                "hd_overlay":[k for k in allids if k.startswith("hd_overlay/")],
                "gene_keys_pulse":[k for k in allids if k.startswith("gene_keys_pulse/")],
                "birth_date_controls":chartctrl,"sky_calendar_controls":sky}
        solar=[longitude_to_gate_line(float(x)) for x in POS[:,bi["Sun"]]]
        g=np.array([x.gate for x in solar]);l=np.array([x.line for x in solar])
        if not np.array_equal(g,TGATE[:,0]):raise RuntimeError("Sun gate coordinate mismatch")
        rows=[]
        for i,t in enumerate(times):
            c=chart_of(t)
            if t>min(DAYS):
                curves=dict.fromkeys(allids)
            else:
                hd=natal(t)["hd"]
                curves=hd_curves(hd["gates"],TGATE,channels,centers)
                curves.update(pulse_curves(hd["activations"],g,l))
            if set(curves)!=set(allids):raise RuntimeError("roster mismatch")
            curves.update({k:fn(c) for k,fn in controls.items()})
            rank_cache={}
            row={}
            for k,v in curves.items():
                key=None if v is None else np.asarray(v,dtype=np.float64).tobytes()
                if key not in rank_cache:rank_cache[key]=rank_curve(v,windows,shifts)
                row[k]=dict(rank_cache[key])
            if i:
                for v in row.values():v.pop("shift_ranks",None)
            rows.append(row)
        summary=compare_ranks(rows,groups)
        record={"protocol":"hd-gene-keys-transit-shift-rank-v1","fixture":"invented_smoke" if args.smoke else "authorized_external_input",
                "source_sha256":hashlib.sha256(raw).hexdigest(),"n_decoys":n,"n_events":len(windows),"n_days":ND,
                "n_shifts":len(shifts),"decoy_seed":DECOY_SEED,"shift_seed":SHIFT_SEED,"shift_indices":shifts.tolist(),
                "groups":groups,"rows":rows,"summary":summary}
        with out.open("x") as f:json.dump(record,f,indent=2,sort_keys=True,allow_nan=False);f.write("\n")
        print(json.dumps({"charts":len(rows),"columns":len(rows[0]),"groups":{k:len(v["complete"]) for k,v in summary["groups"].items()}},indent=2))

if __name__=="__main__":main()
