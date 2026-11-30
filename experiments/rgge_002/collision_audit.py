"""RGGE-002: depth-three nearest-neighbor audit with explicit controls.
Numerical exhaustive search of 240^3 addresses, partitioned by first digit,
is expensive. Default is a reproducible sampled census, not certification.
"""
import itertools
import json
import math
import random
import unittest
import numpy as np
from scipy.spatial import cKDTree
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"rgge_001"))
from rgge import ROOTS, PHI, GOLD, rotate
from coupled import phase

def frames(mode,seed):
    rng=np.random.default_rng(seed)
    out=[]
    for j in range(3):
        if mode=="random":
            q,r=np.linalg.qr(rng.normal(size=(8,8)))
            q=q@np.diag(np.sign(np.diag(r)))
            if np.linalg.det(q)<0: q[:,0]*=-1
        else:
            a={"fixed":0,"golden":j*GOLD,"funnel":phase(j),"weyl":j*math.pi/2}[mode]
            q=np.array([rotate(v,a) for v in np.eye(8)]).T
        out.append(np.array(ROOTS)@q.T/math.sqrt(8))
    return out

def census(mode,ratio,seed=214,count=20000):
    f=frames(mode,seed)
    rng=random.Random(seed)
    paths=np.array(sorted(set(tuple(rng.randrange(240) for _ in range(3)) for _ in range(count))))
    p=sum(ratio**j*f[j][paths[:,j]] for j in range(3))
    tree=cKDTree(p)
    d,i=tree.query(p,k=2)
    k=int(np.argmin(d[:,1]))
    # Compare projected and actual distance for the nearest projected pair.
    pd,pi=cKDTree(p[:,:3]).query(p[:,:3],k=2)
    h=int(np.argmin(pd[:,1]))
    return {"mode":mode,"ratio":ratio,"seed":seed,"sample_size":len(p),
        "sample_min_distance":float(d[k,1]),"witness":[paths[k].tolist(),paths[i[k,1]].tolist()],
        "nearest_quantiles":np.quantile(d[:,1],[0,.01,.5,1]).tolist(),
        "projected_min":float(pd[h,1]),"actual_distance_of_projected_pair":float(np.linalg.norm(p[h]-p[pi[h,1]])),
        "scope":"sample only; no global collision certificate"}

class Audit(unittest.TestCase):
    def test_frames(self):
        base=np.array(ROOTS)/math.sqrt(8)
        for mode in ("fixed","golden","funnel","weyl","random"):
            for f in frames(mode,214):
                np.testing.assert_allclose(f@f.T,base@base.T,atol=1e-12)
    def test_weyl(self):
        base={tuple(r) for r in ROOTS}
        for f in frames("weyl",214):
            self.assertEqual({tuple(r) for r in np.rint(f*math.sqrt(8)).astype(int)},base)
    def test_sample(self):
        a=census("fixed",.3,count=500)
        self.assertGreater(a["sample_min_distance"],0)
        self.assertEqual(a,census("fixed",.3,count=500))

if __name__=="__main__":
    result=unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Audit))
    if not result.wasSuccessful(): raise SystemExit(1)
    print(json.dumps([census(m,r,s) for m,r,s in itertools.product(
        ("fixed","golden","funnel","weyl","random"),(.3,PHI**-2),(214,215,216))],indent=2))
