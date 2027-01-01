"""Exact outer interval for the filed ten-round design. Standard library only.

python reader.py readings.csv 1/10
The CSV must have ten rows in schedule order and 24 columns in device order,
without headers. Use integer, decimal or fraction strings. Epsilon is in the
same units. Input readings must match the filed sign and assignment log.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import csv
import json
import sys

ROOT = Path(__file__).resolve().parent


def estimate(y,eps):
    if len(y)!=10 or any(len(row)!=24 for row in y) or eps<0:
        raise ValueError('Expected ten rounds of 24 readings each and a nonnegative error.')
    layouts = json.loads((ROOT/'ten.json').read_text())
    votes = []
    for p in (0,2,4):
        for a,b in combinations(range(6,10),2):
            h = (a-6)^(b-6)
            def diff(t):
                sites = layouts[t]['site']
                return y[t][sites.index(0)]-y[t][sites.index(h)]
            v = (diff(p)-diff(p+1)-diff(a)-diff(b))*F(1,2)
            votes.append(((p,p+1,a,b),v))
    intervals = {}
    for omit in range(10):
        valid = [v for ids,v in votes if omit not in ids]
        lo,hi = max(valid)-4*eps,min(valid)+4*eps
        if lo<=hi:
            intervals[omit] = (lo,hi)
    return intervals


def report(y,eps):
    intervals = estimate(y,eps)
    if not intervals:
        return 'INCOMPATIBLE with the contrast checks'
    lo = min(a for a,b in intervals.values())
    hi = max(b for a,b in intervals.values())
    assert hi-lo<=8*eps
    status = 'POSITIVE' if lo>0 else 'NEGATIVE' if hi<0 else 'ZERO' if hi==lo==0 else 'UNRESOLVED'
    return '\n'.join([f'{status} conditional on the model',f'outer interval [{lo}, {hi}]',
        f'midpoint {(lo+hi)/2}', 'possible omissions under these checks']+
        [f'{i} [{a}, {b}]' for i,(a,b) in intervals.items()])


if __name__=='__main__':
    if len(sys.argv)!=3:
        sys.exit(__doc__)
    with open(sys.argv[1],newline='') as stream:
        y = [[F(v) for v in row] for row in csv.reader(stream)]
    print(report(y,F(sys.argv[2])))
