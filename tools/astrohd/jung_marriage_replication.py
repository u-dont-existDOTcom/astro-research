"""Prespecified aggregate-only Jung marriage-aspect reanalysis. See docs protocol."""
from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
import hashlib
import json
import math
from pathlib import Path
import re
import zipfile

import numpy as np
import swisseph as swe

ARCHIVE_SHA256 = "ef07ec5dd095f1b125a10a227f7e4dfd5f6c94182f7fb2c354d3f542dc303904"
SEED = 20261228
ORB = 8.0
PLANETS = ("Sun", "Moon", "Mars", "Venus")
POINTS = PLANETS + ("Ascendant", "Descendant")
ASPECTS = (
    tuple((f, m, a) for f in range(4) for m in range(4) for a in (0, 180))
    + tuple((f, m, 0) for f in range(4) for m in (4, 5))
    + tuple((f, m, 0) for f in (4, 5) for m in range(4))
    + ((4, 4, 0), (4, 5, 0))
)
PRIMARY = ((1, 0, 0), (1, 1, 0), (1, 4, 0))
assert len(ASPECTS) == len(set(ASPECTS)) == 50

@dataclass(frozen=True)
class Birth:
    clock: datetime
    zone: int
    lat: float
    lon: float

@dataclass(frozen=True)
class Pair:
    block: str
    mother: Birth
    father: Birth

def coordinate(s: str, latitude: bool) -> float:
    m = re.fullmatch(r"(\d+)([NSEW])(\d{2})", s)
    if not m:
        raise ValueError("invalid coordinate")
    d, h, mi = m.groups()
    degrees, minutes = int(d), int(mi)
    if h not in ("NS" if latitude else "EW") or minutes >= 60 or degrees + minutes / 60 > (90 if latitude else 180):
        raise ValueError("invalid coordinate range")
    return (degrees + minutes / 60) * (-1 if h in "SW" else 1)

def birth(fields: list[str]) -> Birth:
    d, m, y, h, mi, tz, la, lo = fields
    zone = int(tz)
    if zone not in (0, -1):
        raise ValueError("unexpected zone")
    return Birth(datetime(int(y), int(m), int(d), int(h), int(mi)), zone,
                 coordinate(la, True), coordinate(lo, False))

def load_pairs(path: Path) -> tuple[list[Pair], dict]:
    if hashlib.sha256(path.read_bytes()).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("archive hash mismatch")
    with zipfile.ZipFile(path) as archive:
        with archive.open("gq-heredity-newalch-20916.csv") as handle:
            rows = list(csv.reader((line.decode("utf-8") for line in handle), delimiter=";"))
    if len(rows) != 20916:
        raise ValueError("unexpected row count")
    seen = set()
    pairs = []
    duplicated = 0
    for i, row in enumerate(rows, 1):
        try:
            if len(row) != 28 or not re.fullmatch("[A-M]", row[0]):
                raise ValueError("unexpected source format")
            if row[1] != f"{i}.Mom" or row[10] != f"{i}.Dad":
                raise ValueError("unexpected parent linkage")
            mom, dad = birth(row[2:10]), birth(row[11:19])
        except (ValueError, IndexError) as error:
            raise ValueError(f"input row {i}: invalid schema or values") from None
        if (mom, dad) in seen:
            duplicated += 1
            continue
        seen.add((mom, dad))
        pairs.append(Pair(row[0], mom, dad))
    return pairs, {"source_rows": len(rows), "exact_duplicate_couple_profiles": duplicated,
                   "deduplicated_pairs": len(pairs),
                   "zero_zone_pairs": sum(p.mother.zone == p.father.zone == 0 for p in pairs),
                   "nonzero_zone_pairs": sum(p.mother.zone != 0 or p.father.zone != 0 for p in pairs)}

def longitudes(b: Birth, zone_sign: int) -> np.ndarray:
    utc = b.clock + timedelta(hours=zone_sign * b.zone)
    jd = swe.julday(utc.year, utc.month, utc.day, utc.hour + utc.minute / 60, swe.GREG_CAL)
    planets = []
    for planet in (swe.SUN, swe.MOON, swe.MARS, swe.VENUS):
        values, flags = swe.calc_ut(jd, planet, swe.FLG_MOSEPH)
        if not flags & swe.FLG_MOSEPH:
            raise RuntimeError("unexpected ephemeris backend")
        planets.append(values[0])
    asc = swe.houses_ex(jd, b.lat, b.lon, b"P", 0)[1][0]
    return np.array(planets + [asc, (asc + 180) % 360])

