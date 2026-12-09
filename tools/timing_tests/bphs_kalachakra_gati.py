"""BPHS 46.96–111: named major-period transitions, not Chapter 64 outcomes.

No chart, health prediction or individualized lifespan calculation is embedded.
The two source readings and uncertain wrap/birth conventions are explicit.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Mapping

from bphs_kalachakra_source import ROWS

WITNESSES = ("sanskrit_els", "english_rendering")
WRAP_POLICIES = ("exclude_row_wrap", "admit_named_row_wrap")
BIRTH_POLICIES = ("observed_entries_only", "infer_prior_row_occurrence")
FROG = frozenset((frozenset(("Vi", "Cn")), frozenset(("Le", "Ge"))))
LION = frozenset((frozenset(("Pi", "Sc")), frozenset(("Sg", "Ar"))))

# The Cancer/Leo reversal is special only in a row that reverses its local
# direction between the two frog leaps. S1/1 etc. have ordinary Cancer→Leo.
MONKEY = {
    "S1/2": ("Cn", "Le"), "S2/1": ("Cn", "Le"),
    "S2/4": ("Cn", "Le"), "A1/1": ("Le", "Cn"),
    "A1/4": ("Le", "Cn"), "A2/3": ("Le", "Cn"),
}


@dataclass(frozen=True)
class Entry:
    row_id: str
    position: int
    predecessor: str | None
    sign: str
    start: float
    end: float
    gati: str | None
    row_wrap: bool
    inferred_birth_predecessor: bool


def classify(row: str, position: int, *, wrap_policy: str) -> str | None:
    """Classify only named pairs on a validated BPHS row occurrence."""
    if row not in ROWS or type(position) is not int or not 0 <= position < 9:
        raise ValueError("invalid row occurrence")
    if wrap_policy not in WRAP_POLICIES:
        raise ValueError("explicit row-wrap policy required")
    if position == 0 and wrap_policy == "exclude_row_wrap":
        return None
    a, b = ROWS[row][position-1], ROWS[row][position]
    pair = frozenset((a,b))
    if pair in FROG:
        return "frog"
    if pair in LION:
        return "lion"
    if MONKEY.get(row) == (a,b):
        return "monkey"
    return None


def entries(periods, *, wrap_policy: str, birth_policy: str) -> tuple[Entry, ...]:
    """Retain chronological occurrence identity, including repeated signs.

    Input must contain all nine MDs of one fixed-row BPHS schedule; never
    interpret a clipped AD list, a cross-row Rao schedule or an arbitrary
    subset as a complete cycle. First entry at birth is explicitly censored
    or given its nominal predecessor under the declared birth policy.
    """
    if wrap_policy not in WRAP_POLICIES or birth_policy not in BIRTH_POLICIES:
        raise ValueError("explicit birth and wrap policies required")
    pp = tuple(periods)
    if len(pp) != 9:
        raise ValueError("expected nine major periods")
    row = pp[0]["row_id"]
    if row not in ROWS:
        raise ValueError("unsupported non-BPHS row")
    result = []
    for i,p in enumerate(pp):
        pos = p["position"]
        if (p["row_id"] != row or type(pos) is not int or not 0 <= pos < 9
                or p["sign"] != ROWS[row][pos]):
            raise ValueError("period does not match registered row occurrence")
        start, end = float(p["start"]), float(p["end"])
        if not math.isfinite(start) or not math.isfinite(end) or start >= end:
            raise ValueError("invalid period bounds")
        if i and (pos != (result[-1].position+1)%9
                  or not math.isclose(start,result[-1].end,rel_tol=0,abs_tol=1e-8)):
            raise ValueError("noncontiguous or nonconsecutive periods")
        infer = i == 0 and birth_policy == "infer_prior_row_occurrence"
        admitted = (i > 0 or infer) and (pos != 0 or wrap_policy == "admit_named_row_wrap")
        prev = ROWS[row][pos-1] if admitted else None
        result.append(Entry(row,pos,prev,p["sign"],start,end,
                            classify(row,pos,wrap_policy=wrap_policy) if admitted else None,
                            pos==0,infer and admitted))
    return tuple(result)


# Each tuple gives the clause ID, orientation, transition class, optional
# ordered pair, broad-domain tags, source certainty note, strict event types.
# The generic and directed clauses remain separate rather than counting
# the same event twice. "Fear" and "danger" do not generate strict IDs.
BASE = (
    ("46.101","S","frog",None,
     ("family/relatives","family/parent","safety/poison","health/injury","safety/fire","health/illness","safety/theft"),
     "fear or danger, not realized injury",()),
    ("46.102","S","frog",("Le","Ge"),
     ("family/parent","life-risk","status/authority","health/illness"),
     "alternative adverse possibilities; no certain event",()),
    ("46.103","S","monkey",None,
     ("wealth/loss","agriculture/grain","family/parent","family/relatives","wellbeing/distress"),
     "parent loss explicitly stated alongside alternatives",("father_death",)),
    ("46.104","S","lion",None,
     ("safety/animals","family/relatives","wellbeing/distress"),
     "fear, relationship loss and distress are distinct",()),
    ("46.105","S","lion",None,
     ("safety/fall","safety/poison","health/injury","safety/fire","health/illness"),
     "alternative harms and fears",()),
    ("46.106","A","frog",None,
     ("relationship/spouse","family/children","health/illness","safety/animals","status/office"),
     "distress, fever and status loss; source readings differ on children",()),
    ("46.107","A","monkey",None,
     ("safety/water","status/office","family/parent","status/authority"),
     "father's loss/destruction versus distress; strict type unresolved",()),
    ("46.108","A","lion",None,
     ("family/parent","family/relatives"),
     "parent death explicitly stated, not certainty of a particular person's future",("father_death",)),
    ("46.109a","*","lion",("Pi","Sc"),
     ("health/illness",),"named directed transition",("fever",)),
    ("46.109b","*","frog",("Vi","Cn"),
     ("family/siblings","family/relatives"),"named directed transition; loss/destruction wording",()),
    ("46.110a","*","frog",("Le","Ge"),
     ("relationship/spouse","relationship/women","health/illness"),"wife/woman illness; translation differs",()),
    ("46.110b","*","monkey",("Cn","Le"),
     ("life-risk",),"named direction differs in English witness",()),
    ("46.111a","*","lion",("Sg","Ar"),
     ("family/relatives",),"specific kin loss, not necessarily parent loss",()),
)


def clause_registry(witness: str) -> tuple[dict,...]:
    """Return paraphrased, source-located metadata; witness variants differ."""
    if witness not in WITNESSES:
        raise ValueError("explicit witness required")
    rows = []
    for ident,orientation,gati,pair,tags,note,strict in BASE:
        tags = list(tags)
        if ident == "46.101" and witness == "english_rendering":
            tags.append("conflict/enemies")
            tags.remove("safety/fire")  # absent from inspected English rendering
            tags.remove("health/illness")
        if ident == "46.105":
            tags.append("status/office" if witness == "sanskrit_els" else "property/land")
            if witness == "english_rendering":
                tags.remove("safety/fire")
                tags.append("safety/water")
        if ident == "46.106" and witness == "english_rendering":
            tags.remove("safety/animals")
        if ident == "46.108":
            tags.append("status/office" if witness == "sanskrit_els" else "property/land")
        if ident == "46.110a":
            tags.remove("relationship/spouse" if witness == "sanskrit_els" else "relationship/women")
        if ident == "46.110b" and witness == "english_rendering":
            pair = ("Le","Cn")
        rows.append({"clause_id":ident,"orientation":orientation,"gati":gati,
                     "pair":pair,"event_domains":tuple(sorted(set(tags))),
                     "certainty_note":note,"strict_event_types":strict,
                     "witness":witness,"source_locator":"BPHS 46."+ident.split(".")[1]})
    return tuple(rows)


def bind_gati(periods, *, witness: str, wrap_policy: str, birth_policy: str):
    """Return the existing scorer's interval/record structure for Gati only.

    Every admitted rule applies across the destination MD, not a fitted
    symmetric window around entry. Occupant-nature modulation in 46.111b
    is withheld; no invented net favourable/unfavourable or death forecast.
    """
    clauses = clause_registry(witness)
    bound = []
    for e in entries(periods,wrap_policy=wrap_policy,birth_policy=birth_policy):
        matches = tuple(c for c in clauses if c["gati"] == e.gati
                        and c["orientation"] in ("*",e.row_id[0])
                        and (c["pair"] is None or c["pair"] == (e.predecessor,e.sign)))
        bound.append((e.start,e.end,matches))
    return tuple(bound)
