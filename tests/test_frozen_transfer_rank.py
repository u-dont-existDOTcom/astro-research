"""Synthetic manifest/roster selection; no private source data."""
import unittest
from tools.timing_tests.run_frozen_transfer_rank import select_groups

def registry():
    return [(f"astro {i}","family",False,None) for i in range(79)] + [
        (f"birth {i}","controls",False,None) for i in range(3)] + [
        (f"sky {i}","sky only",False,None) for i in range(7)] + [
        ("Control: weekend","controls",False,None)]

class FrozenTransferRankTests(unittest.TestCase):
    def test_explicit_subset_and_disjoint_controls(self):
        arms=["legacy/astro 5","geometry/angular_strict7/pd_ptolemy_modern_clock"]
        groups,_=select_groups(registry(),arms)
        self.assertEqual(groups["selected_astrology"],arms)
        self.assertEqual(len(groups["birth_date_controls"]),3)
        self.assertEqual(len(groups["sky_calendar_controls"]),8)
        self.assertEqual(len(set(sum(groups.values(),[]))),13)
        groups["selected_astrology"].append("x")
        self.assertEqual(len(arms),2)

    def test_bad_manifest_not_silently_filtered(self):
        for arms in ([], ["legacy/astro typo"], ["legacy/sky 0"], ["legacy/birth 0"],
                     ["legacy/Control: weekend"], ["legacy/astro 5"]*2,
                     ["geometry/no_such_geometry/pd_ptolemy_modern_clock"], [None],
                     "legacy/astro 5"):
            with self.subTest(arms=arms),self.assertRaises(ValueError):
                select_groups(registry(),arms)

    def test_roster_change_rejected(self):
        with self.assertRaises(ValueError):
            select_groups(registry()[:-1],["legacy/astro 5"])
