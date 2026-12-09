"""BPHS 74 entry-chart bridge and Chapter 11 house topics.

Generic retrospective research. House topics are not exact event predictions.
No natal record or observation chronology is embedded.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from fractions import Fraction
from typing import Callable, Mapping
import math

from bphs_sudarshana import CLOCKS, LEVELS, Period, periods_at, entry_house_flags
from bphs_planetary_friendship import EXALTATION, PLANETS, planetary_nature

# Chapter 11.2–13: topics, not automatically positive or negative events.
# Preserve broader semantic categories without upgrading children to childbirth,
# parent topics to bereavement, or authority topics to career changes.
HOUSE_TOPICS = {
    1: ("body/general","learning/knowledge","wellbeing"),
    2: ("wealth","agriculture/grain","family/relatives","conflict/enemies"),
    3: ("family/siblings","family/parent","learning/instruction","travel/general"),
    4: ("family/relatives","family/parent","property/land","vehicles","wealth"),
    5: ("learning/knowledge","family/children","status/authority","spiritual/practice"),
    6: ("family/relatives","conflict/enemies","health/injury"),
    7: ("relationship/spouse","travel/general","business","property/lost_articles"),
    8: ("conflict/enemies","wealth/inheritance","property/fortification"),
    9: ("family/relatives","spiritual/practice","travel/pilgrimage","fortune"),
    10: ("status/authority","status/reputation","career","family/parent","travel/foreign","wealth/debt"),
    11: ("wealth","family/children","relationship/spouse","agriculture/livestock"),
    12: ("wealth","conflict/enemies","loss/general"),
}
# Life-risk/longevity subjects in chapter 11 are intentionally not mapped to
# a runnable individual-risk endpoint. The source map documents that limit.
BODIES = tuple(PLANETS) + ("Rahu","Ketu")
NATURE_POLICIES = ("chapter3_natural", "chapter74_sun_exaltation_sensitivity")
MERCURY_POLICIES = ("unknown", "same_sign_malefic_sensitivity")


def _utc(dt: datetime) -> datetime:
    if not isinstance(dt,datetime) or dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError("timezone-aware datetime required")
    return dt.astimezone(timezone.utc)


def _sign(longitude: float) -> int:
    if isinstance(longitude,bool) or not math.isfinite(longitude) or not 0<=longitude<360:
        raise ValueError("finite sidereal longitude in [0,360) required")
    return int(longitude//30)


def _entry_datetime(birth: datetime, age_days: Fraction) -> datetime:
    # Explicit nearest-microsecond projection; preserve exact source-day axis.
    return _utc(birth)+timedelta(microseconds=round(age_days*86400000000))


@dataclass(frozen=True)
class Snapshot:
    instant: datetime
    longitudes: Mapping[str,float]
    provenance: Mapping[str,str|float]
    lagna_longitude: float|None = None

    def signs(self) -> dict[str,int]:
        if set(self.longitudes)!=set(BODIES):
            raise ValueError("exact seven classical planets and both nodes required")
        return {p:_sign(x) for p,x in self.longitudes.items()}


class MoiraEntryProvider:
    """Optional pinned Moira 7.0.0 geocentric provider.

    UTC civil instants are converted by Moira's own UT1 policy. No location is
    needed for entry planets; the natal Lagna requires explicit coordinates.
    Supply the exact package build/ref separately in the provenance label.
    """
    def __init__(self, *, ayanamsa: str, node_mode: str, source_label: str):
        import importlib.metadata
        from moira import Moira,Ayanamsa
        if importlib.metadata.version("moira-astro")!="7.0.0":
            raise ValueError("provider requires moira-astro 7.0.0")
        if ayanamsa not in Ayanamsa.ALL or node_mode not in ("true","mean") or not source_label:
            raise ValueError("explicit ayanamsa, node mode and source build label required")
        self.engine=Moira()
        self.ayanamsa=ayanamsa
        self.node_mode=node_mode
        self.source_label=source_label

    def snapshot(self, instant: datetime, *, natal_coordinates: tuple[float,float]|None=None) -> Snapshot:
        from moira import Body,HouseSystem
        from moira.julian import utc_to_ut1
        instant=_utc(instant)
        chart=self.engine.chart(instant,bodies=list(PLANETS),include_nodes=True)
        ut1=utc_to_ut1(chart.jd_ut)
        offset=self.engine.ayanamsa(ut1,self.ayanamsa,mode="true")
        longitudes={p:(chart.planets[p].longitude-offset)%360 for p in PLANETS}
        node=Body.TRUE_NODE if self.node_mode=="true" else Body.MEAN_NODE
        longitudes["Rahu"]=(chart.nodes[node].longitude-offset)%360
        longitudes["Ketu"]=(longitudes["Rahu"]+180)%360
        lagna=None
        if natal_coordinates is not None:
            lat,lon=natal_coordinates
            if not (math.isfinite(lat) and math.isfinite(lon) and -90<lat<90 and -180<=lon<=180):
                raise ValueError("invalid natal coordinates")
            # Moira's angular ASC is shifted into the supplied sidereal zodiac.
            lagna=self.engine.houses(instant,lat,lon,HouseSystem.WHOLE_SIGN,
                                     ayanamsa_offset=offset).asc%360
        snap=Snapshot(instant,longitudes,{"provider":"moira-astro 7.0.0",
            "build_label":self.source_label,"ayanamsa":self.ayanamsa,"node_mode":self.node_mode,
            "jd_utc":chart.jd_ut,"jd_ut1":ut1,"ayanamsa_degrees":offset},lagna)
        snap.signs()
        return snap


def nature_at(snapshot: Snapshot, active_sign: int, *, nature_policy: str,
              mercury_policy: str) -> dict[str,str]:
    """Source nature inputs with explicit engineering conventions.

    Waxing/waning is determined by elongation, exact syzygies remain unknown.
    Chapter 74.8–9's house-context Sun/exaltation rules are a separate
    sensitivity when applied to the entry-chart rules of 74.24–25.
    """
    if type(active_sign) is not int or not 0<=active_sign<12:
        raise ValueError("invalid active sign")
    if nature_policy not in NATURE_POLICIES or mercury_policy not in MERCURY_POLICIES:
        raise ValueError("explicit nature and Mercury policies required")
    signs=snapshot.signs()
    phase=(snapshot.longitudes["Moon"]-snapshot.longitudes["Sun"])%360
    moon_phase="waxing" if 0<phase<180 else "waning" if 180<phase<360 else "unknown"
    n={p:planetary_nature(p,moon_phase=moon_phase) for p in BODIES}
    if mercury_policy=="same_sign_malefic_sensitivity":
        companions=[p for p in BODIES if p!="Mercury" and signs[p]==signs["Mercury"]]
        if any(n[p]=="malefic" for p in companions):
            n["Mercury"]="malefic"
        elif any(n[p]=="unknown" for p in companions):
            n["Mercury"]="unknown"
        else:
            n["Mercury"]="benefic"
    if nature_policy=="chapter74_sun_exaltation_sensitivity":
        n["Sun"]="benefic" if signs["Sun"]==active_sign else "malefic"
        # Exemption from harm is not a claim of positive benefic results.
        for p in PLANETS:
            if n[p]=="malefic" and signs[p]==EXALTATION[p]:
                n[p]="unknown"
    return {p:"unclassified" if kind=="unknown" else kind for p,kind in n.items()}


@dataclass(frozen=True)
class HouseTopicFlag:
    house: int
    source_verse: str
    topics: tuple[str,...]
    positive: bool
    adverse: bool
    majority_diagnostic: bool


def topic_flags(snapshot: Snapshot, active_sign: int, *, outcome_reading: str,
                nature_policy: str, mercury_policy: str) -> tuple[HouseTopicFlag,...]:
    n=nature_at(snapshot,active_sign,nature_policy=nature_policy,mercury_policy=mercury_policy)
    flags=entry_house_flags(active_sign,snapshot.signs(),n,outcome_reading=outcome_reading)
    return tuple(HouseTopicFlag(f.house,f"11.{f.house+1}",HOUSE_TOPICS[f.house],
                                f.benefic_positive or f.malefic_positive,
                                f.benefic_negative or f.node_harm,
                                f.malefic_majority_diagnostic) for f in flags)


@dataclass(frozen=True)
class EntryAssessment:
    ring: str
    period: Period
    visible_start: Fraction
    visible_end: Fraction
    entry: Snapshot
    house_flags: tuple[HouseTopicFlag,...]


def entry_windows(birth: datetime, natal: Snapshot, age_start: Fraction, age_end: Fraction,
                  *, level: str, clock: str, sequence_policy: str, outcome_reading: str,
                  nature_policy: str, mercury_policy: str,
                  provider: Callable[[datetime],Snapshot]):
    """Enumerate clipped windows but compute at the un-clipped period entry.

    All admitted rings share one astronomical call per boundary. The active
    sign, not the entry chart's ascendant, supplies each rotating reference.
    No future/current transits are substituted for entry snapshots.
    """
    birth=_utc(birth)
    if natal.instant!=birth or natal.lagna_longitude is None:
        raise ValueError("natal snapshot must identify birth instant and Lagna")
    if level not in LEVELS or clock not in CLOCKS:
        raise ValueError("explicit period level and clock required")
    a,b=Fraction(age_start),Fraction(age_end)
    if not 0<=a<b:
        raise ValueError("nonnegative increasing observation bounds required")
    natal_signs=natal.signs()
    index=LEVELS.index(level)
    cursor=a
    while cursor<b:
        periods=periods_at(cursor,lagna=_sign(natal.lagna_longitude),
            moon=natal_signs["Moon"],sun=natal_signs["Sun"],clock=clock,
            sequence_policy=sequence_policy,natal_planet_signs=natal_signs)
        first=periods.rings[0].periods[index]
        instant=_entry_datetime(birth,first.start_day)
        snapshot=provider(instant)
        if _utc(snapshot.instant)!=instant:
            raise ValueError("provider returned wrong entry instant")
        # A caller may choose its own provider implementation, but its declared
        # frame, node policy and build must not vary across natal and entry.
        for key in ("provider","build_label","ayanamsa","node_mode"):
            if not natal.provenance.get(key) or snapshot.provenance.get(key)!=natal.provenance.get(key):
                raise ValueError("entry provider frame/provenance differs from natal")
        for r in periods.rings:
            p=r.periods[index]
            if (p.start_day,p.end_day)!=(first.start_day,first.end_day):
                raise AssertionError("rings do not share the same timing boundary")
            yield EntryAssessment(r.ring,p,max(a,p.start_day),min(b,p.end_day),snapshot,
                topic_flags(snapshot,p.sign,outcome_reading=outcome_reading,
                            nature_policy=nature_policy,mercury_policy=mercury_policy))
        cursor=first.end_day
