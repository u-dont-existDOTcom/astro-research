from datetime import datetime
import sys
from pathlib import Path
import unittest
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "astrohd"))
import jung_marriage_replication as j

class JungProtocolTests(unittest.TestCase):
    def test_aspects_and_orb(self):
        self.assertEqual(len(set(j.ASPECTS)), 50)
        self.assertEqual(j.PRIMARY, ((1,0,0),(1,1,0),(1,4,0)))
        f=np.array([50.,359.,0.,0.,0.,0.])
        m=np.array([7.,351.,0.,0.,350.99,0.])
        self.assertEqual(j.angular_hits(f,m,j.PRIMARY).tolist(),[True,True,False])
        self.assertTrue(j.angular_hits(np.array([0.,0.,0.,0.,0.,0.]),np.array([180.,0.,0.,0.,0.,0.]),((0,0,180),))[0])

    def test_exact_null_and_singletons(self):
        b=j.Birth(datetime(1900,1,1,12),0,48.,2.)
        c=j.Birth(datetime(1900,1,2,12),0,48.,2.)
        pairs=[j.Pair("A",b,b),j.Pair("A",c,c),j.Pair("B",b,c)]
        mom=np.array([[0.,0.,0.,0.,0.,0.],[0.,90.,0.,0.,0.,0.],[0.,180.,0.,0.,0.,0.]])
        dad=np.array([[0.,0.,0.,0.,0.,0.],[90.,90.,0.,0.,90.,0.],[180.,180.,0.,0.,180.,0.]])
        r=j.run_null(pairs,mom,dad,2,1,999,321,j.PRIMARY)
        self.assertEqual(r["n"],2)
        self.assertEqual(r["singleton_pairs"],1)
        np.testing.assert_array_equal(r["observed"],[2,2,2])
        np.testing.assert_array_equal(r["expected"],[1,1,1])
        self.assertTrue(set(np.unique(r["draws"])) <= {0,2})
        self.assertTrue(np.all(r["draws"][:,0] == r["draws"][:,1]))
        self.assertGreater(np.mean(r["draws"][:,0]),.8); self.assertLess(np.mean(r["draws"][:,0]),1.2)

    def test_demographic_invariants(self):
        m=j.Birth(datetime(1900,1,1,12),0,48.,2.)
        d=j.Birth(datetime(1898,1,1,12),0,49.,3.)
        p=j.Pair("A",m,d)
        self.assertEqual(j.key(p,2,1),("A",1900,1898,(24,1),(24,1)))
        self.assertNotEqual(j.key(p,1,1),j.key(p,2,1))
        self.assertEqual(j.coordinate("48N30", True),48.5)
        self.assertEqual(j.coordinate("4W06", False),-4.1)
        with self.assertRaises(ValueError): j.coordinate("4W66",False)
        np.testing.assert_allclose(j.holm(np.array([.01,.04,.02])),[.03,.04,.04])
        pos=j.longitudes(m,1)
        self.assertAlmostEqual((pos[5]-pos[4])%360,180.)
        self.assertTrue(np.all((pos>=0)&(pos<360)))

if __name__=="__main__":
    unittest.main()
