import math
import unittest

from tools.timing_tests.lilly_position_circle import (
    ecliptic_to_equatorial, fixed_pole_arc, position_coordinate,
    printed_od_residuals, regiomontanus_arc, regiomontanus_signed_pole,
)


class LillyPositionCircleTests(unittest.TestCase):
    def test_coordinate_rotation(self):
        self.assertEqual(ecliptic_to_equatorial(0,0,obliquity=23.5), (0.,0.))
        ra, dec = ecliptic_to_equatorial(90,0,obliquity=23.5)
        self.assertAlmostEqual(ra,90.)
        self.assertAlmostEqual(dec,23.5)
        self.assertNotEqual(ecliptic_to_equatorial(20,0,obliquity=23.5),
                            ecliptic_to_equatorial(20,4,obliquity=23.5))

    def test_same_pole_arc_forward_wrap(self):
        for pole in (-50,0,50):
            self.assertAlmostEqual(fixed_pole_arc((359,12),(1,12),
                signed_pole=pole,direction="forward"),2)
            self.assertAlmostEqual(fixed_pole_arc((359,12),(1,12),
                signed_pole=pole,direction="converse"),358)
        self.assertEqual(fixed_pole_arc((40,20),(40,20),
            signed_pole=40,direction="forward"),0)
        self.assertGreater(position_coordinate(50,15,signed_pole=-40),50)
        self.assertLess(position_coordinate(50,15,signed_pole=40),50)

    def test_angular_limits_agree_with_existing_formula(self):
        a, lat, ra, dec = 23, 40, 67, 12
        ad = math.degrees(math.asin(math.tan(math.radians(lat))*math.tan(math.radians(dec))))
        for shift,expected_pole,expected_arc in (
            (0,0,ra-a), (180,0,ra-a-180),
            (90,lat,ra-ad-a-90), (270,-lat,ra+ad-a-270)):
            s=(a+shift,0)
            self.assertAlmostEqual(regiomontanus_signed_pole(s,armc=a,geographic_latitude=lat),expected_pole)
            self.assertAlmostEqual(regiomontanus_arc(s,(ra,dec),armc=a,
                geographic_latitude=lat,direction="forward"), expected_arc%360)

    def test_nonangular_great_circle_contact(self):
        # Independent Cartesian plane check after forward rotation.
        def unit(ra, dec):
            t,d=math.radians(ra),math.radians(dec)
            return (math.cos(d)*math.cos(t),math.cos(d)*math.sin(t),math.sin(d))
        for lat in (-40,40):
            phi=math.radians(lat)
            n=(-math.sin(phi),0,math.cos(phi))
            for relative_ra in (40,140,220,320):
                s=(23+relative_ra,8)
                x,y,z=unit(relative_ra,8)
                normal=(-n[2]*y,n[2]*x-n[0]*z,n[0]*y)
                arc=regiomontanus_arc(s,(170,-16),armc=23,
                            geographic_latitude=lat,direction="forward")
                q=unit(170-23-arc,-16)
                self.assertAlmostEqual(sum(x*y for x,y in zip(normal,q)),0,places=12)
                converse=regiomontanus_arc(s,(170,-16),armc=23,
                            geographic_latitude=lat,direction="converse")
                self.assertAlmostEqual(arc+converse,360)

    def test_invalid_angles_and_non_crossing_not_clipped(self):
        for p,d in ((60,50),(45,45),(90,0),(10,float("nan"))):
            with self.assertRaises(ValueError):
                position_coordinate(0,d,signed_pole=p)
        with self.assertRaises(ValueError):
            regiomontanus_signed_pole((23,70),armc=23,geographic_latitude=50)
        with self.assertRaises(ValueError):
            fixed_pole_arc((1,0),(3,0),signed_pole=2,direction="shortest")

    def test_original_term_table_comparison(self):
        residual=printed_od_residuals(obliquity=23.5)
        self.assertEqual(len(residual),44)
        self.assertEqual(sum(abs(r)<=3 for r in residual.values()),37)
        self.assertEqual(sum(abs(r)<=5 for r in residual.values()),42)
        self.assertAlmostEqual(residual[777,(48,0),168],57.266,places=3)
        self.assertAlmostEqual(residual[780,(48,0),259],6.501,places=3)
        self.assertAlmostEqual(residual[778,(48,0),180],0)
        self.assertNotEqual(residual,printed_od_residuals(obliquity=23.44))


if __name__ == "__main__":
    unittest.main()
