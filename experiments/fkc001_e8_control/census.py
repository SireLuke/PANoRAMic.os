"""Public E8 root arithmetic control; no cryptographic construction or claim.
Run: python experiments/fkc001_e8_control/census.py
Coordinates are doubled; all operations exact integers.
"""
from collections import Counter
from itertools import combinations, product
import json


def roots():
    result = []
    for i, j in combinations(range(8), 2):
        for a, b in product((-2, 2), repeat=2):
            v = [0] * 8
            v[i], v[j] = a, b
            result.append(tuple(v))
    result.extend(v for v in product((-1, 1), repeat=8)
                  if v.count(-1) % 2 == 0)
    return sorted(result)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def census():
    r = roots()
    n = len(r)
    require(n == len(set(r)) == 240, "root uniqueness")
    require(all(sum(x*x for x in v) == 8 for v in r), "norm")
    require(set(r) == {tuple(-x for x in v) for v in r}, "antipodes")
    h = Counter()
    for i, u in enumerate(r):
        for j, v in enumerate(r):
            require(divmod(i*n+j, n) == (i, j), "roundtrip")
            s = tuple(a+b for a, b in zip(u, v))
            require(s == tuple(b+a for a, b in zip(u, v)), "swap")
            h[s] += 1
    require(sum(h.values()) == n*n, "histogram mass")
    require(h[(0,)*8] == n, "zero sum")
    require(all(h[s] == h[tuple(-x for x in s)] for s in list(h)), "sign symmetry")
    return {"depth1": n, "depth2_ordered": n*n,
            "depth2_distinct_sums": len(h),
            "multiplicity_histogram": dict(sorted(Counter(h.values()).items())),
            "zero_multiplicity": h[(0,)*8]}


if __name__ == "__main__":
    print(json.dumps(census(), indent=2, sort_keys=True))
