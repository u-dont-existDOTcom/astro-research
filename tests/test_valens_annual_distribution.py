import unittest
from fractions import Fraction as F
from tools.timing_tests.valens_annual_distribution import *

class AnnualDistributionTests(unittest.TestCase):
    def test_literal_tables(self):
        a=DAYS["minor_period_days_literal"]
        expected={"Saturn":F(85),"Sun":F(53)+F(20,24),"Mercury":F(56)+F(16,24),
                  "Venus":F(22)+F(16,24),"Jupiter":F(34),"Moon":F(70)+F(20,24),"Mars":F(42)+F(12,24)}
        self.assertEqual(a,expected)
        self.assertEqual(sum(a.values()),F(731,2))
        self.assertEqual(sum(DAYS["fourfold_minimum_luminary_exceptions"].values()),F(1461,4))
    def test_year_stop_ruler_and_boundary(self):
        args=dict(allocation="minor_period_days_literal",normalization="literal")
        # Libra 28th ordinal year reaches Capricorn, whose ruler is Saturn.
        p=annual_partitions(PRINTED_EXAMPLE_ORDER,185,27,**args)
        self.assertEqual(p[0].ruler,"Saturn")
        self.assertEqual(p[0].end-p[0].start,85)
        self.assertEqual(p[-1].end,28*F(731,2))
        self.assertEqual(annual_distribution_at(PRINTED_EXAMPLE_ORDER,185,p[0].end,**args).ruler,"Mercury")
        self.assertEqual(annual_partitions(PRINTED_EXAMPLE_ORDER,185,29,**args)[0].ruler,"Jupiter")
    def test_fourfold_example_and_normalization(self):
        a=annual_partitions(PRINTED_EXAMPLE_ORDER,185,27,allocation="fourfold_minimum_luminary_exceptions",normalization="literal")
        self.assertEqual([p.end-p.start for p in a],[120,80,32,48,60,25,F(1,4)])
        b=annual_partitions(PRINTED_EXAMPLE_ORDER,185,27,allocation="minor_period_days_literal",normalization="julian_36525")
        self.assertEqual(b[-1].end,28*F(1461,4))
        self.assertEqual(b[0].end-b[0].start,F(85)*F(1461,1462))
    def test_exact_exposure_grid(self):
        import numpy as np
        positions={p:10+20*i for i,p in enumerate(PLANETS)}
        edges=np.arange(1.5,1000.5)
        r=distribution_curves(positions,185,edges)
        self.assertEqual(len(r),18)
        self.assertTrue(all(v is not None and len(v)==len(edges)-1 for v in r.values()))
        for k,v in r.items():
            if k.endswith("_fraction"):
                self.assertTrue(np.all((v>=0)&(v<=1)))
        bad=distribution_curves(positions,185,[-1,0,1])
        self.assertTrue(all(v is None for v in bad.values()))
    def test_reject_unresolved(self):
        with self.assertRaises(ValueError):annual_distribution_at(PLANETS,10,0,allocation="term_count_example",normalization="literal")

if __name__=="__main__":unittest.main()
