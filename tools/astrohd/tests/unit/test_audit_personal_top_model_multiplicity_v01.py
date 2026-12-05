import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"scripts"))
import audit_personal_top_model_multiplicity_v01 as a

class TestTopModelMultiplicity(unittest.TestCase):
    def test_tied_includes_reference_and_unique_top_is_one(self):
        x=[{"family":"f","tag":"unique","rank_counts":{"higher":0,"tied":1,"lower":8}},
           {"family":"f","tag":"co_top","rank_counts":{"higher":0,"tied":3,"lower":6}},
           {"family":"f","tag":"not_top","rank_counts":{"higher":1,"tied":2,"lower":6}}]
        z=a.summarize(x,n=9)
        self.assertEqual(z["models"],3)
        self.assertEqual(z["co_top_models"],2)
        self.assertEqual(z["unique_top_models"],1)
        self.assertEqual(z["top_tie_min"],1)
        self.assertEqual(z["top_tie_max"],3)
        self.assertEqual(z["by_family"]["f"]["unique_top"],1)

    def test_many_co_top_models_are_not_one_model(self):
        x=[{"family":"f","tag":str(i),"rank_counts":{"higher":0,"tied":i+2,"lower":7-i}} for i in range(3)]
        z=a.summarize(x,n=9)
        self.assertEqual(z["co_top_models"],3)
        self.assertEqual(z["unique_top_models"],0)
        self.assertEqual(z["top_tie_min"],2)

    def test_bad_denominator_and_negative_counts_rejected(self):
        with self.assertRaises(ValueError):
            a.validate({"higher":0,"tied":1,"lower":1},n=3)
        with self.assertRaises(ValueError):
            a.validate({"higher":-1,"tied":1,"lower":9},n=9)

if __name__=="__main__":unittest.main()
