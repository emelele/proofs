"""Standard-library audit of the signed layer inequalities. No optimizer or generator."""
import json
from fractions import Fraction
from math import comb
from pathlib import Path
import sys

DEFAULT = Path(__file__).resolve().parents[1] / "results" / "weights.jsonl"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(d, n, pairs):
    require(type(d) is int and type(n) is int and 1 <= d <= n, "bad size")
    require(type(pairs) is list and 0 < len(pairs) <= n+1, "bad list")
    weights = {}
    for pair in pairs:
        require(type(pair) is list and len(pair) == 2, "bad term")
        k, w = pair
        require(type(k) is int and 0 <= k <= n and k not in weights, "bad layer")
        require(type(w) is int and w != 0, "bad weight")
        weights[k] = w
    gap = weights.pop(0, 0) - weights.pop(1, 0) - sum(
        abs(w) for k, w in pairs if k >= 2)
    require(gap > 0, "nonpositive guaranteed value")
    # (1+z)^(n-k)(1-z)^k = sum_i binom(k,i)(-2z)^i(1+z)^(n-i).
    moment = [0]*(d+1)
    for k, w in pairs:
        term = w
        for i in range(min(k, d)+1):
            moment[i] += term
            term = term*(k-i)//(i+1)
    scaled = [(-2)**i * m for i, m in enumerate(moment)]
    worst = Fraction(0)
    for j in range(d+1):
        # Descending i generates binom(n-i,j-i) from 1.
        c = 1
        total = 0
        for i in range(j, -1, -1):
            total += c*scaled[i]
            c = c*(n-i+1)//(j-i+1)
        ratio = Fraction((1 << (d-1))*abs(total), gap*comb(n, j))
        require(ratio < 1, f"degree {d}, moment {j} violates strict test")
        worst = max(worst, ratio)
    return 1 - worst


def audit(path, end=160):
    rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
    require(len(rows) == end-2, "missing or extra record")
    smallest, count, terms = (Fraction(1), None), 0, 0
    for expected, (d, n, pairs) in enumerate(rows, 3):
        require(d == expected, "wrong or repeated degree")
        if d < 19:
            require(n == (d*d)//2+3, "incorrect additive bound")
        elif d < 33:
            require(2*(n-1) < d*d <= 2*n, "incorrect half threshold")
        else:
            require(100*(n-1) < 49*d*d <= 100*n, "incorrect 49/100 threshold")
        margin = verify(d, n, pairs)
        if margin < smallest[0]:
            smallest = margin, d
        count += d+1
        terms += len(pairs)
    print(f"PASS degrees 3..{end}: {len(rows)} certificates, {count} moments, {terms} weights")
    print(f"Smallest relative slack at d={smallest[1]}, floor in ppb = {int(10**9*smallest[0])}")


if __name__ == "__main__":
    audit(sys.argv[1] if len(sys.argv)>1 else DEFAULT)
