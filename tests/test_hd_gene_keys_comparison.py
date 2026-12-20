import unittest
import numpy as np
from tools.timing_tests.hd_gene_keys_comparison import hd_curves,pulse_curves,roster,SPHERES
class TestHDGeneKeys(unittest.TestCase):
    def test_geometry_distinguishes_mixed_and_transit(self):
        tg=np.full((3,13),5);tg[0,0]=2;tg[1,0]=3;tg[1,1]=4
        x=hd_curves({1},tg,((1,2,"a","b"),(3,4,"b","c")),("a","b","c"))
        self.assertEqual(x["hd_overlay/all/mixed_count"].tolist(),[1,0,0])
        self.assertEqual(x["hd_overlay/all/solely_transit_count"].tolist(),[0,1,0])
        self.assertEqual(x["hd_overlay/all/new_center_count"].tolist(),[2,2,0])
        self.assertEqual(x["hd_overlay/sun_earth/new_center_count"].tolist(),[2,0,0])
    def test_pulse_key_vs_line(self):
        a=[dict(side=side,body=body,gate=i+1,line=2) for i,(side,body) in enumerate(SPHERES.values())]
        r=pulse_curves(a,[1,1,4,5],[1,2,2,2])
        self.assertEqual(r["gene_keys_pulse/lifes_work/key"].tolist(),[1,1,0,0])
        self.assertEqual(r["gene_keys_pulse/any_activation_sphere/key_line"].tolist(),[0,1,1,0])
        self.assertEqual(len(roster(tuple("abcdefghi"))),49)