def key(p: Pair, degree: int, year_width: int, unrestricted: bool = False) -> tuple:
    if unrestricted:
        return ("all",)
    def geo(b: Birth) -> tuple[int, int]:
        return (math.floor(b.lat / degree), math.floor(b.lon / degree))
    return (p.block, p.mother.clock.year // year_width, p.father.clock.year // year_width,
            geo(p.mother), geo(p.father))

def angular_hits(left: np.ndarray, right: np.ndarray, aspects: tuple) -> np.ndarray:
    f, m, a = np.array(aspects).T
    return np.abs((left[..., f] - right[..., m] - a + 180.) % 360. - 180.) <= ORB

def holm(p: np.ndarray) -> np.ndarray:
    p = np.asarray(p, dtype=float)
    order = np.argsort(p, kind="stable")
    out = np.empty_like(p)
    out[order] = np.minimum(1., np.maximum.accumulate(p[order] * np.arange(len(p), 0, -1)))
    return out

def summaries(observed: np.ndarray, expected: np.ndarray, draws: np.ndarray, n: int, two_sided: bool) -> list[dict]:
    if two_sided:
        exceed = (np.abs(draws - expected) >= np.abs(observed - expected) - 1e-10).sum(axis=0)
    else:
        exceed = (draws >= observed).sum(axis=0)
    p = (exceed + 1) / (len(draws) + 1)
    adjusted = holm(p)
    quantiles = np.quantile(draws, [.025, .975], axis=0)
    return [dict(observed_count=int(o), null_expected_count=float(e),
                 observed_rate=float(o/n), expected_rate=float(e/n),
                 excess_percentage_points=float(100*(o-e)/n),
                 observed_expected_ratio=float(o/e) if e else None,
                 null_count_95pct=[float(quantiles[0,i]), float(quantiles[1,i])],
                 p=float(p[i]), holm_p=float(adjusted[i]))
            for i,(o,e) in enumerate(zip(observed,expected))]

