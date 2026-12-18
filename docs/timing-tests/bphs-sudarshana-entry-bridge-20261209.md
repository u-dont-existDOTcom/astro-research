# Sudarshana period-entry astronomy and house-topic boundary

**Status:** executable generic calculation with synthetic and actual astronomy smoke tests; no private event scoring.

## Source basis and operational choices

[BPHS 74.21–26](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-74/) associates period results with the beginning of the respective year/month and the house treated as the rotating reference. The [modern teaching account](https://www.parasara.net/learn/sudarshan-chakra-intro-l54) explicitly recommends evaluating a period-entry chart rather than reusing the natal planetary placements.

The [BPHS 11.2–13 house-topic witness](https://vedicpupil.in/library/books/brihat-parashara-hora-shastra/chapter-11) supplies the twelve subject lists; [Sanskrit/ELS witness](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-11/) allows cross-checking the assignments. For example, 11.6 names children and learning as fifth-house topics, 11.8 includes spouse and trade in the seventh, and 11.11 explicitly includes the father and livelihood in the tenth. The same subject map applies to each rotating Lagna/Moon/Sun reference. These are topics of inquiry, not exact event assertions. Do not infer childbirth from a children topic, a relationship transition from a spouse topic, or bereavement from a parent topic. Historical longevity and mortality subjects are not exposed as individual-risk endpoints.

The existing Chapter 74.24–25 placement flags retain the English and Sanskrit/ELS readings. The [English rendering](https://devoteesvaishnavas.blogspot.com/2010/02/brihat-parashara-hora-sashtra-by-rishi_519.html) contains the broader rule for benefic placement outside the sixth/twelfth; the Sanskrit/ELS reading differs on those houses. No net score is constructed. A majority of malefics remains an explicit diagnostic rather than an automatic translation of the unspecified classical threshold. The full doctrine also considers aspects, lordship, strength, dignity and divisional charts; these remain outside this entry-placement candidate.

The natural-nature input and two explicit sensitivities are kept separate:
- BPHS 3.11 natural nature, with Moon phase and an explicit Mercury-association choice. Exact elongations 0 and 180 degrees are unclassified.
- Mercury association either remains unclassified or uses a same-sign natural-malefic conjunction operationalization. No claim that the Sanskrit specifies that exact threshold.
- Application of 74.8–9's Sun-in-first and exaltation exemption to the entry-placement calculation is a distinct sensitivity, not a resolved obligation of vv.24–25. Exemption from adverse results is not promoted to a positive benefic classification. The Mercury-association check uses natural natures before the Chapter 74 sensitivity.

## Executable astronomy

[Generic module](../../tools/timing_tests/bphs_sudarshana_entry.py) exposes a callback-based entry enumeration and an optional Moira 7.0.0 adapter.

- Natal Lagna uses explicitly supplied coordinates and Moira's whole-sign angular Ascendant, shifted to the selected sidereal frame. Natal and entry planet longitudes are geocentric; true/mean node modes are distinct, Ketu opposite Rahu.
- Time is the UTC-aware civil instant passed to Moira; it resolves its own UT1 policy. The source-day axis remains exact rational arithmetic. Conversion to datetime rounds to nearest microsecond, a documented engineering convention.
- All admitted rings share one astronomical snapshot at each boundary. The active period sign supplies the rotating reference. If the observation begins midway through a period, use its true entry snapshot and clip only the visible interval. The snapshot must declare a consistent provider, build label, ayanamsa, node mode and instant.
- The 17 named ayanamsas and both node choices are explicit input parameters, not selected defaults. The build label must be tied to the caller's independently verified runtime receipt before a research run. No public code reads private birth inputs.
- The optional adapter uses the Moira public chart, ayanamsa and houses methods. It was checked against the official release snapshot `9dfd55ed96bd03cc04438450571867dbb7131f0f`: synthetic 2000-01-01 12:00 UTC, 0° latitude/longitude; all 34 ayanamsa/node combinations, 204 ring entry assessments across a month boundary. Installed-package hashes matched the previous frozen release receipt; all seven longitudes matched the public sidereal-chart calculation; ascendant shift, opposite nodes, and two distinct entry instants were verified. This is an astronomy/software consistency check, not an independent ephemeris validation.

[Synthetic regression tests](../../tests/test_bphs_sudarshana_entry.py) cover clipping, five-hour boundaries, Lagna-only applicability, nature policies, source topic/verse identity, wrong epoch and frame refusal. The existing period engine is unchanged.

## Next experiment boundary

A future private experiment must freeze a mapping from existing event descriptions to neutral house topics, polarity where evidence supports it, and a declared ring-aggregation policy. Test the unweighted topical overlap separately from direction-sensitive flags, and preserve noncoverage. Comparing three rings or twelve houses can make broad topical overlap nearly ubiquitous, so report background and quiet exposure. A strict event-specific endpoint remains unavailable without additional source rules. Distinguish this placement-only arm from the complete Chapter 74 doctrine and from the 74.27–28 Ashtakavarga corroboration, which still needs operational binding.
