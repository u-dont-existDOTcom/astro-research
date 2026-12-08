# Moira 7.0.0 — Kalachakra Dasha ayanamsa compatibility

**Date:** 8 December 2026

**Status:** source-verified software option set; parameter arms retained; no personal scoring.

## Version identity and exact source

The inspected GitHub main head is 57cc7e50602d109314f30d52abbfabef8d0c996e. Its pyproject.toml declares moira-astro version 7.0.0. The same commit contains the sidereal registry, Kalachakra catalogue/engine, date-derived astronomy path, and transport tests.

- [Version declaration](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/pyproject.toml)
- [Sidereal registry and Ayanamsa.ALL](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/moira/sidereal.py)
- [Kalachakra catalogue](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/moira/kalachakra_policy.py)
- [Kalachakra named-option validation](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/moira/_kalachakra_types.py)
- [Date-derived astronomy](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/moira/_kalachakra_astronomy.py)
- [Kalachakra API contract](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/wiki/02_services/KALACHAKRA_DASHA_API.md)
- [Discovery/OpenAPI equality test](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/tests/server/test_server_kalachakra_openapi.py)
- [Default ephemeris and coverage](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/README.md)
- [Facade reader initialization and binding](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/moira/_facade_kernel.py)
- [UTC/UT1, Delta-T, and TT/TDB policies](https://github.com/TheDaniel166/moira/blob/57cc7e50602d109314f30d52abbfabef8d0c996e/moira/julian.py)

## Complete named ayanamsa set

The code's Ayanamsa.ALL is ordered as twelve base systems followed by five explicit apparent-star variants. list_ayanamsa_systems() returns the J2000 reference-value dictionary; the five apparent variants are inserted into that dictionary from their corresponding base system. The Kalachakra catalogue returns tuple(Ayanamsa.ALL). The transport test checks that both the discovery response and KalachakraChartRequest.ayanamsa_system OpenAPI enum equal list(Ayanamsa.ALL).

| # | Named option | Class |
|---:|---|---|
| 1 | Lahiri | Base |
| 2 | Fagan-Bradley | Base |
| 3 | Krishnamurti | Base |
| 4 | Raman | Base |
| 5 | Yukteshwar | Base |
| 6 | Djwhal Khul | Base |
| 7 | True Chitrapaksha | Base star-anchored |
| 8 | De Luce | Base |
| 9 | Aldebaran (15 Tau) | Base star-anchored |
| 10 | True Revati | Base star-anchored |
| 11 | True Pushya | Base star-anchored |
| 12 | True Mula | Base star-anchored |
| 13 | True Chitrapaksha (apparent) | Apparent star-anchor variant |
| 14 | Aldebaran (15 Tau, apparent) | Apparent star-anchor variant |
| 15 | True Revati (apparent) | Apparent star-anchor variant |
| 16 | True Pushya (apparent) | Apparent star-anchor variant |
| 17 | True Mula (apparent) | Apparent star-anchor variant |

This explains the apparent count difference: the project overview says twelve admitted ayanamsha systems, while the code/API count is seventeen when the five apparent star-anchor variants are enumerated separately. The five are not five new base traditions; they are different anchor-product conventions for five star-anchored systems.

## Input-basis distinction

The seventeen ayanamsa names apply when Moira derives the Moon from a birth datetime or converts a supplied tropical Moon longitude. A supplied sidereal Moon longitude is already in the sidereal frame and bypasses ayanamsa computation; it is a separate input-basis arm, not an eighteenth ayanamsa. Do not mix these input bases without recording their provenance.

## What the Kalachakra path actually admits

- named_ayanamsa() requires a string in Ayanamsa.ALL. Custom UserDefinedAyanamsa objects, custom offsets and the separate doctrinal ayanamsa object families are not admitted by this Kalachakra input contract.
- Date-derived Kalachakra uses true mode. The base star-anchored systems use astrometric star positions; the five apparent variants use apparent star positions.
- The catalogue lists two executable profiles: bphs_santhanam_longitude_row_cycle_v1 and rao_2000_longitude_continuous_v1. Four other named candidates are explicitly non-selectable.
- The Santhanam/BPHS profile uses the 46.93 longitude-fraction balance. Its source ledger explicitly does not add the fixed-15-ghatika (46.90–91) or actual-quarter-duration (46.92) formulas as switches. Those remain separate source arms in this project's broader specification.
- The API exposes two explicit date-projection clocks: savana_360 and julian_365.25. There is no default clock; the projection is separate from source-year arithmetic.
- The bounded output is nine major-period occurrences, optionally with nine full Antardasha records per parent (90 nodes total). The API states that eligibility is not evaluated.

## Astronomy and reproducibility

A fresh Moira() selects the built-in VSOP87+DE441 provider when no explicit SPK kernel path is configured. The built-in provider advertises coverage JD(TDB) 2287184.5–2688976.5; an explicit SPK reader/kernel path takes precedence. The Kalachakra date-derived path receives the facade-bound reader, records the actual provider identity, and derives an apparent geocentric Moon in the true ecliptic frame with aberration, gravitational-deflection and nutation corrections. UTC-to-UT1 is EOP-first: the bundled IERS-style EOP registry is used when it covers the instant; outside coverage Moira uses its documented fallback. UT1-to-TT uses direct EOP-derived Delta-T when available, otherwise the hybrid Delta-T resolver. TT-to-TDB uses the pinned NAIF LSK naif0012.tls fixed-point conversion. The public Kalachakra result records UT1 numerically and records Delta-T, correction, TDB-TT and ephemeris identity, but it does not expose the UTC-to-UT1 source_mode. Capture utc_to_ut1_with_truth separately to preserve the actual DUT1/EOP branch; also capture delta_t_from_jd_with_truth. Reproduce a result with the actual reader identity, coverage and time-scale receipts, not just the package version.

## Prior-work disposition

**Adapt/compose, not wholesale reuse.** Moira is a useful astronomy/ayanamsa provider and a strong external implementation comparator for the 46.93 longitude-balance/Santhanam row-cycle arm. It is not a full substitute for this research candidate because it does not expose the three BPHS birth-balance formulas as separate choices and the inspected public API does not supply the three outcome registries used here (Chapter 64 Antardasha, Goud Chapter 65 Rasi-Dasha-in-Amsa, and VedicPupil Chapter 65 Navamsha-Dasha). Do not collapse the two Moira executable profiles into one source variant or treat the software implementation as predictive validation.

Machine-readable option manifest: tools/timing_tests/moira_7_0_0_kalachakra_options.json.
