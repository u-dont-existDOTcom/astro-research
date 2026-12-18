"""Phaladeepika 19.5–26 and 21.3–83: source-indexed thematic coding.

Generic retrospective research metadata, not individual forecasts. The
codes are our selective analytical taxonomy, not a translation or exhaustive
digest of the verses. Fear, loss and family associations do not establish
specific realized events. No individual mortality or medical-risk endpoint.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from typing import Mapping

from phaladeepika_nakshatra_nisarga import (
    VIM_ORDER, VIM_YEARS, SEED_OFFSETS, Period, vim_children,
    shifted_periods, Balance,
)

# Use the established domain vocabulary where possible; general travel is
# separate from foreign travel and relocation. Polarity refers to wording,
# not subjective welfare or probability.
TOPICS = {
    "W": ("wealth/gain", "wealth/loss"), "P": "family/parent",
    "C": "family/children", "R": "family/relatives", "SB": "family/siblings",
    "S": "relationship/spouse", "V": "relationship/women",
    "Q": "conflict/quarrel", "X": "conflict/enemies", "A": "status/authority",
    "N": "status/reputation", "O": "status/office", "L": "property/land",
    "G": "agriculture/grain", "U": ("wellbeing/happiness", "wellbeing/distress"),
    "K": "learning/knowledge", "D": "spiritual/practice",
    "B": ("business/profit", "business/loss"), "T": "travel/general",
    "F": "travel/foreign", "M": "travel/relocation", "H": "health/illness",
    "I": "health/injury", "E": "health/eye", "BL": "health/blood",
    "FI": "safety/fire", "PO": "safety/poison", "WA": "safety/water",
    "TH": "safety/theft", "AN": "safety/animals", "SU": "success/general",
}
MAJOR_LISTS = ("general_5_17", "vimshottari_18_26")
SCHOOLS_41 = ("first_adverse", "second_auspicious")
RAHU_15 = ("both_conditions_sastri", "either_condition_kapoor")
SOURCE_VARIANTS = ("kapoor_base", "sastri_spot_variants")
SOURCE_ORDER = ("Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury", "Ketu", "Venus")

# Verse numbers are stable identifiers. The 19.8 modifier and 19.16
# end-of-period clause are represented separately; they are not full-period
# event rows. Conditional outcomes never silently become unconditional.
GENERAL = (
    (5, "Sun", "Q- A- R- T~ U- FI- C- S-", "sun_adverse"),
    (6, "Sun", "W+ T~ Q- A+ N+ SU+ U+", "sun_favourable"),
    (7, "Moon", "U+ SU+ W+ S+ C+ L+ D+", None),
    (9, "Mars", "W+ H- BL- V~ Q- S- C- R- U-", None),
    (10,"Mercury","R+ U+ N+ K+ S+ C+",None),
    (11,"Jupiter","D+ C+ A+ N+ SU+ S+ R+ U+",None),
    (12,"Venus","U+ W+ V+ K+ T~ A+",None),
    (13,"Saturn","S- C- G- V~ W- H-",None),
    (14,"Rahu","A- TH- PO- FI- C- U- R- N- B- O-",None),
    (15,"Rahu","SU+ U+ W+ N+", "rahu_15"),
    (16,"Rahu","N+ U+ L+", "rahu_sign_vps"),
    (17,"Ketu","X- TH- A- I- H- N- FI- M-",None),
)
VIM_MAJOR = (
    (18,"Sun","W+ W- A+ E- H- S- C- R- P-",None),
    (19,"Moon","W+ W- D+ A+ S+ L+ X- H-",None),
    (20,"Mars","L+ W- W+ A+ SB- C- Q- V~ BL- H- FI-",None),
    (21,"Rahu","H- S- C- PO- X- E- R- A-",None),
    (22,"Jupiter","W+ N+ C+ R+ R- H-",None),
    (23,"Saturn","W+ V~ S- C- H-",None),
    (24,"Mercury","K+ W+ L+ D+ N+ H-",None),
    (25,"Ketu","U- V- A- W- M- H-",None),
    (26,"Venus","S+ W+ B+ G+ P- R- U-",None),
)

# One row per ordered MD/AD position. Page/verse alignment was inspected
# against Kapoor pp.197–208. Only coded topics, not translated passages.
# A second explicit school at 41 is kept out of the base row.
PAIR_CODES = {
    3:"A+ N+ T~ W+ H- P-",
    4:"X+ U+ W+ G+ L+ R+",
    5:"H- O- X- Q- R- A- W- I-",
    6:"X- Q- W- TH- PO- H- E-",
    7:"X+ W+ D+ R+ H-",
    8:"W- C- S- R- H-",
    9:"H-",
    10:"R- Q- X- W- H-",
    11:"G~ G- L- W- C- S- H-",
    12:"C+ P+ W+ U+",
    13:"H- BL- FI- X- TH- U- W-",
    14:"N- X- R- H-",
    15:"D+ A+ R+ W+ U+",
    16:"H- R- C- S-",
    17:"W+ L+ U+",
    18:"U- W- R- WA-",
    19:"W+ G~ C+ R+ V~",
    20:"A+ X+ H+ H-",
    21:"H- I- SB- R- Q- A- TH- FI- W+ G+",
    22:"I- FI- TH- X- A- PO- R- H- E-",
    23:"D+ T~ C+ R+ H-",
    24:"C- R- X- W- H- U-",
    25:"A- X- W- TH-",
    26:"FI- I- M- W- S-",
    27:"X- F~ TH- E-",
    28:"A+ N+ X+ W+ G+ V+",
    29:"W+ C+ L+ X+ R- H-",
    30:"H- WA- PO- AN- V~ R- U-",
    31:"U+ D+ H+ V+ K+",
    32:"H- I- S- C- SB- Q- O-",
    33:"C+ W+ R+ U-",
    34:"H- FI- X- R- Q- I- PO-",
    35:"S+ L+ R- Q- H-",
    36:"X- H- PO- FI- I- E- A- S- C-",
    37:"S- Q- U- R- WA- G- W- C-",
    38:"A- FI- TH- I- H- O- E-",
    39:"U+ N+ C+ A+ R+ SU+",
    40:"V~ N+ R- W- U- C- E-",
    41:"V- H-",
    42:"I- Q- S- C- H- R-",
    43:"W+ G+ S+ C+ U+ D+",
    44:"X+ A+ C+ W+ U+",
    45:"V+ W+ D+ N+ G+ B+ X+",
    46:"R+ W+ X~ L+ D+ N+ R- E- I-",
    47:"R- U- H- TH- A- X- W-",
    48:"G+ W+ V+",
    49:"U+ A+ X+ V+ R+ H- SB- C-",
    50:"H- FI- X- Q- S- C- AN-",
    51:"S+ C+ R+ W+ G+ B+ T~ N+",
    52:"X- R- H- E- W- G-",
    53:"S- R- H- WA-",
    54:"O- Q- R- H- FI- I- PO- X- E-",
    55:"H- I-",
    56:"D+ S+ C+ U+ W+ G+",
    57:"D+ K+ W+ N+ U+",
    58:"U- Q- X- G-",
    59:"D+ W+ R+",
    60:"W+ L+ U+ A+",
    61:"H- E-",
    62:"FI- E- TH- U- O- H-",
    63:"H- E- W- FI- PO- WA- N- O-",
    64:"X+ H+ K+ D+ A+",
    65:"W- D- B- H-",
    66:"Q- X- R- H- W-",
    67:"Q- S- R- C+ N- U-",
    68:"R- Q- H- B+ W+ A~",
    69:"W+ W- C- C+ U-",
    70:"Q- R- SB- TH- FI- X-",
    71:"X- Q- A- FI- TH-",
    72:"C+ D+ W+ L+ A+",
    73:"X- Q- I- W- O-",
    74:"C+ A+ L+ W+ X- G-",
    75:"W+ U+",
    76:"H- E- A- R-",
    77:"H- I- W-",
    78:"H- BL- W+ L+ V~ O-",
    79:"W+ C+ R+ X+ FI- TH- PO- I-",
    80:"D+ S+ C+ A+ U+",
    81:"A+ S+ W+ U+",
    82:"C+ W+ L+ N+ A+ X+ H-",
    83:"C- U- H- FI- V~",
}

# These are audited local changes, NOT a complete independent Sastri
# retranslation. They preserve material differences rather than unioning.
SASTRI_SPOT_CHANGES = {
    9: ((), ("L-",)),
    10: ((), ("O-",)),
    13: ((), ("N-",)),
    58: (("G-",), ("L-",)),
    63: (("W-",), ()),  # svaksaya ambiguous; don't silently equate with money
    68: (("B+",), ("F~",)),
    70: (("SB-",), ("AN-",)),
    81: (("S+",), ("V+",)),
    82: (("L+","W+"), ("U+",)),
}
# Conditions affecting only a part of a verse. Chapter 21.4's adverse
# branch is explicitly conditional in the verse; 21.3 and 21.7's notes
# are commentary, and are not imposed on the base verse.
FATHER_AMBIGUITY = {
    3:"fear/separation in Sanskrit; English possible paternal loss",
    8:"elder loss; Kapoor lists father as one possible elder",
    68:"elder loss, not a uniquely specified parent",
}
# Explicit lexical childbirth candidates after checking the indicated
# Sanskrit/translation witnesses. Preserve the specified sex as a source
# qualifier; do not promote ordinary child acquisition or satisfaction.
BIRTH_LEXICAL = {
    12:"daughter_birth",
    67:"daughter_birth",
    69:"delivery",
    72:"son_birth",
    74:"son_birth",
}

@dataclass(frozen=True)
class Topic:
    domain: str
    direction: str

@dataclass(frozen=True)
class Row:
    identifier: str
    verse: int
    parent: str
    child: str | None
    topics: tuple[Topic, ...]
    condition: str | None = None
    lexical_candidate: str | None = None
    note: str | None = None


def decode(codes) -> tuple[Topic, ...]:
    out=[]
    for token in codes.split() if isinstance(codes,str) else codes:
        raw,direction=token[:-1],token[-1:]
        if raw not in TOPICS or direction not in ("+","-","~"):
            raise ValueError("unknown code")
        name=TOPICS[raw]
        if isinstance(name,tuple):
            if direction=="~": raise ValueError("direction required for split domain")
            name=name[0 if direction=="+" else 1]
        out.append(Topic(name,{"+":"favourable","-":"adverse","~":"neutral"}[direction]))
    return tuple(dict.fromkeys(out))


def major_rows(reading: str) -> tuple[Row,...]:
    if reading not in MAJOR_LISTS:raise ValueError("explicit major list required")
    table=GENERAL if reading==MAJOR_LISTS[0] else VIM_MAJOR
    return tuple(Row(f"19.{n}",n,p,None,decode(c),cond,
                     note="19.8 lunar strength modifier" if n==7 else
                          "19.16 terminal loss clause has no specified interval" if n==16 else None)
                 for n,p,c,cond in table)


def pair_for_verse(verse: int) -> tuple[str,str]:
    if type(verse) is not int or not 3<=verse<=83:
        raise ValueError("pair verse must be 3..83")
    md,offset=divmod(verse-3,9)
    return SOURCE_ORDER[md],SOURCE_ORDER[(md+offset)%9]


def pair_rows(*, school_41: str, source_variant: str) -> tuple[Row,...]:
    if school_41 not in SCHOOLS_41 or source_variant not in SOURCE_VARIANTS:
        raise ValueError("explicit registered school and variant required")
    rows=[]
    for n,c in PAIR_CODES.items():
        md,ad=pair_for_verse(n)
        if n==41 and school_41=="second_auspicious":c="D+ C+ W+ U+"
        tokens=c.split()
        if source_variant=="sastri_spot_variants" and n in SASTRI_SPOT_CHANGES:
            remove,add=SASTRI_SPOT_CHANGES[n]
            assert all(x in tokens for x in remove)
            tokens=[x for x in tokens if x not in remove]+list(add)
        ident = (("21.41a" if school_41 == "first_adverse" else "21.41b")
                 if n == 41 else "21.4a" if n == 4 else f"21.{n}")
        rows.append(Row(ident,n,md,ad,decode(tokens),lexical_candidate=BIRTH_LEXICAL.get(n),
                        note=FATHER_AMBIGUITY.get(n)))
        if n==4:
            # Keep literal conditional branch distinct from base verse.
            cond="moon_malefic" if source_variant=="sastri_spot_variants" else "moon_adverse"
            codes="H- WA- FI-" if source_variant=="sastri_spot_variants" else "H- WA-"
            rows.append(Row("21.4b",4,md,ad,decode(codes),condition=cond))
    return tuple(rows)


FACT_KEYS=frozenset(("sun_favourable","sun_adverse","rahu_benefic_association",
                     "rahu_good_house","rahu_sign_vps","moon_malefic","moon_adverse"))


def condition_state(row: Row, facts: Mapping[str,bool|None], *, rahu_15: str) -> str:
    """Three-valued logic: active, inactive or unresolved.

    The caller supplies declared placement facts. A missing value does not
    mean false; a failed condition is not evidence for the opposite outcome.
    """
    if rahu_15 not in RAHU_15:raise ValueError("explicit Rahu reading required")
    if set(facts)-FACT_KEYS or any(v is not None and type(v) is not bool for v in facts.values()):
        raise ValueError("invalid condition input")
    if row.condition is None:return "active"
    if row.condition=="rahu_15":
        a,b=(facts.get(k) for k in ("rahu_benefic_association","rahu_good_house"))
        if rahu_15==RAHU_15[0]:
            value=False if False in (a,b) else True if a is True and b is True else None
        else:
            value=True if True in (a,b) else False if a is False and b is False else None
    else:value=facts.get(row.condition)
    return "active" if value is True else "inactive" if value is False else "unresolved"


@dataclass(frozen=True)
class Binding:
    path: tuple[int,...]
    start: Fraction
    end: Fraction
    active: tuple[Row,...]
    unresolved: tuple[Row,...]
    inactive: tuple[Row,...]


def bind_periods(major_periods, *, family: str, major_reading: str,
                 school_41: str, source_variant: str,
                 rahu_15: str, facts: Mapping[str,bool|None]):
    """Bind exact MD and parent-AD occurrences, clipping only after partition.

    No implicit application to third or deeper levels; verse 84's hierarchy
    interpretation remains a separate question. This binding is limited to
    the Janma/shifted-star nine-lord engine, not arbitrary sign-lord periods.
    """
    if family not in ("major","pair"):raise ValueError("explicit family required")
    table=major_rows(major_reading) if family=="major" else pair_rows(school_41=school_41,source_variant=source_variant)
    last=None
    out=[]
    for p in major_periods:
        if p.system not in SEED_OFFSETS or p.lord not in VIM_ORDER or len(p.path)!=1 or p.full_end-p.full_start!=VIM_YEARS[p.lord]:
            raise ValueError("expected full nine-lord major period")
        if last is not None:
            if p.system!=last.system or p.full_start!=last.full_end or p.path!=(last.path[0]+1,) or p.lord!=VIM_ORDER[(VIM_ORDER.index(last.lord)+1)%9]:
                raise ValueError("discontinuous or mixed major sequence")
        last=p
        for q in (p,) if family=="major" else vim_children(p):
            if q.visible_end is None:continue
            matches=[r for r in table if r.parent==p.lord and (r.child is None if family=="major" else r.child==q.lord)]
            classified={k:tuple(r for r in matches if condition_state(r,facts,rahu_15=rahu_15)==k) for k in ("active","unresolved","inactive")}
            out.append(Binding(q.path,q.visible_start,q.visible_end,**classified))
    return tuple(out)


def topic_intervals(bindings, domain: str, *, direction: str|None=None,
                    include_unresolved: bool=False):
    """Thematic interval union, never an individual-event assertion."""
    if direction not in (None,"favourable","adverse","neutral"):
        raise ValueError("invalid direction")
    if domain not in {t.domain for k in TOPICS for c in ("+","-") for t in decode(k+c)}:
        raise ValueError("unknown coded domain")
    result=[]
    for b in bindings:
        rows=b.active+(b.unresolved if include_unresolved else ())
        if any(t.domain==domain and (direction is None or t.direction==direction)
               for r in rows for t in r.topics):
            if result and result[-1][1]==b.start:result[-1]=(result[-1][0],b.end)
            else:result.append((b.start,b.end))
    return tuple(result)


def cycle_exposure(domain: str, *, family: str, major_reading: str,
                   school_41: str, source_variant: str, rahu_15: str,
                   facts: Mapping[str,bool|None], direction: str|None=None):
    """Exact full-cycle coded-topic prevalence; not a calibrated event rate."""
    p=shifted_periods(0,"janma",Balance("full_first_period",Fraction(1)),count=9)
    b=bind_periods(p,family=family,major_reading=major_reading,school_41=school_41,
                   source_variant=source_variant,rahu_15=rahu_15,facts=facts)
    assert b[0].start==0 and b[-1].end==120
    def extent(include):
        return sum((z-a for a,z in topic_intervals(b,domain,direction=direction,
                                                 include_unresolved=include)),Fraction(0))/120
    return extent(False),extent(True)
