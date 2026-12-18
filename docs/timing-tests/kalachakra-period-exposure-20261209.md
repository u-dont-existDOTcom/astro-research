# Kalachakra period-exposure experiment

This is an executable, bounded retrospective discovery design, not independent predictive validation. It uses the already frozen BPHS source registry. It does not require that every textual or software variant be solved before testing a separately identified executable subfamily.

## First executable subfamily

- Longitude-fraction birth balance (BPHS 46.93), two fixed projection clocks, the 17 named ayanamsas in the pinned Moira contract, and the two admitted longitude-balance profiles. Distinct source-pinned software revisions remain separate arms.
- The BPHS row-cycle profile binds Chapter 64 clauses to the natal Amsa and exact Antardasha row occurrence; Chapter 65 uses the exact major-period occurrence in that Amsa. Keep the Goud and VedicPupil Chapter 65 witnesses separate.
- Rao continuous-row arithmetic is an external comparator, not an attested joint BPHS/Rao outcome method. The exploratory adapter binds each occurrence to the Amsa template of its own row. Where a changed row has two printed Amsa labels, keep both consistent zodiac-order label policies; the natal row retains its actual natal Amsa. This adapter is explicitly Savya-only. An Apsavya case is not silently interpreted by it.
- For Chapter 64 retain both v.6 Sun assignments, both v.25 and v.38 readings, and the unresolved Capricorn/Saturn alternatives. The latter comprise both possible occurrences retained together, or the four separate assignments of the two clauses to Capricorn/Aquarius. They are sensitivity policies, not asserted source resolutions.
- Missing clauses mean no matching assertion stated, not a prediction that an event cannot occur. Repeated signs are distinguished by their row positions.

The fixed-15-ghatika and actual-quarter birth-balance formulas are separate unexecuted arms of this bounded experiment. Their astronomical elapsed-time conventions, including the Bhabhog/4 reading versus actual quarter crossing, still need explicit binding. No result from this subfamily is a full-library selection result.

## Measurement

Use a fixed observed civil-day horizon, with the convention recorded before scoring. Retain exact fractional-day exposure to half-open period intervals. An exact-day record is still an uncertain within-day event; its score is the fraction of that day exposed. For an interval-coded record take the mean exposure across all its days. Give events equal weight. Do not sharpen dates or add tolerances.

Report separate endpoints:
- timing-only coverage: any indexed clause in force, a coverage diagnostic rather than a predictive score;
- broad domain overlap: any independently coded domain in an active clause, ignoring polarity and exact semantics; this is deliberately permissive and cannot be called a specific correct prediction;
- strict event semantics: only an explicitly pre-coded source clause that describes the same actual event kind and certainty. Report structural noncoverage and the eligible subset; never promote fear or danger to a realized event.

Core, exact-day and supplementary windows are distinct analysis sets. Use the same circular offset for every event and every variant, taking all offsets of the common observed day horizon. Standardize nonconstant mean scores against their own shift distribution; report the maximum across variants using the same shift rows. These are sensitivity diagnostics, not calibrated p-values without a justified joint null. A constant activation/score is uninformative and receives no standardized rank. Exact equivalent outcomes may share computations, but retain every original arm identity.

Report the observed event-window overlap, expected exposure over the horizon, their difference, per-event contributions, and actual interval exposure/episode counts inside explicitly confirmed quiet periods. The quiet exposure is not a lifetime false-positive estimate; the owner may not have reported every event. Compare with chart decoys in a subsequent chart-specificity experiment. A retrospective winner needs independent testing.

## Implementation

- tools/timing_tests/kalachakra_event_scoring.py: fractional-day union exposure, shared circular offsets, quiet-window burden, and exact occurrence-to-outcome binding.
- tests/test_kalachakra_event_scoring.py: invented-data integrity tests.
- The private caller binds the actual astronomy receipts, event codes, horizon, and private data. It keeps all inputs and person-level results outside this public repository.
