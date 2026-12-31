"""JANUS 008. Mean energies, nonlinear exchange and witness bounds on [0,2π)^2."""
import json, math
import numpy as np
import sympy as sy

NU=.05
CASES={'baseline':(1,1,0),'outward':(1,1,.4),'inward':(-1,1,.4),
       'mirror':(-1,-1,.4),'quiet':(4,0,0)}
def check(ok,name):
    if not ok: raise ValueError(name)

def symbolic():
    x,y,A,B,c=sy.symbols("x y A B c",real=True)
    h=sy.sin(x)*sy.sin(2*y)
    def vel(psi): return sy.Matrix([psi.diff(y),-psi.diff(x)])
    def avg(f):
        f=sy.expand(f)
        return sy.simplify(sy.integrate(sy.integrate(f,(x,0,2*sy.pi)),(y,0,2*sy.pi))/(4*sy.pi**2))
    O=vel(A*sy.cos(x)+B*sy.cos(2*y));X=vel(h)
    J=X.jacobian([x,y]);S=(J+J.T)/2
    checks=[(avg(O.dot(O))/2,A*A/4+B*B),
            (avg(X.dot(X))/2,sy.Rational(5,8)),
            (avg(O.dot(S*O)),3*A*B/2),
            (avg(X.dot(S*X)),0),
            (avg((A*sy.cos(x)+4*B*sy.cos(2*y))**2),(A*A+16*B*B)/2),
            (avg((5*h)**2),sy.Rational(25,4))]
    for actual,expected in checks:check(sy.simplify(actual-expected)==0,'exact initial data')
    check(S[0,0]==2*sy.cos(x)*sy.cos(2*y) and S[0,1]==-3*h/2,'strain')
    return 'PASS'

