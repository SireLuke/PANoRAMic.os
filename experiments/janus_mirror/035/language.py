"""Recover the missing questions from persistent but anonymous response channels."""
from collections import Counter,defaultdict
from itertools import combinations,permutations,product
from math import factorial
from fractions import Fraction as Q
from random import Random
from diamond import sites,answer,replies,reconstruct


def rank(rows):
    pivots={}
    for row in rows:
        v=list(map(Q,row))
        for j in range(len(v)):
            x=v[j]
            if not x:
                continue
            if j not in pivots:
                pivots[j]=[a/x for a in v]
                break
            v=[a-x*b for a,b in zip(v,pivots[j])]
    return len(pivots)


def calibration(n):
    return [(k,1) for k in range(2,n)]+[(1,k) for k in range(2,n)]


def response(q,point):
    return int(point[0]<=q[0] and point[1]<=q[1])


def name_channels(signatures,n):
    # Threshold hypothesis. Neither historical counts nor the true wiring are read.
    result=[]
    for record in signatures:
        i,j=1+sum(record[:n-2]),1+sum(record[n-2:])
        if list(record)!=[response((i,j),p) for p in calibration(n)]:
            raise ValueError('outside the threshold signatures')
        result.append((i,j))
    if sorted(result)!=sites(n):
        raise ValueError('collision or missing channel')
    return result


def census(n):
    positions=sites(n)
    channels=positions.copy()
    Random(n+3500).shuffle(channels)
    sig=[[response(q,p) for p in calibration(n)] for q in channels]
    decoded=name_channels(sig,n)
    assert decoded==channels
    conditional=defaultdict(set)
    bags=Counter(); possible=Counter()
    dims=[]; clocks=Counter()
    for p in permutations(range(1,n+1)):
        raw=[answer(p,*q) for q in channels]
        bags[tuple(sorted(raw))]+=1
        timed=tuple(sorted((max(i,j),v) for (i,j),v in zip(channels,raw)))
        clocks[timed]+=1
        keyed=dict(zip(decoded,raw))
        ordered=tuple(keyed[q] for q in positions)
        assert ordered==replies(p)
        R=reconstruct(n,ordered)
        assert tuple(row.index(1)+1 for row in R)==p
        possible[ordered]+=1
        if n<=5:
            dims.append([1]+raw)
        if n==4:
            conditional[tuple(sorted(raw))].add(ordered[4])
    assert len(possible)==factorial(n)
    print('n',n,'panels',len(possible),'bag classes',len(bags),'max',max(bags.values()),
          'batched by arrival classes',len(clocks),'max',max(clocks.values()),'calibrations',len(sig[0]))
    if dims:
        d=rank(dims)-1
        assert d==(n-1)**2
        print('affine response dimension',d,'retained margin dimension 0')
    if n==4:
        print('bags ambiguous about (2,2)',sum(len(s)>1 for s in conditional.values()))
        print('recovered channel names',decoded)


def lower_check():
    n=4
    for k in range(5):
        working=[]
        for points in combinations(sites(n),k):
            signatures={tuple(response(q,p) for p in points) for q in sites(n)}
            if len(signatures)==9:
                working.append(points)
        print('single-event calibration sets of size',k,'working',len(working))
        assert len(working)==int(k==4)
    # A threshold and an alternative lookup agree at every axis test.
    q=(2,2)
    fake=lambda p:response(q,p)*int(p!=q)
    assert all(fake(p)==response(q,p) for p in calibration(n))
    assert fake(q)!=response(q,q)
    print('off-family impostor PASS')


def unlabeled_grid(n):
    # Throw away all coordinate names. Recover the order of a grid of
    # binary predicates by inclusion of their sets of positive test rows.
    anchors=sites(n+1)
    rng=Random(n)
    rows=anchors.copy()
    rng.shuffle(rows);rng.shuffle(anchors)
    support=[frozenset(k for k,p in enumerate(rows) if response(q,p)) for q in anchors]
    bottom=min(support,key=len)
    axes=[s for s in support if s!=bottom and
          all(a<=b or b<=a for a,b in combinations([u for u in support if u<=s],2))]
    assert len(axes)==2*(n-1)
    x=axes[0]
    left=[u for u in axes if u<=x or x<=u]
    right=[u for u in axes if u not in left]
    infer=[(1+sum(u<=s for u in left),1+sum(u<=s for u in right)) for s in support]
    assert infer==anchors or infer==[(j,i) for i,j in anchors]
    # Erase every interior question, keep the cumulative one-axis cuts.
    top=max(support,key=len)
    def upper_covers(s):
        return [t for t in support if s<t and not any(s<u<t for u in support)]
    margins=[s for s in support if s==top or len(upper_covers(s))==1]
    assert len(margins)==2*n-1
    rebuilt={s&t for s in margins for t in margins}
    assert rebuilt==set(support)
    print('nameless grid',n,'by',n,'decoded up to axis exchange, intersections rebuilt',len(rebuilt)-len(margins))


if __name__=='__main__':
    for n in range(3,8):
        census(n)
        unlabeled_grid(n)
    lower_check()
