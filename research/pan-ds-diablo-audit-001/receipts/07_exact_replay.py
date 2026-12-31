"""#352 replay with Diablo's own evaluator (direct image sum, cut 3400; no Ewald resummation) and Codex's published case definitions.
No stored trajectory is used as input; stored arrays are read only after integration, for comparison."""
import sys,json,hashlib,time,numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.linalg import eigh
sys.path.insert(0,'/home/claude/audit'); from common import *
J=pot.images(3400.); x=np.r_[qs,als]
for _ in range(3):
    g=np.r_[pot_qa(x[:7],x[7:],J)[1:]]; x+=np.linalg.solve(hess(J,x[:7],x[7:]),-g)
q0,a0=x[:7],x[7:]; V0=pot_qa(q0,a0,J)[0]; H0=np.sqrt(V0/3); S=V0/3
H=hess(J,q0,a0); m2,M=eigh(H[:7,:7]/S,A); M*=np.sign(M[np.argmax(abs(M),0),np.arange(7)]); m=np.sqrt(m2)
rng=np.random.default_rng(12262026); d=rng.normal(size=7); d/=np.linalg.norm(d); a=2e-5; Z=np.zeros(7)
md=M@(a*m[0]/m*d); mv=M@(a*m[0]*np.roll(d,1))
cases=dict(stationary=(Z,Z,.12),slow_amplitude=(a*M[:,0],Z,.12),slow_half=(a/2*M[:,0],Z,.12),slow_velocity=(Z,a*m[0]*M[:,0],.12),
 mixed_coarse=(md,mv,.012),mixed_medium=(md,mv,.012),mixed_tight=(md,mv,.012),mixed_algebraic=(md,mv,.012))
opts=dict(mixed_coarse=("DOP853",2e-5,2e-9,.0012),mixed_medium=("DOP853",2e-7,1e-10,.0006),mixed_tight=("DOP853",2e-9,1e-11,.0003),
 mixed_algebraic=("RK45",2e-9,4e-11,.0003))
stored='/home/claude/rerun/PAN-DS-REF-IVP-001/runs/003/'
def state(q,al):
    v,gq,ga=pot_qa(q,al,J); return v/S,gq/S,ga/S
def go(name,full):
    dq,dp,T=cases[name]; meth,rt,at,ms=opts.get(name,("DOP853",1e-5,1e-8,4e-4)); alg=name=="mixed_algebraic"
    n=10 if full else 7; tau=np.linspace(0,T,257)
    def rhs(t,y):
        qq=y[:n]; vv=y[n:2*n]; q=q0+qq[:7]; al=a0+qq[7:] if full else a0
        U,gq,ga=state(q,al); ad=vv[7:] if full else np.zeros(3); e2=np.exp(2*B@q)
        K=.5*vv[:7]@A@vv[:7]+.25*np.sum(e2*ad**2)
        h=np.sqrt((K+U)/3) if alg else y[2*n]
        qdd=-3*h*vv[:7]-np.linalg.solve(A,gq-.5*(B.T@(e2*ad**2)))
        acc=np.r_[qdd,-(3*h+2*(B@vv[:7]))*ad-2*np.exp(-2*B@q)*ga] if full else qdd
        return np.r_[vv,acc,-K]
    y0=np.r_[dq,np.zeros(n-7),dp,np.zeros(n-7),0.]
    U=state(q0+dq,a0)[0]; y0[-1]=np.sqrt((.5*dp@A@dp+U)/3)
    s=solve_ivp(rhs,(0,T),y0,method=meth,rtol=rt,atol=at,max_step=ms,first_step=1e-5,t_eval=tau); assert s.success
    Y=s.y.T
    E=[];K=[];F=[]
    for y in Y:
        q=q0+y[:7]; al=a0+y[7:10] if full else a0; U,gq,ga=state(q,al)
        ad=y[17:20] if full else np.zeros(3)
        k=.5*y[n:n+7]@A@y[n:n+7]+.25*np.sum(np.exp(2*B@q)*ad**2); K.append(k); E.append(k+U); F.append(ga)
    return tau,Y,np.array(E),np.array(K),np.array(F),int(s.nfev)
def main(names):
    for name in names:
        t0=time.time(); tau,Y,E,K,F,nf=go(name,False)
        h=Y[:,14]; 
        if name=="mixed_algebraic": h=np.sqrt(E/3)
        W=cumulative_simpson(6*h*K,x=tau,initial=0); loss=E[0]-E[-1]
        rec=json.load(open(stored+name+'.json')); X=np.array(rec['series'])
        om=m[-1]
        _,Yf,*_=go(name,True)
        q=q0+Yf[:,:7]; dfull=(a0+Yf[:,7:10])*np.exp(q@B.T); dref=a0*np.exp(q@B.T)
        r=dict(case=name,nfev=nf,m_over_H=m.tolist(),
          dq_vs_stored=float(np.max(abs(Y[:,:7]-X[:,:7]))),dp_over_wmax_vs_stored=float(np.max(abs(Y[:,7:14]-X[:,7:14]))/om),
          signal_q=float(np.max(abs(X[:,:7]))),loss=float(loss),raw_defect=float(np.max(abs(E-E[0]+W))),
          raw_over_loss=None if loss<=1e-12 else float(np.max(abs(E-E[0]+W))/loss),
          friedmann=float(np.max(abs(3*h**2-E))/3),Hmin=float(h.min()),force_da_max=np.abs(F).max(0).tolist(),
          full_shear_departure_d=np.max(abs(dfull-dref),0).tolist(),full_minus_restricted_q=float(np.max(abs(Yf[:,:7]-Y[:,:7]))),
          sha256=hashlib.sha256(Y.tobytes()).hexdigest(),secs=round(time.time()-t0))
        np.savez_compressed(f'out/x_{name}.npz',restricted=Y,full=Yf,E=E)
        json.dump(r,open(f'out/x_{name}.json','w'),indent=1); print(json.dumps({k:v for k,v in r.items() if k!='m_over_H'}),flush=True)
main(sys.argv[1:])
