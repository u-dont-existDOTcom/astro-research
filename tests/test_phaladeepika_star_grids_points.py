"""Coordinate and source-table regressions, artificial inputs only."""
import sys
import unittest
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/timing_tests"))

from phaladeepika_star_grids import (
    STARS_27,STARS_28,ABHIJIT_START,ABHIJIT_END,SAPA_PAIRS,SAPA_OPPOSITE,
    SAPA_TARGETS,star_at,count_star,saptashalaka_contacts,sapa_topics,ANGA_FAMILIES,
    anga,sbc_grid,sbc_rays,sbc_star_targets,sbc_star_contacts,sbc_directions,
    tithi_group,weekday_group,
)
from phaladeepika_ashtakavarga import (
    TABLES,BAV_TOTALS,PLANETS,PHALA_TABLE,KAPOOR_SPOT,RawPoints,raw_points,
    raw_sav,KAKSHA_ORDER,KAKSHA_WIDTH,kaksha,bav_polarity,sav_polarity,
    transit_points,
)
from bphs_ashtakavarga import compute_bav


class StarGridTests(unittest.TestCase):
    def test_exact_star_boundaries(self):
        for i,star in enumerate(STARS_27):
            self.assertEqual(star_at(F(i*40,3),convention="equal_27"),star)
        for c,end in ABHIJIT_END.items():
            self.assertEqual(star_at(ABHIJIT_START-F(1,1000),convention=c),"Uttara Ashadha")
            self.assertEqual(star_at(ABHIJIT_START,convention=c),"Abhijit")
            self.assertEqual(star_at(end-F(1,1000),convention=c),"Abhijit")
            self.assertEqual(star_at(end,convention=c),"Shravana")
        self.assertEqual(star_at(F(561,2),convention="ua_last_quarter"),"Shravana")
        self.assertEqual(star_at(F(561,2),convention="ashtottari_split"),"Abhijit")
        for x in (-1,360):
            with self.assertRaises(ValueError):star_at(x,convention="equal_27")

    def test_inclusive_cycles(self):
        self.assertEqual(count_star("Uttara Ashadha",2,cycle="27"),"Shravana")
        self.assertEqual(count_star("Uttara Ashadha",2,cycle="28"),"Abhijit")
        self.assertEqual(count_star("Revati",2,cycle="27"),"Ashwini")
        self.assertEqual(count_star("Revati",2,cycle="28"),"Ashwini")
        with self.assertRaises(ValueError):count_star("Abhijit",1,cycle="27")

    def test_sapa_pairs_and_contacts(self):
        self.assertEqual(len(SAPA_PAIRS),14)
        self.assertEqual(set(SAPA_OPPOSITE),set(STARS_28))
        for star in STARS_28:
            other=SAPA_OPPOSITE[star]
            self.assertEqual(SAPA_OPPOSITE[other],star)
            self.assertNotEqual(star,other)
            rows=saptashalaka_contacts(star,other,target_cycle="28",contact_policy="line_only")
            self.assertEqual(tuple(r.ordinal for r in rows),SAPA_TARGETS)
            self.assertTrue(rows[0].matched and rows[0].line_vedha)
            self.assertFalse(rows[0].occupation)
            rows=saptashalaka_contacts(star,star,target_cycle="28",contact_policy="occupation_only")
            self.assertTrue(rows[0].matched and rows[0].occupation)
        with self.assertRaises(ValueError):
            saptashalaka_contacts("Abhijit","Rohini",target_cycle="27",contact_policy="either")

    def test_sapa_selected_source_topics(self):
        target=count_star("Ashwini",10,cycle="28")
        rows=saptashalaka_contacts("Ashwini",SAPA_OPPOSITE[target],
                                   target_cycle="28",contact_policy="line_only")
        topics=sapa_topics(rows,"Sun",nature="malefic")
        self.assertIn("wealth/loss",{t.topic.domain for t in topics})
        self.assertFalse(any(t.source=="26.28" for t in topics))
        topics=sapa_topics(rows,"Jupiter",nature="benefic")
        self.assertTrue(all(t.source=="26.28" for t in topics))
        self.assertTrue(topics)
        self.assertEqual(sapa_topics(rows,"Jupiter",nature=None),())

    def test_anga_partition_all_rotations(self):
        widths={"Sun":(1,4,4,4,6,4,2,2),"Moon":(2,4,2,2,5,3,6,3),
                "Mars":(2,6,3,4,2,4,4,2),
                "Mercury":(3,3,6,5,2,8),"Jupiter":(3,3,6,5,2,8),"Venus":(3,3,6,5,2,8),
                **{p:(1,4,3,3,4,5,3,2,2) for p in ("Saturn","Rahu","Ketu")}}
        self.assertEqual(set(widths),set(ANGA_FAMILIES))
        for p,w in widths.items():
            for start in STARS_27:
                rows=[anga(p,start,count_star(start,n,cycle="27"),witness="kapoor_printed")
                      for n in range(1,28)]
                self.assertEqual(tuple(Counter(r.segment for r in rows).values()),w)
                self.assertEqual([r.ordinal for r in rows],list(range(1,28)))
                self.assertTrue(all(r.first<=r.ordinal<=r.last for r in rows))
        with self.assertRaises(ValueError):
            anga("Sun","Abhijit","Rohini",witness="kapoor_printed")

    def test_anga_witness_conflict(self):
        for p in ("Mercury","Jupiter","Venus"):
            a=anga(p,"Ashwini","Punarvasu",witness="kapoor_printed")
            b=anga(p,"Ashwini","Punarvasu",witness="sastri_sanskrit_spot")
            self.assertEqual((a.first,a.last,a.limb),(7,12,"hands"))
            self.assertEqual(a.segment,b.segment)
            self.assertEqual(a.topics[0].direction,"favourable")
            self.assertEqual(b.topics[0].direction,"adverse")
        rows=[anga("Mars","Ashwini",star,witness="kapoor_printed") for star in STARS_27]
        self.assertEqual(len({r.segment for r in rows if r.limb=="face"}),2)

    def test_sbc_full_grid_and_front_lines(self):
        cells=sbc_grid()
        self.assertEqual(len({(c.row,c.col) for c in cells}),81)
        self.assertEqual(Counter(c.kind for c in cells),
                         {"star":28,"consonant_slot":20,"vowel":16,"sign":12,"tithi_weekday":5})
        for star in STARS_28:
            rays=sbc_rays(star,side_tithi_policy="geometry_all_cells")
            self.assertEqual(rays["front"][-1].label,SAPA_OPPOSITE[star])
            self.assertEqual(len(rays["front"]),8)

    def test_sbc_example_and_tithi_alternatives(self):
        rays=sbc_rays("Punarvasu",side_tithi_policy="geometry_all_cells")
        self.assertEqual({ray[-1].label for ray in rays.values() if ray[-1].kind=="star"},
                         {"Mula","Purva Bhadrapada","Uttara Phalguni"})
        self.assertEqual({c.label for c in rays["front"] if c.kind=="sign"},{"Cn","Sc"})
        rays=sbc_rays("Krittika",side_tithi_policy="geometry_all_cells")
        self.assertEqual({c.label for c in rays["left"] if c.kind=="tithi_weekday"},{"Nanda","Bhadra"})
        alt=sbc_rays("Krittika",side_tithi_policy="prose_excludes_side_tithi")
        self.assertFalse(any(c.kind=="tithi_weekday" for c in alt["left"]))
        self.assertEqual(rays["front"],alt["front"])
        self.assertEqual([tithi_group(i) for i in range(1,31)],
                         ["Nanda","Bhadra","Jaya","Rikta","Purna"]*6)
        self.assertEqual(weekday_group("Tuesday"),"Nanda")
        self.assertEqual(weekday_group("Saturday"),"Purna")

    def test_sbc_contact_motion_and_count(self):
        self.assertEqual(sbc_star_targets("Uttara Ashadha")["Janma"],"Uttara Ashadha")
        self.assertEqual(len(sbc_star_targets("Abhijit")),9)
        for m,want in (("swift",("left",)),("mean",("front",)),("retrograde",("right",))):
            self.assertEqual(sbc_directions("Saturn",motion=m,policy="horaratna_motion"),want)
        self.assertIsNone(sbc_directions("Saturn",motion=None,policy="horaratna_motion"))
        def contact(m,policy):
            return sbc_star_contacts("Mula","Punarvasu","Saturn",motion=m,
                       direction_policy=policy,side_tithi_policy="geometry_all_cells")[0]
        self.assertEqual(contact(None,"all_three").candidate_rays,("front",))
        self.assertTrue(contact(None,"all_three").matched)
        self.assertIsNone(contact(None,"horaratna_motion").matched)
        self.assertTrue(contact("mean","horaratna_motion").matched)
        self.assertFalse(contact("retrograde","horaratna_motion").matched)


