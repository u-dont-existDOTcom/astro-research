"""Phaladeepika 19.2–4, 21.1–2, 22.15–17: alternative period systems.

All arithmetic is on an exact source-year axis. Generic timing calculations
only; no individual outcome, lifespan or risk assertion. Shifted-star
balance conventions are explicit adaptations of separate source rules.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from bphs_kalachakra_source import _fraction
from bphs_kalachakra_time_balance import MoonCrossings, _crossing_values

# Ashwini=0, Bharani=1, Krittika=2; all star coordinates are zero-based.
SEED_OFFSETS = {"janma": 0, "kshema": 3, "utpanna": 4, "adhana": 7}
VIM_ORDER = ("Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury")
VIM_YEARS = dict(zip(VIM_ORDER, (7, 20, 6, 10, 7, 18, 16, 19, 17)))
NISARGA_ORDER = ("Moon", "Mars", "Mercury", "Venus", "Jupiter", "Sun", "Saturn")
NISARGA_YEARS = dict(zip(NISARGA_ORDER, (1, 2, 9, 20, 18, 20, 50)))
BALANCE_POLICIES = ("fixed_60_remaining_time", "actual_nakshatra_time",
                    "angular_fraction", "full_first_period")
CLOCKS = {"savana_360": Fraction(360), "julian_365.25": Fraction(1461,4)}


def shifted_star(natal_star: int, system: str) -> int:
    """Inclusive counts from birth star: 4th, 5th, 8th."""
    if type(natal_star) is not int or not 0 <= natal_star < 27:
        raise ValueError("natal star index must be 0..26")
    if system not in SEED_OFFSETS:
        raise ValueError("explicit registered seed system required")
    return (natal_star + SEED_OFFSETS[system]) % 27


def angular_star(longitude) -> tuple[int,Fraction]:
    x = _fraction(longitude, "moon_sidereal_longitude")
    if not 0 <= x < 360:
        raise ValueError("longitude outside [0,360)")
    u = x * Fraction(3,40)
    i = int(u)
    return i, u-i


@dataclass(frozen=True)
class Balance:
    policy: str
    remaining_fraction: Fraction | None
    reason: str | None = None


def balance_options(crossings: MoonCrossings) -> tuple[Balance, ...]:
    """Four distinct birth-balance conventions, same measured natal star.

    Fixed 60 follows 19.3. The actual-duration reading is documented by
    Kapoor's commentary, and angular progress/full-start are comparator
    conventions. Applying the natal fraction to a shifted lord is an
    explicit composition, not an additional formula stated in 22.16.
    """
    b, ns, ne, _, _ = _crossing_values(crossings)
    _, elapsed = angular_star(crossings.birth_longitude)
    rem_ghati = (ne-b)*60
    literal = rem_ghati/60
    fixed = (Balance(BALANCE_POLICIES[0], literal)
             if 0 < literal <= 1 else
             Balance(BALANCE_POLICIES[0], None, "remaining_time_exceeds_full_fixed_divisor"))
    return (fixed, Balance(BALANCE_POLICIES[1], (ne-b)/(ne-ns)),
            Balance(BALANCE_POLICIES[2], 1-elapsed),
            Balance(BALANCE_POLICIES[3], Fraction(1)))


@dataclass(frozen=True)
class Period:
    system: str
    path: tuple[int,...]
    lord: str
    full_start: Fraction
    full_end: Fraction

    @property
    def visible_start(self) -> Fraction | None:
        return max(Fraction(0), self.full_start) if self.full_end > 0 else None

    @property
    def visible_end(self) -> Fraction | None:
        return self.full_end if self.full_end > 0 else None


def shifted_periods(natal_star: int, system: str, balance: Balance, *,
                    count: int) -> tuple[Period,...]:
    """Build full parents, including the elapsed part before age zero."""
    seed = shifted_star(natal_star,system)
    if not isinstance(balance,Balance) or balance.policy not in BALANCE_POLICIES or balance.reason is not None:
        raise ValueError("an available explicit balance is required")
    f = _fraction(balance.remaining_fraction,"remaining_fraction")
    if not 0 < f <= 1 or (balance.policy=="full_first_period" and f!=1):
        raise ValueError("invalid remaining fraction")
    if type(count) is not int or not 1 <= count <= 108:
        raise ValueError("count must be in 1..108")
    first=seed%9
    cursor=-(1-f)*VIM_YEARS[VIM_ORDER[first]]
    out=[]
    for i in range(count):
        lord=VIM_ORDER[(first+i)%9]
        end=cursor+VIM_YEARS[lord]
        out.append(Period(system,(i,),lord,cursor,end))
        cursor=end
    return tuple(out)


def vim_children(parent: Period) -> tuple[Period,...]:
    """21.1–2: parent lord first, cyclic order, weight/120.

    Partitions the full parent, never its clipped remainder. Children
    wholly before birth retain their full bounds and no visible bounds.
    This is not a Nisarga subdivision rule.
    """
    if parent.system not in SEED_OFFSETS or parent.lord not in VIM_ORDER or parent.full_end<=parent.full_start:
        raise ValueError("expected valid nine-lord parent")
    width=parent.full_end-parent.full_start
    first=VIM_ORDER.index(parent.lord)
    cursor=parent.full_start
    out=[]
    for i in range(9):
        lord=VIM_ORDER[(first+i)%9]
        end=cursor+width*VIM_YEARS[lord]/120
        out.append(Period(parent.system,parent.path+(i,),lord,cursor,end))
        cursor=end
    assert cursor==parent.full_end
    return tuple(out)


def nisarga_periods() -> tuple[Period,...]:
    """22.17 and Brihat Jataka 8.9: fixed seven natural age periods.

    No Lagna extension/deduction is invented: witnesses disagree and the
    duration is not specified in the cited text. The finite source window
    is not a lifespan estimate; ages outside it are simply uncovered.
    """
    cursor=Fraction(0)
    out=[]
    for i,lord in enumerate(NISARGA_ORDER):
        end=cursor+NISARGA_YEARS[lord]
        out.append(Period("nisarga",(i,),lord,cursor,end))
        cursor=end
    assert cursor==120
    return tuple(out)


def natural_coincidences(ordinary_periods, *, level: str):
    """Brihat Jataka 8.9: overlap of the same ordinary and natural lord.

    The primary verse and Iyer's subperiod note are distinct caller levels.
    Returns only coincidence intervals, not exact events. The supplied
    ordinary periods must all be from one ordered level and clock.
    """
    depths={"major":1,"subperiod":2}
    if level not in depths:raise ValueError("explicit major or subperiod level required")
    pp=tuple(ordinary_periods)
    for i,p in enumerate(pp):
        if p.system not in SEED_OFFSETS or len(p.path)!=depths[level] or p.lord not in VIM_ORDER or p.full_end<=p.full_start:
            raise ValueError("wrong ordinary period family/level")
        if i and (p.system!=pp[0].system or p.full_start<pp[i-1].full_end):
            raise ValueError("ordinary periods overlap or mix systems")
    result=[]
    for p in pp:
        for n in nisarga_periods():
            if p.lord!=n.lord:continue
            a,b=max(p.full_start,n.full_start),min(p.full_end,n.full_end)
            if b>a:result.append((p.path,p.lord,a,b))
    return tuple(result)
