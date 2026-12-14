"""Controls for the square certificate and a finite model of §3."""
from fractions import Fraction as F
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'verification'))
import faces
from cardinal import I


class Controls(unittest.TestCase):
    def test_stricter_target(self):
        data = json.loads(faces.DEFAULT.read_text())
        self.assertEqual(faces.TARGET, F(15, 32))
        self.assertLess(F(48,100), F(484924,10**6)*F(199,200)**2)
        with self.assertRaises(ValueError):
            faces.check(data, F('.468'))

    def test_invalid_cut(self):
        base = dict(N=4, eq=[[0]*3]*7, weights=[], box=[], ray=[], gram=[], squared=[])
        for field, row in [('gram', [0,1,[1,1,1]]), ('squared', [1,1,[1,1]]),
                           ('weights', [1,0,-1]), ('ray', [1,0,[1]])]:
            with self.assertRaises(ValueError):
                faces.combine({**base, field: [row]}, I(1))

    def test_origin(self):
        # Input on level 0 of sign +. With K=1 this has slack m_0^+ - u_0^+.
        data = dict(N=3, eq=[[0]*2]*7, weights=[], box=[], ray=[], gram=[],
                    squared=[[0,-1,[faces.SCALE]]])
        c,q,p,B,r = faces.combine(data, I(1))
        self.assertEqual((c.hi, q[0].hi, q[1].hi, p[0].hi), (F(-3,4), F(1,4), -1, F(-1,2)))
        self.assertEqual(c.hi+q[0].hi-q[1].hi+p[0].hi, 0)
        self.assertTrue(all(v.l == v.h == 0 for v in B+r+q[2:]+p[1:]))

    def test_cross(self):
        # At layer 1 the off-diagonal term has maximum 2 sqrt(2)
        # on a square with both middle signs + and both endpoints -.
        data = dict(N=3, eq=[[0]*2]*7, weights=[], box=[], ray=[], squared=[],
                    gram=[[1,1,[0,faces.SCALE,faces.SCALE]]])
        c,q,p,B,r = faces.combine(data, I(1))
        # L_1^+ = p_0/2+(q_1-q_0)/4, max H_1^+ = 2 on another square.
        self.assertEqual((q[0].hi, p[0].hi), (F(-1,4), F(1,2)))
        self.assertLess(abs((c.hi-F(3,4))**2-8), F(1,10**35))

    def test_lattice_and_parity(self):
        # Six-bit example, integer Walsh numerators in units of 1/8.
        def mask(bits):
            return sum(1 << i for i in bits)
        a = {1 << i: -2 for i in range(6)}
        a.update({mask(S): 1 for S in combinations(range(6),3)})
        for core, cycle, weight in [([0,1],[2,3,4,5],2), ([2,3],[0,4,1,5],1)]:
            for j in range(4):
                slot = mask(core+[cycle[j],cycle[(j+1)%4]])
                self.assertNotIn(slot,a)
                a[slot] = (-1)**j*weight

        def sign(s,x):
            return (-1)**((s & x).bit_count())

        def verify(vals, n, d):
            self.assertEqual(vals[0],1)
            self.assertTrue(all(vals[1 << i] == -1 for i in range(n)))
            self.assertEqual(sum(v*v for v in vals),2**n)
            self.assertTrue(any(abs(v) > 1 for v in vals))
            for k in range(n+1):
                self.assertLessEqual(abs(sum(v for i,v in enumerate(vals)
                                             if i.bit_count() == k)),comb(n,k))
            for s in range(2**n):
                coeff = sum(v*sign(s,x) for x,v in enumerate(vals))/2**n
                self.assertTrue(s.bit_count() <= d or coeff == 0)
                self.assertEqual((coeff*2**(d-1)).denominator,1)

        g = [F(sum(v*sign(s,x) for s,v in a.items()),8) for x in range(64)]
        verify(g,6,4)
        # Condition on two more bits, switching to parity when either is set.
        P = mask([0,1,2,3,6,7])
        h = g+[F(sign(P,x)) for x in range(64,256)]
        verify(h,8,6)


if __name__ == '__main__':
    unittest.main()
