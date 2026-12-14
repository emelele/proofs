"""Replay exactly the degrees used by the uniform theorem, via binomial moments."""
import json
from check import DEFAULT, require, verify


def records(first=DEFAULT, second=DEFAULT.with_name("bridge-weights.jsonl")):
    rows = []
    for path, start, stop in [(first, 3, 161), (second, 161, 310)]:
        lines = path.read_text().splitlines()
        require(len(lines) == stop-start, "wrong file length")
        for expected, line in enumerate(lines, start):
            d, n, pairs = json.loads(line)
            require(type(d) is int and d == expected, "degree out of sequence")
            if d >= 33:
                require(type(n) is int and n == (49*d*d+99)//100, "incorrect ceiling")
                rows.append((d, n, pairs))
    require([d for d, _, _ in rows] == list(range(33, 310)), "gap in range")
    return rows


if __name__ == "__main__":
    rows = records()
    smallest = min((verify(d, n, pairs), d) for d, n, pairs in rows)
    print(f"PASS degrees 33..309: {len(rows)} certificates, "
          f"{sum(d+1 for d,_,_ in rows)} moments, {sum(len(w) for _,_,w in rows)} weights")
    print(f"Smallest relative slack at d={smallest[1]}, floor in ppb = {int(10**9*smallest[0])}")