def run_null(pairs: list[Pair], mom: np.ndarray, dad: np.ndarray, degree: int, year_width: int,
             draws_count: int, seed: int, aspects: tuple, unrestricted: bool = False) -> dict:
    strata = defaultdict(list)
    for i,p in enumerate(pairs):
        strata[key(p,degree,year_width,unrestricted)].append(i)
    if unrestricted:
        # One enormous stratum: compute exact expected counts in bounded 128-row chunks;
        # generate uniformly random bijections with RNG.permutation in each draw.
        n = len(pairs)
        obs = angular_hits(mom,dad,aspects).sum(0)
        exp = np.zeros(len(aspects))
        for start in range(0,n,128):
            exp += angular_hits(mom[start:start+128,None,:],dad[None,:,:],aspects).sum((0,1))/n
        rng = np.random.default_rng(seed)
        draws = np.empty((draws_count,len(aspects)),dtype=np.int32)
        for i in range(draws_count):
            draws[i] = angular_hits(mom,dad[rng.permutation(n)],aspects).sum(0)
        return {"n":n,"n_input":n,"singleton_pairs":0,"strata":1,"informative_strata":1,
                "observed":obs,"expected":exp,"draws":draws}
    by_size = defaultdict(list)
    for g in strata.values():
        if len(g)>1:
            by_size[len(g)].append(g)
    n = sum(s*len(gs) for s,gs in by_size.items())
    if not n:
        raise ValueError("no exchangeable stratum")
    obs = np.zeros(len(aspects),dtype=np.int64)
    exp = np.zeros(len(aspects))
    draws = np.zeros((draws_count,len(aspects)),dtype=np.int32)
    rng = np.random.default_rng(seed)
    for s, gs in sorted(by_size.items()):
        # Chunk groups to bound tensor memory, including broad cohort sensitivity.
        for first in range(0,len(gs),max(1,200000//(s*s))):
            idx = np.array(gs[first:first+max(1,200000//(s*s))])
            g = len(idx)
            matrix = angular_hits(mom[idx][:,:,None,:],
                                  dad[idx][:,None,:,:],aspects)
            obs += matrix[:,np.arange(s),np.arange(s),:].sum((0,1))
            exp += matrix.sum((0,1,2))/s
            # Continuous iid ranks yield a uniform random permutation; all draws keep
            # each father exactly once in his stratum. Limit temporary allocations.
            batch = max(1,min(128,2_000_000//(g*s*len(aspects))))
            for start in range(0,draws_count,batch):
                b = min(batch,draws_count-start)
                perm = np.argsort(rng.random((b,g,s)),axis=2)
                values = matrix[np.arange(g)[None,:,None],np.arange(s)[None,None,:],perm,:]
                draws[start:start+b] += values.sum((1,2),dtype=np.int32)
    return {"n":n,"n_input":len(pairs),"singleton_pairs":len(pairs)-n,
            "strata":len(strata),"informative_strata":sum(len(gs) for gs in by_size.values()),
            "observed":obs,"expected":exp,"draws":draws}

def name(a: tuple) -> str:
    return f"female_{POINTS[a[0]]}_{'conj' if a[2]==0 else 'opp'}_male_{POINTS[a[1]]}"

def report(result: dict, aspects: tuple, include_secondary: bool) -> dict:
    n = result["n"]
    o,e,d = (result[k] for k in ("observed","expected","draws"))
    indices = [aspects.index(a) for a in PRIMARY]
    po,pe,pd = o[indices],e[indices],d[:,indices]
    po,pe,pd = np.append(po,po.sum()),np.append(pe,pe.sum()),np.column_stack((pd,pd.sum(1)))
    labels = [name(a) for a in PRIMARY]+["combined_three"]
    out = {k:result[k] for k in ("n","n_input","singleton_pairs","strata","informative_strata")}
    out["permutations"] = len(d)
    out["primary"] = dict(zip(labels,summaries(po,pe,pd,n,False)))
    if include_secondary:
        out["secondary_50"] = dict(zip(map(name,aspects),summaries(o,e,d,n,True)))
    return out

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive",required=True,type=Path)
    parser.add_argument("--output",required=True,type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError("refusing to overwrite existing outcome")
    pairs, audit = load_pairs(args.archive)
    zero = [p for p in pairs if p.mother.zone == p.father.zone == 0]
    cache = {}
    def chart(b: Birth, sign: int) -> np.ndarray:
        k=(b,sign if b.zone else 0)
        if k not in cache:
            cache[k] = longitudes(b,sign)
        return cache[k]
    def execute(label, cohort, sign, deg, yr, count, seed, aspects, unrestricted=False):
        print("running",label, "input_pairs",len(cohort),flush=True)
        mom=np.array([chart(p.mother,sign) for p in cohort])
        dad=np.array([chart(p.father,sign) for p in cohort])
        return report(run_null(cohort,mom,dad,deg,yr,count,seed,aspects,unrestricted),
                      aspects, aspects==ASPECTS)
    results = {"schema":1,"archive_sha256":ARCHIVE_SHA256,"numpy":np.__version__,
               "swisseph":swe.version,"audit":audit,"orb_degrees":ORB,
               "protocol":"jung-marriage-replication-protocol-v1",
               "seed":SEED,"primary":execute("primary",zero,1,2,1,9999,SEED,ASPECTS)}
    rounded = [p for p in zero if p.mother.clock.minute != 0 and p.father.clock.minute != 0]
    specs = [
        ("geo1_exact_year",zero,1,1,1,False),
        ("geo5_exact_year",zero,1,5,1,False),
        ("geo2_five_year",zero,1,2,5,False),
        ("unrestricted_zero_zone",zero,1,2,1,True),
        ("all_zones_clock_plus_zone",pairs,1,2,1,False),
        ("all_zones_clock_minus_zone",pairs,-1,2,1,False),
        ("exclude_round_hour",rounded,1,2,1,False),
    ]
    results["sensitivity"]={}
    for i,(label,cohort,sign,deg,yr,unrestricted) in enumerate(specs,1):
        results["sensitivity"][label]=execute(label,cohort,sign,deg,yr,1999,SEED+i,PRIMARY,unrestricted)
    args.output.write_text(json.dumps(results,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print("aggregate saved",flush=True)

if __name__=="__main__":
    main()
