import sys,json,time,hashlib,numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
sys.path.insert(0,'/home/claude/audit'); from common import *
CUT=float(sys.argv[1]) if len(sys.argv)>1 else 1150.
J=pot.images(CUT)
# refit stationary point for this cutoff
x=np.r_[qs,als]
for _ in range(20):
    g=np.r_[pot_qa(x[:7],x[7:],J)[1:]]
    dx=np.linalg.solve(hess(J,x[:7],x[7:]),-g); x+=dx
    if np.max(abs(dx)/np.r_[np.ones(7),np.maximum(abs(x[7:]),1e-9)])<1e-10: break
q0=x[:7]; a0=x[7:]
V0=pot_qa(q0,a0,J)[0]; H0=np.sqrt(V0/3); T=2/H0; amp=1e-3
H=hess(J,q0,a0); w,v=eigh(H[:7,:7],A); nm=lambda u:u/np.max(abs(u))
slow=nm(v[:,0]); rng=np.random.default_rng(20261226); Z=np.zeros(7)
cases={"C1":(Z,Z),"C2":(amp*slow,Z),"C3":(-amp*slow,Z),
 "C4":(amp*nm(nm(v[:,0])+nm(v[:,1])+nm(v[:,-1])),Z),"C5":(Z,amp*H0*slow),
 "C6":(amp*np.ones(7),Z),"C7":(-amp*np.ones(7),Z),"C8":(amp*nm(rng.standard_normal(7)),Z)}
def rhs(full):
    def f(t,y):
        n=10 if full else 7
        q=y[:n][:7]; qd=y[n:2*n][:7]; a=y[7:10] if full else a0; ad=y[17:20] if full else np.zeros(3)
        Hub=y[2*n]
        V,gq,ga=pot_qa(q,a,J)
        e2=np.exp(2*B@q)
        force=gq-0.5*(B.T@(e2*ad**2))
        qdd=-3*Hub*qd-np.linalg.solve(A,force)
        Tk=0.5*qd@A@qd+0.25*np.sum(e2*ad**2)
        tail=[-Tk, 6*Hub*Tk, gq@qd+ga@ad]       # Hdot, loss W, potential change G
        if full:
            add=-(3*Hub+2*(B@qd))*ad-2*np.exp(-2*B@q)*ga
            return np.r_[qd,ad,qdd,add,tail]
        return np.r_[qd,qdd,tail]
    return f
def energy(y,full):
    n=10 if full else 7; q=y[:7]; qd=y[n:n+7]
    a=y[7:10] if full else a0; ad=y[17:20] if full else np.zeros(3)
    V=pot_qa(q,a,J)[0]; Tk=0.5*qd@A@qd+0.25*np.sum(np.exp(2*B@q)*ad**2)
    return V,Tk
def init(dq,dqd,full):
    q=q0+dq
    qq=np.r_[q,a0] if full else q; vv=np.r_[dqd,Z[:3]] if full else dqd
    y=np.r_[qq,vv,0,0,0]
    V,Tk=energy(y,full); y[-3]=np.sqrt((V+Tk)/3); return y
def run(name,dq,dqd,full,rtol):
    t0=time.time(); grid=np.linspace(0,T,4001)
    s=solve_ivp(rhs(full),(0,T),init(dq,dqd,full),method="DOP853",rtol=rtol,
                atol=rtol*1e-4,t_eval=grid)
    Y=s.y.T; n=10 if full else 7
    E=np.array([sum(energy(y,full)) for y in Y]); Hs=Y[:,2*n]; W=Y[:,2*n+1]; G=Y[:,2*n+2]
    V0_,T0=energy(Y[0],full); Vf,Tf=energy(Y[-1],full)
    loss=E[0]-E[-1]; comp=-((Tf-T0)+G[-1])
    r=dict(case=name,full=full,rtol=rtol,ok=bool(s.success),nfev=int(s.nfev),Hmin=float(Hs.min()),
      friedmann_max_rel=float(np.max(abs(3*Hs**2-E)/E)),loss=float(loss),max_E_rise=float(np.max(np.diff(E))),
      raw_rel=None if loss==0 else float(abs(loss-W[-1])/abs(loss)),
      comp_rel=None if W[-1]==0 else float(abs(comp-W[-1])/abs(W[-1])),
      final_q=(Y[-1,:7]-q0).tolist(),secs=round(time.time()-t0,1),
      sha256=hashlib.sha256(Y.tobytes()).hexdigest())
    return r,Y
res=[]; summ=[]
for nme,(dq,dqd) in [(k,v) for k,v in cases.items() if k in sys.argv[2:]]:
    r1,Y=run(nme,dq,dqd,False,1e-11)
    r2,Y2=run(nme,dq,dqd,False,1e-13)
    rf,F=run(nme,dq,dqd,True,1e-11)
    ga=np.array([pot_qa(y[:7],a0,J)[2] for y in Y[::20]]); q_=Y[::20,:7]
    nacc=2*np.exp(-2*(q_@B.T))*ga                       # |alpha ddot| required
    orth=np.abs(nacc*np.exp(q_@B.T))
    np.savez_compressed(f'out/{nme}_cut{int(CUT)}.npz',restricted=Y,restricted_tight=Y2,full=F)
    d=dict(case=nme,solver_diff_q=float(np.max(abs(Y[:,:7]-Y2[:,:7]))),
      force_dv_da_max=np.abs(ga).max(0).tolist(),normal_acc_orthonormal_max=orth.max(0).tolist(),
      full_shear_departure_d=np.max(abs(F[:,7:10]*np.exp(F[:,:7]@B.T)-a0*np.exp(F[:,:7]@B.T)),0).tolist(),
      full_minus_restricted_q=float(np.max(abs(F[:,:7]-Y[:,:7]))))
    res+= [r1,r2,rf]; summ.append(d); print(json.dumps(d),flush=True)
    for r in (r1,r2,rf):
        print("   full=%d rtol=%g ok=%d Hmin=%.6g fried=%.1e raw=%s comp=%s rise=%.1e %ss"%(r['full'],r['rtol'],r['ok'],r['Hmin'],r['friedmann_max_rel'],r['raw_rel'],r['comp_rel'],r['max_E_rise'],r['secs']),flush=True)
json.dump(dict(cut=CUT,H0=H0,T=T,q_star=q0.tolist(),alpha_star=a0.tolist(),inputs={k:[a.tolist(),b.tolist()] for k,(a,b) in cases.items()},runs=res,summary=summ),open(f'out/replay_cut{int(CUT)}_{"".join(sys.argv[2:])}.json','w'),indent=1)
