"""Synthetic HB-ClV controls; no audio inference or physical cymatics."""
from itertools import combinations, product
from math import pi, sqrt
from cmath import exp

# Doubled E8 roots, exact integer geometry.
roots = set()
for i,j in combinations(range(8),2):
    for a,b in product((-2,2),repeat=2):
        r=[0]*8; r[i]=a; r[j]=b; roots.add(tuple(r))
roots.update(s for s in product((-1,1),repeat=8) if s.count(-1)%2==0)
roots=sorted(roots)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert len(roots)==240
assert all(dot(r,r)==8 for r in roots)
assert all(tuple(-x for x in r) in roots for r in roots)
assert all(sum(dot(r,s)==4 for s in roots)==56 for r in roots)

def features(c):
    if len(c)!=12 or any(x<0 for x in c): raise ValueError("nonnegative 12-bin chroma required")
    total=sum(c)
    if not total: return (0j,)*4
    return tuple(sum(w*exp(2j*pi*k*j/12) for j,w in enumerate(c))/total for k in range(1,5))

def activation(z,r):
    v=[u for w in z for u in (w.real,w.imag)]
    return max(0,dot(r,v))/(2*sqrt(2))

assert features([0]*12)==(0j,)*4
cases=0
for mask in range(1,4096):
    c=[(mask>>j)&1 for j in range(12)]
    z=features(c)
    for t in range(12):
        shifted=features([c[(j-t)%12] for j in range(12)])
        assert all(abs(a-b*exp(2j*pi*k*t/12))<1e-12 for k,(a,b) in enumerate(zip(shifted,z),1))
        cases+=1
    inv=features([c[-j%12] for j in range(12)])
    assert all(abs(a-b.conjugate())<1e-12 for a,b in zip(inv,z))
z=features([int(j in (4,7,11)) for j in range(12)])
assert all(abs(activation(tuple(-w for w in z),r)-activation(z,tuple(-x for x in r)))<1e-12 for r in roots)
print("PASS: 240 roots, degree 56;",cases,"transposition controls; 4095 inversion controls; 240 antipodal activation controls")
