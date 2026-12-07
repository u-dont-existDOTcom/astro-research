"""Eligibility screening for selected BPHS alternative Dasha systems.

This module evaluates only source-stated birth/chart conditions. It does not
calculate Dasha sequences, Dasha balance, or event scores. Ambiguous source
readings are exposed as separate candidate variants rather than collapsed.
All sign indexes are 0..11, Aries=0 through Pisces=11.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


DayNight = Literal["day", "night"]
Paksha = Literal["shukla", "krishna"]
HoraLord = Literal["Sun", "Moon"]


@dataclass(frozen=True)
class ChartContext:
    lagna_sign: int | None = None
    lagna_lord_sign: int | None = None
    tenth_lord_sign: int | None = None
    sun_sign: int | None = None
    rahu_sign: int | None = None
    lagna_navamsa_lord: str | None = None
    lagna_dwadashamsa_sign: int | None = None
    lagna_vargottama: bool | None = None
    birth_day_night: DayNight | None = None
    birth_paksha: Paksha | None = None
    lagna_hora_lord: HoraLord | None = None


@dataclass(frozen=True)
class Eligibility:
    system: str
    variant: str
    eligible: bool | None
    source_rule: str
    note: str = ""


def _valid_sign(value: int | None, name: str) -> None:
    if value is not None and not 0 <= value < 12:
        raise ValueError(f"{name} must be a sign index in 0..11")


def _kendra_trikona_from(reference_sign: int, target_sign: int) -> bool:
    """Kendra/trikona offsets: 1, 4, 5, 7, 9, 10 from the reference sign."""
    offset = (target_sign - reference_sign) % 12
    return offset in {0, 3, 4, 6, 8, 9}


def evaluate_eligibility(context: ChartContext) -> list[Eligibility]:
    """Return source-specific eligibility results for the clearer BPHS systems.

    None means the required chart/birth input was not supplied; it is not a
    negative eligibility result.
    """
    for name in (
        "lagna_sign", "lagna_lord_sign", "tenth_lord_sign", "sun_sign",
        "rahu_sign", "lagna_dwadashamsa_sign",
    ):
        _valid_sign(getattr(context, name), name)

    results: list[Eligibility] = []

    # BPHS 46.17: Rahu is in a Kendra/Trikona from the Lagna lord, but not
    # in Lagna itself. The Sanskrit (lagneshat kendrakonasthé rahau
    # lagnaṃ vinā sthite) and independent translations agree on this polarity.
    required = (context.lagna_sign, context.lagna_lord_sign, context.rahu_sign)
    if any(x is None for x in required):
        eligible = None
    else:
        eligible = (
            context.rahu_sign != context.lagna_sign
            and _kendra_trikona_from(context.lagna_lord_sign, context.rahu_sign)
        )
    results.append(Eligibility(
        "Ashtottari",
        "verse_46_17_rahu_in_kendra_trikona_except_lagna",
        eligible,
        "BPHS Ch.46 v.17: Rahu is in a Kendra/Trikona from the Lagna lord, excluding Lagna.",
        "Confirmed by the Sanskrit verse and independent English renderings; the former opposite-polarity reading was incorrect.",
    ))

    # Chapter 46 assigns verse 23 to Ashtottari and verse 24 to Shodshottari.
    # Keep both clauses separate. The text's relation between v.17 and v.23
    # is not made explicit here, so do not silently combine them.
    if context.birth_day_night is None or context.birth_paksha is None:
        paksha_time = None
    else:
        paksha_time = (
            (context.birth_day_night == "day" and context.birth_paksha == "krishna")
            or
            (context.birth_day_night == "night" and context.birth_paksha == "shukla")
        )
    results.append(Eligibility(
        "Ashtottari",
        "verse_46_23_day_night_plus_paksha",
        paksha_time,
        "BPHS Ch.46 v.23: day birth in Krishna Paksha or night birth in Shukla Paksha.",
        "Second Ashtottari eligibility clause; its relation to v.17 remains unresolved, so it is not silently combined.",
    ))

    if context.birth_paksha is None or context.lagna_hora_lord is None:
        paksha_hora = None
    else:
        paksha_hora = (
            (context.birth_paksha == "krishna" and context.lagna_hora_lord == "Moon")
            or
            (context.birth_paksha == "shukla" and context.lagna_hora_lord == "Sun")
        )
    results.append(Eligibility(
        "Shodshottari",
        "verse_46_24_paksha_plus_lagna_hora",
        paksha_hora,
        "BPHS Ch.46 v.24: Krishna Paksha with Lagna in Moon Hora, or Shukla Paksha with Lagna in Sun Hora.",
        "Independent verse-24 clause; no additional day/night condition appears in this verse.",
    ))

    # Dwadashottari: Lagna Navamsa falls in a sign owned by Venus.
    results.append(Eligibility(
        "Dwadashottari",
        "lagna_navamsa_lord_venus",
        None if context.lagna_navamsa_lord is None
        else context.lagna_navamsa_lord.lower() == "venus",
        "BPHS Ch.46: Lagna occupies a Navamsa of Venus.",
    ))

    # Panchottari: Cancer Lagna and Cancer Dwadashamsa.
    results.append(Eligibility(
        "Panchottari",
        "cancer_lagna_and_cancer_dwadashamsa",
        None if context.lagna_sign is None or context.lagna_dwadashamsa_sign is None
        else context.lagna_sign == 3 and context.lagna_dwadashamsa_sign == 3,
        "BPHS Ch.46: Cancer rising and Cancer Dwadashamsa.",
    ))

    results.append(Eligibility(
        "Shatabdika",
        "lagna_vargottama",
        context.lagna_vargottama,
        "BPHS Ch.46: Lagna is Vargottama.",
    ))

    if context.lagna_sign is None or context.tenth_lord_sign is None:
        chaturashiti = None
    else:
        tenth_sign = (context.lagna_sign + 9) % 12
        chaturashiti = context.tenth_lord_sign == tenth_sign
    results.append(Eligibility(
        "Chaturashiti-sama",
        "tenth_lord_in_tenth",
        chaturashiti,
        "BPHS Ch.46: lord of the tenth house occupies the tenth house.",
    ))

    if context.lagna_sign is None or context.lagna_lord_sign is None:
        dwisaptati = None
    else:
        seventh_sign = (context.lagna_sign + 6) % 12
        dwisaptati = context.lagna_lord_sign in {
            context.lagna_sign, seventh_sign
        }
    results.append(Eligibility(
        "Dwisaptati-sama",
        "lagna_lord_in_lagna_or_seventh",
        dwisaptati,
        "BPHS Ch.46: Lagna lord occupies Lagna or the seventh house.",
    ))

    results.append(Eligibility(
        "Shasthayani",
        "sun_in_lagna",
        None if context.lagna_sign is None or context.sun_sign is None
        else context.sun_sign == context.lagna_sign,
        "BPHS Ch.46: Sun occupies Lagna.",
    ))

    if context.birth_day_night is None or context.lagna_hora_lord is None:
        shattrimshat = None
    else:
        shattrimshat = (
            context.birth_day_night == "day" and context.lagna_hora_lord == "Sun"
        ) or (
            context.birth_day_night == "night" and context.lagna_hora_lord == "Moon"
        )
    results.append(Eligibility(
        "Shattrimshat-sama",
        "day_sun_hora_or_night_moon_hora",
        shattrimshat,
        "BPHS Ch.46: day birth with Lagna in Sun Hora, or night birth with Lagna in Moon Hora.",
    ))

    # These require twilight/elapsed-Ghatika or full Nakshatra-pada calculations.
    results.append(Eligibility(
        "Kaala Dasha",
        "twilight_and_ghatika_rule",
        None,
        "BPHS Ch.46: determined from birth's relation to sunrise/sunset Sandhya and elapsed Ghatikas.",
        "Not evaluated by this module; needs sunrise/sunset and local-time conversion.",
    ))
    results.append(Eligibility(
        "Chakra Dasha",
        "day_night_sandhya_starting_sign",
        None,
        "BPHS Ch.46: starting sign depends on day, night or Sandhya.",
        "Not evaluated by this module; starting-sign rule requires a separate source extraction.",
    ))
    results.append(Eligibility(
        "Kala Chakra Dasha",
        "nakshatra_pada_savya_apsavya",
        None,
        "BPHS Ch.46: Savya/Apsavya cycle depends on Nakshatra Pada and Deha/Jiva signs.",
        "Not evaluated by this module; full sequence and balance rules are not yet implemented.",
    ))

    return results
