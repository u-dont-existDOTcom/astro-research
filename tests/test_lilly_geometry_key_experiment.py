import unittest
import numpy as np

from tools.timing_tests.lilly_geometry_key_experiment import (
    geometry_arcs, score_geometry_chart, summarize_crossed, GEOMETRIES, ARMS, EXPECTED,
)
from tools.timing_tests.lilly_key_comparison import CANDIDATES, rate_candidates, activation_curve


class GeometryKeyExperimentTests(unittest.TestCase):
    def fixture(self, lat=32):
        ra=np.arange(10)*31.0
        dec=np.linspace(-18,18,10)
        lon=np.arange(10)*35.0
        return geometry_arcs(ra,dec,lon,armc=22,geographic_latitude=lat,
                             obliquity=23.4,fortune=41)

    def test_frozen_rosters(self):
        g=self.fixture()
        self.assertEqual(set(g),set(GEOMETRIES))
        self.assertEqual(len(ARMS),60)
        for name,cell in g.items():
            self.assertEqual(cell["expected"], EXPECTED[name])
            self.assertEqual(cell["valid"], EXPECTED[name])
            self.assertTrue(np.all((cell["arcs"]>=0)&(cell["arcs"]<360)))

    def test_converse_and_equatorial_geometry_at_equator(self):
        g=self.fixture(lat=0)
        for lat in ("body","zero_latitude"):
            for direc in ("forward","converse"):
                ra=g[f"nonangular_equatorial_{lat}_{direc}"]["arcs"]
                reg=g[f"nonangular_regiomontanus_{lat}_{direc}"]["arcs"]
                np.testing.assert_allclose(ra,reg,atol=1e-12)
            f=g[f"nonangular_regiomontanus_{lat}_forward"]["arcs"]
            c=g[f"nonangular_regiomontanus_{lat}_converse"]["arcs"]
            np.testing.assert_allclose(c,(-f)%360,atol=1e-10)

    def test_angular_reference_and_no_crossing(self):
        g=self.fixture()
        old=g["angular_legacy10"]["arcs"]
        strict=g["angular_strict7"]["arcs"]
        np.testing.assert_allclose(strict[:14],np.r_[old[:7],old[10:17]])
        np.testing.assert_allclose(strict[14:],np.array([old[20+i+j*10] for i in range(7) for j in (0,1)]))
        high=self.fixture(lat=85)
        self.assertGreater(high["angular_legacy10"]["clipped_crossings"],0)
        self.assertIsNone(high["angular_strict7"]["arcs"])
        self.assertIsNotNone(high["nonangular_equatorial_body_forward"]["arcs"])
        self.assertIsNone(high["nonangular_regiomontanus_body_forward"]["arcs"])

    def test_source_abstention_normalization_and_zero_exposure(self):
        g=self.fixture(lat=85)
        rates=rate_candidates(None,10,11)
        days=np.arange(2200,dtype=float)+1000
        windows=[(1,10),(100,3)]
        shifts=np.array([40,50,60,70])
        row=score_geometry_chart(g,rates,0,days,windows,shifts,keep_null=True)
        a=f"angular_legacy10/{CANDIDATES[0]}"
        b=f"angular_strict7/{CANDIDATES[0]}"
        self.assertEqual(row[b]["status"],"geometry_unavailable")
        self.assertEqual(row[f"angular_strict7/{CANDIDATES[-1]}"]["status"],"geometry_and_clock_unavailable")
        self.assertEqual(row[f"angular_legacy10/{CANDIDATES[-1]}"]["status"],"clock_unavailable")
        curve=activation_curve(g["angular_legacy10"]["arcs"],0,days,1)/40
        self.assertAlmostEqual(row[a]["observed_mean"],(curve[1:11].mean()+curve[100:103].mean())/2)
        row2=score_geometry_chart(g,rates,0,days,windows,shifts,keep_null=False)
        result=summarize_crossed([row,row2])
        self.assertNotIn(b,result["source_complete"])
        self.assertEqual(result["raw_excess"]["decoy_max_at_least_reference"],1)
        self.assertEqual(result["per_arm"][a]["available_decoys"],1)
