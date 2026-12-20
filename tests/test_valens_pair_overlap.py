import unittest
from itertools import product

from tools.timing_tests.valens_pair_overlap import Flags, Overlap, flags, overlap
from tools.timing_tests.valens_transmission_outcomes import PAIRS


class PairOverlapTests(unittest.TestCase):
    def test_sources_and_order(self):
        self.assertEqual(flags("Sun", "Moon"), Flags(True, False))
        self.assertEqual(flags("Moon", "Sun"), Flags(False, False))
        self.assertEqual(flags("Jupiter", "Jupiter"), Flags(True, False))
        self.assertEqual(flags("Saturn", "Venus"), Flags(False, True))

    def test_unresolved_local_conditions(self):
        for a, b in [("Venus", "Venus"), ("Sun", "Jupiter"), ("Venus", "Mercury")]:
            self.assertEqual(flags(a, b), Flags(False, False))

    def test_retains_both(self):
        mixed = {p for p in PAIRS if flags(*p) == Flags(True, True)}
        self.assertEqual(mixed, {("Moon", "Venus"), ("Mercury", "Jupiter")})
        self.assertEqual(overlap(flags("Sun", "Venus"), flags("Moon", "Venus")),
                         Overlap(True, True, False, False))

    def test_one_sided_is_classified(self):
        blank, one = Flags(False, False), Flags(True, False)
        self.assertEqual(overlap(blank, one), Overlap(False, False, False, False))
        self.assertTrue(overlap(blank, blank).unclassified)
        self.assertTrue(overlap(one, one).both_without_friction)

    def test_person_order_and_totals(self):
        for a, b in product(PAIRS, repeat=2):
            x, y = flags(*a), flags(*b)
            out = overlap(x, y)
            self.assertEqual(out, overlap(y, x))
            self.assertEqual(out.both_without_friction,
                             out.both_social and not out.either_friction)
            if out.unclassified:
                self.assertFalse(any([x.social, y.social, x.friction, y.friction]))
        self.assertEqual(sum(flags(*p).social for p in PAIRS), 12)
        self.assertEqual(sum(flags(*p).friction for p in PAIRS), 17)

    def test_missing_is_not_a_classified_period(self):
        with self.assertRaises(TypeError):
            overlap(None, Flags(False, False))
        with self.assertRaises(ValueError):
            flags("Venus", "other")
