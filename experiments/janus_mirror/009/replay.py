"""Run with Python 3 and NumPy. Compare to the checked-in receipt."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json
import numpy as np

here = Path(__file__).resolve().parent
source = (here.parent/'008/results.json').read_bytes()
assert sha256(source).hexdigest() == '79f6ebe856beb1ab5394ba4378e1495e1733127dbfcf104f8467bf691fcb18b7'
runs = json.loads(source, parse_float=F)['runs']
a,b = [runs[k]['history'] for k in ('outward','inward')]
assert len(a)==len(b)==41
gaps = []
for i,(x,y) in enumerate(zip(a,b)):
    assert x['t']==y['t']==F(i,50)
    gaps.append(abs(x['visible']-y['visible'])/2)
peak = gaps.index(max(gaps))
print('Peak half gap', peak/50, float(gaps[peak]))
for e in ['0.001','0.01','0.02','0.05','0.1','0.2']:
    i = next((i for i,g in enumerate(gaps) if g>F(e)),None)
    print('Error',e,'first grid separation',None if i is None else i/50)
for h in (a,b):
    t = h[1]['t']
    center = (h[1]['visible']-F('0.1'))/t + F('0.05')
    radius = 2*F('0.001')/t + 10*t/2
    print('Conditional interval',float(center-radius),float(center+radius))
    assert abs(h[0]['transfer']-center)<radius<abs(center)

def stack(n,shift):
    # Complex Fourier coefficients on the square with the origin removed.
    modes = [(i,j) for i in range(-n,n+1) for j in range(-n,n+1) if i or j]
    eye = np.eye(len(modes),dtype=complex)
    matrices = []
    for k in range(3):
        r = np.zeros_like(eye)
        for col,(i,j) in enumerate(modes):
            row = modes.index((j,i) if k==2 else (i,-j))
            r[row,col] = np.exp(2j*j*shift) if k==1 else 1
        assert np.allclose(r,r.conj().T) and np.allclose(r@r,eye)
        matrices.append((eye-r)/2)
    return matrices

def nullity(parts):
    vals = np.linalg.eigvalsh(sum(parts))  # projections are their own Gram matrices
    return int(sum(vals<1e-10)), round(float(np.sqrt(max(0,vals[0]))),8)

for n in range(1,9):
    p = stack(n,np.pi/(n+1))
    pairs = [nullity([p[i],p[j]])[0] for i,j in [(0,1),(0,2),(1,2)]]
    count,small = nullity(p)
    assert min(pairs)>0 and pairs[0]==2*n and count==0
    lam = 1-np.cos(np.pi/(n+1))
    predicted = np.sqrt((1+lam-np.hypot(1,lam))/2)
    assert abs(predicted-small)<1e-8
    bad = nullity(stack(n,np.pi/n))[0]
    assert bad>0
    print('N',n,'pair nullities',pairs,'triple',count,'sigma_min',small,'resonant nullity',bad)
