"""Coverage, strictness and data integrity at the junctions."""
from pathlib import Path
import tempfile
import json
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from uniform import DEFAULT, records, verify


class BridgeControls(unittest.TestCase):
    def test_junctions(self):
        rows = records()
        for d in (33, 160, 161, 309):
            degree, n, pairs = rows[d-33]
            self.assertEqual(degree, d)
            self.assertTrue(100*(n-1) < 49*d*d <= 100*n)
            self.assertGreater(verify(degree, n, pairs), 0)
        self.assertEqual(sum(d+1 for d,_,_ in rows), 47644)

    def test_reject_broken_bridge(self):
        lines = DEFAULT.with_name("bridge-weights.jsonl").read_text().splitlines()
        d, n, pairs = json.loads(lines[-1])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"bad.jsonl"
            for bad in (lines[1:], lines[:-1], lines+[lines[-1]],
                        [lines[1]]+lines[1:],
                        lines[:-1]+[json.dumps([d,n+1,pairs])],
                        lines[:-1]+[json.dumps([d,n-1,pairs])]):
                path.write_text("\n".join(bad))
                with self.assertRaises(ValueError):
                    records(DEFAULT, path)

    def test_corruption(self):
        d, n, pairs = records()[-1]
        bad = [[k, w * (10000 if k == 0 else 1)] for k, w in pairs]
        with self.assertRaisesRegex(ValueError, "strict"):
            verify(d, n, bad)


if __name__ == "__main__":
    unittest.main()
