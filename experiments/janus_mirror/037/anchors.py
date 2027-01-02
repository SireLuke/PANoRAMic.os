"""Exact support for real sensor fields. Use integer units for data and bounds."""
from fractions import Fraction as Q
from itertools import combinations
from math import inf


def subsets(m, k):
    if not 0 <= k <= m:
        raise ValueError('bad subset size')
    return combinations(range(m), k)


def union(intervals):
    out = []
    for lo, hi in sorted(intervals):
        if out and lo <= out[-1][1]:
            out[-1] = (out[-1][0], max(hi, out[-1][1]))
        else:
            out.append((lo, hi))
    return out


def support(n, edges, reports, target, budget=1, mode='fixed', positive=True):
    """Site IDs 0..n-1. Edges (i,j,sum,error). Reports (site,value,error,parity).
    fixed = calibrated, raw = one additive offset, oriented = parity times offset.
    Return feasible closed intervals with exact witnesses for each deletion.
    """
    if mode not in ('fixed', 'raw', 'oriented') or not 0 <= target < n:
        raise ValueError('unknown model or target')
    if not all(type(x) is int for row in list(edges)+list(reports) for x in row):
        raise ValueError('choose integer units')
    if any(not (0<=i<n and 0<=j<n and e>=0) for i,j,y,e in edges):
        raise ValueError('invalid edge')
    if any(not (0<=i<n and e>=0 and s in (-1,1)) for i,y,e,s in reports):
        raise ValueError('invalid anchor')
    # + and - copies use adjacent indices, with a final zero fixed under reflection.
    B = 2*n
    zero = B+2
    N = zero+1
    def rev(i):
        return zero if i == zero else i^1
    def add(d, u, v, c):
        # p[v]-p[u] <= c and the reflected inequality
        d[u][v] = min(d[u][v], c)
        d[rev(v)][rev(u)] = min(d[rev(v)][rev(u)], c)
    def band(d, u, v, y, e):
        add(d, u, v, y+e)
        add(d, v, u, -y+e)
    results = []
    for dropped in subsets(len(reports), budget):
        d = [[inf]*N for _ in range(N)]
        for i in range(N):
            d[i][i] = 0
        if positive:
            for i in range(n):
                add(d, 2*i, 2*i+1, 0)
        for i,j,y,e in edges:
            band(d, 2*j+1, 2*i, y, e)
        for a,(i,y,e,s) in enumerate(reports):
            if a in dropped:
                continue
            u = zero if mode == 'fixed' else B+int(mode == 'raw' or s == 1)
            band(d, u, 2*i, y, e)
        for k in range(N):
            for row in d:
                if row[k] != inf:
                    offset = row[k]
                    for j,w in enumerate(d[k]):
                        if offset+w < row[j]:
                            row[j] = offset+w
        if any(d[i][i]<0 for i in range(N)):
            continue
        def extremum(root):
            # A super-source supplies all unreachable nodes without shortening
            # finite distances from root. Each row minimum includes its zero.
            if d[root][rev(root)] == inf:
                return inf, None
            low = [min(col) for col in zip(*d)]
            shift = max(w-low[i] for i,w in enumerate(d[root]) if w != inf)
            p = [min(w, shift+low[i]) for i,w in enumerate(d[root])]
            z = [Q(p[i]-p[i+1], 2) for i in range(0,zero,2)]
            if positive:
                assert min(z[:n]) >= 0
            assert all(abs(z[i]+z[j]-y)<=e for i,j,y,e in edges)
            for a,(i,y,e,s) in enumerate(reports):
                b = 0 if mode=='fixed' else z[-1]*(1 if mode=='raw' else s)
                assert a in dropped or abs(z[i]+b-y)<=e
            assert 2*z[target]*(-1 if root%2==0 else 1) == d[root][rev(root)]
            return Q(d[root][rev(root)],2), z
        minus, low = extremum(2*target)
        plus, high = extremum(2*target+1)
        results.append((dropped, -minus, plus, low, high))
    return union((a,b) for _,a,b,_,_ in results), results
