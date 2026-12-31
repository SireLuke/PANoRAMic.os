"""Janus 011 companion | 24 points of view, eight octants
Lucas suggested 24 observation combinations. Val modeled each as a local
triad of point samples on one stationary scalar angular signal. Private pilot.
Run with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, assertions enabled.

Directions are dimensionless. Local east and north form a tangent basis.
Stations follow itertools sign order (- before +), then dominant x,y,z.
The roll alternates 0,60 degrees by station index, so opposite stations
have opposite parity. Each triad samples a ring 15 degrees off center.
These choices came from exploratory comparisons, with no optimality claim.

Real spherical harmonics through degree D span (D+1)^2 coefficients.
Columns have unit RMS on the continuous sphere. Condition numbers use the
2-norm in this basis. Each loss is a known erasure of an entire triplet.
The simulation assumes aligned, calibrated point readings except in the
last additive offset test. No volume reconstruction or hardware claim.
"""
from itertools import combinations, product
import numpy as np
from scipy.special import sph_harm_y

a = 1 + np.sqrt(2)
centers = np.array([np.array(s)*v for s in product([-1,1], repeat=3)
                    for v in [[a,1,1],[1,a,1],[1,1,a]]])/np.sqrt(a*a+2)
east = np.cross([0,0,1], centers)
east /= np.linalg.norm(east, axis=1)[:,None]
north = np.cross(centers,east)

def frame(radius, roll):
    t = np.deg2rad(roll*(np.arange(24)[:,None] % 2) + 120*np.arange(3))
    tangent = np.cos(t)[:,:,None]*east[:,None] + np.sin(t)[:,:,None]*north[:,None]
    r = np.deg2rad(radius)
    v = np.cos(r)*centers[:,None] + np.sin(r)*tangent
    assert np.allclose(np.linalg.norm(v,axis=2),1)
    return v

def design(v, degree=7):
    x,y,z = v.reshape(-1,3).T
    cols = []
    for l in range(degree+1):
        for m in range(-l,l+1):
            u = sph_harm_y(l,abs(m),np.arccos(z),np.arctan2(y,x))
            cols.append((np.sqrt(2) if m else 1)*(u.imag if m<0 else u.real))
    return np.stack(cols,1)*np.sqrt(4*np.pi)

def main():
    for r,p,target in [(0,0,(22,24)),(15,0,(25,62)),(15,60,(25,64))]:
        H = design(frame(r,p))
        ranks = tuple(int(np.linalg.matrix_rank(H[:,:k],tol=1e-9)) for k in (25,64))
        print('radius',r,'roll',p,'ranks for 25 and 64 coefficients',ranks)
        assert ranks == target

    rng = np.random.default_rng(11)
    signal = rng.normal(size=64)
    for lost in (0,1,2):
        conds, errors = [], []
        for indices in combinations(range(24),lost):
            M = np.delete(H.reshape(24,3,64),indices,axis=0).reshape(-1,64)
            fit,_,rank,sv = np.linalg.lstsq(M,M@signal,rcond=1e-10)
            assert rank == 64
            conds.append(sv[0]/sv[-1])
            errors.append(np.linalg.norm(fit-signal)/np.linalg.norm(signal))
        assert max(errors)<1e-10
        print('lost',lost,'cases',len(conds),'worst condition',round(max(conds),3),
              'worst relative error %.3g'%max(errors))
    assert 3*(24-3)<64

    # One unknown constant bias per station cancels under local differencing.
    # The first harmonic is identically 1, so it also disappears.
    M = H[:,:25].reshape(24,3,25)
    obs = M@signal[:25]+rng.normal(size=(24,1))
    diff = (M-M.mean(axis=1,keepdims=True)).reshape(72,25)
    data = (obs-obs.mean(axis=1,keepdims=True)).ravel()
    assert np.allclose(diff[:,0],0)
    fit,_,rank,_ = np.linalg.lstsq(diff[:,1:],data,rcond=1e-10)
    assert rank == 24 and np.linalg.norm(fit-signal[1:25])<1e-10
    print('With unknown station offsets, all 24 nonconstant degree <=4 coefficients recovered.')
    print('An absolute reference is needed to identify the constant.')

if __name__ == '__main__':
    main()
