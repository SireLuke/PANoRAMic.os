"""Derive the 4_21 ridge (6-face) census from the E8 roots (issue #255 follow-up).

Independent source for the constants used in lean/GossetOrthoplex/Basic.lean:
  17280 simplex cells, 2160 orthoplex cells, 207360 ridges,
  138240 simplex-orthoplex ridges, 69120 orthoplex-orthoplex ridges.

Method (integer arithmetic, no floats): vertices = 240 E8 roots in doubled
coordinates; edges = root pairs with inner product 1.
  * simplex cells  = 8-cliques; ridges = 7-cliques
  * orthoplex cells <-> norm-4 lattice vectors s = r + r' (r.r' = 0) with
    14 roots at inner product 2 with s (centre s/2, 7 antipodal pairs)
  * a 7-clique C lies in the orthoplex of s iff s.v = 2 for all v in C.
Run: python3 experiments/gosset_421_ridge_census.py   (~1 min)
"""
import itertools, json
from collections import Counter
import numpy as np


def roots():
    R = []
    for i, j in itertools.combinations(range(8), 2):
        for si in (2, -2):
            for sj in (2, -2):
                v = [0] * 8; v[i] = si; v[j] = sj; R.append(tuple(v))
    for s in itertools.product((1, -1), repeat=8):
        if s.count(-1) % 2 == 0:
            R.append(tuple(s))
    return np.array(R)


def census():
    R = roots(); n = len(R); G = R @ R.T          # doubled Gram = 4 x true inner product
    A = G == 4
    nbr = [set(np.nonzero(A[i])[0]) for i in range(n)]
    level = [(i,) for i in range(n)]; cl = {}
    for k in range(2, 9):
        level = [c + (w,) for c in level
                 for w in set.intersection(*[nbr[v] for v in c]) if w > c[-1]]
        cl[k] = level
    S = sorted({tuple(R[a] + R[b]) for a in range(n) for b in range(a + 1, n) if G[a, b] == 0})
    S = np.array(S); M = R @ S.T                  # doubled inner products with centres
    in_simplex = Counter()
    for c in cl[8]:
        for k in range(8):
            in_simplex[c[:k] + c[k + 1:]] += 1
    per_ridge = Counter()
    for c in cl[7]:
        per_ridge[(in_simplex.get(c, 0), int((M[list(c)] == 8).all(axis=0).sum()))] += 1
    return {
        "vertices": n, "edges": len(cl[2]),
        "simplex_cells": len(cl[8]), "orthoplex_cells": len(S),
        "roots_per_orthoplex": sorted(set(int((M[:, j] == 8).sum()) for j in range(len(S)))),
        "ridges": len(cl[7]),
        "ridge_types_(simplex_cells,orthoplex_cells):count":
            {str(k): v for k, v in sorted(per_ridge.items())},
    }


if __name__ == "__main__":
    r = census()
    print(json.dumps(r, indent=2))
    pr = {k: v for k, v in r["ridge_types_(simplex_cells,orthoplex_cells):count"].items()}
    assert (r["vertices"], r["simplex_cells"], r["orthoplex_cells"], r["ridges"]) == (240, 17280, 2160, 207360)
    assert pr == {"(0, 2)": 69120, "(1, 1)": 138240}
    assert 8 * r["simplex_cells"] == 138240 and 128 * r["orthoplex_cells"] == 276480
    print("OK: census matches lean/GossetOrthoplex/Basic.lean constants")
