"""Exact four-event regions, checked against inverse-clock linear programs."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from functools import lru_cache
from scipy.optimize import linprog
from witness import ABC, E, fields, panel, regular

UNIT = ((F(0),F(0)), (F(1),F(1)), (F(0),F(1)))


def clip(poly, values):
    if not poly:
        return ()
    out = []
    for i,(p,b) in enumerate(zip(poly,values)):
        q,a = poly[i-1],values[i-1]
        if (a<0<b) or (b<0<a):
            out.append(tuple(v+a*(w-v)/(a-b) for v,w in zip(q,p)))
        if b>=0:
            out.append(p)
    return tuple(dict.fromkeys(out))


def add(poly, row, eps):
    # All bands are separated here, including at the endpoint labels.
    assert min(b-a for a,b in zip(row,row[1:]))>2*eps
    for i,j,k in combinations(range(4),3):
        for sign in (-1,1):
            def slack(p):
                t = (0,*p,1)
                return (2*eps-sign*(row[j]-row[i]))*(t[k]-t[i])+sign*(row[k]-row[i])*(t[j]-t[i])
            poly = clip(poly, [slack(p) for p in poly])
            if not poly:
                return ()
    return poly


def region(rows, eps):
    poly = UNIT
    for row in rows:
        poly = add(poly,row,eps)
    return poly


def feasible(rows, eps):
    # t_i in [offset+slope*(y_i-e), offset+slope*(y_i+e)].
    # Endpoints and disjoint bands force positive slope and strict order.
    n = len(rows[0])
    width = n+2*len(rows)
    A = []
    for j,row in enumerate(rows):
        assert min(b-a for a,b in zip(row,row[1:]))>2*eps
        for i,y in enumerate(row):
            for s in (-1,1):
                v = [0.]*width
                v[i],v[n+2*j],v[n+2*j+1] = s,-s,float(-s*y-eps)
                A.append(v)
    bounds = [(0,0)]+[(0,1)]*(n-2)+[(1,1)]+[(None,None),(0,None)]*len(rows)
    result = linprog([0]*width,A_ub=A,b_ub=[0]*len(A),bounds=bounds,
                     options={'primal_feasibility_tolerance':1e-9})
    assert result.status in (0,2),result.message
    return result.success


def census(eps):
    rows = [tuple(10*i+s for i,s in enumerate(v)) for v in product((-1,1),repeat=4)]
    @lru_cache(None)
    def shape(group):
        return add(shape(group[:-1]),rows[group[-1]],eps) if group else UNIT
    counts = Counter()
    for ids in combinations(range(16),3):
        if any(not shape((i,)) for i in ids):
            kind = 'single'
        elif any(not shape(pair) for pair in combinations(ids,2)):
            kind = 'pair'
        elif not shape(ids):
            kind = 'triple'
        else:
            kind = 'fit'
        agrees = feasible([rows[i] for i in ids],eps)
        assert agrees == (kind=='fit')
        counts[kind] += 1
    print('16 sign rows, 560 triples at',eps,'single pair triple fit',*[counts[k] for k in ('single','pair','triple','fit')])


def main():
    for e in (F(9,10),F(19,20),F(99,100),F(1)):
        for ids in ((0,1),(0,2),(1,2),(0,1,2)):
            rows = [ABC[i] for i in ids]
            poly = region(rows,e)
            assert bool(poly)==feasible(rows,e)
            print(e,''.join('ABC'[i] for i in ids),'vertices',len(poly),
                  'example',' '.join(map(str,poly[0])) if poly else 'none')
    for eps in (F(3,4),F(9,10),F(19,20),F(1)):
        census(eps)
    count = 0
    schedules = [regular(k) for k in (2,3,4,5,8,12,24)]
    schedules += [fields(g,r) for g,r in product((500,1000,2000),(117,120,123))]
    for s in schedules:
        rows = panel(s,E)
        eps = E-s[1]*E/(32*(len(s)-1))
        assert not feasible(rows,eps) and feasible(rows,E)
        for j in range(len(rows)):
            assert feasible(rows[:j]+rows[j+1:],eps)
        count += len(rows)+2
    print('schedule LP checks',count,'including 24 clocks')
    print('total inverse-clock LP checks',count+16+4*560)


if __name__=='__main__':
    main()