class RawPointTests(unittest.TestCase):
    def setUp(self):
        self.signs=dict(zip(PLANETS,(0,2,5,7,11,3,9)))

    def test_three_complete_tables_and_spot_sensitivity(self):
        for w in TABLES:
            points=raw_points(self.signs,4,witness=w)
            self.assertEqual({p:sum(row.counts) for p,row in points.items()},BAV_TOTALS)
            self.assertEqual(sum(raw_sav(points)),337)
        self.assertNotEqual(PHALA_TABLE,TABLES["parashara_337"])
        self.assertNotEqual(PHALA_TABLE,TABLES["varahamihira_337"])
        diff={(p,q) for p in PLANETS for q in PHALA_TABLE[p]
              if PHALA_TABLE[p][q]!=KAPOOR_SPOT[p][q]}
        self.assertEqual(diff,{("Mars","Jupiter"),("Mercury","Mercury"),("Jupiter","Jupiter"),("Venus","Mars")})

    def test_existing_engine_parity_and_rotation(self):
        for w in ("parashara_337","varahamihira_337"):
            base=raw_points(self.signs,4,witness=w)
            for shift in range(12):
                pos={p:(s+shift)%12 for p,s in self.signs.items()};lagna=(4+shift)%12
                new=raw_points(pos,lagna,witness=w)
                old=compute_bav(pos,lagna,table_variant=w)
                for p in PLANETS:
                    self.assertEqual(new[p].counts,old[p])
                    self.assertEqual(new[p].counts,
                         tuple(base[p].counts[(s-shift)%12] for s in range(12)))

    def test_kaksha_all_boundaries(self):
        for w in TABLES:
            for p,row in raw_points(self.signs,4,witness=w).items():
                for s in range(12):
                    rows=[kaksha(row,30*s+i*KAKSHA_WIDTH) for i in range(8)]
                    self.assertEqual(tuple(r.lord for r in rows),KAKSHA_ORDER)
                    self.assertEqual(sum(r.point_contributed for r in rows),row.counts[s])
                    for i,r in enumerate(rows):
                        self.assertEqual((r.sign,r.index),(s,i))
                        self.assertEqual(r.end-r.start,KAKSHA_WIDTH)
                        self.assertEqual(kaksha(row,r.end-F(1,1000000)),r)
                with self.assertRaises(ValueError):kaksha(row,360)

    def test_threshold_equality_and_witness(self):
        self.assertEqual(bav_polarity(4,policy="23.10_preponderance"),"equal_unresolved")
        self.assertEqual(bav_polarity(4,policy="23.11_sastri"),"adverse")
        self.assertEqual(bav_polarity(4,policy="23.11_kapoor_printed"),"favourable")
        self.assertEqual(bav_polarity(8,policy="23.11_sastri"),"favourable")
        self.assertEqual(bav_polarity(8,policy="23.11_kapoor_printed"),"unresolved_printed_omission")
        self.assertEqual(bav_polarity(0,policy="23.11_sastri"),"uncoded_zero")
        self.assertEqual(sav_polarity(28,policy="23.20_strict_28"),"equal_unresolved")
        self.assertEqual(sav_polarity(30,policy="24.37_sastri_inclusive"),"favourable")
        self.assertEqual(sav_polarity(30,policy="24.37_strict_sanskrit"),"middle")
        self.assertEqual(sav_polarity(25,policy="24.37_strict_sanskrit"),"equal_unresolved")

    def test_26_41_separate_bases_and_invalid_rows(self):
        points=raw_points(self.signs,4,witness="phaladeepika_23_sastri")
        diff=False
        for p in PLANETS:
            for s in range(12):
                a=transit_points(points,p,s*30,bav_policy="23.10_preponderance",
                                 sav_policy="23.20_strict_28",source_26_41_basis="own_bav")
                b=transit_points(points,p,s*30,bav_policy="23.10_preponderance",
                                 sav_policy="23.20_strict_28",source_26_41_basis="combined_sav")
                self.assertEqual(a.kaksha,b.kaksha)
                diff |= a.source_26_41_flag!=b.source_26_41_flag
        self.assertTrue(diff)
        with self.assertRaises(ValueError):
            RawPoints("phaladeepika_23_sastri","Sun",(frozenset(),)*12)
        alt=raw_points(self.signs,4,witness="parashara_337")
        with self.assertRaises(ValueError):raw_sav({**points,"Sun":alt["Sun"]})


if __name__=="__main__":unittest.main()
