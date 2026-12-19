import unittest
import numpy as np
from tools.timing_tests.valens_exposure import previous_syzygy, roster, groups, chart_curves, IV_SEED
from tools.timing_tests.cross_family_shift_rank import rank_curve, compare_ranks
from tools.timing_tests.valens_time_lords import PLANETS

POS=dict(zip(PLANETS,(30.,75.,140.,200.,260.,300.,350.)))

class ExposureTests(unittest.TestCase):
    def test_syzygy_exact_and_wrap(self):
        # Invented 12-degree/day synodic phase, new at 0/full at 15/new at 30.
        fn=lambda jd: (50.,(50+12*jd)%360)
        for now,expected,kind in [(0,0,"new"),(0.1,0,"new"),(14.999,0,"new"),
              (15,15,"full"),(29.99,15,"full"),(31,30,"new")]:
            with self.subTest(now=now):
                t,k,m=previous_syzygy(now,fn)
                self.assertAlmostEqual(t,expected,places=7)
                self.assertEqual(k,kind)
                self.assertAlmostEqual((m-(50+12*expected)+180)%360-180,0,places=5)
        with self.assertRaises(ValueError):
            previous_syzygy(3,lambda jd:(0.,30.))

    def test_complete_roster_class_fractions_and_bins(self):
        ids=roster()
        self.assertEqual(len(ids),59)
        self.assertEqual(len(set(ids)),59)
        curves=chart_curves(POS,ascendant=2,day_birth=True,
                  elapsed_edges=np.arange(0.,4001.),syzygy_longitude=12)
        self.assertEqual(set(curves),set(ids))
        self.assertTrue(all(v is not None and len(v)==4000 for v in curves.values()))
        for key,v in curves.items():
            self.assertTrue(np.isfinite(v).all() and (v>=0).all())
            if key.endswith("_fraction"):
                self.assertTrue((v<=1).all())
            if key.endswith("benefic_receiver_fraction"):
                self.assertTrue((v+curves[key.replace("benefic","malefic")]<=1+1e-10).all())
        k="valens/vi7_global/sect_luminary_unqualified/subperiod_entry"
        self.assertEqual(curves[k][19],1)
        self.assertEqual(curves[k][18],0)
        self.assertEqual(curves[k][0],0)

    def test_nonunit_elapsed_bins_and_partial_exposure(self):
        c=chart_curves(POS,ascendant=2,day_birth=True,
               elapsed_edges=[18.5,19.5,20.5,26.5],syzygy_longitude=12)
        prefix="valens/vi7_global/sect_luminary_unqualified/"
        np.testing.assert_allclose(c[prefix+"subperiod_entry"],[1,0,0])
        # Sun's next natal planet Venus -> 0.5 favourable exposure in first bin.
        np.testing.assert_allclose(c[prefix+"natural_benefic_receiver_fraction"],[.5,1,1])
        c=chart_curves(POS,ascendant=2,day_birth=True,
                       elapsed_edges=[18.75,19.25],syzygy_longitude=12)
        np.testing.assert_allclose(c[prefix+"natural_benefic_receiver_fraction"],[.5])

    def test_critodemus_date_bridge(self):
        from tools.timing_tests.valens_exposure import critodemus_curves,critodemus_roster
        c=critodemus_curves(POS|{"Moon":185.5},np.arange(0.,4001.))
        self.assertEqual(set(c),set(critodemus_roster()))
        self.assertEqual(len(c),6)
        self.assertTrue(all(v is not None for v in c.values()))
        self.assertEqual(c["critodemus/fixed_360/major_entry"][1800],1)
        self.assertEqual(c["critodemus/julian_36525/major_entry"][1800],0)
        self.assertTrue(all(v is None for v in critodemus_curves(POS,np.arange(10.)).values()))

    def test_missing_data_and_comparison(self):
        c=chart_curves(POS,ascendant=30,day_birth=False,
               elapsed_edges=np.arange(100,600),syzygy_longitude=None)
        self.assertTrue(all(v is None for k,v in c.items() if IV_SEED in k or "asc_successor" in k))
        self.assertTrue(all(v is not None for k,v in c.items() if IV_SEED not in k and "asc_successor" not in k))
        rows=[{k:rank_curve(v,[(10,2),(150,1)], [1,7,50,200]) for k,v in c.items()} for _ in range(2)]
        summary=compare_ranks(rows,groups())
        self.assertLess(len(summary["groups"]["valens_all_exploratory"]["complete"]),59)
        self.assertEqual(summary["groups"]["valens_all_exploratory"]["decoy_at_least_reference"],1)
        c=chart_curves(POS,ascendant=0,day_birth=True,elapsed_edges=[-1,0,1])
        self.assertTrue(all(v is None for v in c.values()))
        with self.assertRaises(ValueError):
            chart_curves(POS,ascendant=0,day_birth=True,elapsed_edges=[0,0,1])

if __name__=="__main__": unittest.main()
