"""Three-valued diagnostic binding for provisional 1607 limit clauses.

This is not a prediction engine. Lexical contacts and star/layer assignments
require explicit evidence. Only two geometries directly expressed by the
selected wording are evaluated, with explicitly provided branch coordinates.
No modern Zi Wei engine or default transit-aspect map is used.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping, Sequence


@dataclass(frozen=True)
class SamePalaceEvidence:
    """Caller-selected layer and benefic classification; never inferred.

    'benefic_branches' must be the complete candidate set within the declared
    caller-selected layer, or None if completeness cannot be established.
    The source does not select a star layer or resolve the competing taxonomies.
    """
    layer_label: str
    xing_branch: int | None
    benefic_branches: tuple[int, ...] | None

    def __post_init__(self) -> None:
        if not isinstance(self.layer_label, str) or not self.layer_label.strip():
            raise ValueError("explicit layer label required")
        if self.xing_branch is not None:
            _branch(self.xing_branch)
        if self.benefic_branches is not None:
            for branch in self.benefic_branches:
                _branch(branch)

    def matches(self) -> bool | None:
        if self.xing_branch is None or self.benefic_branches is None:
            return None
        return self.xing_branch in self.benefic_branches


def _branch(value: int) -> int:
    if type(value) is not int or not 0 <= value < 12:
        raise ValueError("branch must be an integer in 0..11")
    return value


def evaluate_clause(
    clause: Mapping[str, object],
    *,
    evidence: Mapping[str, bool | None] | None = None,
    limit_branch: int | None = None,
    same_palace: SamePalaceEvidence | None = None,
) -> dict[str, object]:
    """Evaluate one *proposed* conjunction, without returning event outcomes.

    Explicit false is distinct from absent or unknown evidence. Conditions
    evaluated from branch inputs cannot be overridden with supplied booleans.
    The caller may select the candidate layer/limit, but the result does not
    settle that historical assignment. A matched conjunction is NOT an
    empirical prediction or a validated source rule.
    """
    if limit_branch is not None:
        _branch(limit_branch)
    atoms = clause["conditions_all_provisional"]
    if not isinstance(atoms, Sequence) or not atoms:
        raise ValueError("nonempty condition sequence required")
    ids = [a["id"] for a in atoms]
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate condition ids")
    known = {a["id"] for a in atoms if a["kind"] == "explicit_evidence"}
    supplied = {} if evidence is None else dict(evidence)
    if set(supplied) - known:
        raise ValueError("unknown or coordinate-derived evidence key")
    if any(v is not None and type(v) is not bool for v in supplied.values()):
        raise ValueError("explicit evidence must be True, False, or None")
    checks = {}
    for atom in atoms:
        key, kind = atom["id"], atom["kind"]
        if kind == "explicit_evidence":
            value = supplied.get(key)
        elif kind == "limit_branch_in":
            allowed = tuple(_branch(b) for b in atom["allowed_branches"])
            if not allowed:
                raise ValueError("empty allowed branch set")
            value = None if limit_branch is None else limit_branch in allowed
        elif kind == "xing_good_same_palace":
            value = None if same_palace is None else same_palace.matches()
        else:
            raise ValueError(f"unsupported condition kind: {kind}")
        checks[key] = value

    state = ("candidate_not_matched" if any(v is False for v in checks.values())
             else "candidate_unknown" if any(v is None for v in checks.values())
             else "candidate_matched")
    return {
        "clause_id": clause["id"],
        "condition_state": state,
        "conditions": checks,
        "timing_qualifier": clause["timing_qualifier"],
        "same_palace_candidate_layer": (
            same_palace.layer_label if same_palace is not None and
            any(a["kind"] == "xing_good_same_palace" for a in atoms) else None
        ),
        "status": "PROVISIONAL_CONTACT_DIAGNOSTIC_ONLY",
    }
