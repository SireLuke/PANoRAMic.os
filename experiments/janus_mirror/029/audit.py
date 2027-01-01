"""Separate receipt verifier. No imports from the archive decoder or generator."""
from math import prod,comb
from itertools import combinations
from pathlib import Path
import csv,json
from collections import defaultdict
from functools import lru_cache

@lru_cache(None)
def pattern(x):
    if x==0:
        return ()
    x-=1
    for k in range(1,73):
        size=comb(767-767//k,k-1)
        if x<size:
            break
        x-=size
    else:
        return None
    v=[0]
    high=767-767//k
    for j in range(k-1,0,-1):
        low=j-1
        while high-low>1:
            mid=(high+low)//2
            if comb(mid,j)<=x:
                low=mid
            else:
                high=mid
        x-=comb(low,j)
        v.insert(1,low+1)
        high=low
    assert x==0
    # Score both directions by longest empty suffix, then lexicographic order.
    variants=(tuple(sorted((d*(z-t))%768 for z in v)) for t in v for d in (1,-1))
    best=min(variants,key=lambda row:(row[-1],row))
    return best if tuple(v)==best else None


def direct(rows):
    # A separate sum-of-basis implementation on 14 retained answers.
    ans=set()
    for subset in combinations(rows,14):
        M=prod(p for p,w in subset)
        assert M>=1+sum(comb(767-767//i,i-1) for i in range(1,73))
        x=sum((M//p)*pow(M//p,-1,p)*w for p,w in subset)%M
        if sum(x%p!=w for p,w in rows)<=1 and pattern(x) is not None:
            ans.add(x)
    return ans


def dist(ps,x,y):
    return sum(x%p!=y%p for p in ps)


def check():
    worlds={d['start']:d for d in json.loads(Path('worlds.json').read_text())}
    seen=set()
    counts=0
    for row in csv.DictReader(Path('witnesses.csv').read_text().splitlines()):
        t,label=int(row['window']),row['world']
        i,j=int(row['missing_1'])-1,int(row['missing_2'])-1
        w=worlds[t]
        x=int(w[label.lower()])
        ps=w['tags']
        R=prod(p for h,p in enumerate(ps[:15]) if h not in (i,j))
        y=x%R+R*int(row['multiplier'])
        assert pattern(y) is not None and y not in [int(w[z]) for z in 'abcd']
        assert [h for h,p in enumerate(ps) if x%p!=y%p]==[i,j,15]
        assert (t,label,i,j) not in seen
        seen.add((t,label,i,j))
    assert seen=={(t,label,i,j) for t in worlds for label in 'ACD' for i,j in combinations(range(13),2)}
    print('independent unranking and distance checks',len(seen))
    groups=defaultdict(set)
    alarms=0
    for row in csv.DictReader(Path('alarms.csv').read_text().splitlines()):
        t,j=int(row['window']),int(row['slot'])-1
        w=worlds[t]
        ps=w['tags']
        p=ps[j]
        y=int(row['outside'])
        x=int(w[row['reference'].lower()])
        assert pattern(y) is not None and y not in (int(w['a']),int(w['b']))
        assert dist(ps,x,y)==3 and x%p!=y%p
        groups[t,j].add(tuple(sorted((x%p,y%p))))
        alarms+=1
    for t,w in worlds.items():
        a,b,c,d=(int(w[z]) for z in 'abcd')
        assert list(pattern(c))==w['marks'][0] and list(pattern(d))==w['marks'][1]
        ps=w['tags']
        for j,p in enumerate(ps):
            edges=groups[t,j]
            assert len(edges)==(1 if j<13 else 3)
            assert len(set().union(*edges))==(2 if j<13 else 3)
        for i in range(13):
            view=[(p,(a if j<15 else c)%p) for j,p in enumerate(ps) if j!=i]
            found=direct(view)
            assert a in found and len(found)==w['sizes'][i]
            counts+=1
    print('forced local inequalities',alarms,'slot graphs',len(groups))
    print('omission sizes by direct reconstruction',counts)


if __name__=='__main__':
    check()
