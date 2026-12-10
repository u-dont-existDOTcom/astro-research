"""Reproduce the generic scalar/vector parity and transit-variant sweep.

No private file input, no actual life events or chart rankings.
Run from the repository root with numpy and the existing AstroHD dependencies.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from itertools import product
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "astrohd" / "scripts"))
from compare_chinese_behavior_century_v01 import ziwei_masks  # noqa: E402
from ziwei_natal_core import MAIN_STARS, natal_core  # noqa: E402
from ziwei_transit_stars import (  # noqa: E402
    TRANSFORMATION_TABLES, monthly_transformation_stem, period_overlay, subperiod_geometry,
)


def run():
    rows = np.array(list(product(range(1984, 2044),
                                 tuple(range(1, 13)) + tuple(range(-12, 0)),
                                 (1, 15, 16, 30), range(12))), dtype=np.int64)
    generic = rows.tolist()
    count = 0
    for policy in ("same", "next", "split15"):
        old = ziwei_masks(rows, policy)
        for i, (year, month, day, hour) in enumerate(generic):
            n = natal_core((year-1984)%10, (year-1984)%12, month, day, hour,
                           leap_policy=policy)
            stars = dict(n.star_branches)
            life = sum(1 << j for j, s in enumerate(MAIN_STARS) if stars[s] == n.life_branch)
            union = sum(1 << j for j, s in enumerate(MAIN_STARS)
                        if stars[s] in (n.life_branch, n.body_branch))
            if life != int(old["life"][i]) or union != int(old["life_body_union"][i]):
                raise AssertionError((year, month, day, hour, policy))
            count += 1
    counts = Counter()
    for birth, month, hour in product(range(0, 60, 5), (1, 4, 8, 12), (0, 3, 6, 9)):
        natal = natal_core(birth%10, birth%12, month, 17, hour, leap_policy="same")
        for k in range(60):
            stem, branch = k%10, k%12
            args = dict(period_life_branch=branch, natal_stars=dict(natal.star_branches),
                        palace_branches=natal.palace_branches,
                        kui_yue_witness="iztro_ncc_manual", include_flow_qu=True)
            base = period_overlay("annual", stem, branch,
                                  transformation_witness="quanshu_vol2_transcription", **args)
            for witness in TRANSFORMATION_TABLES:
                a = period_overlay("annual", stem, branch, transformation_witness=witness, **args)
                counts["table_overlays"] += 1
                if witness != "quanshu_vol2_transcription":
                    counts[witness+"_compared"] += 1
                    counts[witness+"_target_changes"] += int(
                        tuple(t.natal_star for t in a.transformations) !=
                        tuple(t.natal_star for t in base.transformations))
                    counts[witness+"_palace_changes"] += int(
                        tuple(t.natal_palace for t in a.transformations) !=
                        tuple(t.natal_palace for t in base.transformations))
            for m in (1, 4, 8, 12):
                g = subperiod_geometry(branch, natal, effective_target_month=m,
                                       lunar_day=1, hour_branch=0)
                a, b = (monthly_transformation_stem(
                    stem, natal, effective_target_month=m,
                    month_life_branch=g.month_life_branch, mode=mode)
                    for mode in ("five_tigers", "natal_palace_stem"))
                counts["monthly_stem_compared"] += 1
                counts["monthly_stem_diff"] += int(a != b)
    return {"scalar_vector_configurations": count, "scalar_vector_assertions": count*2,
            **dict(sorted(counts.items()))}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
