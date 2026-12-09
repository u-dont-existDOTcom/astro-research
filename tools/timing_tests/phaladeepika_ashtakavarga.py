"""Phaladeepika 23.3–20, 24.37 and 26.41: raw transit-point diagnostics.

Bindu means a favourable point in these source witnesses. The BPHS
engine calls the same polarity Rekha; do not complement the values by
name. No shodhana/reduction, individual risk estimate, or event score.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Mapping

from bphs_ashtakavarga import (
    PLANETS,SOURCES,REKHA_HOUSES,BAV_TABLE_VARIANTS,
    _validate_sign,compute_sav,
)
from bphs_kalachakra_source import _fraction

# Ch.23 vv.3–9 Sastri's complete seven-planet contributor lists.
# Three source-defined changes relative to the checked Parashara table.
# No independent Lagna target is claimed in this chapter.
PHALA_TABLE = {target: dict(REKHA_HOUSES[target]) for target in PLANETS}
PHALA_TABLE["Moon"]["Moon"] = (1,3,6,7,10,11)
PHALA_TABLE["Moon"]["Mars"] = (2,3,5,6,9,10,11)
PHALA_TABLE["Venus"]["Mars"] = (3,5,6,9,11,12)
# Spot sensitivity only: four complete, same-cardinality Kapoor rows
# superimposed on the complete Sastri baseline. Kapoor has other omitted
# positions, so this is NOT a reconstruction of the entire printed table.
KAPOOR_SPOT = {p: dict(row) for p,row in PHALA_TABLE.items()}
KAPOOR_SPOT["Mars"]["Jupiter"] = (6,8,11,12)
KAPOOR_SPOT["Mercury"]["Mercury"] = (1,3,5,6,7,10,11,12)
KAPOOR_SPOT["Jupiter"]["Jupiter"] = (1,2,4,5,6,9,10,11)
KAPOOR_SPOT["Venus"]["Mars"] = (3,4,6,9,11,12)
TABLES = {
    "kapoor_spot_sensitivity": KAPOOR_SPOT,
    "phaladeepika_23_sastri": PHALA_TABLE,
    "parashara_337": {p:BAV_TABLE_VARIANTS["parashara_337"][p] for p in PLANETS},
    "varahamihira_337": {p:BAV_TABLE_VARIANTS["varahamihira_337"][p] for p in PLANETS},
}
KAKSHA_ORDER = ("Saturn","Jupiter","Mars","Sun","Venus","Mercury","Moon","Ascendant")
KAKSHA_WIDTH = Fraction(15,4)
BAV_TOTALS = {"Sun":48,"Moon":49,"Mars":39,"Mercury":54,"Jupiter":56,"Venus":52,"Saturn":39}


@dataclass(frozen=True)
class RawPoints:
    witness: str
    target: str
    # Row indices are absolute zodiac signs. Store contributing sources,
    # not merely the sum, so the 23.16–19 timing can actually be tested.
    contributors: tuple[frozenset[str],...]

    def __post_init__(self):
        if self.witness not in TABLES or self.target not in PLANETS:
            raise ValueError("invalid raw source identity")
        if len(self.contributors)!=12 or any(not isinstance(x,frozenset) or not x<=set(SOURCES) for x in self.contributors):
            raise ValueError("invalid twelve-sign contributor sets")
        if sum(map(len,self.contributors))!=BAV_TOTALS[self.target]:
            raise ValueError("invalid raw total for declared target")

    @property
    def counts(self):
        return tuple(len(x) for x in self.contributors)


def raw_points(planet_signs:Mapping[str,int],ascendant_sign:int,*,witness:str) -> dict[str,RawPoints]:
    if witness not in TABLES:raise ValueError("explicit BAV witness required")
    if set(planet_signs)!=set(PLANETS):raise ValueError("exact seven classical signs required")
    positions={**planet_signs,"Ascendant":ascendant_sign}
    for p,s in positions.items():_validate_sign(s,p)
    table=TABLES[witness];result={}
    for target in PLANETS:
        cells=tuple(frozenset(source for source in SOURCES
                              if (s-positions[source])%12+1 in table[target][source])
                    for s in range(12))
        row=RawPoints(witness,target,cells)
        assert sum(row.counts)==BAV_TOTALS[target]
        result[target]=row
    return result


def raw_sav(points:Mapping[str,RawPoints]) -> tuple[int,...]:
    if set(points)!=set(PLANETS):raise ValueError("exact seven raw planet rows required")
    if any(not isinstance(v,RawPoints) or v.target!=p for p,v in points.items()):
        raise ValueError("inconsistent row identities")
    if len({v.witness for v in points.values()})!=1:raise ValueError("mixed witnesses")
    out=compute_sav({p:v.counts for p,v in points.items()})
    if sum(out)!=337:raise ValueError("invalid source total")
    return out


def bav_polarity(count:int,*,policy:str) -> str:
    """23.10 preponderance vs 23.11 point-level thematic reading.

    23.11's zero-point personal lifespan claim is not implemented;
    zero is an uncoded row under that policy, not a risk estimate.
    """
    if type(count) is not int or not 0<=count<=8:raise ValueError("invalid BAV point count")
    if policy=="23.10_preponderance":
        return "favourable" if count>4 else "adverse" if count<4 else "equal_unresolved"
    if policy=="23.11_sastri":
        return "favourable" if count>4 else "adverse" if count>0 else "uncoded_zero"
    if policy=="23.11_kapoor_printed":
        if count==8:return "unresolved_printed_omission"
        return "favourable" if count>=4 else "adverse" if count>0 else "uncoded_zero"
    raise ValueError("explicit BAV reading required")


def sav_polarity(count:int,*,policy:str) -> str:
    if type(count) is not int or not 0<=count<=56:raise ValueError("invalid seven-row SAV count")
    if policy=="23.20_strict_28":
        return "favourable" if count>28 else "adverse" if count<28 else "equal_unresolved"
    if policy=="24.37_sastri_inclusive":
        return "favourable" if count>=30 else "middle" if count>=25 else "adverse"
    if policy=="24.37_strict_sanskrit":
        return "favourable" if count>30 else "middle" if count>25 else "adverse" if count<25 else "equal_unresolved"
    raise ValueError("explicit SAV reading required")


@dataclass(frozen=True)
class Kaksha:
    witness: str
    target: str
    sign: int
    index: int
    lord: str
    start: Fraction
    end: Fraction
    point_contributed: bool


def kaksha(row:RawPoints,longitude) -> Kaksha:
    """23.16–19: check the contributor of the current 3°45′ section.

    Use half-open spatial cells in the published order, irrespective of
    retrograde motion. Exact degree coordinates, not exact transit times.
    """
    if not isinstance(row,RawPoints):raise ValueError("raw point row required")
    x=_fraction(longitude,"longitude")
    if not 0<=x<360:raise ValueError("longitude outside [0,360)")
    sign=int(x//30);index=int((x%30)//KAKSHA_WIDTH);lord=KAKSHA_ORDER[index]
    start=sign*30+index*KAKSHA_WIDTH
    return Kaksha(row.witness,row.target,sign,index,lord,start,start+KAKSHA_WIDTH,
                  lord in row.contributors[sign])


@dataclass(frozen=True)
class TransitPoints:
    witness: str
    target: str
    sign: int
    bav_count: int
    sav_count: int
    bav_flag: str
    sav_flag: str
    kaksha: Kaksha
    source_26_41_flag: str
    source_26_41_basis: str


def transit_points(points:Mapping[str,RawPoints],target:str,longitude,*,bav_policy:str,
                   sav_policy:str,source_26_41_basis:str) -> TransitPoints:
    """26.41 'more points' is not a unique table/threshold definition.

    Keep explicit own BAV or combined SAV readings, using 23.10/11
    and 23.20/24.37 thresholds respectively. The favourable condition
    may coexist with an adverse house transit. Do not silently override
    other layers or treat a missing favourable flag as an actual harm.
    """
    if source_26_41_basis not in ("own_bav","combined_sav"):
        raise ValueError("explicit 26.41 basis required")
    sav=raw_sav(points)
    if target not in PLANETS:raise ValueError("no node BAV supplied by these sources")
    row=points[target];k=kaksha(row,longitude)
    bc=row.counts[k.sign];sc=sav[k.sign]
    a=bav_polarity(bc,policy=bav_policy);b=sav_polarity(sc,policy=sav_policy)
    selected=a if source_26_41_basis=="own_bav" else b
    f="favourable" if selected=="favourable" else "unresolved" if selected in ("equal_unresolved","uncoded_zero","unresolved_printed_omission") else "not_favourable"
    return TransitPoints(row.witness,target,k.sign,bc,sc,a,b,k,f,source_26_41_basis)
