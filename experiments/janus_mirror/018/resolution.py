"""Observer resolution. These statistics do not calculate entanglement."""
from fractions import Fraction as F
from math import sqrt,erf
import numpy as np
from events import phase
from paths import warp
from network import PAIRS,row

def correct(gap,m,N,sigma,tau=0):
    # tau is a persistent differential Gaussian bias on the interior measurements.
    s=gap*np.mean(m*(1-m))
    noise=sqrt(2*sigma*sigma/(len(m)*N)+tau*tau)
    return (1+erf(s/(sqrt(2)*noise)))/2

def main():
    p=phase()[1:-1]
    print('exact smallest normalized error radius for an equal-path explanation')
    for gap in (F(1,2),F(1,10),F(1,100),F(1,1000)):
        x=[warp(F(1,4),v) for v in p]
        y=[warp(F(1,4)+gap,v) for v in p]
        eps=max(abs(a-b)/2 for a,b in zip(x,y))
        assert eps==gap*max(v*(1-v) for v in p)/2
        assert all(abs((a+b)/2-v)<=eps for a,b in zip(x,y) for v in (a,b))
        print(float(gap),'%.9f'%eps)
    # Different model shapes can become indistinguishable at fixed resolution.
    # Change both coefficients by 0.3. Match path X exactly by choosing new
    # emission fractions, then measure the residual on Y.
    u=np.array(list(map(float,p)))
    x=warp(.1,u)
    v=(-.6+np.sqrt(.6**2+4*.4*x))/(2*.4)
    assert np.max(abs(warp(.4,v)-x))<1e-14
    for gap in (.25,.025,.0025,.00025):
        residual=max(abs(warp(.1+gap,u)-warp(.4+gap,v)))
        print('alternative shape gap',gap,'largest y discrepancy %.9f'%residual)
        assert abs(residual-gap*max(abs(u*(1-u)-v*(1-v))))<1e-14
    print('repeats, gap, independent sign accuracy, persistent bias sd .005, simulated independent')
    rng=np.random.default_rng(18042)
    for gap0 in (.005,.025,.05):
        for n in (1,4,16,64):
            gap=gap0/sqrt(n)
            target=correct(gap,u,n,.01)
            assert abs(target-correct(gap0,u,1,.01))<1e-14
            # Each row represents four paired interior means over n repeats.
            sample=gap*u*(1-u)+rng.normal(0,.01*sqrt(2/n),size=(50000,len(u)))
            obs=np.mean(sample.sum(axis=1)>0)
            assert abs(obs-target)<.01
            print(n,'%.6f %.6f %.6f %.5f'%(gap,target,correct(gap,u,n,.01,.005),obs))
    print('regular schedule, shift of last event, smallest singular value of 6x6 calibration matrix')
    for shift in (0,.1,.01,.001,.0001):
        ts=[0,1,2,3,4,5+shift]
        matrix=[row(4,i,j,t) for (i,j),t in zip(PAIRS,ts)]
        print(shift,'%.9f'%np.linalg.svd(matrix,compute_uv=False)[-1])
if __name__=='__main__':
    main()
