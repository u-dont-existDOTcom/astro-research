"""Public, invented-coordinate Phaladeepika integration regression.

The fixed pilot runner reads only its versioned public specification.
It does not accept participant records, event histories or personal charts.
The composition is experimental: do not claim that the source uniquely
requires conjunction of period and transit themes or that it predicts events.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime,timedelta
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
import argparse
import csv
import hashlib
import json
import math
import random

import numpy as np

from bphs_planetary_friendship import PLANETS
from bphs_sudarshana_entry import MoiraEntryProvider
from phaladeepika_chart_bridge import frame_match,natal_facts
from phaladeepika_nakshatra_nisarga import (
    Balance,CLOCKS,angular_star,shifted_periods,vim_children,
)
from phaladeepika_outcome_topics import bind_periods
from phaladeepika_house_lords import house_rules,bind_major_periods
from phaladeepika_gochara import assess
from phaladeepika_ashtakavarga import raw_points,kaksha
from phaladeepika_yoga import combustion

SPEC_PATH=Path(__file__).with_name("phaladeepika_integrated_pilot_spec.json")
SPEC=json.loads(SPEC_PATH.read_text())
TOPICS=tuple(tuple(t) for t in SPEC["topics"])
ENDPOINTS=tuple(SPEC["endpoints"]["conditions"])
HORIZON=SPEC["fixture"]["horizon_days"]
MODES=tuple(m["id"] for m in SPEC["transit_grid"]["modes"])
G=SPEC["period_grid"]
FAMILIES=tuple(SPEC["families"])
PLANTED_ID="pair_transit/janma/angular_fraction/savana_360/first_adverse/kapoor_base/raw_topics"
N_TOPICS=len(TOPICS)


@dataclass(frozen=True)
class Segment:
    start: Fraction
    end: Fraction
    lord: str
    definite: frozenset[tuple[str,str]]
    possible: frozenset[tuple[str,str]]

    def __post_init__(self):
        if not isinstance(self.start,Fraction) or not isinstance(self.end,Fraction):
            raise ValueError("exact rational boundaries required")
        if not self.start<self.end or not self.definite<=self.possible:
            raise ValueError("invalid segment")


@dataclass(frozen=True)
class Exposure:
    # 2 endpoints x n days x topic count, with true union by day.
    daily: np.ndarray
    union: np.ndarray
    structural_uncovered_days: float=0.0

    def check(self):
        d,u=self.daily,self.union
        if d.ndim!=3 or d.shape[0]!=2 or d.shape[2]!=N_TOPICS or u.shape!=d.shape[:2]:
            raise ValueError("invalid exposure dimensions")
        if not np.isfinite(d).all() or not np.isfinite(u).all():
            raise ValueError("nonfinite exposure")
        if np.any(d<-1e-10) or np.any(d>1+1e-10) or np.any(u<-1e-10) or np.any(u>1+1e-10):
            raise ValueError("exposure outside [0,1]")
        if np.any(d[0]>d[1]+1e-10) or np.any(u[0]>u[1]+1e-10):
            raise ValueError("inverted uncertainty bounds")
        if np.any(d>u[:,:,None]+1e-10) or np.any(u>d.sum(axis=2)+1e-10):
            raise ValueError("union inconsistent with topical exposure")
        if not 0<=self.structural_uncovered_days<=d.shape[1]+1e-9:
            raise ValueError("invalid structural coverage")
        return self


def _topics(rows):
    return frozenset((t.domain,t.direction) for row in rows for t in row.topics)


def project_bindings(periods, bindings, *, clock, n_days):
    """Bind each visible occurrence and project the full parent-derived axis."""
    if clock not in CLOCKS or type(n_days) is not int or n_days<1:
        raise ValueError("invalid clock/horizon")
    by_path={}
    for p in periods:
        by_path[p.path]=p.lord
        by_path.update({c.path:c.lord for c in vim_children(p)})
    width=CLOCKS[clock]
    result=[];cursor=Fraction(0)
    for b in bindings:
        start=max(Fraction(0),b.start*width)
        end=min(Fraction(n_days),b.end*width)
        if end<=start:continue
        if start!=cursor or b.path not in by_path:
            raise ValueError("nonpartition or unknown occurrence")
        definite=_topics(b.active)
        result.append(Segment(start,end,by_path[b.path],definite,definite|_topics(b.unresolved)))
        cursor=end
    if cursor!=n_days:raise ValueError("incomplete period horizon")
    return tuple(result)


def integrate(segments, n_days, *, transit=None):
    """Intersect exact period intervals with sampled cells without rounding.

    transit maps each admitted classical lord to Boolean [day, topic] rows.
    Missing node transit coverage is recorded, not silently inferred.
    The same day may straddle two period lords with different topic sets;
    union exposure is computed within each disjoint slice, not max/sum of
    per-topic daily totals.
    """
    if type(n_days) is not int or n_days<1:raise ValueError("invalid horizon")
    if transit is not None:
        if set(transit)!=set(PLANETS) or any(
            v.shape!=(n_days,N_TOPICS) or v.dtype!=np.bool_ for v in transit.values()):
            raise ValueError("exact classical Boolean masks required")
    d=np.zeros((2,n_days,N_TOPICS));u=np.zeros((2,n_days));cursor=Fraction(0)
    missing=Fraction(0)
    for s in segments:
        if s.start!=cursor or s.end>n_days:
            raise ValueError("segments must partition the horizon")
        cursor=s.end
        if transit is not None and s.lord not in transit:
            missing+=s.end-s.start
            continue
        lo=math.floor(s.start);hi=math.ceil(s.end)
        weights=np.ones(hi-lo)
        weights[0]=float(min(s.end,Fraction(lo+1))-s.start)
        if hi-lo>1:weights[-1]=float(s.end-Fraction(hi-1))
        for e,topics in enumerate((s.definite,s.possible)):
            matches=np.array([t in topics for t in TOPICS],dtype=bool)
            if transit is None:
                mask=np.broadcast_to(matches,(hi-lo,N_TOPICS))
            else:mask=transit[s.lord][lo:hi]&matches
            d[e,lo:hi]+=weights[:,None]*mask
            u[e,lo:hi]+=weights*mask.any(axis=1)
    if cursor!=n_days:raise ValueError("missing period segments")
    return Exposure(d,u,float(missing)).check()


def transit_only(masks):
    row=np.logical_or.reduce([masks[p] for p in PLANETS])
    d=np.stack((row,row)).astype(float)
    u=d.astype(bool).any(axis=2).astype(float)
    return Exposure(d,u).check()


def transit_masks(natal, samples):
    """Six declared modes over the same snapshots and source topics."""
    n=len(samples);signs=natal.signs();lagna=int(natal.lagna_longitude//30)
    points={m["bav_table"]:raw_points({p:signs[p] for p in PLANETS},lagna,
                 witness=m["bav_table"])
            for m in SPEC["transit_grid"]["modes"] if m["bav_table"]}
    result={m:{p:np.zeros((n,N_TOPICS),dtype=bool) for p in PLANETS} for m in MODES}
    for i,s in enumerate(samples):
        frame_match(natal,s)
        if s.instant!=natal.instant+timedelta(days=i):
            raise ValueError("sample misaligned with artificial origin")
        for p in PLANETS:
            longitude=s.longitudes[p]
            a=assess(p,natal_moon_sign=signs["Moon"],longitudes=s.longitudes,
                     table_policy="sastri_complete",blocker_policy="seven_classical",
                     node_policy="unmapped",phase_policy="26.25_third",ketu_policy="unmapped")
            if a.row is None or a.third_gate is None or a.basic_favourable is None or a.admitted_favourable is None:
                raise ValueError("incomplete classical transit state in this bounded grid")
            raw={(t.domain,t.direction) for t in a.row.topics}
            for j,t in enumerate(TOPICS):
                if t not in raw:continue
                result["raw_topics"][p][i,j]=True
                # For adverse topics, a positive gate's failure never creates
                # a tag; the source row must already contain that adverse tag.
                compatible=a.admitted_favourable if t[1]=="favourable" else a.third_gate
                if not compatible:continue
                result["phase_vedha"][p][i,j]=True
                for m in SPEC["transit_grid"]["modes"][2:]:
                    r=points[m["bav_table"]][p]
                    k=kaksha(r,longitude)
                    result[m["id"]][p][i,j]=(
                        t[1]!="favourable" or (r.counts[k.sign]>4 and k.point_contributed))
    return result


def _periods(natal,seed,balance):
    star,elapsed=angular_star(natal.longitudes["Moon"])
    fraction=1-elapsed if balance=="angular_fraction" else Fraction(1)
    return shifted_periods(star,seed,Balance(balance,fraction),count=9)


def _pair_segments(natal,seed,balance,clock,school,witness,n):
    periods=_periods(natal,seed,balance)
    rows=bind_periods(periods,family="pair",major_reading=G["major_readings"][0],
                     school_41=school,source_variant=witness,
                     rahu_15=G["rahu_15_readings"][0],facts={})
    return project_bindings(periods,rows,clock=clock,n_days=n)


def candidates(natal,masks,n):
    """Generate each declared arm; preserve aliases, no fit-dependent pruning."""
    cb={p:combustion(p,natal.longitudes[p],natal.longitudes["Sun"],retrograde=None,
                     convention="kapoor_note_inclusive") for p in PLANETS}
    lagna,facts=natal_facts(natal,strengths={},retrogrades={},combustions=cb,
                          friendship="natural",direction="lord_to_sign_owner")
    house_tables={(w,g):house_rules(lagna,facts,{},witness=w,gate=g)
                  for w,g in product(G["house_witnesses"],G["house_gates"])}
    for mode in MODES:yield "transit/"+mode,transit_only(masks[mode])
    for seed,balance,clock in product(G["seeds"],G["balances"],G["clocks"]):
        suffix="/".join((seed,balance,clock));periods=_periods(natal,seed,balance)
        for read,rahu in product(G["major_readings"],G["rahu_15_readings"]):
            rows=bind_periods(periods,family="major",major_reading=read,
                  school_41=G["pair_schools"][0],source_variant=G["pair_witnesses"][0],
                  rahu_15=rahu,facts={})
            seg=project_bindings(periods,rows,clock=clock,n_days=n)
            yield "/".join(("major",suffix,read,rahu)),integrate(seg,n)
        for (w,g),table in house_tables.items():
            seg=project_bindings(periods,bind_major_periods(periods,table),clock=clock,n_days=n)
            yield "/".join(("house",suffix,w,g)),integrate(seg,n)
        for school,witness in product(G["pair_schools"],G["pair_witnesses"]):
            seg=_pair_segments(natal,seed,balance,clock,school,witness,n)
            key="/".join((suffix,school,witness))
            yield "pair/"+key,integrate(seg,n)
            for mode in MODES:
                yield "/".join(("pair_transit",key,mode)),integrate(seg,n,transit=masks[mode])


def negative_windows():
    rng=random.Random(20261209);windows=[]
    for _ in TOPICS:
        while True:
            a=rng.randint(60,1390);b=a+rng.randint(1,7)
            if all(b<=x or a>=x+l for x,l in windows):
                windows.append((a,b-a));break
    return tuple(windows)


def planted_windows(daily):
    """Deliberate positive control from the fixed arm, never an independent test."""
    windows=[]
    for i in range(N_TOPICS):
        found=None
        for length in (3,1):
            for a in range(60,1390-length+2):
                b=a+length
                if np.all(daily[a:b,i]>=1-1e-10) and all(
                     w is None or b<=w[0] or a>=w[0]+w[1] for w in windows):
                    found=(a,length);break
            if found is not None:break
        windows.append(found)
    return tuple(windows)


def score_daily(daily,windows):
    """Daily fractional overlap on the same common-shift axis as prior scorer.

    An unavailable synthetic label contributes a structural zero in every
    shift and has no fabricated date; the frozen topic denominator remains.
    Parity with kalachakra_event_scoring.shifted_event_scores is tested.
    """
    n,d= daily.shape
    if len(windows)!=d or d<1 or n<1:raise ValueError("invalid score dimensions")
    if not np.isfinite(daily).all() or np.any(daily<-1e-10) or np.any(daily>1+1e-10):
        raise ValueError("invalid exposure")
    shifts=np.arange(n);rows=[]
    for j,w in enumerate(windows):
        if w is None:
            rows.append(np.zeros(n));continue
        a,l=w
        if type(a) is not int or type(l) is not int or a<0 or l<1 or a+l>n:
            raise ValueError("invalid event window")
        pref=np.concatenate(([0.],np.cumsum(np.tile(daily[:,j],2))))
        s=(shifts+a)%n
        rows.append((pref[s+l]-pref[s])/l)
    by_event=np.asarray(rows);values=by_event.mean(axis=0)
    observed=float(values[0]);avg=float(values.mean());sd=float(values.std())
    z=None if sd<1e-12 else (values-avg)/sd
    return {"observed":observed,"mean_exposure":avg,"excess":observed-avg,
            "z":None if z is None else float(z[0]),"z_by_shift":z,
            "per_event":by_event[:,0].tolist(),
            "shift_exceedance_fraction":None if z is None else float(np.mean(values>=observed-1e-10))}


def quiet_fraction(exposure,endpoint):
    windows=SPEC["synthetic_labels"]["quiet_windows"]
    return float(sum(exposure.union[endpoint,a:b].sum() for a,b in windows)/
                 sum(b-a for a,b in windows))


def summary_score(sc):
    return {k:sc[k] for k in ("observed","mean_exposure","excess","z","shift_exceedance_fraction")}


def update_max(winners,key,arm,sc,quiet,uncovered):
    if sc["z"] is None:return
    record={"arm":arm,**summary_score(sc),"quiet_fraction":quiet,
            "structural_uncovered_days":uncovered}
    old=winners.get(key)
    if old is None or sc["z"]>old["z"]:winners[key]=record


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output-dir",required=True,help="new directory for invented synthetic results only")
    args=ap.parse_args()
    out=Path(args.output_dir);out.mkdir(parents=True,exist_ok=False)
    n=HORIZON;fixture=SPEC["fixture"]
    labels={"negative":negative_windows()}
    assert len(labels["negative"])==N_TOPICS and len(set(labels["negative"]))==N_TOPICS
    dt=datetime.fromisoformat(fixture["origin_utc"])
    totals=defaultdict(int);winners={};frame_results=[];ids=None
    global_shift_max={(lab,e):np.full(n,-np.inf) for lab,e in product(("negative","positive"),ENDPOINTS)}
    planted=None
    columns=("frame","offset","arm","endpoint","label_set","observed","mean_exposure",
             "excess","z","shift_exceedance_fraction","quiet_fraction","structural_uncovered_days")
    ledger=out/"arms.csv"
    with ledger.open("w",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=columns);writer.writeheader()
        for frame in fixture["ayanamsas"]:
            provider=MoiraEntryProvider(ayanamsa=frame,node_mode=fixture["node_mode"],
                                       source_label="moira-7.0.0-release-synthetic-pilot")
            @lru_cache(None)
            def sample(day):
                return provider.snapshot(dt+timedelta(days=day))
            for offset in fixture["offset_days"]:
                natal=provider.snapshot(dt+timedelta(days=offset),
                                        natal_coordinates=tuple(fixture["coordinates"]))
                samples=tuple(sample(offset+i) for i in range(n))
                masks=transit_masks(natal,samples)
                if labels.get("positive") is None:
                    assert frame=="Lahiri" and offset==0
                    seg=_pair_segments(natal,"janma","angular_fraction","savana_360",
                                        "first_adverse","kapoor_base",n)
                    ex=integrate(seg,n,transit=masks["raw_topics"])
                    labels["positive"]=planted_windows(ex.daily[0])
                    planted=score_daily(ex.daily[0],labels["positive"])
                    assert all(w is None or abs(v-1)<1e-9
                               for w,v in zip(labels["positive"],planted["per_event"]))
                    assert sum(w is not None for w in labels["positive"])>=2
                    assert planted["z"] is not None
                    (out/"labels.json").write_text(json.dumps({
                        "scope":"invented labels; no real events",
                        "topics":TOPICS,"windows":labels},indent=2)+"\n")
                found_ids=set();local_winners={};counts=defaultdict(int);nonconstant=defaultdict(int)
                local_max={k:np.full(n,-np.inf) for k in global_shift_max}
                for arm,exp in candidates(natal,masks,n):
                    if arm in found_ids:raise AssertionError("duplicate arm identity")
                    found_ids.add(arm);family=arm.split("/")[0];counts[family]+=1
                    for ei,e in enumerate(ENDPOINTS):
                        quiet=quiet_fraction(exp,ei)
                        for lab,windows in labels.items():
                            sc=score_daily(exp.daily[ei],windows)
                            key=(lab,e);z=sc["z_by_shift"]
                            if z is not None:
                                nonconstant[(family,lab,e)]+=1
                                np.maximum(local_max[key],z,out=local_max[key])
                                np.maximum(global_shift_max[key],z,out=global_shift_max[key])
                                update_max(local_winners,(family,lab,e),arm,sc,quiet,exp.structural_uncovered_days)
                                update_max(local_winners,("all",lab,e),arm,sc,quiet,exp.structural_uncovered_days)
                                update_max(winners,(family,lab,e),f"{frame}/{offset}/{arm}",sc,quiet,exp.structural_uncovered_days)
                                update_max(winners,("all",lab,e),f"{frame}/{offset}/{arm}",sc,quiet,exp.structural_uncovered_days)
                            writer.writerow({"frame":frame,"offset":offset,"arm":arm,"endpoint":e,
                                             "label_set":lab,**summary_score(sc),"quiet_fraction":quiet,
                                             "structural_uncovered_days":exp.structural_uncovered_days})
                            totals["score_rows"]+=1
                            if frame=="Lahiri" and offset==0 and arm==PLANTED_ID and lab=="positive" and ei==0:
                                np.testing.assert_allclose(z,planted["z_by_shift"],rtol=0,atol=1e-10)
                expected={"major":64,"pair":64,"house":64,"transit":6,"pair_transit":384}
                assert counts==expected,(dict(counts),expected)
                if ids is None:ids=found_ids
                else:assert found_ids==ids
                if frame=="Lahiri" and offset==0:
                    assert np.all(local_max[("positive",ENDPOINTS[0])]>=planted["z_by_shift"]-1e-10)
                totals["arms"]+=len(found_ids)
                frame_results.append({"frame":frame,"offset":offset,"family_counts":dict(counts),
                   "nonconstant_counts":{"|".join(k):v for k,v in nonconstant.items()},
                   "winners":{"|".join(k):v for k,v in local_winners.items()},
                   "max_shift_exceedance_fraction":{
                       "|".join(k):float(np.mean(v>=v[0]-1e-10)) if np.isfinite(v[0]) else None
                       for k,v in local_max.items()}})
                print("SCORED",frame,offset,len(found_ids),"arms",flush=True)
            print("ASTRONOMY",frame,sample.cache_info().misses,"distinct daily samples",flush=True)
    assert planted is not None and len(frame_results)==8
    maximums={}
    for k,v in global_shift_max.items():
        assert np.isfinite(v).all()
        maximums["|".join(k)]={"observed_max_z":float(v[0]),
            "max_shift_exceedance_fraction":float(np.mean(v>=v[0]-1e-10)),
            "max_z_by_shift":v.tolist()}
    result={
      "scope":"synthetic integration regression only; not empirical validation",
      "spec_sha256":_sha(SPEC_PATH),"ledger_sha256":_sha(ledger),
      "labels_sha256":_sha(out/"labels.json"),"arm_count":totals["arms"],
      "score_rows":totals["score_rows"],"arm_grid":sorted(ids),
      "planted_arm":PLANTED_ID,"planted_label_count":sum(w is not None for w in labels["positive"]),
      "planted_score":summary_score(planted),"planted_per_topic":planted["per_event"],
      "frames":frame_results,"winners":{"|".join(k):v for k,v in winners.items()},
      "full_search":maximums,
    }
    (out/"summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("COMPLETE",totals,"positive topics",result["planted_label_count"],
          "planted",result["planted_score"],flush=True)
    for k,v in maximums.items():
        print("MAXIMUM",k,v["observed_max_z"],v["max_shift_exceedance_fraction"],flush=True)


if __name__=="__main__":main()
