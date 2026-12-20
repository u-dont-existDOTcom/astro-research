"""Common-controls runner for independently registered timing families."""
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
    parser.add_argument("--family",choices=("bazi","hdlife","calendar","biruni_fraction","conditional","twilight","mansion","ptolemy","short"),required=True)
    args=parser.parse_args()
    source=(HERE/"example_person.json" if args.smoke else args.person).resolve(strict=True)
    out=args.output.resolve()
    if out.exists() or out.is_relative_to(ROOT) or source==out or (not args.smoke and source.is_relative_to(ROOT)):
        parser.error("distinct external input/output paths required")
    raw=source.read_bytes();p=json.loads(raw)
    os.environ.update(ASTRO_PERSON=str(source),ASTRO_LAT=str(p["lat"]),ASTRO_LON=str(p["lon"]),ASTRO_TZ=p["tz"])
    sys.path.insert(0,str(HERE))
    with tempfile.TemporaryDirectory(prefix="cycle-rank-") as cache:
        os.environ["ASTRO_CACHE"]=cache
        from base import DAYS,JD,REF,IDX,ND,jd_of
        from techniques import chart_of
        from astro_engine import lon,BODIES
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
        receipts=None
        details=None
        if args.family=="bazi":
            from .bazi_fortune_cycles import curves as generate,roster
            from techniques import YSTEM,YBR
            allids=list(roster())
            groups={arm:[k for k in allids if k.startswith("bazi/"+arm+"/")]
                    for arm in ("da","xiao","tai_sui")}
            def evaluate(c):
                return generate(c,p.get("sex"),JD,(YSTEM,YBR),lambda j:lon(j,BODIES["Sun"]),jd_of)
        elif args.family=="hdlife":
            from .hd_life_cycles import build_engine,roster
            allids=roster()
            groups={arm:[k for k in allids if k.startswith(arm+"/")] for arm in ("hd_return","hd_cycle")}
            evaluate,receipts=build_engine(times,JD,edges)
        elif args.family=="calendar":
            from .calendar_cycles import build_engine,roster
            from astro_engine import maya
            from .calendar_cycles import day_sign
            allids=roster()
            groups={arm:[k for k in allids if k.startswith(arm+"/")] for arm in ("maya","numerology")}
            evaluate=build_engine([j.date() for j in DAYS])
            for d in DAYS:
                w=maya(d.year,d.month,d.day)
                if day_sign(d.date())[:2]!=(w["number"],w["sign_index"]):
                    raise RuntimeError("day-sign anchor mismatch")
        elif args.family=="biruni_fraction":
            from .albiruni_civil_exposure import curves as generate,roster
            from .albiruni_revolutions import solar_return_offsets
            from techniques import rawlon,swe
            allids=roster()
            small=[k for k in allids if "/subperiod_sign_lord/" in k]
            short=[k for k in allids if "/daily_sign/" in k or "/weekly_sign/" in k]
            groups={"subperiod_fraction":small,"week_day_fraction":short,
                    "long_fraction":[k for k in allids if k not in small+short]}
            def evaluate(c):
                bj=c["bj"]
                rr=solar_return_offsets(bj,max(0.,float(edges[-1]-bj)),lambda j:rawlon(j,swe.SUN))
                return generate(c["asc"],edges-bj,returns=rr)
        elif args.family=="conditional":
            from .conditional_periods import SYSTEMS,roster,context,evaluate as generate
            from .bphs_kalachakra_time_balance import find_moon_crossings
            from techniques import rawlon,swe
            allids=roster()
            groups={arm:[k for k in allids if k.split("/")[1]==arm] for arm in SYSTEMS}
            eligibility=[]
            def evaluate(c):
                bj=c["bj"]
                ayan=swe.get_ayanamsa_ut(bj)
                sid={p:(c["pts"][p]-ayan)%360 for p in ("Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn")}
                sid["ASC"]=(c["asc"]-ayan)%360
                crossings=find_moon_crossings(lambda j:(rawlon(j,swe.MOON)-swe.get_ayanamsa_ut(j))%360,bj)
                signals,flags=generate(context(sid,bool(c["night"])),sid["Moon"],crossings,JD-bj)
                eligibility.append(flags)
                return signals
        elif args.family=="twilight":
            from . import twilight
            from techniques import swe
            allids=twilight.roster()
            groups={arm:[k for k in allids if k.split("/")[1]==arm] for arm in twilight.FAMILIES}
            details=[]
            def evaluate(c):
                bj=c["bj"]
                ayan=swe.get_ayanamsa_ut(bj)
                sid={k:(c["pts"][k]-ayan)%360 for k in ("Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn")}
                sid["ASC"]=(c["asc"]-ayan)%360
                bounds=twilight.brackets(bj,float(p["lat"]),float(p["lon"]))
                signals,info=twilight.evaluate(bj,JD-bj,sid,bounds)
                details.append(info)
                return signals
        elif args.family=="mansion":
            from . import mansion,twilight
            from .vedic_period_comparison import ashtottari_gates
            from .conditional_periods import divisions
            from techniques import rawlon,swe
            allids=mansion.roster()
            groups={arm:[k for k in allids if k.split("/")[1]==arm]
                    for arm in ("sixty","thirty_six","ashtottari")}
            details=[]
            def evaluate(c):
                bj=c["bj"]
                ayan=swe.get_ayanamsa_ut(bj)
                sid={k:(c["pts"][k]-ayan)%360 for k in ("Sun","Moon","Mercury","Venus","Mars","Jupiter","Saturn")}
                sid["ASC"]=(c["asc"]-ayan)%360
                sid["North Node"]=(rawlon(bj,swe.TRUE_NODE)-ayan)%360
                bounds=twilight.brackets(bj,float(p["lat"]),float(p["lon"]))
                ok=ashtottari_gates(sid,bool(c["night"]))
                half=divisions(sid["ASC"])[1]
                def moon_at(j):
                    return (rawlon(j,swe.MOON)-swe.get_ayanamsa_ut(j))%360
                signals,info=mansion.evaluate(c,JD-bj,sid,moon_at,bounds,ok,half)
                details.append(info)
                return signals
        elif args.family=="ptolemy":
            from . import ptolemy_clocks as pt
            from .albiruni_revolutions import solar_return_offsets
            from base import BODY,POS
            from techniques import rawlon,swe
            allids=pt.roster()
            groups={arm:[k for k in allids if k.split("/")[1]==arm] for arm in pt.PLACES}
            sky_grid=pt.sky_signs({planet:POS[:,i] for i,planet in enumerate(BODY)})
            def evaluate(c):
                bj=c["bj"]
                rr=solar_return_offsets(bj,max(0.,float(JD[-1]-bj)),lambda j:rawlon(j,swe.SUN))
                return pt.curves(c,JD-bj,sky_grid,returns=rr)
        elif args.family=="short":
            from .short import build_engine
            from techniques import YBR,MBR,DBR,TGATE,natal,rawlon,swe
            bodies={"moon":swe.MOON,"sun":swe.SUN}
            groups,evaluate=build_engine(edges,JD,(YBR,MBR,DBR),TGATE,
                lambda body,t:rawlon(t,bodies[body]),natal)
            allids=sum(groups.values(),[])
        else:
            raise AssertionError("unregistered family")
        if len(allids)!=len(set(allids)) or sorted(sum(groups.values(),[]))!=sorted(allids):
            raise RuntimeError("roster partition mismatch")
        groups.update({args.family+"_all":allids,
                       "birth_date_controls":chartctrl,"sky_calendar_controls":sky})
        rows=[]
        for i,t in enumerate(times):
            c=chart_of(t)
            curves=evaluate(c)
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
        if len(rows)!=n+1 or any(rows[0][k]["rank"]!=r[k]["rank"] for r in rows for k in sky):
            raise RuntimeError("chart count or sky invariant mismatch")
        summary=compare_ranks(rows,groups)
        record={"protocol":args.family+"-cycles-shift-rank-v1","fixture":"invented_smoke" if args.smoke else "authorized_external_input",
                "source_sha256":hashlib.sha256(raw).hexdigest(),"n_decoys":n,"n_events":len(windows),"n_days":ND,
                "n_shifts":len(shifts),"decoy_seed":DECOY_SEED,"shift_seed":SHIFT_SEED,"shift_indices":shifts.tolist(),
                "groups":groups,"rows":rows,"summary":summary}
        if args.family=="conditional":
            if len(eligibility)!=len(rows):
                raise RuntimeError("eligibility receipt mismatch")
            record["eligibility"]=eligibility
        if details is not None:
            if len(details)!=len(rows):
                raise RuntimeError("timing detail mismatch")
            record["timing_details"]=details
        if receipts is not None:
            if len(receipts)!=len(rows):
                raise RuntimeError("incomplete return pass receipts")
            record["cycle_pass_days_since_birth"]=receipts
        if type(record["n_decoys"]) is not int or record["n_decoys"]!=len(rows)-1:
            raise RuntimeError("invalid decoy-count receipt")
        with out.open("x") as f:json.dump(record,f,indent=2,sort_keys=True,allow_nan=False);f.write("\n")
        print(json.dumps({"charts":len(rows),"columns":len(rows[0]),"groups":{k:len(v["complete"]) for k,v in summary["groups"].items()}},indent=2))

if __name__=="__main__":main()
