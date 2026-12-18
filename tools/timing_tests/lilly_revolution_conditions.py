"""Lilly 1647 pp727–728, 736: source-condition atoms, not event judgments."""

def _tri(v):
    if v is not None and type(v) is not bool:
        raise ValueError("expected True, False, or None")
    return v


def _and(*vs):
    return False if False in vs else None if None in vs else True


def _or(*vs):
    return True if True in vs else None if None in vs else False


def _at_least_two(vs):
    known_true = sum(v is True for v in vs)
    possible = known_true + sum(v is None for v in vs)
    return True if known_true >= 2 else False if possible < 2 else None


def year_lord_condition_atoms(*, natal_powerful, return_powerful,
                              profected_powerful,
                              natal_weak, return_weak,
                              natal_unfortunate, natal_impeded,
                              return_well_disposed, profected_impeded,
                              return_impeded, natal_well_disposed,
                              no_benevolent_configuration,
                              natal_unfortunate_cadent, return_unfortunate_cadent,
                              benevolent_aspect,
                              natal_impeded_by_infortunes, return_impeded_by_infortunes,
                              natal_malevolent_square_or_opposition):
    """Keep scope and source vocabulary separate; require explicit caller facts.

    'Two of the Figures' and 'in both Figures' are deliberately not forced
    into the same condition; no default for profected-vs-natal/return scope.
    Strong, weak, impeded and well disposed are not declared complements.
    """
    values = {k: _tri(v) for k, v in locals().items()}
    a = values
    return {
        "natal_powerful_return_weak": _and(a["natal_powerful"], a["return_weak"]),
        "natal_unfortunate_impeded_return_well_disposed_powerful":
            _and(a["natal_unfortunate"], a["natal_impeded"],
                 a["return_well_disposed"], a["return_powerful"]),
        "radix_and_return_impeded": _and(a["natal_impeded"], a["return_impeded"]),
        "radix_profection_and_return_impeded_candidate":
            _and(a["natal_impeded"], a["profected_impeded"], a["return_impeded"]),
        "both_named_figures_powerful": _and(a["natal_powerful"], a["return_powerful"]),
        "at_least_two_of_three_figures_powerful_candidate":
            _at_least_two((a["natal_powerful"], a["profected_powerful"], a["return_powerful"])),
        "both_well_disposed_no_benevolent_configuration":
            _and(a["natal_well_disposed"], a["return_well_disposed"],
                 a["no_benevolent_configuration"]),
        "both_unfortunate_cadent_benevolent_aspect":
            _and(a["natal_unfortunate_cadent"], a["return_unfortunate_cadent"],
                 a["benevolent_aspect"]),
        "both_impeded_by_infortunes_natal_malevolent_square_or_opposition":
            _and(a["natal_impeded_by_infortunes"], a["return_impeded_by_infortunes"],
                 a["natal_malevolent_square_or_opposition"]),
        "source_inputs": a,
        "selected_scope": None, "score": None, "event_outcome": None,
    }


def ascendant_moon_atoms(*, ascendant_agreement, ascendant_lord_well_dignified,
                        ascendant_lord_combust, moon_powerful, moon_domicile,
                        moon_essential_dignity, moon_weak, moon_unfortunate,
                        nocturnal_nativity):
    """p.736 agreement, combustion and lunar contextual qualifiers.

    Agreement is a supplied source-geometry fact. No orb/house system or
    dignity threshold is inferred; mitigation is conditional on combustion.
    """
    a = {k: _tri(v) for k, v in locals().items()}
    supportive_moon = _or(a["moon_powerful"], a["moon_domicile"], a["moon_essential_dignity"])
    return {
        "ascendant_agreement_and_lord_well_dignified":
            _and(a["ascendant_agreement"], a["ascendant_lord_well_dignified"]),
        "lord_combust": a["ascendant_lord_combust"],
        "combust_and_lunar_mitigation_candidate":
            _and(a["ascendant_lord_combust"], supportive_moon),
        "combust_and_lunar_mitigation_nocturnal_emphasis":
            _and(a["ascendant_lord_combust"], supportive_moon, a["nocturnal_nativity"]),
        "combust_and_moon_both_weak_unfortunate":
            _and(a["ascendant_lord_combust"], a["moon_weak"], a["moon_unfortunate"]),
        "source_inputs": a, "score": None, "event_outcome": None,
    }


