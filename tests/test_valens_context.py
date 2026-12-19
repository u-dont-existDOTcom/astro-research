import unittest
from tools.timing_tests.valens_context import *
class ContextTests(unittest.TestCase):
    def test_source_angle_example(self):
        # Riley III.2: Pisces 13 ASC, Sagittarius 22 MC; first one-third
        # extends 33 deg to Aries 16 and 27 deg to Capricorn 19.
        asc=343;mc=262
        self.assertEqual(operative_sector(15,asc,mc,mode="graded_thirds"),"operative")
        self.assertEqual(operative_sector(16,asc,mc,mode="graded_thirds"),"average")
        self.assertEqual(operative_sector(196,asc,mc,mode="graded_thirds"),"average")
        self.assertEqual(operative_sector(288,asc,mc,mode="binary_first_third"),"operative")
        self.assertEqual(operative_sector(289,asc,mc,mode="binary_first_third"),"inoperative")
        self.assertEqual(operative_sector(289,asc,mc,mode="graded_thirds"),"average")
        self.assertEqual(operative_sector(330,asc,mc,mode="graded_thirds"),"inoperative")
    def fixture(self):
        return {"Sun":1,"Moon":190,"Mercury":24,"Venus":125,"Mars":95,"Jupiter":10,"Saturn":240}
    def test_contact_and_self(self):
        self.assertEqual(whole_sign_contact(1,29),"conjunction")
        self.assertEqual(whole_sign_contact(1,32),"aversion")
        a=natal_context(self.fixture(),day_birth=True,asc=0,mc=270,point=10,point_actor="Jupiter",sector_mode=SECTOR_MODES[0])
        self.assertNotIn("Jupiter",a["contacts"])
        self.assertTrue(a["benefic_aspect"])
        self.assertTrue(a["waning_or_approaching_new"])
        self.assertNotIn("unfavorable_configuration",a)
    def test_lot_or_gate_and_unknowns(self):
        a=inspect_lot_context(self.fixture(),"Fortune","receiver",1,day_birth=True,asc=0,mc=270,sector_mode=SECTOR_MODES[0])
        self.assertTrue(a["context"]["operative_place"])
        self.assertTrue(a["context"]["benefic_conjunction_or_aspect"])
        self.assertNotIn("precedes_angle",a["context"])
        self.assertFalse(a["inspection"]["global_context_resolved"])
    def test_ascendant_context_distinct_scope(self):
        p=self.fixture()
        q=inspect_ascendant_context(p,"ASC","Moon",day_birth=True,asc=0,mc=270,
                                    sector_mode=SECTOR_MODES[0],scope="ASC")
        self.assertEqual(q["scope"],"ASC")
        self.assertNotIn("malefic_harms_transmission",q["context"])
        self.assertFalse(q["inspection"]["global_context_resolved"])

    def test_period_layer_bindings(self):
        from fractions import Fraction as F
        from tools.timing_tests.valens_time_lords import state_at,State,Period,PLANETS
        s=state_at(PLANETS,"Sun",F(0),method="vi6_rotating")
        self.assertEqual(set(period_transmissions(s)),{"major_to_month","major_to_sub","month_to_sub","cycle_to_sub"})
        t=state_at(PLANETS,"Sun",s.sub.end,method="vi6_rotating")
        b=period_transmissions(t,previous_state=s)
        self.assertEqual(b["previous_sub_to_current"],(s.sub.ruler,t.sub.ruler))
        q=state_at(PLANETS,"Sun",F(0),method="iv_quarters_literal")
        self.assertEqual(set(period_transmissions(q)),{"major_to_sub"})
        only=Period(F(0),F(360),"Moon")
        self.assertEqual(period_transmissions(State(only,None,None,only)),{})
        i=inspect_state_context(self.fixture(),s,day_birth=True,asc=0,mc=270,
                                 sector_mode=SECTOR_MODES[1],scope="receiver")
        self.assertEqual(set(i),set(period_transmissions(s)))

    def test_transmission_scope_and_no_implicit_harm(self):
        p=self.fixture()
        for scope in ("transmitter","receiver","either","both"):
            x=inspect_planetary_context(p,"Moon","Mars",day_birth=True,asc=0,mc=270,sector_mode=SECTOR_MODES[1],scope=scope)
            self.assertEqual(x["scope"],scope)
            self.assertNotIn("malefic_beholds_transmission",x["context"])
            self.assertNotIn("favorable_configuration",x["context"])
            self.assertFalse(x["inspection"]["global_context_resolved"])
        with self.assertRaises(ValueError):inspect_planetary_context(p,"Moon","Mars",day_birth=True,asc=0,mc=270,sector_mode=SECTOR_MODES[1],scope="default")

if __name__=="__main__":unittest.main()
