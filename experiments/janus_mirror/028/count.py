"""Lower bound on distinct 027 lists by counting short intervals of ranks."""
from itertools import combinations
from math import prod, comb
from fractions import Fraction as F
from pathlib import Path
import json

def floors(n,m,a,b):
    """Sum floor((a*i+b)/m), i=0,...,n-1. Signed inputs a,b."""
    val=0
    while True:
        q,a=divmod(a,m)
        val+=q*n*(n-1)//2
        q,b=divmod(b,m)
        val+=q*n
        n,b=divmod(a*n+b,m)
        if not n:
            return val
        a,m=m,a


def rectangle(p,c,l,r,b,t):
    # Integers l<=s<=r, b<=u<=t, u == c*s mod p.
    return (floors(r-l+1,p,-c,t-c*l)-floors(r-l+1,p,-c,b-1-c*l))


def pivot(P,i,j,k,H,G):
    # A misses i, B misses j, C misses k.
    d=P//(i*j)
    e=P//(i*k)
    c=(k*pow(j,-1,i))%i
    res=0
    for h in range(G):
        lo=h*H//G
        hi=(h+1)*H//G-1
        if hi<lo:
            continue
        # Overestimate all shifts when A is anywhere in [lo,hi].
        v=rectangle(i,c,-(hi//d),(H-1-lo)//d,-(hi//e),(H-1-lo)//e)
        res=max(res,v-1)  # omit s=u=0
    return res


def calc(ps,g=42,G=8,n=768,k=72):
    P=prod(ps)
    gaps=sum((-1)**(j+1)*comb(k,j)*comb(n-1-j*g,k-1)
             for j in range(1,(n-k)//g+1))
    m=(gaps+2*k-1)//(2*k)
    H=comb(n-1-g,k-1)
    assert H<=prod(sorted(ps)[:-1])
    pairs=sum(F(m*m,P//(i*j))-m for i,j in combinations(ps,2))
    terms=[pivot(P,*tri,H,G) for tri in combinations(ps,3)]
    triples=m*sum(terms)
    return m,H,pairs,triples,terms


def tags():
    ds=json.loads((Path(__file__).resolve().parent.parent/'027/disputes.json').read_text())
    ps=tuple(ds[0]['tags'][:15])
    assert all(tuple(d['tags'][:15])==ps for d in ds)
    return ps


def main():
    from math import isqrt
    import sys
    ps=tags()
    assert len(set(ps))==15 and all(1<p<2**24 and all(p%d for d in range(2,isqrt(p)+1)) for p in ps)
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'027'))
    import event,relay,memory
    assert tuple(p for h,p in enumerate(relay.tags()[:24]) if h%3!=2)[:15]==ps
    assert prod(ps[:-1])>=event.LIMIT
    assert prod(relay.tags(26)[:14])>=memory.MAX==2**360
    assert all((3*comb(r,2)-2*comb(r,3)) <= (5 if r==2 else 10) for r in range(2,16))
    m,H,I,T,terms=calc(ps)
    bound=(3*I-2*T)/10
    assert bound>2**350
    print('n 768 k 72 gap >=42 slices 8')
    print('tag count',len(ps),'product of first 14 exceeds 027 envelope')
    print('minimum classes m',m)
    print('interval length H',H)
    print('shift caps',len(terms),'sum',sum(terms))
    print('pair incidence lower bound rounded down',I//1)
    print('triple incidence upper bound for m',T)
    print('distinct lists lower bound rounded down',bound//1)
    print('multiples of 2^350 rounded down to millionths',bound*10**6//2**350)
    print('25 impossible, 26 sufficient for this schedule and fault model')
    if len(sys.argv)>1:
        # Independent scan reads only tag triples, interval width and expected cap.
        with Path(sys.argv[1]).open('w') as out:
            for tri,v in zip(combinations(ps,3),terms,strict=True):
                print(*tri,v,file=out)


if __name__=='__main__':
    main()
