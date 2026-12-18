# Kalachakra birth-balance time inputs (BPHS 46.90–92)

**Status:** generic calculation adapter with synthetic tests; neither predictive validation nor a private score.

## Source and input binding

BPHS 46.90–91 multiplies the elapsed ghatikas in the natal pada by the total years of its nine-sign Dasha row and divides by 15. Verse 46.92 instead divides by one fourth of the entire Nakshatra's transit duration (Bhabhog). The worked Mrigasira-4 example after 46.94–95 derives elapsed pada time by subtracting three equal-time quarters of Bhabhog from elapsed Nakshatra time (Bhayat). See the [chapter transcription](https://www.siva.sh/brihat-parashara-hora-shastra/46/91-95), [worked example witness](https://divyachadhava.com/en/sanatan-sahitya/bphs-chapter-46-dashas-of-grahas), and [existing source map](bphs-kalachakra-source-map-20261207.md).

The printed example gives 59:31 ghatikas/palas for Bhabhog and 58:15 for Bhayat. Exact division by four gives 14:52:45 ghatikas/palas/vipalas (the printed 14:52:44 is a one-vipala discrepancy). Subtracting three exact quarters gives 13:36:45 elapsed. With the A2/4 100-year row, the fixed divisor consumes 90.75 source years, leaving 2.25 years in Taurus. The 46.92 divisor gives a different balance, 5403/3571 years remaining in Taurus. Preserve the printed discrepancy in the source map; the executable arm uses the stated arithmetic rather than fitting the typo.

A nonuniform lunar speed makes an angular quarter's actual elapsed duration different from Bhabhog/4. Two input conventions are therefore distinct:

| Input convention | Elapsed ghatikas | Quarter duration |
|---|---|---|
| Source-example equal-time partition | 60 × (birth day − Nakshatra ingress day) − (pada−1) × Q | Q = 60 × (Nakshatra egress − ingress)/4 |
| Actual angular crossings (modern sensitivity) | 60 × (birth day − pada ingress day) | 60 × (pada egress − ingress) |

Each convention is evaluated with the fixed-15 and quarter-duration divisors, yielding four named arms. The angular natal pada selects the row in all four. The source-example convention is the textual primary; actual angular crossings are an explicit computational sensitivity, not a separately attested verse. If the equal-time partition conflicts with the angular pada, or the elapsed time equals/exceeds the fixed divisor, preserve an unavailable arm and its reason. No modulo, clipping, reassigning the natal row, or selecting a convention by fit. The longitude formula (46.93) remains unchanged and separately identified.

## Reusable astronomy bridge

[Implementation](../../tools/timing_tests/bphs_kalachakra_time_balance.py) accepts a caller-supplied continuous geocentric sidereal Moon longitude in degrees, on a consistent day coordinate. It brackets all four angular boundary crossings within 3 days of birth, handles 360° wrap, and bisects to 1e-8 day. The 0.25-day search step and numeric tolerance are implementation choices, not source prescriptions. A non-forward or unbracketed local trajectory fails explicitly. The caller must identify the ephemeris, ayanamsa, time-scale and software snapshot, apply the same astronomy at every evaluation, and retain the boundary times and unavailable arms.

The resulting complete BirthBalance objects use the existing nine-MD row cycle and the original full-parent Antardasha partition; no restart at birth. This is a BPHS row-cycle calculation only. A time-balance/Rao combination is not established by this source.

## Comparison boundary

Before evaluating personal records, freeze these four time-based arms and the original longitude arm, all astronomical and clock variants, outcome mappings and event eligibility. The previous Savya-only outcome binding does not yet admit Apsavya decoys. Report decoy eligibility and method availability; never quietly remove charts or reduce a chart's candidate search on the basis of observed fit. Compare on the same age axis, hold event windows fixed, and apply identical method selection to actual and eligible decoy charts. An independent participant/outcome test remains separate.

Tests: [synthetic regression suite](../../tests/test_bphs_kalachakra_time_balance.py), including the source example, uniform and variable lunar speed, wrap, exact boundaries, invalid partitions and unchanged parent-period conservation.
