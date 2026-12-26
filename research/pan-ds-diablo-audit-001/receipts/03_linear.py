import sys,time,numpy as np
from scipy.linalg import eigh
sys.path.insert(0,'/home/claude/audit'); from common import *
J=pot.images(3800.)
H=hess(J,qs,als); K=np.zeros((10,10)); K[:7,:7]=A; K[7:,7:]=np.diag(0.5*np.exp(2*B@qs))
V0=pot_qa(qs,als,J)[0]; H0=np.sqrt(V0/3); print("H0",H0)
w7=eigh(H[:7,:7],A,eigvals_only=True); w10=eigh(H,K,eigvals_only=True)
Hd=hess(J,qs,als); zH=np.load('/home/claude/audit/out/H.npy')
w7d=eigh(zH[:7,:7],A,eigvals_only=True)
schur=H[:7,:7]-H[:7,7:]@np.linalg.solve(H[7:,7:],H[7:,:7]); ws=eigh(schur,A,eigvals_only=True)
for n,w in (("restricted, fixed ORIGINAL shear",w7),("restricted, fixed ORTHONORMAL shear",w7d),("full 10 (q+shear)",w10),("static Schur (shear relaxed)",ws)): print(n,"\n  m^2=",np.array2string(w,precision=6))
M=H[7:,:7]; print("mixed block |d2V/da dq| row norms (x,y,w):",np.linalg.norm(M,axis=1))
print("shear diag m^2 (x,y,w):",np.diag(H[7:,7:])/np.diag(K[7:,7:]))
u=np.ones(7); print("H_aq . uniform =",M@u)
for J2 in (pot.images(1150.),):
    t=time.time(); pot_qa(qs,als,J2); print("eval time cut1150",time.time()-t,"n",J2.shape[1])
t=time.time(); pot_qa(qs,als,J); print("eval time cut3800",time.time()-t)
