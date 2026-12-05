#!/usr/bin/env python3
"""Audit how many pre-existing model variants place one profile in the top tie.

Rank counts are from already executed full-grid receipts; no scores are fit or
recomputed. A unique #1 requires higher=0 and tied=1 (the reference itself).
"""
from __future__ import annotations
import argparse,json,os,statistics
from pathlib import Path
import select_fixed_transfer_models_v01 as sel

FILES=("baseline","context","hd_archetype","hd_specific","western_fixed","western_conditioned","western_lilly")
RUNNERS=sel.RUNNERS

def validate(r,n=sel.N):
    if set(r)!={"higher","lower","tied"} or any(type(v)!=int or v<0 for v in r.values()) or sum(r.values())!=n:
        raise ValueError("Invalid full-grid rank count")
    return r

def summarize(models,n=sel.N):
    if not models:raise ValueError("Empty model registry")
    for m in models:validate(m["rank_counts"],n)
    top=[m for m in models if m["rank_counts"]["higher"]==0]
    unique=[m for m in top if m["rank_counts"]["tied"]==1]
    sizes=[m["rank_counts"]["tied"] for m in top]
    by={}
    for family in sorted({m["family"] for m in models}):
        z=[m for m in models if m["family"]==family]
        t=[m for m in z if m["rank_counts"]["higher"]==0]
        by[family]={"models":len(z),"co_top":len(t),"unique_top":sum(x["rank_counts"]["tied"]==1 for x in t),
                    "top_tie_min":min((x["rank_counts"]["tied"] for x in t),default=None),
                    "top_tie_median":statistics.median([x["rank_counts"]["tied"] for x in t]) if t else None,
                    "top_tie_max":max((x["rank_counts"]["tied"] for x in t),default=None)}
    return {"models":len(models),"co_top_models":len(top),"unique_top_models":len(unique),
            "top_tie_min":min(sizes) if sizes else None,
            "top_tie_median":statistics.median(sizes) if sizes else None,
            "top_tie_max":max(sizes) if sizes else None,
            "top_models":[{"family":m["family"],"tag":m["tag"],"rank_counts":m["rank_counts"]} for m in top],
            "by_family":by}

def collect_narrow(r):
    H=[];W=[]
    base=r["baseline"]["profiles"][1]
    H.append(sel.record("structural_direct","narrow",base["counts"]["HD_direct"],base["reference_HD_score"]))
    W.append(sel.record("direct_sign","narrow",base["counts"]["Western_direct"],base["reference_direct_scores"]["western_direct"]))
    for fam in ("hd_archetype","hd_specific"):
        for tag,z in r[fam]["profiles"][1].items():
            for kind,v in z["ranks"].items():
                H.append(sel.record(fam,tag+"|"+kind,v["full_grid"],z["reference"][kind]))
    z=r["western_fixed"]["profiles"][1]
    for tag,v in z["reference"].items():
        for arm,scores in v["scores"].items():
            if "western" in scores:
                W.append(sel.record("western_fixed",tag+"|"+arm,z["counts"][tag+"|"+arm+"|western"],scores["western"]))
    z=r["western_conditioned"]["profiles"][1]
    for tag,v in z["reference"].items():
        for kind in ("character","sign","blend"):
            W.append(sel.record("western_conditioned",tag+"|"+kind,z["counts"][tag+"|"+kind],v["scores"][kind]))
    z=r["western_lilly"]["profiles"][1]
    for tag,v in z["reference"].items():
        for kind in ("single_strong","single_weak","mean_strong","mean_weak"):
            W.append(sel.record("western_lilly",tag+"|"+kind,z["scenarios"][tag][kind+"|western"],v["scores"][kind]["western"]))
    if len(H)!=121 or len(W)!=1153:raise ValueError(f"Candidate registry drift: {len(H)}/{len(W)}")
    return H,W

def run(a):
    if a.output.exists() or a.output.resolve().is_relative_to(sel.b.ROOT):
        raise ValueError("Private new output required")
    paths={k:getattr(a,k) for k in FILES}
    if any(p.resolve().is_relative_to(sel.b.ROOT) for p in (*paths.values(),a.selection)):
        raise ValueError("Private input store required")
    r={k:json.loads(p.read_text()) for k,p in paths.items()}
    for k,mod in RUNNERS.items():
        if r[k]["runner_sha256"]!=sel.b.digest(mod.__file__):
            raise ValueError("Frozen runner receipt drift: "+k)
    broad_h,broad_w=sel.collect(r)
    narrow_h,narrow_w=collect_narrow(r)
    # Reconcile broad selection exactly to the saved, pre-transfer model choice.
    frozen=json.loads(a.selection.read_text())
    if frozen["selector_sha256"]!=sel.b.digest(sel.__file__):
        raise ValueError("Frozen selector drift")
    if len(broad_h)!=121 or len(broad_w)!=1153:
        raise ValueError("Broad candidate registry drift")
    result={"schema":"private_personal_top_model_multiplicity_v01",
            "status":"EXECUTED_EXISTING_FULL_GRID_RANK_RECEIPT_AUDIT_NOT_VALIDATION",
            "ranked_rows":sel.N,
            "interpretation":"co-top means no timestamp strictly exceeds the reference; tied includes the reference. unique top requires exactly one tied row. Model variants are correlated and not equally plausible.",
            "broad":{"HD":summarize(broad_h),"Western":summarize(broad_w)},
            "narrow":{"HD":summarize(narrow_h),"Western":summarize(narrow_w)},
            "selected_development_models":{"HD":frozen["HD"]["primary"],"Western":frozen["Western"]["primary"]},
            "source_receipts_sha256":{k:sel.b.digest(v) for k,v in paths.items()},
            "selector_sha256":sel.b.digest(sel.__file__),
            "frozen_selection_sha256":sel.b.digest(a.selection),
            "runner_sha256":sel.b.digest(__file__)}
    os.umask(0o077)
    with a.output.open("x") as f:json.dump(result,f,indent=2,sort_keys=True);f.write("\n")
    print("Existing full-grid model top-tie multiplicity audited; no new scores.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in (*FILES,"selection","output"):
        p.add_argument("--"+k.replace("_","-"),type=Path,required=True)
    run(p.parse_args())

if __name__=="__main__":main()
