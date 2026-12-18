"""Three digital witnesses of Quanshu moving-limit conditions.

Source-local lexical contact facts are supplied explicitly. We do not classify
stars as universally beneficial/adverse, normalize ambiguous terms, select an
any/all reading, infer an actual event, or score a chart.
"""
from __future__ import annotations

from collections.abc import Mapping

WITNESSES = {
    "wikisource_vol3": ("https://zh.wikisource.org/wiki/紫微斗數全書/卷三",262,262,"太陰","吉凶","無救"),
    "shidian_vol5": ("https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzop58rvdbm",54,55,"大陰","吉凶","無故"),
    "nanyang_section50": ("https://www.chenshupaipan.com/books/1/3281.html",8,8,"大陰","順逆","無故"),
}
# Normalize obvious simplified/traditional variants to traditional tokens, but
# not distinct lexical readings (Tai Yin vs Da Yin, literal Kong etc).
BRANCH_A = frozenset((0,2,5,6,8,11))
BRANCH_B = frozenset((1,3,4,7,9,10))
SIX = ("羊","陀","火","鈴","空","劫")
SEVEN = SIX + ("忌",)
ADVERSE_B = ("廉貞","天使") + SEVEN
HELPER = ("左","右","昌","曲")
ANNUAL = ("奏書","將軍","直符","天使","天傷") + SEVEN
LAYERS = frozenset(("natal","major_limit","minor_limit","annual","explicit_mixed_hypothesis"))
GEOMETRIES = frozenset(("same_palace_hypothesis","same_trine_opposition_hypothesis","caller_supplied_other_hypothesis"))


def _tri(x):
    if x is not None and type(x) is not bool:
        raise ValueError("contact must be True, False, or None")
    return x


def _and(*xs):
    return False if False in xs else None if None in xs else True


def _or(*xs):
    return True if True in xs else None if None in xs else False


def _atoms(tokens, contacts):
    return {t:contacts.get(t) for t in tokens}


def _list_arms(atoms):
    return {"named_contacts":atoms,"any_contact":_or(*atoms.values()),"all_contacts":_and(*atoms.values())}


def moving_limit_branch_atoms(*, witness: str, branch: int | None,
                              layer: str, geometry: str,
                              contacts: Mapping[str,bool|None]) -> dict:
    """The paragraph is under the decade heading; generic moving limit is not
    automatically bound to the major or minor branch. Both list readings and
    helper contacts remain separate; missing named contacts remain unknown.
    """
    if witness not in WITNESSES or layer not in LAYERS or geometry not in GEOMETRIES:
        raise ValueError("explicit known witness, layer and geometry required")
    if branch is not None and (type(branch) is not int or not 0<=branch<12):
        raise ValueError("branch must be integer 0..11 or None")
    url,line,_,yin,judgment,rescue=WITNESSES[witness]
    good=("紫微","天府","天同","太陽",yin,"昌","曲","祿存","祿主")
    allowed=set(good+ADVERSE_B+HELPER+("惡殺",))
    if not isinstance(contacts,Mapping) or not set(contacts)<=allowed:
        raise ValueError("use only the named witness-local contact tokens; no silent aliases")
    for v in contacts.values():_tri(v)
    a=None if branch is None else branch in BRANCH_A
    b=None if branch is None else branch in BRANCH_B
    def row(tokens,gate):
        r=_list_arms(_atoms(tokens,contacts))
        r["branch_gate"]=gate
        r["any_candidate"]=_and(gate,r["any_contact"])
        r["all_candidate"]=_and(gate,r["all_contacts"])
        return r
    return {"witness":witness,"source_url":url,"source_line":line,
            "generic_moving_limit_branch":branch,"actor_layer_hypothesis":layer,
            "geometry_hypothesis":geometry,
            "group_A":row(good,a),"group_B":row(ADVERSE_B,b),
            "group_B_generic_malefic_atom":contacts.get("惡殺"),
            "group_B_generic_malefic_gate_candidate":_and(b,contacts.get("惡殺")),
            "helper":_list_arms(_atoms(HELPER,contacts)),
            "judgment_wording":judgment,"rescue_wording":rescue,
            "selected_encounter_reading":None,"event_outcome":None,"score":None}


def decade_condition_atoms(*, witness: str,
                           limit_contacts: Mapping[str,bool|None],
                           limit_layer: str, geometry: str,
                           palace_all_auspicious: bool|None,
                           dignity_favorable: bool|None,
                           dignity_fallen: bool|None,
                           annual_adverse_convergence: bool|None,
                           minor_adverse_encounter: bool|None) -> dict:
    """Named six-star absence and seven-star encounters are different clauses.

    The generic auspiciousness and dignity atoms and cross-period convergence
    are caller-supplied, not inferred from these lexical contacts. Both any
    and all list combination hypotheses are returned; no override.
    """
    if witness not in WITNESSES or limit_layer not in LAYERS or geometry not in GEOMETRIES or not isinstance(limit_contacts,Mapping) or not set(limit_contacts)<=set(SEVEN):
        raise ValueError("recognized source and exact contact tokens required")
    for v in (*limit_contacts.values(),palace_all_auspicious,dignity_favorable,dignity_fallen,
              annual_adverse_convergence,minor_adverse_encounter):_tri(v)
    absence=_and(*(None if x is None else not x for x in _atoms(SIX,limit_contacts).values()))
    mixed=_list_arms(_atoms(SEVEN,limit_contacts))
    return {"witness":witness,"source_line":WITNESSES[witness][1],
            "actor_layer_hypothesis":limit_layer,"geometry_hypothesis":geometry,
            "first_named_six_absence":absence,"seven_encounter":mixed,
            "first_decade_condition_and_hypothesis":_and(palace_all_auspicious,dignity_favorable,absence),
            "cross_period_any_hypothesis":_and(dignity_fallen,mixed["any_contact"],annual_adverse_convergence,minor_adverse_encounter),
            "cross_period_all_hypothesis":_and(dignity_fallen,mixed["all_contacts"],annual_adverse_convergence,minor_adverse_encounter),
            "override":None,"event_outcome":None,"score":None}


def annual_encounter_count_atoms(*, witness:str, encounter_position_count:int|None,
                                 layer:str, geometry:str, contacts:Mapping[str,bool|None]) -> dict:
    """Explicit one-or-two positions in the Tai Sui passage, not number of actors.
    Only source-list contact and count atoms, not a resolved consequence.
    """
    if witness not in WITNESSES or layer not in LAYERS or geometry not in GEOMETRIES or not isinstance(contacts,Mapping) or not set(contacts)<=set(ANNUAL):
        raise ValueError("recognized source and exact Tai Sui contact tokens required")
    if encounter_position_count is not None and (type(encounter_position_count) is not int or encounter_position_count<0 or encounter_position_count>12):
        raise ValueError("supply nonnegative position count 0..12 or None")
    for v in contacts.values():_tri(v)
    count=None if encounter_position_count is None else 1<=encounter_position_count<=2
    return {"witness":witness,"source_line":WITNESSES[witness][2],
            "actor_layer_hypothesis":layer,"geometry_hypothesis":geometry,
            "position_count":encounter_position_count,"one_or_two_positions":count,
            "named_contact_atoms":_list_arms(_atoms(ANNUAL,contacts)),
            "count_contact_binding":None,"event_outcome":None,"score":None}
