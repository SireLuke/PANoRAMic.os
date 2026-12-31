"""Two paired monotone quadratic time maps. Rational inversion from the readings alone."""
from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import isqrt
from events import phase,normalize

def warp(a,u):
    return u-a*u*(1-u)

def solve(x,y):
    # Two interior readings on each path. Inputs are normalized to their own endpoints.
    # Positive affine readout changes have already canceled.
    if x==y: return None
    z=[v-w for v,w in zip(x,y)]
    assert z[0]*z[1]>0
    # h_i(lambda)=(x_i+lambda*z_i)(1-x_i-lambda*z_i)/z_i
    B=-2*(x[0]-x[1])
    A=z[1]-z[0]
    C=x[0]*(1-x[0])/z[0]-x[1]*(1-x[1])/z[1]
    if not A:
        roots=[-C/B]
    else:
        D=B*B-4*A*C
        assert D>0
        s=F(isqrt(D.numerator),isqrt(D.denominator))
        assert s*s==D
        roots=[(-B+s)/(2*A),(-B-s)/(2*A)]
    candidates=[]
    for lam in roots:
        t=tuple(v+lam*d for v,d in zip(x,z))
        if not 0<t[0]<t[1]<1: continue
        gap=z[0]/(t[0]*(1-t[0]))
        a,b=lam*gap,(lam+1)*gap
        if max(abs(a),abs(b))>=1: continue
        assert tuple(warp(a,u) for u in t)==x and tuple(warp(b,u) for u in t)==y
        candidates.append((a,b,t))
    assert len(candidates)==1
    return candidates[0]

def main():
    values=[F(i,10) for i in range(-9,10)]
    cases=ties=0
    for r in (117,120,123):
        u=phase(r=r)
        for a,b in product(values,repeat=2):
            x=normalize([17+3*warp(a,t) for t in u])
            y=normalize([-9+11*warp(b,t) for t in u])
            for i,j in combinations(range(1,5),2):
                fit=solve((x[i],x[j]),(y[i],y[j]))
                if a==b:
                    assert fit is None
                    ties+=1
                else:
                    assert fit==(a,b,(u[i],u[j]))
                    cases+=1
    print('field schedules distinct',cases,'identical',ties)
    stress=0
    for i,j in combinations(range(1,20),2):
        u=F(i,20),F(j,20)
        for a,b in permutations([F(-99,100),F(-1,3),F(0),F(1,3),F(99,100)],2):
            assert solve(tuple(warp(a,t) for t in u),tuple(warp(b,t) for t in u))==(a,b,u)
            stress+=1
    print('rational stress tests including symmetric pairs',stress)
    # One interior event admits two different exact fits.
    for u in (F(1,2),F(3,5)):
        x,y=F(2,5),F(3,5)
        a,b=(u-x)/(u*(1-u)),(u-y)/(u*(1-u))
        assert (warp(a,u),warp(b,u))==(x,y) and max(abs(a),abs(b))<1
        print('one interior event x=2/5 y=3/5, possible u a b',u,a,b)
    # A signal outside the quadratic family can agree on two interior reports.
    u=phase()
    def other(t):
        return warp(F(1,4),t)+F(1,10)*t*(1-t)*(t-u[1])*(t-u[2])
    diffs=[other(t)-warp(F(1,4),t) for t in u]
    assert [i for i,v in enumerate(diffs) if v]==[3,4]
    print('off-model residuals on 6 reports',*['%.8f'%v for v in diffs])
    # Any common increasing relabeling of time can be transferred to both paths.
    new=tuple(warp(F(1,3),v) for v in u)
    assert new!=u
    x,y=[tuple(warp(a,v) for v in new) for a in (F(-1,4),F(1,2))]
    fits=[solve((x[i],x[j]),(y[i],y[j])) for i,j in combinations(range(1,5),2)]
    assert all(pair[:2]==(F(-1,4),F(1,2)) and pair[2]!=(u[i],u[j])
               for pair,(i,j) in zip(fits,combinations(range(1,5),2)))
    print('shared nonlinear time warp: all six pair fits agree on the relabeled times')
if __name__=='__main__':
    main()
