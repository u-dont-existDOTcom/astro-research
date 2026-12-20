# BaZi major, minor and annual cycles

## What the sources give us

[San Ming Tong Hui, book II, sections on major fortunes, minor fortunes
and Tai Sui](https://zh.wikisource.org/zh-hant/三命通會/卷二) specifies
three elapsed days per fortune year and ten years per major pillar.
The five-day, three-double-hour example totals 63 double hours, giving
630 conventional days or one year and nine months. The printed passage
contains an apparent repeated unit. [Parallel transcription](https://www.shidianguji.com/zh/book/SK1610/chapter/1kf5v6ol1vhnp)
also contains this difficulty. We use the internally consistent arithmetic,
without reconstructing the damaged wording or claiming a facsimile check.
The annual text describes matching pillars and a branch clash accompanied
by directional stem control. Its other qualifications prevent a fixed
positive or negative reading from geometry alone.

The chapter gives two distinct minor fortunes. The earlier sequence starts
men on Bing-Yin counting forward and women on Ren-Shen counting backward.
The Zui Xing Zi sequence starts one place from the hour pillar with direction
determined by year polarity and sex. A male born in a yang year at Jia-Zi
starts at Yi-Chou and then Bing-Yin. The text uses the minor sequence
before major fortunes start and also compares it with major fortunes later.

[Hong Kong Observatory](https://www.hko.gov.hk/en/gts/time/24solarterms.htm)
gives the twelve alternating month-opening solar longitudes starting at
315 degrees and spaced by 30 degrees. See the pinned lunar-python 1.4.8
source inspected locally, [Yun](https://github.com/6tail/lunar-python/blob/master/lunar_python/eightchar/Yun.py)
and [DaYun](https://github.com/6tail/lunar-python/blob/master/lunar_python/eightchar/DaYun.py),
for two modern conversions and the adjacent birth-month pillar convention.
The online links follow upstream development. The pinned package fixes the
software witness for this experiment.

## Frozen choices and limits

The [implementation](../../tools/timing_tests/bazi_fortune_cycles.py) uses
the same Li Chun year and the same month, local civil day and hour pillars
as the existing engine. For men born in a yang year and women born in a yin
year it moves forward, otherwise backward. Missing explicit sex leaves
direction-dependent signals unavailable. First major pillar is one step
from the natal month. Keep a strict distinction between coordinate
construction and exploratory event concentration.

* 68 major signals. Locate the next opening term for forward motion or the
  preceding term for reverse motion with checked Swiss Ephemeris roots.
  At equality the next term is exclusive and the previous inclusive. Map
  distance divided by three to either 360-day or 365.24219-day years. These
  are two realizations of an age, not a recovered ancient civil calendar.
  Also test the pinned software's double-hour and minute start calculations
  in fixed UTC+08, using ten Gregorian years from the resulting start for
  each next boundary. These last two exchange the start clock only. They
  keep the common natal pillars. A direction disagreement abstains.
  For each clock test one symmetric 30-day entry indicator and two sets
  of eight contacts. One set is major-only with pre-start abstention.
  The other uses the hour-seeded minor sequence until the first major
  boundary. Twelve complete major spans are allowed. The symmetric window
  is an exploratory operational choice and differs from the older smooth
  proximity curve. It carries no precise claim about when events occur.
* 32 minor signals. Two starting rules by two increment conventions
  (Li Chun year or fixed mean tropical year since birth) by eight contacts.
  The increment conventions express uncertainty about annual rollover.
* Four annual coordinates independent of direction. Compare Tai Sui with
  the birth year and day for exact equality and with the day pillar for
  each of two directed stem controls during a six-place branch clash.

Eight contacts track equality to natal day, day-branch opposition, day-branch
six-pair contact, count of opposing natal branches, exact coincidence with
the current year, opposition to its branch, and the two directed stem
controls conditional on this opposition. Applying the same contacts to
both minor and major pillars is our comparison design. No chart strength,
useful deity, auspiciousness or outcome label is imputed. Temporary overlap
of underlying rules is retained and identical rank vectors counted separately.

[Tests](../../tests/test_bazi_fortune_cycles.py) cover the source numbers,
year direction, both minor sequences, directed clashes, exact boundaries,
wrap-around, unavailable support and both pinned modern conversions.
The [comparison runner](../../tools/timing_tests/run_cycle_shift_rank.py)
uses the previous local-noon, window-mean and common circular-shift scheme.
An invented reference plus two alternatives produced 345 cells including
11 controls per chart. All 104 candidate signals were supported on all three.
