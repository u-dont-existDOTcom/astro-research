"""Exploratory comparison of two calendars. No inferred relationship outcomes.

Only directly selected clauses without a local predicate qualify. A false
flag means that the filter did not select a clause. It says nothing about
the person's behavior. Global chart conditions remain unresolved.
"""
from dataclasses import dataclass
from functools import lru_cache

from .valens_transmission_outcomes import inspect_transmission

SOCIAL = frozenset(("marriage", "friendship_alliance", "friendship_support",
                    "success_in_associations"))
FRICTION = frozenset(("family_conflict", "interpersonal_conflict",
                      "relationship_conflict", "friendship_separation",
                      "unstable_friendships", "separation",
                      "marital_separation", "separation_from_female_person"))


@dataclass(frozen=True)
class Flags:
    social: bool
    friction: bool


@dataclass(frozen=True)
class Overlap:
    both_social: bool
    either_friction: bool
    both_without_friction: bool
    unclassified: bool


@lru_cache(maxsize=49)
def flags(transmitter: str, receiver: str) -> Flags:
    rows = inspect_transmission(transmitter, receiver, {})["rows"]
    matched = [c for c, status in rows if status == "local_match" and not c.conditions]
    return Flags(
        any(c.endpoint in SOCIAL and c.polarity == "favorable" for c in matched),
        any(c.endpoint in FRICTION and c.polarity == "adverse" for c in matched),
    )


def overlap(a: Flags, b: Flags) -> Overlap:
    """Compare two short periods at the same instant. Columns can overlap."""
    if not isinstance(a, Flags) or not isinstance(b, Flags):
        raise TypeError("two classified periods required")
    both = a.social and b.social
    either = a.friction or b.friction
    return Overlap(both, either, both and not either,
                   not (a.social or b.social or either))
