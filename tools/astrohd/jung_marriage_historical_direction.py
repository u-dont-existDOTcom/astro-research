"""Post-freeze source clarification: reverse the third aspect, preserve original run."""
import argparse
import json
from pathlib import Path
import numpy as np
import jung_marriage_replication as r

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--frozen-aggregate", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        raise FileExistsError("refusing overwrite")
    pairs, _ = r.load_pairs(a.archive)
    cohort = [p for p in pairs if p.mother.zone == p.father.zone == 0]
    mom = np.array([r.longitudes(p.mother, 1) for p in cohort])
    dad = np.array([r.longitudes(p.father, 1) for p in cohort])
    x = r.run_null(cohort, mom, dad, 2, 1, 9999, r.SEED, r.ASPECTS)
    original = json.loads(a.frozen_aggregate.read_text())["primary"]
    if r.report(x, r.ASPECTS, True) != original:
        raise RuntimeError("frozen primary did not reproduce exactly")
    historical = ((1,0,0), (1,1,0), (4,1,0))
    idx = [r.ASPECTS.index(k) for k in historical]
    o,e,d = x["observed"][idx],x["expected"][idx],x["draws"][:,idx]
    values = r.summaries(np.append(o,o.sum()), np.append(e,e.sum()), np.column_stack((d,d.sum(1))), x["n"], False)
    report = {"status":"post-freeze historical-direction clarification, exploratory",
              "n":x["n"],"permutations":len(d),"frozen_primary_exactly_reproduced":True,
              "historical_direction":dict(zip([r.name(k) for k in historical]+["combined_three"],values))}
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")

if __name__ == "__main__":
    main()
