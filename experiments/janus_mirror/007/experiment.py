"""JANUS 007. Closed KdV identities and unforced periodic 2D Navier–Stokes."""
import json,math,sys
from pathlib import Path
import numpy as np
import sympy as S

def require(ok,msg):
    if not ok: raise ArithmeticError(msg)

def algebra():
    # a=exp(2x-8t), b=exp(4x-64t); positive tau, no division by zero.
    a,b,z=S.symbols("a b z",positive=True)
    tau=1+3*a+3*b+a*b
    def dx(f): return S.cancel(2*a*f.diff(a)+4*b*f.diff(b))
    def dt(f): return S.cancel(-8*a*f.diff(a)-64*b*f.diff(b))
    for T in (tau,1+a):
        U=2*dx(dx(T)/T)
        require(S.cancel(dt(U)+6*U*dx(U)+dx(dx(dx(U))))==0,'KdV')
        if T==tau: two=U
        else: one=U
    require(S.expand(tau.subs({a:z,b:z**2})-(1+z)**3)==0,'tau at zero')
    require(S.cancel((two-3*one).subs({a:z,b:z**2}))==0,'matched snapshot')
    def at0(f): return f.subs({a:1,b:1})
    vals=[]
    for f in (3*one,two):
        vals.append([int(at0(x)) for x in (f,dt(f),dt(dt(f)))])
    require(vals==[[6,0,-192],[6,0,-7680]],'temporal curvature')
    # An arithmetic sum of two isolated solutions fails in general.
    tagged=2*dx(dx(1+3*a)/(1+3*a))+2*dx(dx(1+3*b)/(1+3*b))
    residual=S.cancel(dt(tagged)+6*tagged*dx(tagged)+dx(dx(dx(tagged))))
    require(at0(residual)!=0,'sum control')
    x,y,A,B,k,l,nu=S.symbols('x y A B k l nu',real=True)
    psi=A*S.cos(k*x)+B*S.cos(l*y)
    lap=lambda f:f.diff(x,2)+f.diff(y,2)
    u,v=psi.diff(y),-psi.diff(x)
    w=-lap(psi)
    require(u.diff(x)+v.diff(y)==0,'divergence')
    wt=-u*w.diff(x)-v*w.diff(y)+nu*lap(w)
    fold=lambda f:S.expand((f-f.subs(y,-y))/2)
    require(fold(w)==0,'initial curl of folded velocity')
    require(S.expand(fold(wt)-A*B*k*l*(l**2-k**2)*S.sin(k*x)*S.sin(l*y))==0,'projected slope')
    return dict(center_value_slope_curvature=vals,sum_control_residual=str(at0(residual)),exact_identities='PASS')

def pulse(x,t,two):
    if not two: return 2/math.cosh(x-4*t)**2
    # Positive weighted variance, stable under exponent shifts.
    ex=(0, math.log(3)+2*x-8*t,math.log(3)+4*x-64*t,6*x-72*t)
    m=max(ex)
    w=[math.exp(r-m) for r in ex]
    q=sum(w)
    mu=sum(2*i*v for i,v in enumerate(w))/q
    return 2*sum(v*(2*i-mu)**2 for i,v in enumerate(w))/q

def kdv():
    error=0
    for i in range(-60,61):
        t=i/100
        for j in range(-100,101):
            x=j/10
            p=pulse(x,t,True)
            error=max(error,abs(p-pulse(-x,-t,True)))
            if i==0: error=max(error,abs(p-3*pulse(x,t,False)))
    require(error<1e-12,'space-time symmetry')
    left=3*pulse(0,.05,False)
    right=pulse(0,.05,True)
    return dict(samples=121*201,max_symmetry_error=error,
                center_at_005=[left,right],half_gap=abs(left-right)/2)

def curl_fold(w):
    # Vorticity is a pseudoscalar under y reflection, index zero fixed.
    return (w-w[:,(-np.arange(len(w)))%len(w)])/2

