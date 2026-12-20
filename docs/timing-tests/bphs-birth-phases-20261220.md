# Kaala and Chakra periods from the birth horizon

The [Kaala](../../tools/timing_tests/bphs_kaala_dasha.py) and
[Chakra](../../tools/timing_tests/bphs_chakra_dasha.py) selectors now
receive an astronomical birth phase from a [shared adapter](../../tools/timing_tests/twilight.py).
These are separate systems. The twelve ten-year signs of Chakra are
distinct from Kalachakra's lunar quarters.

## Textual checks

The Sanskrit of [46.44](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-44/)
through [46.49](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-49/)
and the worked arithmetic in [Padma Nabha Sharma’s commentary](https://archive.org/stream/brihatparasharhorashastrampadmanabhasharma/Brihat%20Parashar%20Hora%20Shastram%20-%20Padma%20Nabha%20Sharma_djvu.txt)
at printed pp. 259–261 support two twilight intervals centered on
sunrise and sunset. Each extends five ghatis on either side. In the
example a birth 2.25 ghatis after sunrise is already 7.25 ghatis into
morning twilight. Multiplying by 4/15 gives 29/15 nominal years, or
one year, eleven months and six days on the worked 360-day scale.
Multiplication by 1 through 9 gives 87 years in total.

The [English parallel](https://divyachadhava.com/en/sanatan-sahitya/bphs-chapter-46-dashas-of-grahas)
reverses the labels Purna and Mugdha relative to Sharma and the
[Sanskrit day rule](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-45/).
Both ordinary phases use 2/15. Swapping the words alone cannot change
the result. We use Purna by day and Mugdha by night. Khanda and Sudha
denote the two twilights.

[46.50](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-50/)
and [46.51](https://enjoylearningsanskrit.com/scriptures/parashara/chapter-46/verse-51/)
give the Chakra starts. Use the rising sign at night, the sign of its
ruler by day and the second sign in twilight. Sharma's twilight example
starts in Leo as the second sign. His Hindi transcription appears to
repeat night in the preceding explanation. Follow the Sanskrit day/night
contrast. Retain reverse order as a sensitivity to the sequential reading.

## Alternative conventions

The [solar horizon helper](../../tools/timing_tests/albiruni_hour_return.py)
now also accepts the apparent disk center. This is closest to the
half-disk wording. Keep the upper limb and geometric center as
alternatives. Existing hour experiments still request their original
two horizons. All use sea level and fixed atmospheric inputs.

The text combines nominal 20-unit ordinary phases and ten-unit twilights
with observed sunrise and sunset. At most latitudes the daylight span
changes with season. The two clocks below are operational alternatives.

* Fixed ghatis last 24 minutes. No rescaling outside the twilights.
  Retain Chakra's start even if Kaala exceeds the stated 20-unit range.
  Withhold the affected phase if the two twilights overlap.
* Seasonal ghatis divide the actual daylight and following night into
  thirty units each. The last five units before a horizon and first five
  after it belong to one twilight. The unit length may change at the horizon.

Use half-open intervals, Lahiri sidereal positions, local noon samples
and one cycle. Zero-length Kaala and horizons beyond the calculated
end are unavailable. No automatic restart. The two year lengths are
360 and 365.25 days. The scoring hypotheses compare Mars/Saturn or
Venus/Jupiter as the active planet or sign ruler. The source specifies
the clocks and gives no generic life-event test. A decade-long signal
cannot isolate an event day.

Six [unit checks](../../tests/test_twilight.py) cover the example,
short and long days, actual horizon order, sign changes and missing
support. The invented fixture gives 3 × 83 cells, including eleven
controls, with all 72 signals available on all three charts.
Run `python3 -m tools.timing_tests.run_cycle_shift_rank --family twilight --smoke --output /tmp/fresh-twilight.json`
with a new external output path.
