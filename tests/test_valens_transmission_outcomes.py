import unittest
from tools.timing_tests.valens_transmission_outcomes import CLAUSES, PAIRS, inspect_transmission

class TransmissionTests(unittest.TestCase):
    def test_all_ordered_luminary_pairs_covered(self):
        self.assertEqual(set((c.transmitter,c.receiver) for c in CLAUSES),set(PAIRS))
        self.assertEqual(len(PAIRS),14)
        self.assertEqual(len({(c.transmitter,c.receiver,c.endpoint,c.polarity,c.conditions) for c in CLAUSES}),len(CLAUSES))

    def test_actor_order_and_context(self):
        sun=inspect_transmission("Sun","Moon",{})
        moon=inspect_transmission("Moon","Sun",{})
        self.assertNotEqual([(c.endpoint,c.polarity) for c,_ in sun["rows"]],
                            [(c.endpoint,c.polarity) for c,_ in moon["rows"]])
        by=lambda r,n:next(s for c,s in r["rows"] if c.endpoint==n)
        self.assertEqual(by(moon,"career_success"),"unknown")
        self.assertEqual(by(inspect_transmission("Moon","Sun",{"established_rank":False}),"career_success"),"not_matched")
        self.assertEqual(by(inspect_transmission("Moon","Sun",{"established_rank":True}),"career_success"),"local_match")

    def test_compound_condition_and_no_global_verdict(self):
        r=inspect_transmission("Moon","Venus",{"unfavorable_configuration":True})
        by=lambda q:next(s for c,s in q["rows"] if c.endpoint=="financial_expense")
        self.assertEqual(by(r),"unknown")
        self.assertEqual(by(inspect_transmission("Moon","Venus",{"unfavorable_configuration":True,"malefic_beholds_transmission":False})),"not_matched")
        self.assertEqual(by(inspect_transmission("Moon","Venus",{"unfavorable_configuration":True,"malefic_beholds_transmission":True})),"local_match")
        self.assertFalse(r["global_context_resolved"])
        self.assertTrue(any(c.polarity=="favorable" and s=="local_match" for c,s in r["rows"]))
        self.assertTrue(any(c.polarity=="adverse" and s=="local_match" for c,s in r["rows"]))

    def test_missing_is_not_negative(self):
        r=inspect_transmission("Jupiter","Moon",{})
        self.assertEqual(r["source_coverage"],"uncovered")
        self.assertEqual(r["rows"],())
        with self.assertRaises(ValueError): inspect_transmission("Moon","Sun",{"unknown":True})

if __name__=="__main__": unittest.main()
