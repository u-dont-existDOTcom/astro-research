import unittest
from fractions import Fraction as F
import numpy as np
from tools.timing_tests.albiruni_hour_return import *
class TestHourReturn(unittest.TestCase):
    def test_sunday_printed_16_8_example(self):
        # 4am sunrise, 8pm sunset, 4am following sunrise, Sunday.
        self.assertEqual(temporal_hour(F(4),4,20,28,6),(0,"Sun"))
        self.assertEqual(temporal_hour(F(4)+F(4,3),4,20,28,6),(1,"Venus"))
        self.assertEqual(temporal_hour(20,4,20,28,6),(12,"Jupiter"))
        self.assertEqual(temporal_hour(F(27)+F(2,3),4,20,28,6),(23,"Mercury"))
        self.assertEqual(temporal_hour(28,28,40,52,0),(0,"Moon"))
    def test_reject_invalid(self):
        for b in (3,28):
            with self.assertRaises(ValueError):temporal_hour(b,4,20,28,6)
        with self.assertRaises(ValueError):temporal_hour(7,4,3,28,6)
    def test_solar_month_root_grid(self):
        roots=solar_month_offsets(1000,800,lambda j:((j-1000)*360/365.25+23)%360)
        self.assertGreater(roots[-1],800)
        np.testing.assert_allclose(roots,np.arange(len(roots))*365.25/12,rtol=0,atol=1e-8)
    def test_sampled_support(self):
        roots=tuple(float(x)*30 for x in range(14))
        seeds=dict.fromkeys(SEEDS,"Sun")
        r=sampled_curves([1.,30.,361.,370.],seeds,roots,lambda d:0. if d<30 else 30.)
        self.assertEqual(len(r),36)
        self.assertEqual(r["albiruni_actual_return/solar_month_asc_lord/malefic"].tolist(),[1.,0.,0.,0.])
        self.assertEqual(r["albiruni_actual_return/solar_year_asc_lord/malefic"].tolist(),[1.,1.,0.,0.])
        self.assertEqual(r["albiruni_hour/unequal_apparent_upper_limb/external_return_equal/benefic"].tolist(),[0.,0.,1.,1.])
        self.assertTrue(all(v is None for v in sampled_curves([-1,1],seeds).values()))
        missing=sampled_curves([1.,3.],{})
        self.assertTrue(all(v is None for v in missing.values()))
