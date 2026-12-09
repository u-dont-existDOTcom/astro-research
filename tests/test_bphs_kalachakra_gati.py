"""Synthetic transition and source-binding regression tests."""
import unittest
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))
from bphs_kalachakra_source import ROWS,ROW_REVERSAL_PAIRS,SIGN_YEARS
from bphs_kalachakra_gati import classify,entries,bind_gati,clause_registry


def periods(row,first=0):
    cursor=0
    result=[]
    for i in range(9):
        pos=(first+i)%9
        sign=ROWS[row][pos]
        width=SIGN_YEARS[sign]
        result.append(dict(row_id=row,position=pos,sign=sign,start=cursor,end=cursor+width))
        cursor+=width
    return result


class GatiTests(unittest.TestCase):
    def test_named_reverse_pairs_preserve_classification(self):
        for s,a in ROW_REVERSAL_PAIRS.items():
            for p in range(1,9):
                self.assertEqual(classify(s,p,wrap_policy="exclude_row_wrap"),
                                 classify(a,9-p,wrap_policy="exclude_row_wrap"),(s,p))
            self.assertEqual(classify(s,0,wrap_policy="admit_named_row_wrap"),
                             classify(a,0,wrap_policy="admit_named_row_wrap"))

    def test_cancer_leo_regular_not_monkey(self):
        for row in ("S1/1","S1/4","S2/2","A2/4","A2/1","A1/3"):
            p=next(i for i in range(1,9) if set(ROWS[row][i-1:i+1])=={"Cn","Le"})
            self.assertIsNone(classify(row,p,wrap_policy="exclude_row_wrap"))
        for row in ("S1/2","S2/1","S2/4","A2/3","A1/4","A1/1"):
            p=next(i for i in range(1,9) if set(ROWS[row][i-1:i+1])=={"Cn","Le"})
            self.assertEqual(classify(row,p,wrap_policy="exclude_row_wrap"),"monkey")

    def test_wrap_is_separate_not_default(self):
        pp=periods("S1/1",1)
        a=entries(pp,wrap_policy="exclude_row_wrap",birth_policy="observed_entries_only")
        b=entries(pp,wrap_policy="admit_named_row_wrap",birth_policy="observed_entries_only")
        self.assertEqual(a[-1].position,0)
        self.assertIsNone(a[-1].gati)
        self.assertEqual(b[-1].gati,"lion")

    def test_birth_predecessor_not_silently_inferred(self):
        pp=periods("S1/2",3)  # Pi→Sc, first visible MD begins at birth
        a=entries(pp,wrap_policy="exclude_row_wrap",birth_policy="observed_entries_only")
        b=entries(pp,wrap_policy="exclude_row_wrap",birth_policy="infer_prior_row_occurrence")
        self.assertIsNone(a[0].predecessor)
        self.assertEqual(b[0].predecessor,"Pi")
        self.assertTrue(b[0].inferred_birth_predecessor)
        self.assertEqual(b[0].gati,"lion")

    def test_all_rotations_cover_exact_nine_occurrences(self):
        for row in ROWS:
            for first in range(9):
                result=entries(periods(row,first),wrap_policy="admit_named_row_wrap",
                               birth_policy="infer_prior_row_occurrence")
                self.assertEqual({e.position for e in result},set(range(9)))
                self.assertEqual(len(result),9)

    def test_source_orientation_and_direction_are_distinct(self):
        kw=dict(witness="sanskrit_els",wrap_policy="exclude_row_wrap",birth_policy="observed_entries_only")
        s=bind_gati(periods("S1/2"),**kw)
        a=bind_gati(periods("A2/3"),**kw)
        self.assertIn("46.103",{r["clause_id"] for _,_,rs in s for r in rs})
        self.assertIn("46.107",{r["clause_id"] for _,_,rs in a for r in rs})
        self.assertNotIn("46.103",{r["clause_id"] for _,_,rs in a for r in rs})
        self.assertIn("46.110b",{r["clause_id"] for _,_,rs in s for r in rs})
        self.assertNotIn("46.110b",{r["clause_id"] for _,_,rs in a for r in rs})
        kw["witness"]="english_rendering"
        self.assertIn("46.110b",{r["clause_id"] for _,_,rs in bind_gati(periods("A2/3"),**kw) for r in rs})

    def test_source_conflicts_and_strict_type(self):
        s={c["clause_id"]:c for c in clause_registry("sanskrit_els")}
        e={c["clause_id"]:c for c in clause_registry("english_rendering")}
        self.assertEqual(set(s),set(e))
        self.assertIn("status/office",s["46.108"]["event_domains"])
        self.assertIn("property/land",e["46.108"]["event_domains"])
        self.assertEqual(s["46.107"]["strict_event_types"],())
        self.assertEqual(s["46.101"]["strict_event_types"],())
        self.assertEqual(s["46.108"]["strict_event_types"],("father_death",))

    def test_invalid_schedules_fail(self):
        kw=dict(wrap_policy="exclude_row_wrap",birth_policy="observed_entries_only")
        for pp in (periods("S1/1")[:8],list(reversed(periods("S1/1")))):
            with self.assertRaises(ValueError):
                entries(pp,**kw)
        p=periods("S1/1")
        p[2]["sign"]="Pi"
        with self.assertRaises(ValueError):
            entries(p,**kw)

if __name__=="__main__":
    unittest.main()
