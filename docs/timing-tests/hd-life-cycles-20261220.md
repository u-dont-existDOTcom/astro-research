# Human Design life cycles and the two solar clocks

## Source recovery

The [IHDS manual catalogue](https://ihdschool.com/digital-products/8/life-cycles-analysis-student-manual)
identifies the 2005 training and the [IHDS services page](https://www.ihdschool.com/personal-services/12/cycle-analysis)
lists the solar, Saturn, Uranus opposition and Kiron cycles. A searchable
[copy of the course transcript](https://studylib.net/doc/28440120/human-design---life-cycles-analysis----ra-uru-hu----4f0b1...)
was consulted for the following distinctions. Its page headers identify
the course. This copy has OCR defects and has not been collated against
the original digital edition. The distinctions below are bounded readings
of that witness and do not authenticate every sentence in the copy.

* Lecture one, pp. 17–19, separates additional unpaired activations,
  personal connections and educational dominance. A return supplying
  the missing endpoint of a natal gate and a return supplying both ends
  of the same channel share a personal classification. We keep these two
  geometries available separately. If neither endpoint was natal, a full
  return channel falls under educational dominance.
* The question about when to give a solar reading and the later discussion
  of 88 degrees describe an earlier Design onset and a solar Personality
  onset. See also the [2025 teaching account](https://humandesigncollective.com/in-the-shadow-of-the-sun/).
  Compute 88 degrees of actual solar motion, independent of the length in days.
* In the Saturn, Kiron and Uranus lectures, the proposed timing of a
  consultation differs from the physical event. The closing Uranus
  discussion emphasizes a transition between nodal themes. The Kiron
  discussion expressly leaves questions of duration unsettled.
  These are reasons to preserve each astronomical pass and avoid deriving
  a daily event forecast from the training's recommended reading ages.

## Calculation and research choices

[Implementation](../../tools/timing_tests/hd_life_cycles.py) obtains
tropical apparent geocentric solar roots, plus a preceding solar arc
root per year, and uses the engine's 13 carriers including the true
nodes. The birth combination must reproduce the existing natal gates.
This checks an independent route through the existing ephemeris. Each
data sample uses the reference chronology's local noon. Solar cycles
have two different updates per year. The following scopes compare how
the two parts might be combined.

1. Latest Personality only.
2. Latest Design only, from the actual 88-degree-prior onset.
3. Both sides of the most recent completed solar return.
4. Asynchronous, with each side changing on its own date. No future
   Personality chart is applied during the earlier Design interval.

Each scope has six exploratory counts. They measure newly added gates
that stay unpaired, electromagnetic completions, compromises, both personal
classes pooled, educational channels, and personal completions where
a node supplies the missing endpoint. Count a channel once even with
multiple carriers and exclude already complete natal channels. One more
binary indicator tracks the interval after the Design change and before
the corresponding solar return. These 25 coordinates have no claim of
calibrated effect size, intensity or topic. Profile and sixth-line-specific
judgment, natal conditioning, and interpretation of individual channels
remain separate research questions. No authority score is introduced.

For the three slow cycles, solve for the first unwrapped 360 degrees of
Saturn and Chiron or 180 degrees of Uranus from the natal longitude.
Split the longitude track at speed zeroes and solve the crossings in
each segment. A shared grid extends 65 years past the latest alternative
birth, to bracket the first cycle and retain retrograde recrossings.
Archive all computed pass offsets privately. A separate set of nine
date-concentration checks marks the earliest, latest, or every pass
in a half-open civil-day bin. This is our exploratory test of the date
itself. A pass outside the chronology contributes no observation. An
arm with no observed pass is unavailable. These sparse dates can have
very low power. The full return-chart readings and interpretation of
multi-year transitions remain open.

## Verification

[Five synthetic tests](../../tests/test_hd_life_cycles.py) check channel
classes, return clock timing, sign wrap and three-pass recovery, civil
bin membership, no support, and the two independent onset dates. A
boundary test caught an exact-return sample misassigned by floating
point rounding. The implementation now checks signed longitude when a
sample is within root tolerance. For 43 invented birth instants per
slow body, all 129 pass lists agreed between one-day and four-day
sampling within 0.000001 days. One Chiron example yielded five passes.
This is a numerical cross-check, not an absolute guarantee at an exact
tangency. The invented three-chart comparison returned 135 cells with
28 of 34 candidates complete. All 11 controls were present.
