"""Recursive relative calibration, time-varying rates, erasures and bounded lags."""
from fractions import Fraction as F
from itertools import combinations
from random import Random
from collections import Counter
from events import phase
from paths import warp

def align(readings):
    # Choose an arbitrary local display as coordinates. Each new registration
    # needs two distinct events already located by the merged clocks.
    world=dict(readings[0])
    maps={0:(F(1),F(0))}
    remaining=list(range(1,len(readings)))
    while remaining:
        for i in remaining:
            y=readings[i]
            overlap=sorted(world.keys() & y.keys())
            if len(overlap)<2: continue
            j,k=overlap[:2]
            a=(world[k]-world[j])/(y[k]-y[j])
            b=world[j]-a*y[j]
            if a<=0 or any(world[e]!=a*y[e]+b for e in overlap):
                return 'conflict',world,maps
            maps[i]=a,b
            world.update({e:a*v+b for e,v in y.items()})
            remaining.remove(i)
            break
        else: return 'incomplete',world,maps
    return 'aligned',world,maps

def evidence(t,y,J):
    # Unknown affine receiver scale and offset. Any triple gives a
    # one-sided-lag-safe sign certificate if its chord residual exceeds J.
    signs=set()
    for i,j,k in combinations(sorted(y),3):
        x=(t[j]-t[i])/(t[k]-t[i])
        r=(1-x)*y[i]+x*y[k]-y[j]
        if abs(r)>J: signs.add(1 if r>0 else -1)
    return signs

def main():
    rng=Random(18031)
    schedules=[phase(r=r) for r in (117,120,123)]
    print('epoch, relative rates of 1,2 in clock 0 coordinates')
    for epoch in range(3):
        u=schedules[epoch]
        rates=[F(100+epoch,100),F(91+4*epoch,100),F(111-2*epoch,100)]
        def read(pattern,curves):
            return [{j:rates[i]*warp(curves[i],u[j])+3*i+epoch for j in keys}
                    for i,keys in enumerate(pattern)]
        pattern=[(0,1,2),(0,1,3),(2,3,4,5)]
        status,t,maps=align(read(pattern,[0]*3))
        assert status=='aligned' and all(maps[i][0]==rates[0]/rates[i] for i in range(3))
        print(epoch,maps[1][0],maps[2][0])
        # One local nonlinearity cannot be tested with just two correspondences.
        relative=[0,0,F(1,5)]
        status,t,_=align(read(pattern,relative))
        assert status=='aligned' and t[5]!=rates[0]+epoch
        pattern[2]=(1,2,3,4,5)
        assert align(read(pattern,relative))[0]=='conflict'
        status,t,_=align(read(pattern,[F(1,5)]*3))
        assert status=='aligned'
        # Every source clock sees the same nonlinear relabeling. A genuinely
        # affine receiver now looks concave in the reconstructed clock.
        assert evidence(t,dict(enumerate(u)),0)=={-1}
    print('third comparison detects local warp, misses common warp in all 3 epochs')
    counts=Counter()
    for trial in range(4096):
        u=schedules[trial%3]
        rates=[F(rng.randrange(80,121),100) for _ in range(3)]
        clocks=[{j:rates[i]*v+i for j,v in enumerate(u) if rng.randrange(4)!=0} for i in range(3)]
        state,t,maps=align(clocks)
        counts[state]+=1
        if state!='aligned': continue
        assert all(maps[i][0]==rates[0]/rates[i] for i in range(3))
        assert all(v==rates[0]*u[j] for j,v in t.items())
        bend=(F(-2,5),F(0),F(2,5))[(trial//3)%3]
        J=F(1,25)
        y={j:2+warp(bend,u[j])+F(rng.randrange(41),1000) for j in sorted(t) if rng.randrange(4)!=0}
        signs=evidence(t,y,J)
        assert not signs or (len(signs)==1 and next(iter(signs))*bend>0)
        counts[(str(bend),'episodes')]+=1
        counts[(str(bend),'certified sign')]+=bool(signs)
        counts['less than three arrivals']+=len(y)<3
        counts['lag ignored false or inconsistent sign']+=any(s*bend<=0 for s in evidence(t,y,0))
    for label,n in counts.items(): print(label,n)
    assert not evidence({}, {}, 0)
    print('zero deliveries: no direction certified')

if __name__=='__main__':
    main()
