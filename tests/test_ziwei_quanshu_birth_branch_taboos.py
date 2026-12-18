from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"/"timing_tests"))
from ziwei_quanshu_birth_branch_taboos import BRANCHES, WITNESSES, compare_birth_branch_taboos


class QuanshuBirthBranchTabooTests(unittest.TestCase):
    def test_exhaustive_literal_coordinate_comparisons(self):
        # Independent transcription of expected targets per birth-year branch.
        expected = {
            0: {"sui_limit_branch": ["寅申"]},
            1: {"sui_limit_branch": ["丑午"]},
            2: {"sui_limit_branch": ["巳亥"]},
            3: {"sui_limit_branch": ["巳亥"]},
            4: {"annual_year_branch": ["辰"], "limit_branch": ["辰", "戌"]},
            5: {"annual_year_branch": ["巳"], "limit_branch": ["巳"]},
            6: {"sui_limit_branch": ["丑午"]},
            7: {"sui_limit_branch": ["酉戌"]},
            8: {"annual_year_branch": ["寅"]},
            9: {"limit_branch": ["卯"], "annual_year_branch": ["卯"]},
            10: {"sui_limit_branch": ["戌", "辰"]},
            11: {},
        }
        for witness in WITNESSES:
            for birth in range(12):
                for moving in range(12):
                    with self.subTest(witness=witness, birth=birth, moving=moving):
                        axes = expected[birth]
                        if birth == 7 and witness in {"shidian_vol5", "nanyang_vol5"}:
                            axes = {"sui_limit_branch": ["酉亥"]}
                        result = compare_birth_branch_taboos(
                            birth, witness=witness, sui_limit_branch=moving,
                            limit_branch=moving, annual_year_branch=moving)
                        actual = {}
                        for item in result["comparisons"]:
                            actual.setdefault(item["axis"], []).append("".join(item["targets"]))
                            self.assertEqual(item["match"], BRANCHES[moving] in item["targets"])
                        self.assertEqual(actual, axes)
                        self.assertIsNone(result["score"])
                        self.assertIsNone(result["event_outcome"])

    def test_axis_missing_is_unknown_not_substituted(self):
        a=compare_birth_branch_taboos(4,witness="wikisource_vol3",sui_limit_branch=4)
        self.assertTrue(all(x["match"] is None for x in a["comparisons"]))
        b=compare_birth_branch_taboos(4,witness="wikisource_vol3",annual_year_branch=4)
        self.assertEqual([x["match"] for x in b["comparisons"]],[True,None,None])
        c=compare_birth_branch_taboos(0,witness="wikisource_vol3",annual_year_branch=2)
        self.assertIsNone(c["comparisons"][0]["match"])

    def test_wei_edition_disagreement_and_closed_verse(self):
        wiki=compare_birth_branch_taboos(7,witness="wikisource_vol3",sui_limit_branch=10)
        shidian=compare_birth_branch_taboos(7,witness="shidian_vol5",sui_limit_branch=10)
        self.assertTrue(wiki["comparisons"][0]["match"])
        self.assertFalse(shidian["comparisons"][0]["match"])
        self.assertEqual(wiki["source"]["wei_mnemonic"],shidian["source"]["wei_mnemonic"])
        for witness,token in (("wikisource_vol3","蛇"),("shidian_vol5","陀"),("nanyang_vol5","陀")):
            hai=compare_birth_branch_taboos(11,witness=witness,sui_limit_branch=5,
                                           limit_branch=5,annual_year_branch=5)
            self.assertEqual(hai["source"]["closing_avoid"],token)
            self.assertEqual(hai["coverage"],"NO_ADMITTED_COORDINATE_ATOM")
            self.assertEqual(hai["comparisons"],[])
            self.assertTrue(hai["unresolved"])

    def test_strict_branch_and_explicit_witness(self):
        for bad in (-1,12,True,1.0,"子",None):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    compare_birth_branch_taboos(bad,witness="wikisource_vol3")
        for axis in ("sui_limit_branch","limit_branch","annual_year_branch"):
            with self.assertRaises(ValueError):
                compare_birth_branch_taboos(0,witness="wikisource_vol3",**{axis:False})
        with self.assertRaises(ValueError):
            compare_birth_branch_taboos(0,witness="unknown")
        with self.assertRaises(TypeError):
            compare_birth_branch_taboos(0)


if __name__=="__main__":
    unittest.main()
