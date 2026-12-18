from __future__ import annotations
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"/"timing_tests"))
from ziwei_quanshu_element_trigram import (
    BUREAU_ELEMENTS, ELEMENT_TARGETS, MODERN_BRANCH_TRIGRAMS, STAGE_NAMES,
    candidate_natal_elements, compare_element_trigram, chang_sheng_stage, verse_stage_comparisons,
)
from ziwei_natal_core import element_bureau, palace_stem

class QuanshuElementTrigramTests(unittest.TestCase):
    def test_all_literal_elements_trigrams_and_missing_witness(self):
        targets={"金":("坎",),"木":("離",),"水":("艮",),"火":("兌",),"土":("震","巽")}
        for witness in ("wikisource_vol3","shidian_vol5","nanyang_vol5"):
            for elem,ts in targets.items():
                for trigram in "乾兌離震巽坎艮坤":
                    r=compare_element_trigram(element=elem,element_basis="literal_supplied",
                                             witness=witness,trigram=trigram)
                    self.assertEqual(r["comparisons"],[{"target_trigram":t,"match":t==trigram} for t in ts]
                                     if witness=="wikisource_vol3" else [])
                    self.assertTrue(r["generic_final_warning_present"])
                    self.assertIsNone(r["period_layer"])
                    self.assertIsNone(r["score"])
                    self.assertIsNone(r["event_outcome"])

    def test_modern_explicit_partial_branch_bridge(self):
        for e,ts in ELEMENT_TARGETS.items():
            for branch in range(12):
                r=compare_element_trigram(element=e,element_basis="life_palace_bureau_candidate",
                  witness="wikisource_vol3",branch=branch,branch_mapping="modern_ziwei_ist_partial")
                observed=MODERN_BRANCH_TRIGRAMS.get(branch)
                self.assertEqual(r["observed_trigram"],observed)
                self.assertEqual([x["match"] for x in r["comparisons"]],
                                 [None if observed is None else observed==t for t in ts])
        self.assertEqual(set(MODERN_BRANCH_TRIGRAMS),{0,1,2,3,4,5,6,9})

    def test_both_nayin_element_origins_all_valid_pairs_and_life_branches(self):
        agree=disagree=0
        for stem in range(10):
            for branch in range(12):
                if stem%2 != branch%2: continue
                for life in range(12):
                    r=candidate_natal_elements(year_stem=stem,year_branch=branch,life_branch=life)
                    a=BUREAU_ELEMENTS[element_bureau(stem,branch)]
                    b=BUREAU_ELEMENTS[element_bureau(palace_stem(stem,life),life)]
                    self.assertEqual((r["birth_year_nayin_candidate"],r["life_palace_bureau_candidate"]),(a,b))
                    self.assertIsNone(r["selected_verse_element"])
                    agree+=a==b
                    disagree+=a!=b
        self.assertEqual((agree,disagree),(144,576))

    def test_full_stage_sequences_no_direction_default(self):
        seeds={"金":5,"木":11,"水":8,"火":2,"土":8}
        for e,seed in seeds.items():
            for direction,sign in (("forward",1),("reverse",-1)):
                for ordinal in range(12):
                    r=chang_sheng_stage(element=e,branch=(seed+sign*ordinal)%12,direction=direction)
                    self.assertEqual(r["stage"],STAGE_NAMES[ordinal])
                    self.assertIsNone(r["verse_stage_binding"])

    def test_modern_stage_claim_not_universal_earth_counterexamples(self):
        rows=verse_stage_comparisons()
        self.assertEqual(len(rows),16)
        self.assertEqual(sum(x["modern_proposed_stage_set_match"] for x in rows),12)
        exceptions={(x["element"],x["branch"],x["direction"],x["stage"])
                    for x in rows if not x["modern_proposed_stage_set_match"]}
        self.assertEqual(exceptions,{("土","辰","forward","墓"),("土","巳","forward","絕"),
                                     ("土","辰","reverse","帝旺"),("土","巳","reverse","臨官")})

    def test_rejects_implicit_cross_axis_inputs(self):
        base={"element":"土","witness":"wikisource_vol3","element_basis":"literal_supplied"}
        for bad in ({"branch":3},{"branch":True,"branch_mapping":"modern_ziwei_ist_partial"},
                    {"branch":3,"trigram":"震","branch_mapping":"modern_ziwei_ist_partial"},
                    {"trigram":"X"},{"branch_mapping":"modern_ziwei_ist_partial"},
                    {"element_basis":"default"},{"witness":"unknown"}):
            with self.assertRaises(ValueError):
                compare_element_trigram(**{**base,**bad})
        with self.assertRaises(ValueError): chang_sheng_stage(element="木",branch=0,direction="unknown")
        with self.assertRaises(ValueError): candidate_natal_elements(year_stem=0,year_branch=1,life_branch=0)

if __name__=="__main__": unittest.main()