def simulate(n,steps,case,collect=False):
    A,B,c=CASES[case]
    grid=2*np.pi*np.arange(n)/n
    x,y=grid[:,None],grid[None,:]
    h=np.sin(x)*np.sin(2*y)
    sx=2*np.cos(x)*np.cos(2*y)
    sxy=-1.5*h
    freq=np.rint(np.fft.fftfreq(n)*n)
    k,l=freq[:,None],freq[None,:]
    sq=k*k+l*l
    inv=np.where(sq==0,0,1/np.maximum(sq,1))
    radius=np.maximum(abs(k),abs(l))
    mask=(radius*3<n)&(sq!=0)
    mirror=(-np.arange(n))%n
    W=np.fft.fft2(A*np.cos(x)+4*B*np.cos(2*y)+5*c*h)*mask
    dt=.8/steps
    ifft=lambda v:np.fft.ifft2(v).real
    visible=lambda w:(w-w[:,mirror])/2
    def velocity(w):
        p=w*inv
        return ifft(1j*l*p),ifft(-1j*k*p)
    def rhs(w):
        u,v=velocity(w)
        return -np.fft.fft2(u*ifft(1j*k*w)+v*ifft(1j*l*w))*mask-NU*sq*w
    def dot(a,b,weight=inv):
        return float(np.sum((a.conj()*b).real*weight)/n**4)
    def qform(w):
        a,b=velocity(w)
        return float(np.mean(sx*(a*a-b*b)+2*sxy*a*b))
    def diagnostic(w,der):
        e=visible(w);o=w-e
        de=visible(der);do=der-de
        ke,ko=dot(e,e)/2,dot(o,o)/2
        le,lo=NU*dot(e,e,1),NU*dot(o,o,1)
        te=dot(e,de)+le;to=dot(o,do)+lo
        a,b=velocity(o);p=e*inv
        transfer=float(np.mean((a*a-b*b)*ifft(-k*l*p)+a*b*ifft((k*k-l*l)*p)))
        m=4*float(np.mean(ifft(e)*h));dm=4*float(np.mean(ifft(de)*h))
        q=(dm+5*NU*m)/4-qform(e)
        strain_bound=float(np.sum(abs(e))/(2*n*n))
        lb=abs(te)/(2*strain_bound) if strain_bound>1e-12 else 0.
        err=max(abs(transfer-te),abs(transfer+to),abs(q-qform(o)),abs(ke+ko-dot(w,w)/2))
        check(err<1e-10,'energy identity or mixed-mode witness')
        check(max(lb,abs(q)/4)<=ko+1e-10,'lower bound')
        d=dict(visible=ke,hidden=ko,total=ke+ko,transfer=transfer,visible_rate=dot(e,de),
               hidden_rate=dot(o,do),loss_visible=le,loss_hidden=lo,
               mode=m,mode_rate=dm,visible_feedback=qform(e),witness=q,
               weak_bound=abs(q)/4,power_bound=lb,balance_error=err)
        return d
    def cuts(w,der):
        e=visible(w);de=visible(der)
        out={}
        for K in (1,2,4,8,12,15):
            if 3*K>=n:continue
            keep=radius<=K;low=e*keep
            kl=dot(low,low)/2
            tail=dot(e-low,e-low)/2
            # Only the strip within 2 modes of the cut can couple across it through S_X.
            strip=low*(radius>K-2)
            band=dot(strip,strip)/2
            qlow=(float(np.mean(ifft(de*keep+5*NU*low)*h))-qform(low)) if K>=2 else None
            penalty=8*math.sqrt(band*tail)+4*tail
            out[str(K)]=dict(low_energy=kl,visible_tail=tail,
                bound_with_tail=None if K<2 else max(0.,abs(qlow)-penalty)/4,
                raw_estimate=None if K<2 else abs(qlow)/4,penalty=penalty)
            if K>=2:
                check(abs(qform(e)-qform(low))<=penalty+1e-11,'strip estimate')
        return out
    trows=[];peak_error=0.;start=None;prev=math.inf
    for i in range(steps+1):
        r1=rhs(W)
        if i%(steps//40)==0:
            d=diagnostic(W,r1);d['t']=round(i*dt,10)
            if i==0:start=d
            peak_error=max(peak_error,d['balance_error'])
            check(d['total']<=prev+1e-12,'energy increase')
            prev=d['total'];trows.append(d)
        if i==steps:break
        r2=rhs(W+r1*dt/2);r3=rhs(W+r2*dt/2);r4=rhs(W+r3*dt)
        W+=dt/6*(r1+2*r2+2*r3+r4)
    expected=(5*c*c/8,A*A/4+B*B,1.5*A*B*c,1.5*A*B)
    for key,val in zip(('visible','hidden','transfer','witness'),expected):
        check(abs(start[key]-val)<1e-11,'initial '+key)
    # Composite Simpson quadrature on 41 stored diagnostics.
    def integral(name):
        return float(sum((1 if j in (0,40) else 4 if j%2 else 2)*d[name] for j,d in enumerate(trows))*.02/3)
    exchange=integral('transfer')
    dv=trows[-1]['visible']-start['visible']
    dh=trows[-1]['hidden']-start['hidden']
    quad=max(abs(dv+integral('loss_visible')-exchange),abs(dh+integral('loss_hidden')+exchange))
    check(quad<1e-5,'integral budget')
    qint=(trows[-1]['mode']-start['mode']+5*NU*integral('mode'))/4-integral('visible_feedback')
    avg_bound=abs(qint)/3.2
    mean_hidden=integral('hidden')/.8
    check(avg_bound<=mean_hidden+1e-10,'mean bound')
    return dict(start=start,end=trows[-1],max_balance_error=peak_error,
                integral_transfer=exchange,integral_budget_residual=quad,
                time_mean_hidden=mean_hidden,time_mean_lower=avg_bound,cutoffs=cuts(W,r1),
                **({'history':trows} if collect else {})),ifft(W)

def main():
    result=dict(identities=symbolic(),nu=NU)
    runs={};summary={}
    for case in CASES:
        runs[case],_=simulate(48,160,case,True)
    for x,y in zip(runs['mirror']['history'],runs['outward']['history']):
        for key in ('visible','hidden','transfer','mode','witness'):
            check(abs(x[key]-y[key])<1e-10,'reflection invariance')
    check(abs(runs['quiet']['end']['hidden']-4*math.exp(-2*NU*.8))<1e-10,'decay')
    check(runs['outward']['start']['visible_rate']>0 and runs['inward']['start']['hidden_rate']>0,'reversal')
    for case in ['baseline','outward','inward']:
        ref,field=simulate(96,320,case)
        comp={}
        for n,steps in ((24,160),(48,160),(96,160)):
            d,f=simulate(n,steps,case)
            row={k:abs(d['end'][k]-ref['end'][k]) for k in ('visible','hidden','transfer','witness')}
            row['curl_max']=float(np.max(abs(f-field[::96//n,::96//n])))
            comp[f'{n}_{steps}']=row
            if n>=48:check(row['curl_max']<1e-4 and row['transfer']<1e-7,'refinement')
        summary[case]=dict(reference=ref,errors=comp)
    result.update(runs=runs,refinement=summary)
    return result
if __name__=='__main__':
    print(json.dumps(main(),indent=2,allow_nan=False))
