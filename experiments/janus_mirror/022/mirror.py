"""022. Exact scalar model and sign decoder. Python 3.10+, standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import inf

SETTINGS = tuple(product((-1, 1), repeat=2))


def design(counts=(1, 1, 1, 1)):
    # Each repeat includes a bypass and a live visit.
    return [(a, b, m) for (a, b), n in zip(SETTINGS, counts)
            for _ in range(n) for m in (0, 1)]


def command(a, b, m):
    return a * (b if m else 1)


def pilot(raw):
    """Order is input plus, input minus, output plus, output minus."""
    i, j, p, q = raw
    z = (i - j) * (p - q)
    return (z > 0) - (z < 0)


def witness(raw):
    """Three declared separate origins. Zero indicates no majority."""
    votes = Counter(map(pilot, raw))
    return next((v for v in (-1, 1) if votes[v] >= 2), 0)


def radius(rows):
    """Factor on epsilon for clean rows (setting, mode, delivered sign)."""
    cells = {}
    for a, b, m, s in rows:
        key = a, b, m
        if cells.setdefault(key, s) != s:
            return 1
    ks = {(cells[a,b,1] - cells[a,b,0]) // 2 for a, b in SETTINGS
          if (a,b,1) in cells and (a,b,0) in cells}
    if len(ks) < 2:
        return inf
    return 2 if len(ks) == 2 and 0 in ks else 1


def subsets(rows, f):
    if not 0 <= f < len(rows):
        raise ValueError('Require 0 <= f < number of rows')
    for omit in combinations(range(len(rows)), f):
        yield omit, [row for i, row in enumerate(rows) if i not in omit]


def robust(rows, f):
    if 2*f >= len(rows):
        return inf
    return max(radius(r) for _, r in subsets(rows, 2*f))


def fit(rows, eps):
    """Rows (a,b,m,sign,reading). Exact interval after selecting good rows."""
    if any(r[3] == 0 for r in rows):
        return None
    lo, hi = -inf, inf
    pairs = []
    constraints = []
    for u, v in combinations(rows, 2):
        if u[:2] != v[:2]:
            continue
        if u[2] == v[2]:
            constraints.append((u[4]-v[4], u[3]-v[3], 2*eps))
        else:
            h = u[2]-v[2]
            pairs.append((h*(u[4]-v[4]), h*(u[3]-v[3])))
    for (y, s), (z, t) in combinations(pairs, 2):
        constraints.append((y-z, s-t, 4*eps))
    for y, s, bound in constraints:
        if s == 0:
            if abs(y) > bound:
                return None
        else:
            a, b = sorted((F(y-bound)/s, F(y+bound)/s))
            lo, hi = max(lo, a), min(hi, b)
            if hi < lo:
                return None
    return lo, hi


def decode(rows, eps, f, h=None):
    if h is not None and h < 0:
        raise ValueError("Negative delivery budget")
    if eps < 0:
        raise ValueError('Negative error allowance')
    fits = {}
    for omit, keep in subsets(rows, f):
        if h is not None and sum(command(*r[:3]) != r[3] for r in keep) > h:
            continue
        r = fit(keep, eps)
        if r is not None:
            fits[tuple(i+1 for i in omit)] = r
    intervals = []
    for lo, hi in sorted(fits.values()):
        if intervals and lo <= intervals[-1][1]:
            intervals[-1] = intervals[-1][0], max(hi, intervals[-1][1])
        else:
            intervals.append((lo, hi))
    return intervals, fits


def show(intervals):
    return ' U '.join(f'[{a}, {b}]' for a, b in intervals) or 'INCOMPATIBLE'


def verdict(intervals):
    if not intervals:
        return 'incompatible'
    if intervals[0][0] > 0:
        return 'positive'
    if intervals[-1][1] < 0:
        return 'negative'
    if intervals == [(0, 0)]:
        return 'zero'
    return 'unresolved'
