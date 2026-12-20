"""Da Yun and competing Xiao Yun coordinates. See bazi-fortune-cycles-20261220.md."""
from datetime import datetime, timedelta, timezone
from importlib.metadata import version
import math

import numpy as np

TROPICAL = 365.24219
CHINA = timezone(timedelta(hours=8))
CLOCKS = ("jie_360", "jie_tropical", "yun_double_hour", "yun_minute")
SEEDS = ("fixed", "hour")
YEARS = ("li_chun", "elapsed_tropical")
CONTACTS = ("day_identical", "day_branch_clash", "day_branch_pair", "natal_clash_count",
            "annual_identical", "annual_clash", "annual_clash_stem_controls",
            "annual_clash_stem_controlled")


def direction(sex, year_stem):
    if sex not in ("M", "F") or type(year_stem) is not int or year_stem not in range(10):
        raise ValueError("explicit sex convention and year stem required")
    return 1 if (sex == "M") == (year_stem % 2 == 0) else -1


def term_distance(jd, forward, solar):
    """Previous inclusive or next exclusive month-opening Jie, in elapsed days."""
    if not math.isfinite(jd) or type(forward) is not bool:
        raise ValueError("finite birth Julian date and boolean direction required")
    sl = solar(jd)
    if not math.isfinite(sl):
        raise ValueError("unavailable birth longitude")
    target = (315 + 30 * (math.floor((sl - 315) % 360 / 30) + int(forward))) % 360

    def delta(t):
        return (solar(t) - target + 180) % 360 - 180

    lo, hi = (jd, jd + 34) if forward else (jd - 34, jd)
    if not delta(lo) <= 0 <= delta(hi):
        raise ValueError("unbracketed solar term")
    if delta(hi) == 0:
        return hi - jd if forward else 0.0
    for _ in range(55):
        mid = (lo + hi) / 2
        if delta(mid) < 0:
            lo = mid
        else:
            hi = mid
    root = (lo + hi) / 2
    if not abs(delta(root)) < 1e-6:
        raise ValueError("solar-term residual")
    return abs(root - jd)


def equivalent_years(delta):
    if not math.isfinite(delta) or not 0 <= delta <= 34:
        raise ValueError("invalid distance to solar term")
    return delta / 3


def minor(index, sex, year_stem, hour, seed):
    """Index zero is the year containing birth. Stems and branches start at zero."""
    sign = direction(sex, year_stem)
    index = np.asarray(index)
    if not np.issubdtype(index.dtype, np.integer) or np.any(index < 0):
        raise ValueError("nonnegative whole year indices required")
    if seed == "fixed":
        # Bing-Yin or Ren-Shen, inclusive.
        stem, branch, delta = (2, 2, index) if sex == "M" else (8, 8, -index)
    elif seed == "hour":
        stem, branch = hour
        delta = sign * (index + 1)
    else:
        raise ValueError("unknown Xiao Yun seed")
    return (stem + delta) % 10, (branch + delta) % 12


def modern_starts(birth, sex, step, jd_of):
    """Pinned witness in UTC+8. Preserve differences in month and year assignment."""
    if version("lunar-python") != "1.4.8":
        raise ValueError("calendar witness version drift")
    from lunar_python import Solar
    local = birth.astimezone(CHINA)
    solar = Solar.fromYmdHms(local.year, local.month, local.day, local.hour, local.minute, local.second)
    lunar = solar.getLunar()
    for sect in (1, 2):
        yun = lunar.getEightChar().getYun(int(sex == "M"), sect)
        if yun.isForward() != (step == 1):
            yield None
            continue
        first = yun.getStartSolar()
        dates = [first.nextYear(10 * i) for i in range(13)]
        yield np.array([jd_of(datetime(z.getYear(), z.getMonth(), z.getDay(),
                                       z.getHour(), z.getMinute(), z.getSecond(), tzinfo=CHINA))
                        for z in dates])


def cycle_starts(c, sex, solar, jd_of):
    step = direction(sex, c["bazi"]["stems"][0])
    age = equivalent_years(term_distance(c["bj"], step == 1, solar))
    for year in (360., TROPICAL):
        yield c["bj"] + year * (age + 10 * np.arange(13))
    yield from modern_starts(c["bdt"], sex, step, jd_of)


