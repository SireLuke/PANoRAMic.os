"""Exact integer arithmetic on 014's rounded reset times. All intervals use 10^-9 units."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from bisect import bisect_right
from functools import lru_cache
U=10**9
A,H,G=300000000,480000000,40000000
ALL=(90,94,96,98)
models={}
for line in Path(__file__).with_name('fields.txt').read_text().splitlines():
    n,r,w,*z=map(int,line.split())
    models.setdefault((n,r),{})[w]=z

def resets(z,S,t,miss=None):
    # miss specifies a clock with its most recent reset skipped
    return tuple(z[w][bisect_right(z[w],t)-1-int(w==miss)] for w in S)

@lru_cache(None)
def cells(key,S,fault):
    z=models[key]
    edges=sorted({A,H}|{t for w in S for t in z[w] if A<t<H})
    return [(a,b,[(k,resets(z,S,a,k)) for k in (None,)+S*fault])
            for a,b in zip(edges,edges[1:])]

def critical(key,S,fault=0,bias=0):
    # Return 4 * infimal per-channel epsilon, plus attainment flag and cell witness.
    best=None
    for (a,b,X),(c,d,Y) in combinations_with_replacement(cells(key,S,fault),2):
        lo,hi=max(G,c-b),d-a
        if hi<lo or (hi==lo and d!=H): continue
        for i,x in X:
            for j,y in Y:
                s=[v-u for u,v in zip(x,y)]
                m,M=min(s),max(s)
                q=max(M-m,2*(lo-2*bias-m),2*(M-hi-2*bias))
                L=max(2*lo,2*M-q-4*bias)
                R=min(2*hi,2*m+q+4*bias)
                assert L<=R
                closed=L<R or (L>2*(c-b) and (R<2*hi or d==H))
                if best is None or (q,not closed)<(best[0],not best[1]):
                    best=q,closed,(a,b,c,d,i,j,m,M,L,R)
    return best

def compatible(key,S,obs,eps,bias=0,fault=0):
    # Project one shared unknown offset onto t for each reset pattern.
    ranges=[]
    for a,b,states in cells(key,S,fault):
        for miss,x in states:
            sums=[v+z for v,z in zip(obs,x)]
            L,R=max(sums)-eps,min(sums)+eps
            if L>R: continue
            low,high=max(a,L-bias),min(b,R+bias)
            if low<high or (low==high and (low<b or b==H)):
                ranges.append((low,high,high<b or b==H,miss))
    return ranges

def covers(ranges,t):
    return any(a<=t and (t<b or (closed and t==b)) for a,b,closed,_ in ranges)

def snapshot(key,S,t,miss=None):
    return tuple(t-v for v in resets(models[key],S,t,miss))

def main():
    assert len(models)==9
    pairs=list(combinations(ALL,2))
    scores={S:critical((2000,120),S)[0] for S in pairs}
    choice=max(pairs,key=scores.get)
    print('reference pair ranking, units are 4e9 times threshold',scores)
    print('selected',choice)
    print('radial center seeds / critical epsilon clean, offset .010, missed, both. * means infimum only')
    for n in (500,1000,2000):
        for r in (120,117,123):
            for S in (choice,ALL):
                arr=[critical((n,r),S,f,b) for f in (0,1) for b in (0,10000000)]
                print(n,r,S,*['%.10f%s'%(q/(4*U),'' if ok else '*') for q,ok,_ in arr])
                assert arr[0][0]>=arr[1][0]>=arr[3][0] and arr[0][0]>=arr[2][0]>=arr[3][0]
                if n==2000 and r==120 and S==ALL:
                    print('all four, reference, extremal cells in billionths',arr)
    print('held-out snapshots, t=.30 to .48 step .002. matched truth coverage / wrong-template coverage / empty / nonempty excluding truth')
    for r in (117,123):
        for S in (choice,ALL):
            for fault in (0,1):
                total=right=wrong=empty=0
                for t in range(A,H+1,2000000):
                    for miss in (None,)+S*fault:
                        y=snapshot((2000,r),S,t,miss)
                        right+=covers(compatible((2000,r),S,y,4000000,0,fault),t)
                        naive=compatible((2000,120),S,y,4000000,0,fault)
                        wrong+=covers(naive,t)
                        empty+=not naive
                        total+=1
                assert total==right
                print(r,S,'allow miss',fault,right,wrong,empty,total-wrong-empty)
    # A common 0.010 clock bias can be absorbed by a time translation in one reset cell.
    key=(2000,120)
    x=snapshot(key,ALL,360000000)
    y=tuple(v+10000000 for v in x)
    assert y==snapshot(key,ALL,370000000)
    assert not covers(compatible(key,ALL,y,0),360000000)
    assert covers(compatible(key,ALL,y,0,10000000),360000000)
    print('shared bias witness',y,'fits .360+.010 and .370+0')
    # Regression at all cell boundaries and a direct test of endpoint conventions.
    for key,z in models.items():
        for t in {A,H}|{v for w in ALL for v in z[w] if A<v<H}:
            for miss in (None,)+ALL:
                record=snapshot(key,ALL,t,miss)
                assert covers(compatible(key,ALL,record,0,0,1),t)

if __name__=='__main__':
    main()
