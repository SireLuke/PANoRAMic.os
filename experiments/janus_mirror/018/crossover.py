"""Partial numerical check of Salvado-Dias & Roccati, arXiv:2612.47236, Eqs. 1-3, 9-11."""
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre, xlogy

def entropy(p):
    assert p.min()>-1e-10 and p.max()<1+1e-10
    p=p.clip(0,1)
    return (-xlogy(p,p)-xlogy(1-p,1-p)).sum()

def reduced(K,r):
    v=np.linalg.eigvalsh(K)
    assert v.min()>-1e-10 and v.max()<1+1e-10
    z=(1-r*r)*v.clip(0,1)*(1-v.clip(0,1))
    nu=2*z/(1+np.sqrt(np.maximum(0,1-4*z)))
    return 2*entropy(nu)

def sine(x,r,n):
    u,w=roots_legendre(n)
    t=u*x/2
    v=np.sqrt(w*x/(2*np.pi))
    return reduced(np.sinc(np.subtract.outer(t,t)/np.pi)*np.outer(v,v),r)

def discrete(x,r,n):
    k=x/n
    K=(k/np.pi)*np.sinc(k*np.subtract.outer(np.arange(n),np.arange(n))/np.pi)
    score=reduced(K,r)
    if n==32:
        P=np.diag([1.,0.])
        q=[r,np.sqrt(1-r*r)]
        C=np.kron(np.eye(n),P)+np.kron(K,np.outer(q,q)-P)
        assert abs(entropy(np.linalg.eigvalsh(C))-score)<1e-9
    return score

@lru_cache(None)
def saw(n,x,r,order):
    # Fig. 3 parameters. Split at both jumps, using normalized right eigenvectors.
    kstar=x/n
    kappa=np.sqrt(5)*r
    delta=-2*np.cos(kstar)
    z,w=roots_legendre(order)
    blocks=np.zeros((2*n-1,2,2),complex)
    for l,h in ((-np.pi,-kstar),(-kstar,kstar),(kstar,np.pi)):
        if l==h: continue
        k=(l+h)/2+(h-l)*z/2
        t=1+.5*np.exp(1j*(np.pi/2-k))
        omega=-2*np.cos(k)
        lam=np.sqrt(((omega-delta+1j*kappa)/2)**2+abs(t)**2)
        E=(omega+delta-1j*kappa)/2+np.where(lam.imag<0,-lam,lam)
        vec=np.stack((t,E-omega),axis=1)
        vec/=np.linalg.norm(vec,axis=1)[:,None]
        assert np.max(abs(t.conj()*vec[:,0]+(delta-1j*kappa-E)*vec[:,1]))<1e-12
        P=vec[:,:,None]*vec[:,None,:].conj()
        basis=np.exp(1j*np.outer(np.arange(1-n,n),k))*(w*(h-l)/(4*np.pi))
        blocks+=(basis@P.reshape(order,4)).reshape(2*n-1,2,2)
    C=blocks[np.subtract.outer(np.arange(n),np.arange(n))+n-1].transpose(0,2,1,3).reshape(2*n,2*n)
    assert np.allclose(C,C.T.conj()) and abs(np.trace(C)-n)<1e-9
    return entropy(np.linalg.eigvalsh(C))

def main():
    print('r  x   continuum   reduced n=32,128   sawtooth excess n=32,64,128')
    errors=[]
    for r in (.25,.5,.75):
        for x in (.25,1,4,8):
            ref=sine(x,r,96)
            assert abs(ref-sine(x,r,48))<1e-9
            ds=[discrete(x,r,n) for n in (32,128)]
            vals=[]
            for n in (32,64,128):
                def excess(m):
                    return saw(n,x,r,m)-saw(n,0,r,m)
                a,b=excess(2*n+48),excess(3*n+96)
                errors.append(abs(a-b))
                vals.append(b)
            print(r,x,*['%.8f'%u for u in [ref,*ds,*vals]])
            assert abs(ds[1]-ref)<abs(ds[0]-ref)
            assert abs(vals[2]-ref)<abs(vals[1]-ref)<abs(vals[0]-ref)
    print('max quadrature difference < 1e-8',max(errors)<1e-8)
    assert max(errors)<1e-8
    print('merged total entropy at r=.5, n=32,64,128',*['%.8f'%saw(n,0,.5,3*n+96) for n in (32,64,128)])
    assert sine(0,.5,48)==sine(1,1.,48)==0
if __name__=='__main__':
    main()
