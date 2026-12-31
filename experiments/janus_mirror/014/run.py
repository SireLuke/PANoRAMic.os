"""JANUS 014 lab. Run with Python 3.12, NumPy, SciPy and a C++17 compiler."""
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory
import numpy as np
from numpy.polynomial.legendre import leggauss,legvander
from scipy.integrate import solve_ivp
ROOT=Path(__file__).resolve().parent
MU=100.
T=np.arange(241)*.002
R=.35+np.arange(751)*.002

def build(folder):
    exe=Path(folder)/'field'
    sp.run(['g++','-std=c++17','-O3',str(ROOT/'field.cpp'),'-o',str(exe)],check=True)
    return exe

def solve(exe,n=1000,spin=0,m=1,flat=False,linear=False,lower=.35,seeds=((1.2,.8,1),)):
    assert n in (500,1000,2000,4000) and 0<=spin<1
    x,w=leggauss(2*m)
    x,w=x[m:],w[m:]
    V=legvander(x,2*m-2)[:,::2]
    l=np.arange(m)*2
    L=(V*(-l*(l+1)))@np.linalg.inv(V)
    assert np.max(abs(L@np.ones(m)))<1e-9
    args=[n,m,spin/2,int(flat),int(linear),lower,round(.48*4*n),len(seeds),
          *x,*L.ravel(),*np.ravel(seeds)]
    raw=sp.check_output([str(exe)],input=(' '.join(map(str,args))+'\n').encode())
    data=np.frombuffer(raw,dtype=np.float64).reshape(len(T),-1,m,3)
    data=data[:,round((.35-lower)*500):]
    assert data.shape==(241,751,m,3) and np.isfinite(data).all()
    return data,x,w

def trajectory(center=1.2,spin=0,x=0):
    a=spin/2
    def f(t,r):
        return -np.sqrt(r*(r*r+a*a))/(r*r+a*a*x*x)
    return solve_ivp(f,(0,T[-1]),[center],t_eval=T,rtol=1e-11,atol=1e-13).y[0]

def sample(q,r):
    # Four-point local interpolation at a different radius on each slice.
    p=(r-R[0])*500
    j=np.floor(p).astype(int)
    assert j.min()>0 and j.max()+2<len(R)
    z=p-j
    return sum(q[np.arange(len(T)),j+k]*a for k,a in zip((-1,0,1,2),
        (-z*(z-1)*(z-2)/6,(z+1)*(z-1)*(z-2)/2,-(z+1)*z*(z-2)/2,(z+1)*z*(z-1)/6)))

def crossings(y):
    i=np.flatnonzero((y[:-1]<=0)&(y[1:]>0))
    return T[i]-.002*y[i]/(y[i+1]-y[i])

def interp(m,x):
    nodes=leggauss(2*m)[0][m:]
    V=legvander(nodes,2*m-2)[:,::2]
    return legvander(np.atleast_1d(x),2*m-2)[:,::2]@np.linalg.inv(V)

def section(D,x=0.):
    return D[:,:,:,0]@interp(D.shape[2],x)[0]

def trace(D,flat=0,spin=0,x=0.,center=1.2):
    r=trajectory(center,spin,x) if not flat else T*0+center
    return sample(section(D,x),r)

def exact(omega=.94):
    k=MU*np.sqrt(1-omega**2)
    return 4*np.arctan((k/(omega*MU))*np.sin(omega*MU*T[:,None])/np.cosh(k*(R-1.2)))

def density(D,flat=0,linear=False):
    # Only spherical or planar, with a single latitude.
    q,p,u=D[:,:,0,:].transpose(2,0,1)
    potential=q*q/2 if linear else 1-np.cos(q)
    return ((p*p+u*u)/(2*MU**2)+potential)*(1 if flat==1 else R**2)

def fraction(D,flat=0,linear=False):
    r=T*0+1.2 if flat else trajectory()
    e=density(D,flat,linear)
    # Cell overlaps with the moving interval on the common output mesh.
    weight=np.clip((.081-np.abs(R-r[:,None]))/.002,0,1)
    return (weight*e).sum(axis=1)/e.sum(axis=1)

def summary(D,spin=0,flat=0,linear=False,x=0.):
    q=trace(D,spin=spin,flat=flat,x=x)
    t=crossings(q)
    print('  upward zeros',' '.join('%.5f'%v for v in t))
    if not spin:
        f=fraction(D,flat,linear)
        print('  window fraction min/end %.5f %.5f'%(min(f),f[-1]))
    else:
        rr=trajectory(spin=spin,x=x)
        hr=(1+np.sqrt(1-spin**2))/2
        print('  center horizon time %.5f'%np.interp(hr,rr[::-1],T[::-1]))

def refine(exe):
    for scenario,opts in [('planar',dict(flat=1)),('Schwarzschild',{})]:
        last=None
        for n in [500,1000,2000]:
            D=solve(exe,n=n,seeds=((1.2,.94,1),),**opts)[0]
            q=section(D)
            print(scenario,n)
            if scenario=='planar':
                print('  analytic max error %.6g'%abs(q-exact()).max())
            if last is not None:
                print('  max grid difference %.6g'%abs(q-last).max())
            last=q
            summary(D,**opts)
    for n,m in [(500,4),(1000,4),(1000,8),(1000,12),(2000,8)]:
        D=solve(exe,n=n,spin=.6,m=m,seeds=((1.2,.94,1),))[0]
        print('Kerr',n,m)
        for x in (0.,1.):
            print('  x',x)
            summary(D,.6,x=x)
        reduced=D[:,:,:,0]@interp(m,np.linspace(0,1,21)).T
        if n==500: coarse=reduced
        elif m==4:
            print('  radial delta %.5g'%abs(coarse-reduced).max())
            middle=reduced
        elif n==1000 and m==8:
            print('  polar delta %.5g'%abs(middle-reduced).max())
            fine=reduced
        elif m==12:print('  polar delta %.5g'%abs(fine-reduced).max())
        else:print('  radial delta %.5g'%abs(fine-reduced).max())

if __name__=='__main__':
    with TemporaryDirectory() as td:
        refine(build(td))
