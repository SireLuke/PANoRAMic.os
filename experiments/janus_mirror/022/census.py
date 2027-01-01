"""Exact delivered-sign census. Counts have no probability interpretation."""
from itertools import product, combinations
from collections import Counter
from functools import lru_cache
from math import inf
from mirror import SETTINGS, robust, command, design

# Tables contain counts in (bypass -, bypass +, live -, live +) order.
@lru_cache(None)
def cost(t, allowed):
    keep = max(t)
    for i, j in product(range(2), repeat=2):
        if j-i in allowed:
            keep = max(keep, t[i]+t[j+2])
    return sum(t)-keep


def margins(rows):
    groups = {ab:[0]*4 for ab in SETTINGS}
    for a,b,m,s in rows:
        groups[a,b][2*m+(s+1)//2] += 1
    def margin(choices):
        return min(sum(cost(tuple(t), ks) for t in groups.values()) for ks in choices)
    return margin([(-1,0),(0,1)]), margin([(-1,), (0,), (1,)])


def factor(d, f):
    a, b = d
    return inf if b <= 2*f else (2 if a <= 2*f else 1)


def counts(c):
    return tuple(c[k] for k in (1,2,inf))


def run():
    for n in (1,2):
        plan = design((n,)*4)
        nominal = [command(*r) for r in plan]
        bins = [Counter() for _ in range(3)]
        check = 0
        fl = Counter()
        for idx, signs in enumerate(product((-1,1), repeat=len(plan))):
            rows = [(*r,s) for r,s in zip(plan, signs)]
            d = margins(rows)
            for f, hist in enumerate(bins):
                hist[factor(d, f)] += 1
            if n==1 or idx%1021==0:
                for f in (0,1):
                    assert factor(d,f) == robust(rows,f)
                    check += 1
            if sum(x!=y for x,y in zip(nominal, signs)) == 1:
                fl[factor(d,1)] += 1
        base = [(*r,command(*r)) for r in plan]
        print('rounds', len(plan), 'nominal deletion margins', margins(base))
        for f, hist in enumerate(bins):
            print('f', f, 'radii 1 / 2 / unbounded', *counts(hist))
            assert sum(hist.values()) == 2**len(plan)
        print('single delivery flip f=1',*counts(fl),'direct cross-checks',check)
    for f in range(5):
        need = 2*f+1
        best = [None,None]
        for x,y,z in product(range(need+1), repeat=3):
            total = x+y+z
            for i, ok in enumerate((total-max(x,y,z)>=need, min(x,z)>=need)):
                if ok and (best[i] is None or total < best[i]):
                    best[i] = total
        assert best == [3*f+2,4*f+2]
        print('f', f, 'minimum finite / sharp rounds', *[2*b for b in best])
    # Check every set of up to h incorrect deliveries, comparing to direct deletion.
    for h in (0,1,2):
        n = 3+h
        plan = design((n,0,n,0))
        c = Counter()
        for size in range(h+1):
            for flips in combinations(range(len(plan)),size):
                rows = [(*r,command(*r)*(-1 if i in flips else 1))
                        for i,r in enumerate(plan)]
                a = factor(margins(rows),1)
                assert a == robust(rows,1) == 1
                c[a]+=1
        print('sharp f=1 h=',h,'rounds',len(plan),'patterns',c[1])
    for name, ct in [('minimum',(1,1,2,1)),('sharp',(3,0,3,0)),('all settings',(3,1,3,1))]:
        plan = design(ct)
        rows = [(*r,command(*r)) for r in plan]
        print(name, 'rounds',len(rows),'margins',margins(rows),'radius',robust(rows,1))


if __name__ == '__main__':
    run()
