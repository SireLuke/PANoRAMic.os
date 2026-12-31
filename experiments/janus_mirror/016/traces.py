"""Phase age on calibrated 014 test fields. Same falling path, no interactions."""
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'014'))
from run import build, TemporaryDirectory, solve, crossings, trace, T

def continuous(zeros, S):
    # Between zero crossings, all ages have slope one. For each pair of
    # half-open cells, minimize max_j |delta - shift_j| by clamping the
    # midrange of shifts. Endpoints can give an infimum rather than a minimum.
    edges=sorted({.30,.48}|{t for w in S for t in zeros[w] if .30<t<.48})
    candidates=[]
    for (a,b),(c,d) in combinations(list(zip(edges,edges[1:])),2):
        lo,hi=max(.04,c-b),d-a
        if hi<=lo:
            continue
        shifts=[max(t for t in zeros[w] if t<=c)-max(t for t in zeros[w] if t<=a) for w in S]
        sep=np.clip((max(shifts)+min(shifts))/2,lo,hi)
        value=max(abs(sep-t) for t in shifts)
        first=(max(a,c-sep)+min(b,d-sep))/2
        candidates.append((value,first,first+sep))
    # Same-cell pairs have age difference at least .04.
    best=min(candidates)
    assert best[0]<.04
    return best

def main():
    horizon=2*(1.2**1.5-1)/3
    sample=T[T>=.30]
    print('common grid',sample[0],sample[-1],len(sample))
    # A clock records its elapsed proper time since the most recent upward zero.
    # It must have registered a zero after crossing. No cycle index is reported.
    with TemporaryDirectory() as td:
        exe=build(td)
        for n in (500,1000,2000):
            ages={}
            zeros={}
            for omega in (.9,.94,.96,.98):
                D=solve(exe,n,seeds=((1.2,omega,1),))[0]
                z=crossings(trace(D))
                z=z[z>horizon]
                print(n,omega,'inside',*['%.6f'%t for t in z])
                if not len(z) or z[0]>sample[0]:
                    continue
                zeros[omega]=z
                ages[omega]=sample-z[np.searchsorted(z,sample,side='right')-1]
            assert len(ages)==4
            for S in ((.9,.98),(.9,.94,.96,.98)):
                v,t,u=continuous(zeros,S)
                def age(w,s):
                    return s-max(z for z in zeros[w] if z<=s)
                actual=max(abs(age(w,t)-age(w,u)) for w in S)
                print('continuous',S,'infimum %.9f threshold %.9f witness %.9f %.9f gap %.9f'%(v,v/2,t,u,actual))
                assert u-t>=.04-1e-12 and .30<=t<u<=.48 and abs(v-actual)<1e-10
                assert .004<v/2<.005
            print('clock(s) / smallest separation in reading space for delays >=0.04 apart / ambiguous pairs at errors .0005 .002 .005 .01')
            i,j=np.triu_indices(len(sample),k=20)
            assert len(i)==2556
            for size in range(1,len(ages)+1):
                for S in combinations(ages,size):
                    delta=np.max([abs(ages[w][i]-ages[w][j]) for w in S],axis=0)
                    counts=[sum(delta<=2*e+1e-12) for e in (.0005,.002,.005,.01)]
                    k=delta.argmin()
                    print(S,'%.7f'%delta[k],*counts,'closest %.3f %.3f'%(sample[i[k]],sample[j[k]]))
                    if S==(.9,.98):
                        assert counts==[0,0,0,179] and min(delta)>.01
                    if len(S)>1:
                        assert all(np.all(delta>=abs(ages[w][i]-ages[w][j])) for w in S)
if __name__=='__main__':
    main()
