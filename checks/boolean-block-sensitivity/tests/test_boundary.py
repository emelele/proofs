"""Negative controls for the edge and analytic certificates."""
import json
from pathlib import Path
import sys
import unittest
from fractions import Fraction as F

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"verification"))
from cardinal import I, sqrt, cos, pi, cardinal
import edges, witness
import bounds as analytic


class Controls(unittest.TestCase):
    def test_intervals(self):
        for a,b in [(F(-1,3),F(2,7)), (F(31,17),F(-2,9)), (F(-4,13),F(-1,6))]:
            for op in [lambda x,y:x+y,lambda x,y:x-y,lambda x,y:x*y,lambda x,y:x/y]:
                exact=op(a,b)
                enc=op(I(a),I(b))
                self.assertTrue(enc.lo<=exact<=enc.hi)
        with self.assertRaises(ZeroDivisionError):
            I(1)/I(-1,1)
        v=cos(pi/3)
        self.assertTrue(v.lo<=F(1,2)<=v.hi)
        self.assertTrue((sqrt(2)**2).lo<=2<=(sqrt(2)**2).hi)

    def test_formula_for_shifted_node(self):
        # For b=pi/2 and s=1, F'(1) = -8/(3*pi).
        tab=cardinal(pi/2,[1],3)
        self.assertTrue((tab['deriv'][1]+8/(3*pi)).lo<=0<=(tab['deriv'][1]+8/(3*pi)).hi)
        self.assertEqual(tab['F'][1].hi,0)
        for nodes in ([1,1],[2,1],[20]):
            with self.assertRaises(ValueError):
                cardinal(pi/2,nodes,3)

    def test_edge_rows(self):
        d=json.loads(edges.DEFAULT.read_text())
        K=I(d['K'])
        d['weights'][0][2]*=-1
        with self.assertRaises(ValueError):
            edges.combine(d,K)
        d['weights']=[]
        d['cuts']=[[0,1,10**22,[1,1]]]
        c,a,b=edges.combine(d,I(1))
        # Simplify 2 + q0 - q1 - 2p0 - q0 + q1 using q1=-1.
        self.assertEqual((c.lo,a[0].lo,a[1].lo,b[0].lo),(1,0,-1,-2))
        d['cuts'][0][1]=0
        with self.assertRaises(ValueError):
            edges.combine(d,K)

    def test_reject_overclaim(self):
        d=json.loads(edges.DEFAULT.read_text())
        with self.assertRaises(ValueError):
            edges.check(d,F('0.47'))
        self.assertEqual(witness.T,analytic.T_WITNESS)
        self.assertEqual(edges.TARGET,F('0.473'))
        self.assertEqual([(F(row[0]),row[1]) for row in analytic.ROWS],
                         [(F('.49'),310),(F('.486'),3000),(F('.485'),25000),(F('.48492499'),10**8)])
        with self.assertRaises(ArithmeticError):
            analytic.check(analytic.ROWS[1],nodes=[2,2,13,23,36])


if __name__=="__main__":
    unittest.main()
