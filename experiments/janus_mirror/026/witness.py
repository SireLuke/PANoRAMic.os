"""Distributed observations, rank contributions and one-error recovery."""
from math import prod, isqrt, comb
from functools import lru_cache

G=768
SIZE=96
TEAMS=8


def combine(items,op):
    """Binary tree. Internal nodes retain only the result of their operation."""
    if len(items)==1:
        return items[0]
    k=len(items)//2
    return op(combine(items[:k],op),combine(items[k:],op))


def offsets(sizes,base=0):
    """Disjoint ordered sectors. Send each team only its starting count."""
    if len(sizes)==1:
        return [base]
    n=len(sizes)//2
    right=base+combine(sizes[:n],int.__add__)
    return offsets(sizes[:n],base)+offsets(sizes[n:],right)


def read_sector(signs):
    assert len(signs)==SIZE+1
    return sum((a!=b)<<i for i,(a,b) in enumerate(zip(signs,signs[1:])))


def agree(trio):
    a,b,c=trio
    x=(a&b)|(a&c)|(b&c)
    return x,tuple(y^x for y in trio)


def local_ids(team,bits):
    return tuple(team*SIZE+i for i in range(SIZE) if (bits>>i)&1)


@lru_cache(None)
def layout(n):
    """Find a choice of 24 distinct prime moduli or fail closed."""
    M=comb(G,n)
    b=((M-1).bit_length()+13)//14
    primes=[]
    for p in range((1<<b)-1,2,-2):
        if all(p%d for d in range(3,isqrt(p)+1,2)):
            primes.append(p)
            if len(primes)==24:
                break
    P=tuple(reversed(primes))
    if len(P)!=24 or prod(P[:14])<M:
        raise ValueError('Modulus capacity not established for this count')
    return M,b,P


def contribution(team,bits,offset,p):
    return sum(comb(j,offset+i) % p for i,j in enumerate(local_ids(team,bits),1))%p


def store(sectors,n):
    sizes=[x.bit_count() for x in sectors]
    if sum(sizes)!=n:
        raise ValueError('count mismatch')
    prefix=offsets(sizes)
    _,_,P=layout(n)
    def residue(p):
        shares=[contribution(j,x,prefix[j],p) for j,x in enumerate(sectors)]
        return combine(shares,lambda a,b:(a+b)%p)
    return tuple(residue(p) for p in P),prefix


def inverse(n,index):
    ids=[]
    high=G
    for i in range(n,0,-1):
        a,b=i-1,high
        while b-a>1:
            mid=(a+b)//2
            if comb(mid,i)<=index:
                a=mid
            else:
                b=mid
        index-=comb(a,i)
        ids.append(a)
        high=a
    assert not index
    return tuple(reversed(ids))


def survivors(loss):
    assert len(loss)==8 and all(x in (0,1,2) for x in loss)
    return tuple(i for i in range(24) if loss[i//3]!=i%3)


def tree(P):
    """Precompute the public pairwise combination tree for present slots."""
    def build(lo,hi):
        if hi==lo+1:
            return P[lo],lambda xs:xs[lo]
        mid=(lo+hi)//2
        a,L=build(lo,mid)
        b,R=build(mid,hi)
        inv=pow(a,-1,b)
        def join(xs):
            x=L(xs)
            return x+a*(((R(xs)-x)*inv)%b)
        return a*b,join
    return build(0,len(P))


class Reader:
    """Public count, original slot identifiers and 16 surviving words only."""
    def __init__(self,n,loss):
        self.ids=survivors(loss)
        M,self.b,P=layout(n)
        self.M=M
        self.p=tuple(P[i] for i in self.ids)
        L,self.join=tree(self.p)
        self.partial=tuple(L//p for p in self.p)

    def read(self,words):
        if len(words)!=16 or any(type(w)!=int or not 0<=w<1<<self.b for w in words):
            raise ValueError('word format')
        invalid=[i for i,(v,p) in enumerate(zip(words,self.p)) if v>=p]
        if len(invalid)>1:
            return None
        z=self.join(words)
        # Discard one candidate location at a time. In-range survivors
        # outside that location must match by the congruences.
        positions=invalid or range(16)
        for i in positions:
            x=z%self.partial[i]
            if x<self.M:
                bad=self.ids[i] if x%self.p[i]!=words[i] else None
                return x,bad
        return None
