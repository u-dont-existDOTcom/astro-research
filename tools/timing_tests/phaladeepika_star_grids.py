"""Phaladeepika 26.26–28, 35–40 and the Horaratna note on 26.48.

Generic coordinate and selective topic diagnostics. Keep the 27-star
Anga counting, the 28-star line grid and the distinct SBC geometry
separate. No individual life-risk calculation or actual event assertions.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from bphs_kalachakra_source import _fraction
from phaladeepika_nakshatra_nisarga import VIM_ORDER, angular_star
from phaladeepika_outcome_topics import Topic, decode

STARS_27 = (
    "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra",
    "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni",
    "Uttara Phalguni", "Hasta", "Chitra", "Swati", "Vishakha",
    "Anuradha", "Jyeshtha", "Mula", "Purva Ashadha", "Uttara Ashadha",
    "Shravana", "Dhanishta", "Shatabhisha", "Purva Bhadrapada",
    "Uttara Bhadrapada", "Revati",
)
STARS_28 = STARS_27[:21] + ("Abhijit",) + STARS_27[21:]
ABHIJIT_START = Fraction(830, 3)  # 276 degrees 40 minutes
# Two explicit external 28-star input conventions. 26.26 specifies
# membership, not a longitudinal ingress/egress definition.
ABHIJIT_END = {
    "ua_last_quarter": Fraction(280),
    "ashtottari_split": Fraction(280) + Fraction(8, 9),
}

# Printed Kapoor p.252 grid; 7 row pairs + 7 column pairs. These are
# direct endpoints of lines, not a zodiacal opposition aspect.
SAPA_PAIRS = (
    ("Krittika", "Shravana"), ("Rohini", "Abhijit"),
    ("Mrigashira", "Uttara Ashadha"), ("Ardra", "Purva Ashadha"),
    ("Punarvasu", "Mula"), ("Pushya", "Jyeshtha"),
    ("Ashlesha", "Anuradha"),
    ("Bharani", "Magha"), ("Ashwini", "Purva Phalguni"),
    ("Revati", "Uttara Phalguni"), ("Uttara Bhadrapada", "Hasta"),
    ("Purva Bhadrapada", "Chitra"), ("Shatabhisha", "Swati"),
    ("Dhanishta", "Vishakha"),
)
SAPA_OPPOSITE = {s: t for a, b in SAPA_PAIRS for s, t in ((a,b),(b,a))}
SAPA_TARGETS = (1, 3, 5, 7, 10, 19, 23)
SBC_TARGETS = {
    1:"Janma", 10:"Karma", 19:"Adhana", 23:"Vinasha",
    18:"Samudayika", 16:"Sanghatika", 26:"Jati", 27:"Desha", 28:"Abhisheka",
}


def star_at(longitude, *, convention: str) -> str:
    x = _fraction(longitude,"sidereal_longitude")
    if not 0<=x<360: raise ValueError("longitude outside [0,360)")
    if convention == "equal_27": return STARS_27[angular_star(x)[0]]
    if convention not in ABHIJIT_END: raise ValueError("explicit star convention required")
    if ABHIJIT_START<=x<ABHIJIT_END[convention]: return "Abhijit"
    return STARS_27[angular_star(x)[0]]


def count_star(start: str, inclusive: int, *, cycle: str) -> str:
    stars = STARS_27 if cycle=="27" else STARS_28 if cycle=="28" else None
    if stars is None or start not in stars:raise ValueError("star outside selected count cycle")
    if type(inclusive) is not int or not 1<=inclusive<=len(stars):raise ValueError("invalid inclusive count")
    return stars[(stars.index(start)+inclusive-1)%len(stars)]


@dataclass(frozen=True)
class StarContact:
    ordinal: int
    target_star: str
    transit_star: str
    occupation: bool
    line_vedha: bool
    matched: bool
    source: str


def saptashalaka_contacts(natal_star: str, transit_star: str, *,
                          target_cycle: str, contact_policy: str) -> tuple[StarContact,...]:
    """26.26–28 coordinate layer. Occupation/line readings remain distinct.

    The 28-star chart does not uniquely fix the ordinal count convention
    for the named birth-relative targets. Preserve both 27/28 arms.
    Source outcome polarity is not inferred from a bare coordinate match.
    """
    if natal_star not in STARS_28 or transit_star not in STARS_28:
        raise ValueError("invalid star")
    if contact_policy not in ("line_only","occupation_only","either"):
        raise ValueError("explicit contact policy required")
    if target_cycle not in ("27","28") or (natal_star=="Abhijit" and target_cycle=="27"):
        raise ValueError("natal star outside target-count cycle")
    out=[]
    for n in SAPA_TARGETS:
        target=count_star(natal_star,n,cycle=target_cycle)
        occ=target==transit_star
        line=SAPA_OPPOSITE[target]==transit_star
        matched=line if contact_policy=="line_only" else occ if contact_policy=="occupation_only" else occ or line
        out.append(StarContact(n,target,transit_star,occ,line,matched,"26.26–28"))
    return tuple(out)


# Original topic codes; group widths and limb labels are the printed
# positional data. Withhold source-specific health/life-risk outcomes,
# rather than convert danger language to actual injury/death.
_ANGA_GROUPS = {
    "Sun": ((1,"face",""),(4,"head","W+"),(4,"chest","SU+"),
            (4,"right_hand","W+"),(6,"feet","W-"),(4,"left_hand",""),
            (2,"eyes","W+"),(2,"generative_organs","")),
    "Moon": ((2,"face","U-"),(4,"head",""),(2,"back","X+"),
             (2,"eyes","W+"),(5,"chest","U+"),(3,"left_hand","Q-"),
             (6,"feet","F~"),(3,"right_hand","W+")),
    "Mars": ((2,"face",""),(6,"feet","Q-"),(3,"chest","SU+"),
             (4,"left_hand","W-"),(2,"head","W+"),(4,"face","U-"),
             (4,"right_hand","U+"),(2,"eyes","F~")),
    "Mercury_Jupiter_Venus": ((3,"head","U-"),(3,"face","W+"),
              (6,"hands","SU+"),(5,"belly","W+"),(2,"generative_organs","W-"),
              (8,"feet","N+")),
    "Saturn_Rahu_Ketu": ((1,"face","U-"),(4,"right_hand","U+"),
              (3,"right_leg","T~"),(3,"left_leg","W-"),(4,"left_hand","W+"),
              (5,"belly",""),(3,"head","U+"),(2,"eyes","U+"),(2,"back","")),
}
ANGA_FAMILIES = {
    "Sun":("Sun","26.35"), "Moon":("Moon","26.36"), "Mars":("Mars","26.37"),
    **{p:("Mercury_Jupiter_Venus","26.38") for p in ("Mercury","Jupiter","Venus")},
    **{p:("Saturn_Rahu_Ketu","26.39–40") for p in ("Saturn","Rahu","Ketu")},
}


@dataclass(frozen=True)
class Anga:
    lord: str
    ordinal: int
    segment: int
    first: int
    last: int
    limb: str
    topics: tuple[Topic,...]
    source: str
    witness: str
    note: str | None


def anga(lord: str, natal_star: str, transit_star: str, *, witness: str) -> Anga:
    if lord not in ANGA_FAMILIES or natal_star not in STARS_27 or transit_star not in STARS_27:
        raise ValueError("expected named planet and two 27-star coordinates")
    if witness not in ("kapoor_printed","sastri_sanskrit_spot"):
        raise ValueError("explicit witness required")
    ordinal=(STARS_27.index(transit_star)-STARS_27.index(natal_star))%27+1
    family,source=ANGA_FAMILIES[lord]
    cursor=1
    for j,(size,limb,codes) in enumerate(_ANGA_GROUPS[family]):
        end=cursor+size-1
        if cursor<=ordinal<=end:
            note=None
            if family=="Mercury_Jupiter_Venus" and j==2:
                # 26.38 anartha vs Kapoor success. Do not merge.
                if witness=="sastri_sanskrit_spot":codes="U-"
                note="26.38 hand segment outcome differs across witnesses"
            if lord=="Sun" and j in (3,5):
                note="hand laterality follows printed table, Sanskrit wording not resolved"
            if lord=="Mars" and limb=="face":
                note="two separate face segments in the printed/source sequence"
            if not codes and note is None:
                note="coordinate preserved; no admitted non-medical topic"
            return Anga(lord,ordinal,j,cursor,end,limb,decode(codes),source,witness,note)
        cursor=end+1
    raise AssertionError("27-star partition incomplete")


@dataclass(frozen=True)
class Cell:
    row: int
    col: int
    kind: str
    label: str


# The Horaratna supplement (Sastri printed p.310) uses the same 28 outer
# coordinates as the seven-line grid. Distinct inner geometry follows the
# inspected diagram, not the diagram-free 26.48 verse. Consonant slots are
# position IDs pending exact script and equivalence collation.
_EAST = STARS_28[2:9]
_SOUTH = STARS_28[9:16]
_WEST = STARS_28[16:23]
_NORTH = STARS_28[23:]+STARS_28[:2]
_TITHI = {"Nanda":(4,5),"Bhadra":(5,4),"Jaya":(4,3),"Rikta":(3,4),"Purna":(4,4)}
_WEEKDAYS = {"Sunday":"Nanda","Tuesday":"Nanda","Monday":"Bhadra","Wednesday":"Bhadra",
             "Thursday":"Jaya","Friday":"Rikta","Saturday":"Purna"}
_VOWELS = (
    (0,8,"a"),(8,8,"aa"),(8,0,"i"),(0,0,"ii"),
    (1,7,"u"),(7,7,"uu"),(7,1,"r_vocalic"),(1,1,"rr_vocalic"),
    (2,6,"l_vocalic"),(6,6,"ll_vocalic"),(6,2,"e"),(2,2,"ai"),
    (3,5,"o"),(5,5,"au"),(5,3,"anusvara"),(3,3,"visarga"),
)
_SIGN_LABELS=("Ar","Ta","Ge","Cn","Le","Vi","Li","Sc","Sg","Cp","Aq","Pi")


def sbc_grid() -> tuple[Cell,...]:
    cells={}
    def add(row,col,kind,label):
        if (row,col) in cells:raise AssertionError("duplicate grid cell")
        cells[row,col]=Cell(row,col,kind,label)
    for i in range(7):
        add(i+1,8,"star",_EAST[i]);add(8,7-i,"star",_SOUTH[i])
        add(7-i,0,"star",_WEST[i]);add(0,i+1,"star",_NORTH[i])
    for i in range(5):
        add(i+2,7,"consonant_slot",f"E{i+1}")
        add(7,6-i,"consonant_slot",f"S{i+1}")
        add(6-i,1,"consonant_slot",f"W{i+1}")
        add(1,i+2,"consonant_slot",f"N{i+1}")
    signs=_SIGN_LABELS[1:]+_SIGN_LABELS[:1]  # Taurus first east
    for i in range(3):
        add(i+3,6,"sign",signs[i]);add(6,5-i,"sign",signs[i+3])
        add(5-i,2,"sign",signs[i+6]);add(2,i+3,"sign",signs[i+9])
    for row,col,label in _VOWELS:add(row,col,"vowel",label)
    for label,(r,c) in _TITHI.items():add(r,c,"tithi_weekday",label)
    assert len(cells)==81
    return tuple(cells[k] for k in sorted(cells))


_GRID={(c.row,c.col):c for c in sbc_grid()}
_STAR_CELLS={c.label:c for c in _GRID.values() if c.kind=="star"}


def tithi_group(tithi: int) -> str:
    if type(tithi) is not int or not 1<=tithi<=30:raise ValueError("tithi outside 1..30")
    return ("Nanda","Bhadra","Jaya","Rikta","Purna")[(tithi-1)%5]


def weekday_group(weekday: str) -> str:
    if weekday not in _WEEKDAYS:raise ValueError("invalid weekday")
    return _WEEKDAYS[weekday]


def sbc_rays(star: str, *, side_tithi_policy: str) -> dict[str,tuple[Cell,...]]:
    """Three inward rays; left/right relative to facing into the square.

    Side tithi inclusion differs between the prose exclusion and the
    actual examples/diagram; keep both. No name-letter expansion or corner
    exception implied by the plain rays.
    """
    if star not in _STAR_CELLS:raise ValueError("expected a 28-star grid coordinate")
    if side_tithi_policy not in ("geometry_all_cells","prose_excludes_side_tithi"):
        raise ValueError("explicit side-ray policy required")
    c=_STAR_CELLS[star];r,col=c.row,c.col
    inward=(1,0) if r==0 else (-1,0) if r==8 else (0,1) if col==0 else (0,-1)
    dr,dc=inward
    # row increases southward. Inward west => left toward south.
    lr,lc=-dc,dr
    rays={}
    for name,(a,b) in (("front",(dr,dc)),("left",(dr+lr,dc+lc)),("right",(dr-lr,dc-lc))):
        x,y=r+a,col+b
        ray=[]
        while (x,y) in _GRID:
            cell=_GRID[x,y]
            if not (name!="front" and cell.kind=="tithi_weekday" and side_tithi_policy=="prose_excludes_side_tithi"):
                ray.append(cell)
            x,y=x+a,y+b
        rays[name]=tuple(ray)
    return rays


def sbc_directions(lord: str, *, motion: str|None, policy: str) -> tuple[str,...] | None:
    """Horaratna motion-selective arm versus Rao all-three ray arm.

    Caller supplies swift/mean/retrograde; no speed threshold is assumed.
    The mapping uses the declared inward-facing side convention.
    """
    if lord not in VIM_ORDER:raise ValueError("invalid lord")
    if motion not in (None,"swift","mean","retrograde"):raise ValueError("invalid motion category")
    if policy=="all_three":return ("front","left","right")
    if policy!="horaratna_motion":raise ValueError("explicit direction policy required")
    if lord in ("Sun","Moon"):return ("left",)
    if lord in ("Rahu","Ketu"):return ("right",)
    if motion is None:return None
    return ({"swift":"left","mean":"front","retrograde":"right"}[motion],)


def sbc_star_targets(natal_star: str) -> dict[str,str]:
    if natal_star not in STARS_28:raise ValueError("invalid natal star")
    return {label:count_star(natal_star,ordinal,cycle="28") for ordinal,label in SBC_TARGETS.items()}


@dataclass(frozen=True)
class SBCContact:
    target: str
    cell: Cell
    candidate_rays: tuple[str,...]
    selected_rays: tuple[str,...] | None
    matched: bool | None


def sbc_star_contacts(natal_star: str, transit_star: str, lord: str, *,
                      motion: str | None, direction_policy: str,
                      side_tithi_policy: str) -> tuple[SBCContact,...]:
    """Bind the nine named relative stars to plain ray contacts.

    Unavailable motion means unresolved if a candidate ray reaches the
    target; no candidate ray is a definite non-contact. Geometry only:
    no corner/vowel equivalence or benefic/malefic outcome is implied.
    """
    targets=sbc_star_targets(natal_star)
    rays=sbc_rays(transit_star,side_tithi_policy=side_tithi_policy)
    selected=sbc_directions(lord,motion=motion,policy=direction_policy)
    out=[]
    for name,star in targets.items():
        cell=_STAR_CELLS[star]
        candidates=tuple(d for d,ray in rays.items() if cell in ray)
        match=(None if candidates else False) if selected is None else bool(set(candidates)&set(selected))
        out.append(SBCContact(name,cell,candidates,selected,match))
    return tuple(out)


@dataclass(frozen=True)
class SapaTopic:
    contact: StarContact
    lord: str
    source: str
    topic: Topic


def sapa_topics(contacts: tuple[StarContact,...], lord: str, *,
                nature: str | None) -> tuple[SapaTopic,...]:
    """Limited topic binding for 26.26/28, not all the source's outcomes.

    The Sun's named tenth/nineteenth-star line predicates have separate
    thematic labels. Verse 28's business outcome applies to benefic
    contact under the explicitly chosen contact convention. Unknown
    nature never means benefic. Fear/distress is not an observed event.
    """
    if lord not in VIM_ORDER:raise ValueError("unknown lord")
    if nature not in ("benefic","malefic",None):raise ValueError("unknown nature")
    out=[]
    for contact in contacts:
        if lord=="Sun" and contact.line_vedha and contact.matched:
            code={10:"W-",19:"U-"}.get(contact.ordinal)
            if code:
                out.extend(SapaTopic(contact,lord,"26.26",t) for t in decode(code))
        if nature=="benefic" and contact.matched:
            out.extend(SapaTopic(contact,lord,"26.28",t) for t in decode("B-"))
    return tuple(out)
