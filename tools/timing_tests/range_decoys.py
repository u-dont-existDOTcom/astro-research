"""Interval-aware decoy-chart comparison for the timing-method library.

Usage:
  ASTRO_PERSON=private_person.json ASTRO_EPHE=/path/to/ephe \
    python range_decoys.py --decoys 300 --output private_decoys.json

The person JSON and output are private inputs/outputs and must not be committed.
Decoys are sampled at the same location and sex, uniformly within +/-730.5
calendar days of the reference birth moment, with a random local-clock minute.
"""
from __future__ import annotations

import argparse
import json
import os
from datetime import timedelta
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from base import IDX, ND, P, REF, SHIFTS
from intervals import compare_decoy_scores, normalize_windows, score_activation
from techniques import TECHS, TECHS1, chart_of

ALL = TECHS1 + TECHS
METHOD_NAMES = [row[0] for row in ALL]
METHOD_FAMILIES = [row[1] for row in ALL]
EVENT_SETS: dict[str, list[dict]] = {}
WINDOW_COORDS: dict[str, list[tuple[int, int]]] = {}


def prepare_event_sets(include_supplementary: bool) -> None:
    core = P.get("ranges") or P.get("events") or []
    if not core:
        raise ValueError("person input has no event windows")
    EVENT_SETS["core"] = list(core)
    if include_supplementary:
        extra = list(P.get("supplementary", []))
        if not extra:
            raise ValueError("--include-supplementary requested but no supplementary windows exist")
        EVENT_SETS["11_record_sensitivity"] = list(core) + extra
    for label, rows in EVENT_SETS.items():
        WINDOW_COORDS[label] = normalize_windows(rows, IDX, ND)


def score_chart(chart: dict) -> dict[str, dict]:
    result = {}
    for label, windows in WINDOW_COORDS.items():
        z_values = []
        p_values = []
        for _, _, _, fn in ALL:
            scored = score_activation(np.asarray(fn(chart), dtype=float), windows, SHIFTS)
            z_values.append(scored["z"])
            p_values.append(scored["raw_p"])
        result[label] = {
            "z": np.asarray(z_values, dtype=float),
            "raw_p": np.asarray(p_values, dtype=float),
        }
    return result


def one_decoy(job: tuple[int, int]) -> dict[str, list[float]]:
    k, seed = job
    rng = np.random.default_rng(seed + k)
    birth_moment = REF + timedelta(
        days=float(rng.uniform(-730.5, 730.5)),
        minutes=float(rng.uniform(0, 1440)),
    )
    chart = chart_of(birth_moment)
    return {key: value["z"].tolist() for key, value in score_chart(chart).items()}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--decoys", type=int, default=300)
    parser.add_argument("--seed", type=int, default=1000)
    parser.add_argument("--workers", type=int, default=min(8, os.cpu_count() or 2))
    parser.add_argument("--include-supplementary", action="store_true")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    if args.decoys < 1 or args.workers < 1:
        parser.error("--decoys and --workers must be positive")
    prepare_event_sets(args.include_supplementary)

    reference = score_chart(chart_of(REF))
    with Pool(processes=args.workers) as pool:
        decoy_rows = pool.map(one_decoy, [(k, args.seed) for k in range(args.decoys)], chunksize=2)
    if len(decoy_rows) != args.decoys:
        raise RuntimeError("decoy run incomplete; no partial comparison is accepted")

    output = {
        "status": "EXECUTED",
        "method_count": len(ALL),
        "method_families": dict(sorted({f: METHOD_FAMILIES.count(f) for f in METHOD_FAMILIES}.items())),
        "decoys_requested": args.decoys,
        "decoys_completed": len(decoy_rows),
        "seed": args.seed,
        "workers": args.workers,
        "decoy_sampling": (
            "same location and sex; birth moments uniformly sampled within "
            "+/-730.5 days of the reference birth moment, random local-clock minute"
        ),
        "null": (
            f"{len(SHIFTS)} common circular shifts; every event window is moved "
            "by the same offset, preserving interval widths and relative clustering"
        ),
        "event_sets": {},
    }

    for label, rows in EVENT_SETS.items():
        matrix = np.asarray([row[label] for row in decoy_rows], dtype=float)
        person_z = reference[label]["z"]
        summary = compare_decoy_scores(person_z, matrix, METHOD_NAMES, METHOD_FAMILIES)
        best_index = int(person_z.argmax())
        summary["best_method_raw_shift_p"] = float(reference[label]["raw_p"][best_index])
        summary["event_count"] = len(rows)
        summary["window_width_days"] = [length for _, length in WINDOW_COORDS[label]]
        summary["shift_count"] = len(SHIFTS)
        output["event_sets"][label] = summary

    Path(args.output).write_text(json.dumps(output, indent=2), encoding="utf-8")
    for label, summary in output["event_sets"].items():
        print(label, json.dumps({
            "events": summary["event_count"],
            "decoys": summary["decoys"],
            "mean_z": summary["mean_z_over_all_techniques"],
            "best_of_all": summary["best_single_technique"],
            "best_method": summary["best_single_technique_name"],
            "methods_over_z_1_645": summary["techniques_over_z_1_645"],
        }, indent=2))


if __name__ == "__main__":
    main()
