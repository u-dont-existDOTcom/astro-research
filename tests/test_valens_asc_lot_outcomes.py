import unittest
from tools.timing_tests.valens_asc_lot_outcomes import (
    ASC, LOTS, CONDITIONS, inspect_ascendant, inspect_lot, love_necessity)
from tools.timing_tests.valens_transmission_outcomes import ACTORS

class AscLotTests(unittest.TestCase):
    def test_actor_coverage_and_order(self):
        self.assertEqual(set(ASC),set(ACTORS))
        for p in ACTORS:
            a=inspect_ascendant("ASC",p,{})
            b=inspect_ascendant(p,"ASC",{})
            self.assertEqual(a["rows"],b["rows"])
            self.assertEqual(a["transmitter"],"ASC")
            self.assertEqual(b["receiver"],"ASC")
        for a,b in [("ASC","ASC"),("Sun","Moon"),("ASC","Fortune")]:
            with self.assertRaises(ValueError):inspect_ascendant(a,b,{})
    def test_sect_emphasis_not_exclusive(self):
        a=inspect_ascendant("ASC","Mars",{"day_birth":False})
        self.assertFalse(a["sect_emphasis"])
        self.assertTrue(any(c.polarity=="adverse" and s=="local_match" for c,s in a["rows"]))
        self.assertTrue(inspect_ascendant("Saturn","ASC",{"day_birth":False})["sect_emphasis"])
    def test_lot_or_and_missing(self):
        x=inspect_lot("Fortune","transmitter",{"precedes_angle":False,"operative_place":True})
        rows={c.endpoint:s for c,s in x["rows"]}
        self.assertEqual(rows["lower_employment_or_rank"],"unknown")
        self.assertEqual(rows["employment"],"unknown")
        x=inspect_lot("Fortune","receiver",{"precedes_angle":True,"operative_place":True,
                                          "benefic_conjunction_or_aspect":True})
        rows={c.endpoint:s for c,s in x["rows"]}
        self.assertEqual(rows["lower_employment_or_rank"],"local_match")
        self.assertEqual(rows["employment"],"local_match")
        self.assertIsNone(x["counterparty"])
        self.assertFalse(x["global_context_resolved"])
        x=inspect_lot("Necessity","receiver",{"malefic_aspect":True,"malefic_conjunction":False})
        self.assertEqual(next(s for c,s in x["rows"] if c.endpoint=="legal_dispute"),"not_matched")
    def test_directed_lots_wrap_and_reverse(self):
        a=love_necessity(350,300,20,day_birth=True)
        self.assertEqual(a,{"Love":70,"Necessity":270})
        b=love_necessity(350,300,20,day_birth=False)
        self.assertEqual(b,{"Love":270,"Necessity":70})
        with self.assertRaises(ValueError):love_necessity(360,10,20,day_birth=True)
    def test_registry_complete_and_bounded(self):
        self.assertEqual(set(LOTS),{"Fortune","Daimon","Love","Necessity"})
        self.assertTrue(all(c.endpoint for rows in LOTS.values() for c in rows))
        with self.assertRaises(ValueError):inspect_lot("Love","receiver",{"made_up":True})

if __name__=="__main__":unittest.main()
