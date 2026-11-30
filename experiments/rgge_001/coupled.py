"""RGGE stage 2: bounded phase coupling and exhaustive depth-two audit."""
import itertools
import math
import json
import random
import unittest
from rgge import ROOTS, PHI, GOLD, funnel, inverse, rotate, point

def phase(depth, gain=1., inner=False):
    x,y,z=funnel(depth, inner=inner, winding=False)
    return z+gain*math.atan2(y,x)

def coupled(path, ratio=PHI**-2, gain=1., chirality=1, inner=False):
    if not 0<ratio<1 or chirality not in (-1,1):
        raise ValueError("invalid ratio or chirality")
    x=[0.]*8
    for j,i in enumerate(path):
        if not 0<=i<240:
            raise ValueError("invalid address")
        v=rotate(ROOTS[i],phase(j,gain,inner),chirality)
        for k in range(8):
            x[k]+=ratio**j*v[k]/math.sqrt(8)
    return tuple(x)

def depth_two(gain=1., ratio=PHI**-2, chirality=1):
    # Exact within-sibling minimum follows from the root distance.
    # For distinct first roots, all differences factor as a+b.
    # Enumerate unique integer root differences, then search nearest
    # cancellation using NumPy if installed; no quadratic point matrix.
    import numpy as np
    r=np.array(ROOTS,dtype=np.int16)
    d=np.unique((r[:,None,:]-r[None,:,:]).reshape(-1,8),axis=0)
    a=np.array([rotate(v,phase(0,gain),chirality) for v in d if any(v)])/math.sqrt(8)
    b=np.array([rotate(v,phase(1,gain),chirality) for v in d])*ratio/math.sqrt(8)
    best=float("inf")
    for start in range(0,len(a),64):
        u=a[start:start+64]
        sq=(u*u).sum(1)[:,None]+(b*b).sum(1)[None,:]+2*u@b.T
        best=min(best,float(sq.min()))
    return {"gain":gain,"ratio":ratio,"chirality":chirality,
            "addresses":240**2,"unique_root_differences":len(d),
            "cross_branch_min_distance":math.sqrt(max(0,best)),
            "within_branch_min_distance":ratio,
            "global_min_distance":min(ratio,math.sqrt(max(0,best)))}

class Audit(unittest.TestCase):
    def test_control(self):
        for p in [(0,2,5),(239,12),()]:
            for a,b in zip(coupled(p,gain=0),point(p)):
                self.assertAlmostEqual(a,b,places=12)
    def test_inversion(self):
        for ch,inner in itertools.product((-1,1),(False,True)):
            p=(1,17,239,55)
            for a,b in zip(coupled(p,chirality=ch,inner=inner),coupled(inverse(p),chirality=ch,inner=inner)):
                self.assertAlmostEqual(a,-b,places=12)
    def test_child_geometry(self):
        p=(12,23)
        center=coupled(p)
        for ch in (-1,1):
            center=coupled(p,chirality=ch)
            for i in range(240):
                child=coupled(p+(i,),chirality=ch)
                self.assertAlmostEqual(math.dist(center,child),PHI**-4,places=12)
    def test_traversal(self):
        paths=list(itertools.product(range(0,240,19),repeat=2))
        reference={p:coupled(p) for p in paths}
        random.Random(214).shuffle(paths)
        self.assertEqual(reference,{p:coupled(p) for p in paths})
        self.assertEqual(reference,{p:coupled(p) for p in reversed(paths)})

if __name__=="__main__":
    import sys
    result=unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Audit))
    if not result.wasSuccessful(): raise SystemExit(1)
    if "--census" in sys.argv:
        print(json.dumps([depth_two(gain=g,ratio=r,chirality=c)
            for g,r,c in itertools.product((0.,1.),(.3,PHI**-2),(-1,1))],indent=2))
