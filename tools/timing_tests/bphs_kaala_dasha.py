"""BPHS Ch.46 vv.44-49 Kaala Dasha arithmetic.

The caller supplies the elapsed Ghatikas within the birth phase, already
classified from a location-specific sunrise/sunset calculation. This module
does not calculate twilight boundaries or convert civil clock time.

The source says:
- Purna and Mugdha: elapsed Ghatikas * 2 / 15. Sharma labels the
  day Purna and the night Mugdha, reversed in the parallel English text.
  The two labels give identical arithmetic.
- Khanda (sunrise Sandhya) and Sudha (sunset Sandhya): elapsed Ghatikas * 4 / 15;
- multiply that base by the natural serial number of Sun through Ketu (1..9).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Literal


BirthPhase = Literal["purna", "mugdha", "khanda", "sudha"]

PLANET_ORDER = (
    "Sun", "Moon", "Mars", "Mercury", "Jupiter",
    "Venus", "Saturn", "Rahu", "Ketu",
)
PHASE_RULES: dict[BirthPhase, tuple[float, float]] = {
    "purna": (20.0, 2.0 / 15.0),
    "mugdha": (20.0, 2.0 / 15.0),
    "khanda": (10.0, 4.0 / 15.0),
    "sudha": (10.0, 4.0 / 15.0),
}


@dataclass(frozen=True)
class KaalaPeriod:
    planet: str
    serial_number: int
    years: float


@dataclass(frozen=True)
class KaalaDasha:
    birth_phase: BirthPhase
    elapsed_ghatikas: float
    base_years: float
    periods: tuple[KaalaPeriod, ...]
    total_years: float


def build_kaala_dasha(
    birth_phase: BirthPhase,
    elapsed_ghatikas: float,
) -> KaalaDasha:
    """Build the nine planetary Kaala Dasha periods from source arithmetic."""
    if birth_phase not in PHASE_RULES:
        raise ValueError("birth_phase must be purna, mugdha, khanda or sudha")
    if (
        not isinstance(elapsed_ghatikas, (int, float))
        or isinstance(elapsed_ghatikas, bool)
        or not 0 <= elapsed_ghatikas <= PHASE_RULES[birth_phase][0]
    ):
        raise ValueError(
            f"elapsed_ghatikas must be between 0 and {PHASE_RULES[birth_phase][0]}"
        )
    maximum, multiplier = PHASE_RULES[birth_phase]
    base_years = float(elapsed_ghatikas) * multiplier
    periods = tuple(
        KaalaPeriod(planet, serial, base_years * serial)
        for serial, planet in enumerate(PLANET_ORDER, start=1)
    )
    return KaalaDasha(
        birth_phase=birth_phase,
        elapsed_ghatikas=float(elapsed_ghatikas),
        base_years=base_years,
        periods=periods,
        total_years=sum(item.years for item in periods),
    )
