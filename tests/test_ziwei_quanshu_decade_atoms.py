import unittest
from tools.timing_tests.ziwei_quanshu_decade_atoms import (
    moving_limit_branch_atoms,decade_condition_atoms,annual_encounter_count_atoms,
    WITNESSES,SIX,BRANCH_A,BRANCH_B,
)


class QuanshuDecadeAtomicTests(unittest.TestCase):
    def row(self,branch=0,contacts=None,witness="wikisource_vol3"):
        return moving_limit_branch_atoms(witness=witness,branch=branch,layer="natal",
                                         geometry="same_palace_hypothesis",contacts=contacts or {})

    def test_partition_and_independent_groups(self):
        self.assertEqual(BRANCH_A|BRANCH_B,set(range(12)))
        self.assertFalse(BRANCH_A&BRANCH_B)
        for b in range(12):
            row=self.row(b,{"紫微":True,"廉貞":True,"左":True})
            self.assertEqual(row["group_A"]["any_candidate"],b in BRANCH_A)
            self.assertEqual(row["group_B"]["any_candidate"],b in BRANCH_B)
            self.assertTrue(row["helper"]["any_contact"])
            self.assertIsNone(row["event_outcome"])
            self.assertIsNone(row["selected_encounter_reading"])

    def test_digital_readings_and_missing_atoms(self):
        for w,(_,_,_,yin,judgment,rescue) in WITNESSES.items():
            a=self.row(0,{yin:True},w)
            self.assertIn(yin,a["group_A"]["named_contacts"])
            self.assertTrue(a["group_A"]["any_candidate"])
            self.assertIsNone(a["group_A"]["all_candidate"])
            self.assertEqual(a["judgment_wording"],judgment)
            self.assertEqual(a["rescue_wording"],rescue)
            with self.assertRaises(ValueError):
                self.row(0,{"大陰" if yin=="太陰" else "太陰":True},w)
        self.assertIsNone(self.row()["group_A"]["any_candidate"])
        self.assertFalse(self.row()["group_B"]["any_candidate"])
        self.assertIsNone(self.row(None,{"紫微":True})["group_A"]["any_candidate"])
        with self.assertRaises(ValueError):self.row(1,{"地空":True})
        with self.assertRaises(ValueError):self.row(1,{"空":1})
        r=self.row(1,{"惡殺":True})
        self.assertTrue(r["group_B_generic_malefic_gate_candidate"])
        self.assertIsNone(r["group_B"]["any_candidate"])

    def test_six_absence_not_seven_and_cross_period(self):
        r=decade_condition_atoms(witness="wikisource_vol3",limit_layer="natal",geometry="same_palace_hypothesis",limit_contacts={**dict.fromkeys(SIX,False),"忌":True},
            palace_all_auspicious=True,dignity_favorable=True,dignity_fallen=True,
            annual_adverse_convergence=True,minor_adverse_encounter=True)
        self.assertTrue(r["first_named_six_absence"])
        self.assertTrue(r["first_decade_condition_and_hypothesis"])
        self.assertTrue(r["seven_encounter"]["any_contact"])
        self.assertTrue(r["cross_period_any_hypothesis"])
        self.assertFalse(r["cross_period_all_hypothesis"])
        self.assertIsNone(r["override"])
        r=decade_condition_atoms(witness="shidian_vol5",limit_layer="natal",geometry="same_palace_hypothesis",limit_contacts={"忌":True},
            palace_all_auspicious=True,dignity_favorable=True,dignity_fallen=True,
            annual_adverse_convergence=None,minor_adverse_encounter=True)
        self.assertIsNone(r["first_named_six_absence"])
        self.assertIsNone(r["cross_period_any_hypothesis"])

    def test_annual_position_count_separate_from_actor_count(self):
        for n,want in ((0,False),(1,True),(2,True),(3,False),(None,None)):
            r=annual_encounter_count_atoms(witness="nanyang_section50",encounter_position_count=n,layer="annual",geometry="same_palace_hypothesis",contacts={"奏書":True,"將軍":True,"直符":True})
            self.assertEqual(r["one_or_two_positions"],want)
            self.assertTrue(r["named_contact_atoms"]["any_contact"])
            self.assertIsNone(r["count_contact_binding"])
            self.assertIsNone(r["score"])