def ascendant_geometry(natal_asc_arcminutes, return_asc_arcminutes):
    """Separate exact longitude aspects from same-sign/aspect-sign candidates."""
    for v in (natal_asc_arcminutes, return_asc_arcminutes):
        if type(v) is not int or not 0 <= v < 21600:
            raise ValueError("integer zodiac arcminutes required")
    arc = (return_asc_arcminutes - natal_asc_arcminutes) % 21600
    sign_delta = (return_asc_arcminutes // 1800 - natal_asc_arcminutes // 1800) % 12
    return {"same_longitude": arc == 0, "same_sign": sign_delta == 0,
            "exact_square_or_opposition": arc in (5400, 10800, 16200),
            "sign_square_or_opposition": sign_delta in (3, 6, 9),
            "selected_agreement": None, "selected_geometry": None}


# p737: annual house routing and cross-layer actor identity.
_CLASSICAL = ("saturn", "jupiter", "mars", "sun", "venus", "mercury", "moon")


def _mapped(values, keys, validator):
    if set(values) - set(keys):
        raise ValueError("unexpected source key")
    return {key: validator(values.get(key)) for key in keys}


def _in_range(value, low, high):
    if value is not None and (type(value) is not int or not low <= value <= high):
        raise ValueError("invalid coordinate")
    return value


def annual_house_sign_atoms(*, natal_cusp_signs, return_asc_sign, natal_house_unfortunate):
    """p737's explicit sign comparison. Repeated cusp signs may match twice.

    0=Aries through 11=Pisces; no inference of house-boundary containment,
    house system, house misfortune, or other unnamed adverse houses.
    """
    asc = _in_range(return_asc_sign, 0, 11)
    cusps = _mapped(natal_cusp_signs, range(1, 13), lambda v: _in_range(v, 0, 11))
    unfortunate = _mapped(natal_house_unfortunate, range(1, 13), _tri)
    matches = {h: None if v is None or asc is None else v == asc for h, v in cusps.items()}
    named = {h: _and(matches[h], unfortunate[h]) for h in (6, 7, 12)}
    return {
        "matches": matches, "named_adverse_house_sign": _or(*(matches[h] for h in named)),
        "named_house_unfortunate_emphasis": _or(*named.values()),
        "seventh_conflict_clause": matches[7],
        "seventh_marriage_clause": matches[7],
        "score": None, "event_outcome": None,
    }


def annual_wealth_house_routes(*, natal_second_lord_return_house,
                               return_second_lord_return_house_candidate,
                               fortune_return_house, jupiter_return_house):
    """p737 transfer of significators into return houses; retain scope candidate.

    Caller supplies house placements; no default natal/return lord scope,
    Part of Fortune algorithm, pooling of duplicate houses, or house meanings.
    """
    values = {k: _in_range(v, 1, 12) for k, v in locals().items()}
    return {"source_routes": values, "selected_second_lord_scope": None,
            "score": None, "event_outcome": None}


def annual_adverse_contact_atoms(*, natal_asc_hostile, revolution_asc_hostile,
                                 year_lord_body_contact):
    """p737 retains the identity of the planet signifying the adverse event.

    Hostile beam/place/enmity resolution is a supplied actor-specific fact;
    no choice of ray, chart basis, or subsequent timing method is hidden.
    """
    n = _mapped(natal_asc_hostile, _CLASSICAL, _tri)
    r = _mapped(revolution_asc_hostile, _CLASSICAL, _tri)
    c = _mapped(year_lord_body_contact, _CLASSICAL, _tri)
    rows = {p: {"natal_layer": _and(n[p], c[p]), "return_layer": _and(r[p], c[p])}
            for p in _CLASSICAL}
    return {"rows": rows, "any_same_actor": _or(*(_or(*row.values()) for row in rows.values())),
            "selected_timing_method": None, "score": None, "event_outcome": None}


def annual_pattern_reversal_atoms(*, natal_below_horizon, revolution_above_horizon,
                                  natal_cadent_from_own_house,
                                  revolution_in_own_proper_house):
    """p737 literal ALL examples, not a general majority or inverse rule.

    The source's 'own houses' vocabulary is left as a required supplied fact,
    not silently assigned a domicile or angularity convention.
    """
    a = [_mapped(v, _CLASSICAL, _tri) for v in (
        natal_below_horizon, revolution_above_horizon,
        natal_cadent_from_own_house, revolution_in_own_proper_house)]
    return {"all_below_to_all_above": _and(*a[0].values(), *a[1].values()),
            "all_cadent_to_all_own_house": _and(*a[2].values(), *a[3].values()),
            "score": None, "event_outcome": None}
