"""Finite-radius Schwarzschild null paths. All radii and times in horizon units."""
from pathlib import Path
import runpy
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

us,uo=1/4,1/50
bc=3*np.sqrt(3)/2
frame=runpy.run_path(str(Path(__file__).resolve().parent.parent/'011'/'Janus-011-24POV.py'))['frame']
rays=frame(15,60).reshape(-1,3)
source=np.array([1.,2.,3.])/np.sqrt(14)
angles=np.arccos(rays@source)

def trace(nodes):
    x,w=leggauss(nodes)
    def leg(p,low):
        h=np.sqrt(p-low)/2
        t=h*(x+1)
        u=p-t*t
        den=p*(2-3*p)+(3*p-1)*t*t-t**4
        ds=2*h*w/np.sqrt(den)
        return ds.sum(),(ds*p*np.sqrt(1-p)/(u*u*(1-u))).sum()
    def turn(p):
        return np.add(leg(p,us),leg(p,uo))
    def straight(b):
        u=us-((x+1)/2)**2*(us-uo)
        ds=w*(x+1)*(us-uo)/2/np.sqrt(1-b*b*u*u*(1-u))
        return np.array([(ds*b).sum(),(ds/(u*u*(1-u))).sum()])
    tangent=turn(us)[0]
    def solve(theta):
        if theta<tangent:
            b=brentq(lambda b:straight(b)[0]-theta,0,1/us/np.sqrt(1-us),xtol=1e-14)
            angle,time=straight(b)
        else:
            p=brentq(lambda p:turn(p)[0]-theta,us,2/3-1e-8,xtol=1e-14)
            b=1/(p*np.sqrt(1-p))
            angle,time=turn(p)
        assert abs(angle-theta)<1e-6
        return b,time
    return np.array([[solve(2*np.pi*k+th) for k in range(4)] for th in angles])

if __name__=='__main__':
    lo=trace(128)
    hi=trace(256)
    b,t=hi.transpose(2,0,1)
    error=abs(hi-lo).max(axis=(0,1))
    print('Quadrature refinement max delta b, t',*['%.5g'%x for x in error])
    assert max(error)<1e-5
    assert np.all(b[:,1:]>bc) and np.all(np.diff(t,axis=1)>0)
    for k in range(1,4):
        delays=t[:,k]-t[:,k-1]
        gaps=b[:,k]-bc
        print('Winding',k,'delay range %.6f to %.6f, b-bc %.5g to %.5g'%
              (delays.min(),delays.max(),gaps.min(),gaps.max()))
        print('Separated from exact critical b with +/-1e-3 reading',int(sum(gaps>.001)),'of 72')
    print('Circular photon orbit time %.6f'%(2*np.pi*bc))
    assert np.max(abs(t[:,3]-t[:,2]-2*np.pi*bc))<.001
    print('M87* illustrative critical diameter %.3f microarcseconds'%(4*bc*3.8))
    # One unknown flash epoch and one multiplicative time scale.
    for k in range(1,5):
        ranks=[np.linalg.matrix_rank(np.c_[np.ones(k),times[:k]]) for times in t]
        assert set(ranks)=={min(k,2)}
        print('Known geometry, paths',k,'rank',ranks[0])
