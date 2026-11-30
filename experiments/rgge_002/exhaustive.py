"""Exhaustive depth-three numerical minimum via root differences.
No sampling. Floating point nearest-neighbor search is not an exact proof.
"""
import json
import itertools
import numpy as np
from scipy.spatial import cKDTree
from collision_audit import ROOTS, PHI, frames

def exhaustive(mode,ratio,seed=214):
    roots=np.asarray(ROOTS,dtype=np.int16)
    raw=(roots[:,None,:]-roots[None,:,:]).reshape(-1,8)
    d,idx=np.unique(raw,axis=0,return_index=True)
    witnesses=np.column_stack((idx//240,idx%240))
    f=frames(mode,seed)
    # Recover rotated differences using actual frame root endpoints.
    v=[(a[witnesses[:,0]]-a[witnesses[:,1]])*ratio**j for j,a in enumerate(f)]
    nonzero=np.any(d!=0,axis=1)
    # All addresses with distinct first digits; later differences unrestricted.
    tail=(v[1][:,None,:]+v[2][None,:,:]).reshape(-1,8)
    tree=cKDTree(tail)
    dist,ind=tree.query(-v[0][nonzero],k=1,eps=0,workers=1)
    k=int(np.argmin(dist))
    a=int(np.flatnonzero(nonzero)[k])
    b,c=divmod(int(ind[k]),len(d))
    # Distinct second digit, equal first: use a smaller tree.
    dist2,ind2=cKDTree(v[2]).query(-v[1][nonzero],eps=0)
    k2=int(np.argmin(dist2))
    a2=int(np.flatnonzero(nonzero)[k2])
    candidates=[(float(dist[k]),[a,b,c]),(float(dist2[k2]),[int(np.flatnonzero(~nonzero)[0]),a2,int(ind2[k2])]),(ratio**2,[int(np.flatnonzero(~nonzero)[0])]*2+[int(np.argmin(np.where(nonzero,np.linalg.norm(v[2],axis=1),np.inf)))])]
    best,ids=min(candidates,key=lambda t:t[0])
    pairs=witnesses[ids]
    return {"mode":mode,"ratio":ratio,"seed":seed,"difference_count":len(d),"tail_count":len(tail),"minimum_distance":best,"witness_addresses":pairs.T.tolist(),"witness_residual":float(np.linalg.norm(sum(v[j][i] for j,i in enumerate(ids)))),"scope":"exhaustive numerical search, not rigorous floating-point certificate"}

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--mode",choices=["fixed","golden","funnel","weyl","random"],required=True)
    p.add_argument("--ratio",type=float,default=PHI**-2)
    p.add_argument("--seed",type=int,default=214)
    a=p.parse_args()
    print(json.dumps(exhaustive(a.mode,a.ratio,a.seed),indent=2))
