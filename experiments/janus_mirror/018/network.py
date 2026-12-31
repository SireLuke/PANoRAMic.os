"""Affine clock alignment on labelled, simultaneous events. Exact integer ranks."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
from events import local
PAIRS=tuple(combinations(range(4),2))
def row(n,i,j,t):
    v=[0]*(2*n)
    v[2*i:2*i+2]=t,1
    v[2*j:2*j+2]=-t,-1
    return v[2:]  # remove reference slope and offset

def rank(rows):
    basis={}
    for v in rows:
        while any(v):
            k=next(i for i,x in enumerate(v) if x)
            if k not in basis:
                basis[k]=v
                break
            a=basis[k]
            v=[a[k]*x-v[k]*y for x,y in zip(v,a)]
    return len(basis)

def triplet():
    times=[t for t,w,k in local()]
    # Equivalent to actual unknown affine stamps by an invertible change on each clock.
    @lru_cache(None)
    def r(ab,ac,bc):
        return rank([row(3,i,j,t) for (i,j),bits in zip(((0,1),(0,2),(1,2)),(ab,ac,bc))
                     for k,t in enumerate(times) if bits>>k&1])
    outcomes=Counter()
    for a,b,c in product(range(64),repeat=3):
        x,y,z=a&b,a&c,b&c
        linked=[mask.bit_count()>=2 for mask in (x,y,z)]
        recursive=(linked[0] and (y|z).bit_count()>=2 or
                   linked[1] and (x|z).bit_count()>=2 or
                   linked[2] and (x|y).bit_count()>=2)
        identified=r(x,y,z)==4
        assert identified==recursive
        outcomes['masks']+=1
        outcomes['relative alignment']+=identified
        outcomes['direct pair chain']+=sum(linked)>=2
        outcomes['recursive gain']+=identified and sum(linked)<2
        outcomes['all events seen']+=(a|b|c)==63
        outcomes['alignment and all events']+=identified and (a|b|c)==63
    for k,v in outcomes.items(): print(k,v)
    assert outcomes['masks']==2**18
    # A and B calibrate via 0,1. C links to A via 2 and B via 3.
    assert r(3,4,8)==4
    print('A=012 B=013 C=23. No direct C calibration, merged A/B calibrates C.')

def K4(ts):
    # Eliminating offsets via edges from A leaves three rate corrections.
    a,b,c,d,e,f=ts
    # (d-a)B=(d-b)C, (e-a)B=(e-c)D, (f-b)C=(f-c)D
    singular=(d-a)*(e-c)*(f-b)==(e-a)*(d-b)*(f-c)
    value=rank([row(4,i,j,t) for (i,j),t in zip(PAIRS,ts)])
    assert (value==5 if singular else value==6)
    return value

def census(times):
    return Counter(K4(p) for p in permutations(times))

if __name__=='__main__':
    # With six regular pair events, even exact times admit distinct affine maps.
    def transform(i,t):
        return 100*t+(0,2,3,4)[i]*(t-(0,0,1,2)[i])
    shifted=[]
    for t,(i,j) in enumerate(PAIRS):
        assert transform(i,t)==transform(j,t)
        shifted.append(transform(i,t))
    assert shifted!=[100*t for t in range(6)]
    print('regular alternative times x100',shifted)
    triplet()
    for name,t in [('regular',tuple(range(6))),('perturbed',(0,10,20,30,40,51))]:
        print(name,'rank counts',sorted(census(t).items()))
        for k in (5,6):
            p=next((p for p in permutations(t) if K4(p)==k),None)
            if p: print(' witness rank',k,p)
    for n,r in product((500,1000,2000),(117,120,123)):
        t=[v for v,_,_ in local(n,r)]
        print(n,r,'field times',*t,'rank counts',sorted(census(t).items()))
