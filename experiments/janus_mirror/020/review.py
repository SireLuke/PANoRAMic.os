"""Detect a conflict and enumerate possible repairs without appointing a reference."""
from fractions import Fraction as F
from itertools import combinations,product
from math import comb
from regions import ABC,region

EPS = F(19,20)


def subsets(n):
    for k in range(n+1):
        yield from combinations(range(n),k)


def raw_fit(row,t):
    # Intersect slope intervals; derive a valid intercept for a fixed timeline.
    lower = max((row[j]-row[i]-2*EPS)/(t[j]-t[i]) for i,j in combinations(range(4),2))
    upper = min((row[j]-row[i]+2*EPS)/(t[j]-t[i]) for i,j in combinations(range(4),2))
    assert 0<lower<=upper
    b = (lower+upper)/2
    a = max(r-b*x for r,x in zip(row,t))-EPS
    assert max(abs(r-a-b*x) for r,x in zip(row,t))<=EPS
    return a,b


def main():
    for ids in combinations(range(3),2):
        x,y = region([ABC[i] for i in ids],EPS)[0]
        t = (F(0),x,y,F(1))
        print(''.join('ABC'[i] for i in ids),'timeline',x,y)
        for i in ids:
            print(' ', 'ABC'[i],'offset rate',*raw_fit(ABC[i],t))
    # A scalar display rescaling multiplies that display's error budget too.
    # Here use translations so all error budgets stay identical.
    for sizes in [(8,8,8),(7,8,9),(1,11,12)]:
        # Collapse exact translated copies to one geometric constraint each.
        for i,n in enumerate(sizes):
            original = region([ABC[i]],EPS)
            for j in range(n):
                assert region([[v+13*j for v in ABC[i]]],EPS)==original
        possible = {ids:bool(region([ABC[i] for i in ids],EPS)) for ids in subsets(3)}
        assert all(ok==(len(ids)<3) for ids,ok in possible.items())
        totals = [0]*25
        for a,b,c in product(*(range(v+1) for v in sizes)):
            retained = tuple(i for i,v in enumerate((a,b,c)) if v)
            if possible[retained]:
                totals[a+b+c]+=comb(sizes[0],a)*comb(sizes[1],b)*comb(sizes[2],c)
        costs = {ids:sum(n for i,n in enumerate(sizes) if i not in ids)
                 for ids,ok in possible.items() if ok}
        best = min(costs.values())
        options = [''.join('ABC'[i] for i in range(3) if i not in ids)
                   for ids,cost in costs.items() if cost==best]
        assert best==min(sizes) and totals[24-best]==len(options)
        assert sum(totals[25-best:])==0
        assert totals[2]==276 and comb(24,3)-totals[3]==sizes[0]*sizes[1]*sizes[2]
        print('24 observers',sizes,'conflicting triples',comb(24,3)-totals[3],
              'feasible subsets',sum(totals),'min deletions',best,'remove',' or '.join(options))
    print('same three rows, any one family may be the faulty family')


if __name__=='__main__':
    main()
