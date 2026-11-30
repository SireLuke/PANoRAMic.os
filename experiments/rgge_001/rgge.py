"""RGGE-001: independent recursive E8 geometry diagnostic; standard library."""
import itertools as it
import math
import json
import unittest

PHI = (1 + math.sqrt(5))/2
GOLD = 2*math.pi/PHI**2

def roots():
    """Exact doubled E8 roots, squared norm 8."""
    out = []
    for i,j in it.combinations(range(8),2):
        for a,b in it.product((-2,2),repeat=2):
            r=[0]*8
            r[i],r[j]=a,b
            out.append(tuple(r))
    out.extend(r for r in it.product((-1,1),repeat=8) if r.count(-1)%2==0)
    return tuple(sorted(out))

ROOTS=roots()

def rotate(v, phase, chirality=1):
    if chirality not in (-1,1):
        raise ValueError("chirality must be +/-1")
    out=[]
    for k in range(4):
        a=chirality*phase*(k+1)
        c,s=math.cos(a),math.sin(a)
        x,y=v[2*k:2*k+2]
        out.extend((c*x-s*y,s*x+c*y))
    return tuple(out)

def point(path, ratio=PHI**-2, chirality=1, winding=True):
    """Lazy root address; phase depends on depth, not traversal order."""
    if not 0<ratio<1:
        raise ValueError("ratio must be between zero and one")
    x=[0.]*8
    for j,i in enumerate(path):
        if not 0<=i<len(ROOTS):
            raise ValueError("invalid root index")
        v=rotate(ROOTS[i],j*GOLD if winding else 0,chirality)
        for k in range(8):
            x[k]+=ratio**j*v[k]/math.sqrt(8)
    return tuple(x)

def inverse(path):
    return tuple(239-i for i in path)

def bounds(ratio, depth):
    if not 0<ratio<1 or depth<1:
        raise ValueError("invalid ratio or depth")
    tail=sum(ratio**j for j in range(1,depth))
    return {"depth":depth,"paths":240**depth,
            "first_branch_gap_lower_bound":1-2*tail,
            "infinite_gap_lower_bound":1-2*ratio/(1-ratio)}

def funnel(n, quadrant=0, inverted=False, inner=False, amplitude=1., alpha=.15, winding=True, chirality=1):
    f=(PHI**n-math.cos(math.pi*n)*PHI**(-n))/math.sqrt(5)
    l=PHI**n+math.cos(math.pi*n)*PHI**(-n)
    def y(v): return math.copysign(math.log1p(abs(v)),v)*math.exp(alpha*n)
    x=y(l-f if inner else f+l)
    z=y(f if inner else l)+amplitude*math.exp(alpha*n)*math.sin(GOLD*n)
    a=quadrant*math.pi/2+(chirality*GOLD*n if winding else 0)
    sign=-1 if inverted else 1
    return (sign*(x*math.cos(a)-z*math.sin(a)),sign*(x*math.sin(a)+z*math.cos(a)),sign*GOLD*n)

class Audit(unittest.TestCase):
    def test_roots(self):
        self.assertEqual(len(set(ROOTS)),240)
        self.assertTrue(all(sum(x*x for x in r)==8 for r in ROOTS))
        self.assertTrue(all(tuple(-x for x in r)==ROOTS[239-i] for i,r in enumerate(ROOTS)))
        self.assertEqual(min(sum((x-y)**2 for x,y in zip(a,b)) for a,b in it.combinations(ROOTS,2)),8)
    def test_local_gram(self):
        for ch in (-1,1):
            for a,b in it.product(ROOTS[::17],repeat=2):
                u,v=rotate(a,GOLD,ch),rotate(b,GOLD,ch)
                self.assertAlmostEqual(sum(x*y for x,y in zip(a,b)),sum(x*y for x,y in zip(u,v)),places=10)
    def test_inverse(self):
        for ch in (-1,1):
            for p in [(0,13,239),(120,1,20,99),()]:
                self.assertTrue(all(abs(a+b)<1e-12 for a,b in zip(point(p,chirality=ch),point(inverse(p),chirality=ch))))
    def test_funnel(self):
        for n,q,inner,ch in it.product((-8,-1,0,1,8),range(4),(False,True),(-1,1)):
            a=funnel(n,q,inner=inner,chirality=ch)
            b=funnel(n,q,True,inner,chirality=ch)
            c=funnel(n,(q+1)%4,inner=inner,chirality=ch)
            self.assertEqual(a,tuple(-x for x in b))
            for x,y in zip(c,(-a[1],a[0],a[2])):
                self.assertAlmostEqual(x,y,places=10)
    def test_bounds(self):
        self.assertGreater(bounds(PHI**-2,2)["first_branch_gap_lower_bound"],0)
        self.assertLess(bounds(PHI**-2,3)["infinite_gap_lower_bound"],0)
        self.assertGreater(bounds(.3,5)["infinite_gap_lower_bound"],0)

if __name__=="__main__":
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(Audit)
    result=unittest.TextTestRunner().run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"status":"bounded_geometry_audit","ratio":PHI**-2,
        "bounds":[bounds(PHI**-2,d) for d in range(1,6)],
        "control":[bounds(.3,d) for d in range(1,6)],
        "root_seed_count":len(ROOTS)},indent=2))
