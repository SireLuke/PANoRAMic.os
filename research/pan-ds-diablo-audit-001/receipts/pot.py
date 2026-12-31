"""Diablo re-implementation of the pinned reference potential (transcribed after reading the source; NOT clean-room).
z = (7 log-lengths rel. L_REF, 3 orthonormal shears, beta). V in M4^2 D_ref units."""
import numpy as np
from math import gamma, pi
L0=np.array([1681871.0,8275.79,185.290139,122.606849,1243.45366,93.222734,196.476972])
D=2.58348126682962e-17; Q=(2*pi)**3
CAS=256*((2*pi)**8/2)*gamma(5.5)/(2*pi**5.5)
def images(cut):
    u0,v0,f0,w0,z0=158.,106.,1150.,81.,177.
    ax=[np.arange(.5,cut/l,1.) for l in (u0,v0,z0)]
    U,V,Z=[a.ravel() for a in np.meshgrid(*ax,indexing="ij")]
    base=(U*u0)**2+(V*v0)**2+(Z*z0)**2; out=[]
    for s in np.arange(.5,cut/w0,1.):
        reach=np.sqrt(cut**2-(s*w0)**2)/f0
        for t in np.arange(np.ceil(5*s/6-reach-.5)+.5,5*s/6+reach,1.):
            k=base+(s*w0)**2+((t-5*s/6)*f0)**2<=cut**2
            n=k.sum()
            if n: out.append(np.array([U[k],V[k],np.full(n,t-5*s/6),np.full(n,s),Z[k]]))
    return np.concatenate(out,1)
def parts(z,J):
    """value and gradient, split into (tree shear terms, other tree, casimir), BEFORE Einstein factor."""
    X,Y,U,V,F,W,Z=L=L0*np.exp(z[:7]); dx,dy,dw,b=z[7:]
    a=4*F/(X*Y); l=8*Q/(U*V*F*Z)
    r1=Q*(2/3)/(X*V*W*Z); r2=Q*(2/3)/(Y*U*W*Z); r3=Q*(79966+16*b*b)/(X*Y*F*Z)
    def mono(*idx):
        g=np.zeros(11)
        for i in idx: g[i]-=1
        return g
    ga=a*(mono(0,1)+np.eye(11)[4]); gl=l*mono(2,3,4,6)
    gr1=r1*mono(0,3,5,6); gr2=r2*mono(1,2,5,6)
    gr3=r3*mono(0,1,4,6); gr3[10]=Q*32*b/(X*Y*F*Z)
    e=np.eye(11)
    def sq(val,grad): return val*val/4, val*grad/2
    S=0; gS=np.zeros(11)
    for k,d in ((7,dx),(8,dy),(9,dw)):
        v,g=sq(l*d, gl*d+l*e[k]); S+=v; gS+=g
    O=0; gO=np.zeros(11)
    for v,g in (sq(a-l,ga-gl), sq(r1-l*dw*dx, gr1-gl*dw*dx-l*(e[9]*dx+dw*e[7])),
                sq(r2+l*dw*dy, gr2+gl*dw*dy+l*(e[9]*dy+dw*e[8])),
                sq(r3-l*dx*dy, gr3-gl*dx*dy-l*(e[7]*dy+dx*e[8]))):
        O+=v; gO+=g
    w1=1/(3*(X*U)**2); w2=(4*b/(X*Y))**2; c=2*Q/Z
    O+=c*(w1+w2)
    gO+=c*(w1*2*mono(0,2)+w2*2*mono(0,1)+(w1+w2)*mono(6)); gO[10]+=c*32*b/(X*Y)**2
    u,v,t,s,n=J
    u2,v2,z2=(U*u)**2,(V*v)**2,(Z*n)**2; w=W*s; ft=F*t; fw=ft+dw*w
    r2_=u2+v2+fw**2+w**2+z2
    term=16*CAS*r2_**-5.5; co=-11*term/r2_
    C=term.sum(); gC=np.zeros(11)
    for i,ds in ((2,u2),(3,v2),(4,fw*ft),(5,w*w+fw*dw*w),(6,z2),(9,fw*w)):
        gC[i]=(co*ds).sum()
    return (S/D,gS/D),(O/D,gO/D),(C/D,gC/D)
def V(z,J):
    (S,gS),(O,gO),(C,gC)=parts(z,J)
    inner=S+O-C; g=gS+gO-gC; g[:7]-=inner
    f=np.exp(-z[:7].sum())
    return f*inner, f*g
