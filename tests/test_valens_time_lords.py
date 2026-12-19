import unittest
from fractions import Fraction as F
from tools.timing_tests.valens_time_lords import (
    WEIGHTS,PLANETS,METHODS,CYCLE,DECENNIAL,QUARTER_YEAR_DAYS,
    zodiacal_order,first_following,qualified_apheta,state_at,subperiods,
    iter_states,receiver_class)

# Source example's order, not any birth record.
ORDER=("Moon","Venus","Jupiter","Saturn","Mars","Sun","Mercury")

class ValensTimingTests(unittest.TestCase):
    def test_weights(self):
        self.assertEqual(sum(WEIGHTS.values()),129)
        self.assertEqual(DECENNIAL,3870)
        self.assertEqual(sum(F(17,6)*x for x in WEIGHTS.values()),QUARTER_YEAR_DAYS)

    def test_zodiacal_sequence_and_qualification(self):
        positions=dict(zip(ORDER,(1,30,70,115,180,220,301)))
        self.assertEqual(zodiacal_order(positions),ORDER)
        self.assertEqual(first_following(positions,330),"Moon")
        for day,primary in ((True,"Sun"),(False,"Moon")):
            self.assertEqual(qualified_apheta(positions,330,day_birth=day,
                sun_suitable=True,moon_suitable=True),primary)
        self.assertEqual(qualified_apheta(positions,330,day_birth=True,
            sun_suitable=False,moon_suitable=True),"Moon")
        self.assertEqual(qualified_apheta(positions,330,day_birth=False,
            sun_suitable=False,moon_suitable=False),"Moon")
        self.assertIsNone(qualified_apheta(positions,330,day_birth=True,
            sun_suitable=None,moon_suitable=True))
        self.assertIsNone(qualified_apheta(positions,330,day_birth=True,
            sun_suitable=False,moon_suitable=None))
        with self.assertRaises(ValueError):
            first_following(positions,1)
        positions["Sun"]=1
        with self.assertRaises(ValueError): zodiacal_order(positions)

    def test_vi6_source_example(self):
        # Printed example: elapsed 52*365.25+124, four 3870-day eras,
        # 51y3m nominal ends previous monthly ruler; 667 remaining.
        age=52*F(1461,4)+124
        s=state_at(ORDER,"Moon",age,method="vi6_rotating")
        self.assertEqual(age,19117)
        self.assertEqual((s.major.ruler,s.month.ruler,s.cycle.ruler,s.sub.ruler),
                         ("Mars","Saturn","Venus","Saturn"))
        self.assertEqual(age-s.month.start,667)
        self.assertEqual(age-s.cycle.start,22)
        self.assertEqual(age-s.sub.start,2)

    def test_global_examples_and_cycle_ordinal(self):
        age=52*F(1461,4)+123
        self.assertEqual(divmod(age,129),(148,24))
        a=state_at(ORDER,"Moon",age,method="vi7_global")
        b=state_at(ORDER,"Moon",age,method="vi7_global_49")
        self.assertEqual((a.cycle.ruler,a.sub.ruler),("Venus","Saturn"))
        self.assertEqual((b.cycle.ruler,b.sub.ruler),("Mars","Sun"))
        self.assertEqual(state_at(ORDER,"Moon",129,method="vi7_global").cycle.ruler,"Venus")
        self.assertEqual(state_at(ORDER,"Moon",49*129,method="vi7_global_49").cycle.ruler,"Venus")

    def test_x3_reset_intercalary_duration(self):
        order=("Sun","Moon","Mars","Mercury","Jupiter","Venus","Saturn")
        parts=subperiods(order,"Saturn",910,mode="reset")
        cycle,p=next((c,p) for c,p in parts if p.start<=420<p.end)
        self.assertEqual((cycle.ruler,p.ruler),("Saturn","Sun"))
        self.assertEqual(420-p.start,3)
        self.assertEqual(parts[-1][1].end,910)

    def test_proportional_tables(self):
        p=subperiods(PLANETS,"Saturn",900,mode="proportional")
        self.assertEqual(p[0][1].end,F(27000,129))
        # Literal Saturn/Saturn 6m29d6.25h differs by just over one hour.
        self.assertEqual(p[0][1].end-(209+F(25,96)),F(173,4128))
        self.assertEqual(p[-1][1].end,900)
        for a in WEIGHTS:
            span=WEIGHTS[a]*30
            q=subperiods(ORDER,a,span,mode="proportional")
            self.assertEqual(sum(s.end-s.start for _,s in q),span)
            self.assertEqual(q[0][1].ruler,a)

    def test_printed_49_cell_residuals(self):
        from tools.timing_tests.valens_vi7_printed import printed_comparison
        rows=printed_comparison()
        self.assertEqual(set(rows),set(PLANETS))
        self.assertTrue(all(set(r)==set(PLANETS) for r in rows.values()))
        self.assertEqual(sum(abs(v[2])<=F(1,24) for row in rows.values() for v in row.values()),45)
        self.assertEqual({(p,q) for p,row in rows.items() for q,v in row.items()
                          if abs(v[2])>F(2,24)},
                         {("Jupiter","Sun"),("Sun","Jupiter"),("Mercury","Mercury")})
        self.assertEqual(rows["Saturn"]["Saturn"][2],-F(173,4128))
        for p,row in rows.items():
            self.assertEqual(sum(v[1] for v in row.values()),30*WEIGHTS[p])

    def test_quarters_and_rotation(self):
        s=state_at(PLANETS,"Saturn",0,method="iv_quarters_literal")
        self.assertEqual(s.major.end,F(15,2)*QUARTER_YEAR_DAYS)
        self.assertEqual(s.sub.end,F(1275,2))  # literal Saturn 85 * 7.5
        t=state_at(PLANETS,"Saturn",F(129,4)*QUARTER_YEAR_DAYS,
                   method="iv_quarters_literal")
        self.assertEqual(t.major.ruler,"Jupiter")
        u=state_at(PLANETS,"Saturn",0,method="iv_quarters_julian")
        self.assertNotEqual(s.major.end,u.major.end)

    def test_partitions_no_gaps_or_overlaps(self):
        for method in METHODS:
            for seed in PLANETS:
                with self.subTest(method=method,seed=seed):
                    items=list(iter_states(ORDER,seed,4000,method=method))
                    self.assertEqual(items[0].sub.start,0)
                    self.assertGreaterEqual(items[-1].sub.end,4000)
                    self.assertTrue(all(a.sub.end==b.sub.start for a,b in zip(items,items[1:])))
                    for a in items:
                        self.assertEqual(state_at(ORDER,seed,a.sub.start,method=method),a)

    def test_methods_diverge_without_numerical_noise(self):
        age=750+129
        s=state_at(ORDER,"Moon",129,method="vi6_rotating")
        r=state_at(ORDER,"Moon",129,method="x3_reset_nominal")
        self.assertEqual(s.cycle.ruler,"Venus")
        self.assertEqual(r.cycle.ruler,"Moon")
        self.assertNotEqual(s.sub.ruler,r.sub.ruler)
        self.assertNotEqual(state_at(ORDER,"Moon",age,method="vi6_rotating"),
                            state_at(ORDER,"Moon",age,method="vi7_proportional"))

    def test_refusal_and_receiver_class(self):
        self.assertEqual(receiver_class("Venus"),"benefic")
        self.assertEqual(receiver_class("Mars"),"malefic")
        self.assertEqual(receiver_class("Mercury"),"context_required")
        for age in (-1,1.5,True):
            with self.assertRaises(ValueError): state_at(ORDER,"Moon",age,method=METHODS[0])
        with self.assertRaises(ValueError): state_at(ORDER,"Moon",0,method="invented")

if __name__=="__main__": unittest.main()