def contacts(pillar, bazi, annual):
    s, b = pillar
    ys, yb = annual
    diff = (ys // 2 - s // 2) % 5
    clash = (b - yb) % 12 == 6
    return dict(zip(CONTACTS, (
        (s == bazi["dm"]) & (b == bazi["db"]),
        (b - bazi["db"]) % 12 == 6, (b + bazi["db"]) % 12 == 1,
        sum((b - natal) % 12 == 6 for natal in bazi["branches"]),
        (s == ys) & (b == yb), clash, clash & (diff == 2), clash & (diff == 3))))


def roster():
    yield from ("bazi/tai_sui/" + key for key in ("birth_year_identical", "day_identical",
                "day_clash_stem_controls", "day_clash_stem_controlled"))
    for seed in SEEDS:
        for year in YEARS:
            for key in CONTACTS:
                yield f"bazi/xiao/{seed}/{year}/{key}"
    for clock in CLOCKS:
        yield f"bazi/da/{clock}/entry_30_days"
        for sequence in ("major_only", "hour_minor_before_major"):
            for key in CONTACTS:
                yield f"bazi/da/{clock}/{sequence}/{key}"


def curves(c, sex, jd, annual, solar, jd_of):
    out = dict.fromkeys(roster())
    t = np.asarray(jd)
    if t.ndim != 1 or not len(t) or not np.isfinite(t).all() or np.any(np.diff(t) <= 0):
        raise ValueError("ordered daily samples required")
    if t[0] < c["bj"]:
        return out
    z = c["bazi"]
    ys, yb = annual
    if not ys.shape == yb.shape == t.shape:
        raise ValueError("matching year coordinates required")
    day = contacts((z["dm"], z["db"]), z, annual)
    for key, flag in zip(("birth_year_identical", "day_identical", "day_clash_stem_controls",
                          "day_clash_stem_controlled"),
                         ((ys == z["stems"][0]) & (yb == z["branches"][0]),
                          day["annual_identical"], day["annual_clash_stem_controls"],
                          day["annual_clash_stem_controlled"])):
        out["bazi/tai_sui/" + key] = flag
    if sex not in ("M", "F"):
        return out
    hour = z["stems"][3], z["branches"][3]
    # Reconstruct the non-wrapping count from the birth year branch
    # and a continuous local-noon sequence of solar years.
    if np.any(np.diff(t) > 2):
        raise ValueError("solar-year indexing requires a daily grid")
    approx = (t[0] - c["bj"]) / TROPICAL
    first = int((yb[0] - z["branches"][0]) % 12)
    first += 12 * round((approx - first) / 12)
    if first < 0 or abs(first - approx) > 1.1:
        raise ValueError("inconsistent solar-year offset")
    ages = first + np.r_[0, np.cumsum(np.diff(yb) != 0)]
    if not np.array_equal((z["stems"][0]+ages) % 10, ys) or not np.array_equal((z["branches"][0]+ages) % 12, yb):
        raise ValueError("solar year stem/branch discontinuity")
    elapsed = np.floor((t - c["bj"]) / TROPICAL).astype(int)
    for seed in SEEDS:
        for year, index in zip(YEARS, (ages, elapsed)):
            p = minor(index, sex, z["stems"][0], hour, seed)
            for key, flag in contacts(p, z, annual).items():
                out[f"bazi/xiao/{seed}/{year}/{key}"] = flag
    prior = minor(ages, sex, z["stems"][0], hour, "hour")
    sign = direction(sex, z["stems"][0])
    for clock, edges in zip(CLOCKS, cycle_starts(c, sex, solar, jd_of)):
        if edges is None or edges[0] < c["bj"] - 1e-8 or t[-1] >= edges[-1]:
            continue
        index = np.searchsorted(edges, t, side="right")
        prefix = f"bazi/da/{clock}/"
        out[prefix+"entry_30_days"] = np.logical_or.reduce([np.abs(t-e) <= 30 for e in edges[:-1]])
        major = ((z["stems"][1] + sign*index) % 10, (z["branches"][1] + sign*index) % 12)
        for mode in ("major_only", "hour_minor_before_major"):
            if mode == "major_only" and np.any(index == 0):
                continue
            pair = tuple(np.where(index == 0, prev, cur) for prev, cur in zip(prior, major))
            for key, flag in contacts(pair, z, annual).items():
                out[prefix + mode + "/" + key] = flag
    return out
