"""Small independent controls, including a tight equality the checker must reject."""
from itertools import product, combinations
from math import comb
from fractions import Fraction
from pathlib import Path
import tempfile
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from check import verify, audit, DEFAULT


class Controls(unittest.TestCase):
    def test_strict(self):
        # q(z)=(-1)^z on a single bit attains equality. A false exclusion must fail.
        with self.assertRaisesRegex(ValueError, "strict"):
            verify(1, 1, [[0, 1], [1, -1]])
        # No degree-one Boolean function can be sensitive on two bits.
        self.assertEqual(verify(1, 2, [[0, 1], [1, -2], [2, 1]]), 1)

    def test_direct(self):
        # Compute character sums by enumerating the actual cube, no Krawtchouk identities.
        for line in DEFAULT.read_text().splitlines()[:2]:
            d, n, pairs = json.loads(line)
            by_layer = dict(pairs)
            gap = by_layer[0] - by_layer[1] - sum(abs(v) for k,v in pairs if k>1)
            totals = [0]*(d+1)
            for x in product((0,1), repeat=n):
                k = sum(x)
                for j in range(d+1):
                    totals[j] += Fraction((-1)**sum(x[:j])*by_layer.get(k, 0), comb(n, k))
            self.assertEqual(verify(d,n,pairs), 1-max(map(abs,totals))*(2**(d-1))/gap)

    def test_invalid(self):
        for pairs in ([[0, 1], [0, 2]], [[3, 1]], [[0, True]], [[0, -1]], [[0, 1]]):
            with self.assertRaises(ValueError):
                verify(2, 2, pairs)
        d, n, pairs = json.loads(DEFAULT.read_text().splitlines()[0])
        pairs[0][1] *= 10000
        with self.assertRaisesRegex(ValueError, "strict"):
            verify(d,n,pairs)

    def test_coverage(self):
        lines = DEFAULT.read_text().splitlines()
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'changed'
            for records in [lines[:-1], [lines[1]] + lines[1:],
                            [json.dumps([3,8,[[0,1]]])] + lines[1:]]:
                p.write_text('\n'.join(records))
                with self.assertRaises(ValueError):
                    audit(p)


if __name__ == "__main__":
    unittest.main()
