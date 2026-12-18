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
