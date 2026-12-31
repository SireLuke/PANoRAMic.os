"""Measured variable is a synthetic receiver intercept, never a spacetime solution."""

import numpy as np
from scipy.optimize import linprog
from scipy.optimize import brentq

F=np.array([.8,1.,1.2,1.4])
def shape(beta):
    if beta==0:
        return F**2
    # Normalize at reference f=1 for synthetic data.
    return np.exp(beta*(F**2-1))

def ratio(beta):
    # Subtract 1 and scale away beta to reduce cancellation near zero.
    z=(np.expm1(beta*(F**2-1))/beta if beta else F**2)
    a,b=np.diff(z,2)
    return b/a

def inverse(r):
    if r<=1: return 0.
    return brentq(lambda x:ratio(x)-r,0.,30.)

def distance(y,beta):
    # Unrestricted affine component and curvature coefficient. For the
    # synthetic fits below, also check positivity of the curvature coefficient.
    a,b=np.diff(y,2)
    r=ratio(beta)
    return abs(b-r*a)/(4*(1+r))

def numeric(y,beta):
    X=np.stack([np.ones(4),F,shape(beta)],axis=1)
    fit=linprog([0,0,0,1],np.c_[np.r_[X,-X],-np.ones(8)],np.r_[y,-y],
                bounds=[(None,None)]*2+[(0,None)]*2,method='highs')
    assert fit.success
    return fit.fun

def main():
    print('synthetic receiver times. f = .8 1 1.2 1.4. b = .02, slope = .35, wait amplitude = .2')
    for beta in (0,.05,.25,.5,1.,2.):
        y=.02+.35*F+.2*shape(beta)
        a,b=np.diff(y,2)
        assert a>0 and b>=a-1e-14
        assert abs(inverse(b/a)-beta)<1e-10
        assert abs(distance(y,0)-abs(np.diff(y,3)[0])/8)<1e-14
        assert abs(distance(y,beta))<1e-12
        print('beta',beta,'times',*['%.8f'%v for v in y],
              'R %.8f nearest quadratic %.9f robust error < %.9f'%(b/a,distance(y,0),distance(y,0)/2))
        for model in (0,.05,.25,.5,1.,2.):
            assert abs(distance(y,model)-numeric(y,model))<1e-8
        if beta==.5:
            for e in (.0001,.0005,.001,.002,.003,.004,.005):
                if a<=4*e:
                    assert b-4*e<=a+4*e
                    print('  error %.5f all nonnegative shapes feasible'%e)
                    continue
                low=max(1,(b-4*e)/(a+4*e))
                high=(b+4*e)/(a-4*e)
                left,right=inverse(low),inverse(high)
                print('  error %.5f beta interval %.8f %.8f'%(e,left,right))
                for u in (left,right):
                    assert abs(distance(y,u)-numeric(y,u))<1e-8
                    assert distance(y,u)<=e+1e-10
            # Use only the first three masses to set both candidate fits.
            for candidate in (0,.5):
                X=np.stack([np.ones(4),F,shape(candidate)],axis=1)
                k=np.linalg.solve(X[:3],y[:3])
                assert min(k[1:])>0
                print('  fit first three, beta',candidate,'offset slope scale',*['%.8f'%v for v in k],
                      'fourth predicted %.8f actual %.8f'%(X[-1]@k,y[-1]))
            # A shared shift or affine propagation cancels. Quadratic path curvature does not.
            z=y+1.2+.5*F
            assert np.allclose(np.diff(z,2),[a,b])
            z=y+.2*F**2
            k,l=np.diff(z,2)
            print('  hidden .2 f^2 path term, inferred beta %.8f'%inverse(l/k))
            # Worst-case signs to make the measured contrast smaller by exactly 8e.
            for e in (.0001,.001):
                moved=y+e*np.array([1,-1,1,-1])
                assert abs(np.diff(moved,3)[0]-(b-a-8*e))<1e-12
    # Even if D is identified, two freely assigned linear contributions alias.
    assert np.allclose(.35*F,.15*F+.2*F)
    print('36 minimax comparisons and 12 interval endpoint LP checks passed')

if __name__=='__main__':
    main()