def solver(n,steps,a=1,b=1,ell=2,save=False,nu=.05):
    h=.4/steps
    grid=np.arange(n)*2*np.pi/n
    x,y=grid[:,None],grid[None,:]
    K=np.rint(np.fft.fftfreq(n)*n)
    k,l=K[:,None],K[None,:]
    sq=k*k+l*l
    keep=(np.maximum(abs(k),abs(l))*3<n)&(sq!=0)
    inv=1/np.where(sq==0,1,sq)
    W=np.fft.fft2(a*np.cos(x)+ell**2*b*np.cos(ell*y))*keep
    probe=np.sin(x)*np.sin(2*y)
    def field(Z): return np.fft.ifft2(Z).real
    def rhs(Z):
        P=Z*inv
        u,v=field(1j*l*P),field(-1j*k*P)
        adv=u*field(1j*k*Z)+v*field(1j*l*Z)
        return -np.fft.fft2(adv)*keep-nu*sq*Z
    def diag(Z):
        p=np.abs(Z/n**2)**2
        en=.5*np.sum(p*inv)
        ens=.5*np.sum(p)
        return float(en),float(ens)
    def mode(w):return float(4*np.mean(curl_fold(w)*probe))
    slope=mode(field(rhs(W)))
    require(abs(slope-(6*a*b if ell==2 else 0))<1e-11,'initial rate')
    history=[];frames=[]
    prev=(float('inf'),float('inf'))
    for i in range(steps+1):
        E,Z=diag(W)
        require(E<=prev[0]+1e-12 and Z<=prev[1]+1e-12,'dissipation')
        prev=E,Z
        if i%(steps//20)==0:
            w=field(W)
            history.append([round(i*h,8),mode(w),E,Z])
            if save:frames.append(w)
        if i==steps:break
        q=rhs(W);r=rhs(W+.5*h*q);s=rhs(W+.5*h*r);t=rhs(W+h*s)
        W=W+(h/6)*(q+2*r+2*s+t)
    return field(W),slope,history,np.asarray(frames)

def fluids():
    ref,slope,hist,_=solver(96,320)
    # Compare matched grid nodes, no interpolation.
    errors={}
    for n,steps in [(24,160),(48,80),(48,160),(48,320),(96,160)]:
        w,_,h,snaps=solver(n,steps,save=(n==48 and steps==160))
        errors[f'{n}x{n}_{steps}']=dict(final_curl_linf=float(np.max(abs(w-ref[::96//n,::96//n]))),
                                    final_mode_abs=abs(h[-1][1]-hist[-1][1]))
        if n==48 and steps==160: base=snaps;demo=h
    require(errors['48x48_160']['final_curl_linf']<1e-5,'refinement')
    require(errors['96x96_160']['final_curl_linf']<1e-7,'time refinement')
    require(hist[-1][1]>.1,'mixed mode emerges')
    w0,s0,h0,control=solver(48,160,b=2,ell=1,save=True)
    grid=2*np.pi*np.arange(48)/48
    residual=float(np.max(abs(w0-(np.cos(grid[:,None])+2*np.cos(grid[None,:]))*math.exp(-.05*.4))))
    require(residual<1e-10 and abs(h0[0][2]-hist[0][2])<1e-12,'matched energy control')
    folded=np.array([curl_fold(w) for w in base])
    signs={}
    for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]:
        _,s,h,arr=solver(48,160,a,b,save=True)
        tmp=np.array([curl_fold(w) for w in arr])
        # Flip A via translation x->x+pi. Flipping both signs is y reflection.
        expected=folded if a*b==1 else np.roll(folded,24,axis=1)
        err=float(np.max(abs(tmp-expected)))
        require(abs(h[-1][1]-a*b*demo[-1][1])<1e-11,'projected sign')
        require(err<1e-10,'parity classes')
        signs[f'{a},{b}']=dict(slope=s,final_mode=h[-1][1],max_error_vs_symmetry=err,max_error_vs_naive_sign=float(np.max(abs(tmp-a*b*folded))))
    # Visual data only. Encode signed centi-units as integer hundredths.
    visual=dict(n=48,frames=np.rint(100*base).astype(int).tolist(),mode=[round(z[1],8) for z in demo])
    return dict(nu=.05,box='[0,2pi)^2',reference='96x96, 320 steps to 0.4',slope=slope,
                diagnostics_t_mode_energy_enstrophy=hist,errors=errors,signs=signs,
                equal_energy_control_final_error=residual,max_control_fold=float(max(np.max(abs(curl_fold(w))) for w in control))),visual

if __name__=='__main__':
    out={'symbolic':algebra(),'kdv':kdv()}
    out['ns'],vis=fluids()
    if '--visual' in sys.argv: print(json.dumps(vis,separators=(',',':')))
    else:print(json.dumps(out,indent=2))
