from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"/"timing_tests"))
from ziwei_quanshu_dipper_periods import (
    CLASSIFICATIONS,NORTH_NUMBERED,SOUTH_NUMBERED,SOURCE_LOCATORS,TIMING_LOCATORS,compare_dipper_periods
)

class DipperTests(unittest.TestCase):
    def test_numbered_sets_not_modern_main_stars(self):
        self.assertEqual(NORTH_NUMBERED,("Tan Lang","Ju Men","Lu Cun","Wen Qu","Lian Zhen","Wu Qu","Po Jun"))
        self.assertEqual(SOUTH_NUMBERED,("Tian Fu","Tian Liang","Tian Ji","Tian Tong","Tian Xiang","Qi Sha"))
        self.assertEqual(len(CLASSIFICATIONS["wikisource_vol1_numbered"]),13)
        self.assertIn("Lu Cun",CLASSIFICATIONS["wikisource_vol1_numbered"])
        self.assertNotIn("Zi Wei",CLASSIFICATIONS["wikisource_vol1_numbered"])

    def test_all_witnesses_counts_and_named_conflict(self):
        expected={"wikisource_vol1_numbered":(7,6,0,0),"wikisource_vol1_explicit":(9,8,0,1),
                  "wikisource_vol2_summary":(11,8,4,0),"wikisource_vol2_individual":(8,8,6,0),
                  "shidian_vol3_summary":(9,8,6,0),"nanyang_vol3_summary":(9,8,6,0)}
        self.assertEqual(set(CLASSIFICATIONS),set(SOURCE_LOCATORS))
        for name,counts in expected.items():
            row=CLASSIFICATIONS[name]
            self.assertEqual(tuple(list(row.values()).count(f) for f in ("north","south","joint","central")),counts)
        for star in ("Zuo Fu","You Bi"):
            self.assertEqual(CLASSIFICATIONS["wikisource_vol2_summary"][star],"north")
            for w in ("wikisource_vol2_individual","shidian_vol3_summary","nanyang_vol3_summary"):
                self.assertEqual(CLASSIFICATIONS[w][star],"joint")
        self.assertNotIn("Tan Lang",CLASSIFICATIONS["wikisource_vol2_individual"])

    def test_all_ordinal_combinations(self):
        for w,stars in CLASSIFICATIONS.items():
            for tw in TIMING_LOCATORS:
                for star in tuple(stars)+("Unclassified",):
                    for gender,polarity,favor in (("male","yang","south"),("female","yin","south"),
                                                   ("male","yin","north"),("female","yang","north")):
                        for major in range(1,11):
                            for minor in ("first","second"):
                                r=compare_dipper_periods(star=star,classification=w,timing_witness=tw,
                                    gender=gender,year_polarity=polarity,major_year_ordinal=major,minor_half=minor)
                                family=stars.get(star); ma="north" if major<=5 else "south"; mi="north" if minor=="first" else "south"
                                self.assertEqual((r.major_half_family,r.minor_half_family,r.favorable_family),(ma,mi,favor))
                                self.assertEqual((r.major_family_match,r.minor_family_match,r.favorable_family_match),
                                    tuple(family==target if family in ("north","south") else None for target in (ma,mi,favor)))
                                self.assertIsNone(r.event_outcome); self.assertIsNone(r.score)

    def test_no_phase_or_joint_inference(self):
        base=dict(star="Zi Wei",classification="wikisource_vol2_summary",timing_witness="wikisource_vol3",
                  gender="male",year_polarity="yang")
        r=compare_dipper_periods(**base)
        self.assertEqual(r.family,"joint");self.assertTrue(r.central_role_explicit)
        self.assertIsNone(r.major_half_family); self.assertIsNone(r.minor_half_family)
        self.assertIsNone(r.favorable_family_match)
        for bad in ({"major_year_ordinal":0},{"major_year_ordinal":True},{"major_year_ordinal":11},
                    {"minor_half":6},{"classification":"default"},{"timing_witness":"default"},
                    {"gender":"unknown"},{"year_polarity":"unknown"},{"star":""}):
            with self.assertRaises(ValueError): compare_dipper_periods(**{**base,**bad})

if __name__=="__main__": unittest.main()
