"""Independent small cases, and full-size integer cross-checks."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb,prod
from pathlib import Path
import sys
from count import calc,rectangle,tags
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'027'))
from event import pack,unpack


def tiny(n,k,g,ps):
    # Explicitly rank the restricted set, form every received list by
    # generating all single substitutions, then group by equal list.
    words=set()
    for ids in combinations(range(n),k):
        if max((ids[h]-ids[h-1]-1)%n for h in range(k))>=g:
            words.add(pack(ids,n,k))
    assert all(unpack(x,n,k) is not None for x in words)
    m,H,I,T,terms=calc(ps,g,8,n,k)
    assert m<=len(words) and max(words)-min(words)<H
    views=defaultdict(set)
    for x in words:
        code=tuple(x%p for p in ps)
        for j,p in enumerate(ps):
            for w in range(p):
                views[code[:j]+(w,)+code[j+1:]].add(x)
    lists=Counter(frozenset(v) for v in views.values() if len(v)>1)
    assert all(v<=(2 if len(S)==2 else 1) for S,v in lists.items())
    pairs=sum(comb(len(S),2)*v for S,v in lists.items())
    triples=sum(comb(len(S),3)*v for S,v in lists.items())
    exact=sum(a%b==c%b for a,c in product(words,repeat=2) if a!=c
              for b in [prod(ps)//(i*j) for i,j in combinations(ps,2)])
    assert pairs==exact and pairs>=I
    assert triples<=len(words)*sum(terms)
    assert 10*len(lists)>=3*pairs-2*triples
    if 3*I>2*T:
        assert 10*len(lists)>=3*I-2*T
    print(n,k,g,'classes',len(words),'unique lists by size',dict(sorted(Counter(map(len,lists)).items())),
          'pair/triple incidences',pairs,triples)


def crosscheck():
    # Independent bounded-composition recurrence and disjoint count of gaps.
    ways=[1]+[0]*696
    for _ in range(72):
        ways=[sum(ways[max(0,r-41):r+1]) for r in range(697)]
    m,H,I,T,terms=calc(tags())
    assert m==(comb(767,71)-ways[696]+143)//144
    # Coarser common denominator bound, avoiding the pair sum and fractions.
    assert 3*105*(m*m//prod(tags()[-13:])-m)-2*T>10*2**350
    print('bounded compositions and worst 13-tag product PASS')
    checks=0
    for p in range(2,18):
        for c in range(p):
            for l,r,b,t in product(range(-3,4),repeat=4):
                if l<=r and b<=t:
                    want=sum((c*s-u)%p==0 for s in range(l,r+1) for u in range(b,t+1))
                    assert rectangle(p,c,l,r,b,t)==want
                    checks+=1
    print('rectangle comparisons',checks)


if __name__=='__main__':
    tiny(15,5,3,(3,5,7,11,13))
    tiny(17,6,3,(3,5,7,13,17))
    tiny(18,6,4,(3,5,7,13,17))
    crosscheck()
