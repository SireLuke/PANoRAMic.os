import numpy as np, sympy as sp
from scipy.linalg import expm
from scipy.integrate import solve_ivp
# (a) trace identity, random 7x7 data, three disjoint shears simultaneously
rng=np.random.default_rng(3); PAIR=[(2,0),(3,1),(4,5)]
def G(q,a):
    N=np.eye(7)
    for k,(i,j) in enumerate(PAIR): N[i,j]=a[k]
    return N.T@np.diag(np.exp(2*q))@N
worst=0
for _ in range(20):
    q,a,dq,da=rng.normal(0,.3,7),rng.normal(0,.5,3),rng.normal(size=7),rng.normal(size=3)
    h=1e-6; dG=(G(q+h*dq,a+h*da)-G(q-h*dq,a-h*da))/(2*h); M=np.linalg.solve(G(q,a),dG)
    lhs=np.trace(M@M)/4+0.5*dq.sum()**2
    rhs=dq@dq+0.5*dq.sum()**2+0.5*sum(np.exp(2*(q[i]-q[j]))*da[k]**2 for k,(i,j) in enumerate(PAIR))
    worst=max(worst,abs(lhs/rhs-1))
print("trace identity max rel error",worst)
# (b) Christoffels of the 10d metric
q=sp.symbols('q0:7',real=True); a=sp.symbols('a0:3',real=True); x=list(q)+list(a)
K=sp.zeros(10)
K[:7,:7]=sp.eye(7)+sp.ones(7)/2
for k,(i,j) in enumerate(PAIR): K[7+k,7+k]=sp.exp(2*(q[i]-q[j]))/2
Ki=K.inv()
def Gam(u,v,w): return sp.simplify(sum(Ki[u,l]*(sp.diff(K[l,v],x[w])+sp.diff(K[l,w],x[v])-sp.diff(K[v,w],x[l])) for l in range(10))/2)
print("nonzero Gamma^a_ij:",[(u,v,w) for u in range(7,10) for v in range(7) for w in range(7) if Gam(u,v,w)!=0])
print("Gamma^a_{i a}:",[(x[7+k],Gam(7+k,i,7+k)) for k,(i,j) in enumerate(PAIR)])
print("K^aa:",[Ki[7+k,7+k] for k in range(3)])
# (c) TOY (not physics): stable restricted motion that fails the full equations; second branch unstable
def toy(kappa,full):
    def f(t,y):
        u,s,du,ds=y; A=1.0
        S=A*(np.exp(-15*u)-np.exp(-18*u))
        dVu=u+(s*A*(-15*np.exp(-15*u)+18*np.exp(-18*u))); dVs=S+kappa*s
        H=np.sqrt((0.5*(du*du+ds*ds*full)+0.5*u*u+s*S*full+kappa*s*s/2*full+0.05)/3)
        return [du,ds*full,-3*H*du-(dVu if full else u),(-3*H*ds-dVs)*full]
    return f
for kappa in (400.,-1.0):
    for full in (0,1):
        s=solve_ivp(toy(kappa,full),(0,6 if kappa<0 else 20),[0.01,0,0,0],rtol=1e-10,atol=1e-13,max_step=.05)
        print(f"kappa={kappa} full={full}: max|s|={np.max(abs(s.y[1])):.3e} final u={s.y[0,-1]:+.3e} residual_s at t0={np.exp(-.15)-np.exp(-.18):.4e}")
