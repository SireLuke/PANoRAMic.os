import sys,numpy as np
sys.path.insert(0,'/home/claude/audit'); import pot
PAIR=[(2,0),(3,1),(4,5)]                      # d_k = a_k exp(q_i - q_j)
zs=np.load('/home/claude/audit/out/zstar.npy'); qs=zs[:7]; ds=zs[7:10]
B=np.zeros((3,7))
for k,(i,j) in enumerate(PAIR): B[k,i]=1; B[k,j]=-1
als=ds*np.exp(-B@qs)
A=np.eye(7)+0.5*np.ones((7,7))
def pot_qa(q,a,J):
    e=np.exp(B@q); d=a*e
    v,g=pot.V(np.r_[q,d,0.],J)
    return v, g[:7]+B.T@(g[7:10]*d), g[7:10]*e     # V, dV/dq at fixed a, dV/da
def hess(J,q,a,h=1e-6):
    x=np.r_[q,a]; sc=np.r_[np.ones(7),np.exp(-B@q)]
    def G(x): return np.r_[pot_qa(x[:7],x[7:],J)[1:]]
    H=np.column_stack([(G(x+h*sc[i]*e)-G(x-h*sc[i]*e))/(2*h*sc[i]) for i,e in enumerate(np.eye(10))])
    return (H+H.T)/2
