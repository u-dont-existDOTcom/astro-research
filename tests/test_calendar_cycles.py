from datetime import date,datetime,timedelta
import unittest
import numpy as np

from tools.timing_tests import calendar_cycles as c


class Calendars(unittest.TestCase):
    def test_anchors_and_first_round(self):
        self.assertEqual(c.day_sign(c.ANCHOR),(4,19,263))
        self.assertEqual(c.day_sign(c.ANCHOR+timedelta(days=18980)),(4,19,263))
        self.assertEqual(c.day_sign(c.ANCHOR-timedelta(days=1872000%18980)),(4,19,348))
        x=np.arange(1,18981)
        out=c.maya_curves(x,x//365)
        self.assertEqual(np.flatnonzero(out["maya/calendar_round"]).tolist(),[18979])
        self.assertIsNone(out["maya/age_13_35_52"])

    def test_inclusive_offsets_and_progression(self):
        self.assertEqual([c.shift_pair(13,18,d) for d in c.NINE],
                         [(12,4),(5,10),(7,12),(11,16),(13,18),(2,0),(6,4),(8,6),(1,12)])
        self.assertEqual(c.shift_pair(13,18,13),(13,11))
        self.assertEqual(c.shift_pair(10,0,13),(10,13))
        x=np.arange(260)
        out=c.maya_curves(x,x*0)
        for k,n in [("span_29",29),("nine",9),("cross",5),("age_26_rows",3)]:
            self.assertEqual(out["maya/"+k].sum(),n)
        self.assertIsNone(out["maya/progressed_nine"])

    def test_published_numbers(self):
        birth=date(1949,5,15)
        self.assertEqual(c.pinnacles(birth),((11,11,22,1),(29,38,47)))
        self.assertEqual(c.personal(birth,2026,2,3),(3,5,8))
        self.assertEqual(c.reduce_digits(33,True),33)
        self.assertEqual(c.reduce_digits(33),6)

    def test_preparation_ends_before_change(self):
        birth=date(1949,5,15)
        ages=np.array([26,27,28,29,30,36,37,38,46,47])
        out=c.numerology_curves(birth,ages+1949,ages*0+5,ages*0+15,ages)
        for key,expected in (("first_prior_two",[27,28]),("first_prior_one",[28]),
                ("any_prior_two",[27,28,36,37,46]),("any_prior_one",[28,37,46])):
            self.assertEqual(ages[out["numerology/birthday/"+key]].tolist(),expected)
        self.assertEqual(ages[out["numerology/following_birthday/first_prior_one"]].tolist(),[29])

    def test_pinnacle_cutover(self):
        birthday=datetime(1949,5,15)
        dates=[date(1978,5,14)+timedelta(days=i) for i in range(3)]
        v=c.build_engine(dates)({"bdt":birthday})
        self.assertEqual(v["numerology/birthday/index_2"].tolist(),[False,True,True])
        self.assertFalse(v["numerology/following_birthday/index_2"].any())
        self.assertEqual(set(v),set(c.roster()))
        self.assertEqual(len(v),71)
        with self.assertRaises(ValueError):
            c.build_engine(dates[::2])
