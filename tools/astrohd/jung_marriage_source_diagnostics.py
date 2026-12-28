"""Exploratory decomposition of the frozen Moon–Ascendant result by source block.

Uses the exact frozen cohort, orb, matching keys, and both directional aspects.
Independent permutation streams for whole source blocks can be summed for
leave-one-block-out tests. No individual records or sub-stratum summaries.
"""
import argparse
import json
from pathlib import Path
import numpy as np
import jung_marriage_replication as r

ASPECTS = ((1,4,0),(4,1,0))
DRAWS = 9999
SEED = 2026122901

def summary(n, observed, expected, draws):
    return dict(zip(map(r.name, ASPECTS), r.summaries(observed,expected,draws,n,False)))

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--frozen-aggregate", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        raise FileExistsError("refusing overwrite")
    pairs, _ = r.load_pairs(a.archive)
    zero = [p for p in pairs if p.mother.zone == p.father.zone == 0]
    blocks = sorted(set(p.block for p in zero))
    data = []
    for i, block in enumerate(blocks):
        cohort = [p for p in zero if p.block == block]
        # A block without any exchangeable stratum cannot contribute.
        from collections import Counter
        counts = Counter(r.key(p,2,1) for p in cohort)
        if not any(v>1 for v in counts.values()):
            continue
        mom = np.array([r.longitudes(p.mother, 1) for p in cohort])
        dad = np.array([r.longitudes(p.father, 1) for p in cohort])
        x = r.run_null(cohort,mom,dad,2,1,DRAWS,SEED+i,ASPECTS)
        data.append((block,x))
    # Pool the rare blocks before disclosing any contribution.
    small = [x for k,x in data if x["n"]<100]
    large = [(k,x) for k,x in data if x["n"]>=100]
    def combine(items):
        return {k:sum(x[k] for x in items) for k in ("n","observed","expected","draws")}
    if small:
        pooled = combine(small)
        # Avoid publishing a very small group, by pooling with the smallest larger block.
        if pooled["n"]<100:
            k,x = min(large,key=lambda t:t[1]["n"])
            large.remove((k,x))
            pooled = combine([pooled,x])
            large.append(("pooled_small_plus_"+k,pooled))
        else:
            large.append(("pooled_small",pooled))
    total = combine([x for _,x in large])
    s = json.loads(a.frozen_aggregate.read_text())["primary"]
    assert total["n"]==s["n"]
    for i, k in enumerate(map(r.name, ASPECTS)):
        v = s["secondary_50"][k]
        assert total["observed"][i]==v["observed_count"]
        assert np.isclose(total["expected"][i],v["null_expected_count"])
    report = {"status":"exploratory post-outcome internal source-block diagnostic, not independent validation",
              "permutations":DRAWS,"seed":SEED,"n":total["n"],"frozen_counts_reproduced":True,
              "overall":summary(**total),"source_groups":{},"leave_one_group_out":{}}
    for k,x in large:
        # Holm is across directions within each descriptive row, not across source groups.
        report["source_groups"][k]={"n":x["n"],"directions":summary(**{j:x[j] for j in total})}
        minus={j:total[j]-x[j] for j in total}
        report["leave_one_group_out"][k]={"n":minus["n"],"directions":summary(**minus)}
    a.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")

if __name__ == "__main__":
    main()
