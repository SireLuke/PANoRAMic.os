"""Radial sine-Gordon test field in ingoing Painleve-Gullstrand coordinates.
Units c = r_h = 1. Use python -B walls.py with numpy 2.3.5.
"""
import numpy as np

MU = 100.
FRONTS = ((1.12,.15),(1.31,-.75))

def wall(r,center,speed):
    # Smoothly taper each vacuum tail between 8 and 11 contracted widths.
    k=MU/np.sqrt(1-speed**2)
    z=(r-center)*k
    a=np.abs(z)
    t=np.clip((a-8)/3,0,1)
    w=1-t**3*(10-15*t+6*t*t)
    dw=-10*t*t*(1-t)**2
    tail=4*np.arctan(np.exp(-a))
    q=np.where(z<0,w*tail,2*np.pi-w*tail)
    u=k*(2*w/np.cosh(z)-dw*tail)
    return np.array([q,(1-speed)*u,(-1-speed)*u])

def exact(r,t,v=.6):
    k=MU/np.sqrt(1-v*v)
    z=k*(r-1.2)
    arg=-np.sinh(k*v*t)/(v*np.cosh(z))
    p=-4*k*np.cosh(k*v*t)/(np.cosh(z)*(1+arg**2))
    u=-4*k*arg*np.tanh(z)/(1+arg**2)
    return np.array([4*np.arctan(arg),p+u,p-u])

def evolve(n,stop=.32,flat=False,perturb=False,kick=False):
    h=1/n
    r=1+np.arange(-n*6//10,n*7//10+1)*h
    j=n*6//10
    beta=0*r if flat else r**(-.5)
    bp=-.5*beta/r
    dt=h/4
    a,b=[wall(r,*f) for f in FRONTS]
    U=np.stack([a-b,a,-b],axis=1)
    assert not U[:,:,r<=1].any()
    if flat:
        U=exact(r,-.06)[:,None,:]
    if perturb:
        # Smooth interior change of initial normal velocity only.
        U[1:,0]+=20*np.maximum(0,1-((r-.90)/.05)**2)**4

    if kick:
        # Interior velocity data only. Flat scattering solution at t=0
        # sets the pulse shape. The support is entirely inside r=1.
        z=(r-.85)*MU/.8
        t=np.clip((np.abs(z)-8)/3,0,1)
        impulse=5*MU*(1-t**3*(10-15*t+6*t*t))/np.cosh(z)
        U[:]=0
        U[1:,:,:]=impulse*np.array([1.,.5,1.])[:,None]
        assert not U[:,:,r>=1].any()

    def deriv(w):
        # Forward-biased third order for inward speed, one-sided at excision
        # and the horizon. Reverse bias for the outward exterior family.
        du=np.zeros_like(w)
        du[:,:,1:-2]=(-2*w[:,:,:-3]-3*w[:,:,1:-2]+6*w[:,:,2:-1]-w[:,:,3:])/(6*h)
        for i in ([0] if flat else [0,j]):
            du[:,:,i]=(-3*w[:,:,i]+4*w[:,:,i+1]-w[:,:,i+2])/(2*h)
        k=2 if flat else j+1
        du[1,:,k:-1]=(w[1,:,k-2:-3]-6*w[1,:,k-1:-2]+3*w[1,:,k:-1]+2*w[1,:,k+1:])/(6*h)
        if not flat:
            du[1,:,k]=(w[1,:,k+1]-w[1,:,k-1])/(2*h)
        return du

    def rhs(V):
        q,wp,wm=V
        p=(wp+wm)/2
        u=(wp-wm)/2
        src=-MU**2*np.sin(q)
        if kick:
            src[2]=-MU**2*q[2]
        if not flat:
            src+=2*(u+beta*p)/r
        d=deriv(V[1:])
        out=np.stack([p+beta*u,(beta+1)*d[0]+bp*wp+src,
                      (beta-1)*d[1]+bp*wm+src])
        out[:,:,-2:]=0
        return out

    history=[]
    for i in range(round(stop/dt)+1):
        if i%(n//125)==0:
            history.append(U.copy())
        if i==round(stop/dt): break
        k1=rhs(U)
        k2=rhs(U+dt*k1/2)
        k3=rhs(U+dt*k2/2)
        k4=rhs(U+dt*k3)
        U+=dt/6*(k1+2*k2+2*k3+k4)
    H=np.array(history)
    assert np.isfinite(H).all()
    return r,H

