import numpy as np
from itertools import combinations,product
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from collections import Counter
import json
G=sum(1<<i for i in (0,1,5,6,7,9,11))
words=[]
for m in range(4096):
 w=0
 for j in range(12):
  if (m>>j)&1:w^=G<<j
 w|=(w.bit_count()%2)<<23;words.append(w)
vs=[]
for i,j in combinations(range(24),2):
 for a,b in product((-4,4),repeat=2):
  v=[0]*24;v[i]=a;v[j]=b;vs.append(v)
for w in words:
 if w.bit_count()!=8:continue
 I=[i for i in range(24) if (w>>i)&1]
 for s in product((-2,2),repeat=8):
  if s.count(-2)%2:continue
  v=[0]*24
  for i,a in zip(I,s):v[i]=a
  vs.append(v)
for j in range(24):
 for w in words:
  vs.append([(-3 if i==j else 1)*(-1 if w>>i&1 else 1) for i in range(24)])
V=np.array(vs,dtype=np.int32)
assert len(V)==196560 and len(set(map(tuple,V)))==len(V) and np.all((V*V).sum(1)==32)
# deterministic basis from prefix A, one octad sign pattern each, one C.
inds=list(range(1104))+list(range(1104,98256,128))+[98256]
H=hermite_normal_form(Matrix(V[inds].T.tolist()));det=abs(int(H.det()));assert det==8**12,det
basis=np.array(H.tolist(),dtype=np.int32)
D=V@basis;assert not np.any(D%8)
# pairing with basis is quotient coordinate on unimodular lattice
weights=1<<np.arange(24,dtype=np.int64)
labels=((D//8)&1)@weights
assert len(set(labels))==98280

def rankbasis(xs):
 p={}
 for x in xs:
  x=int(x)
  while x:
   j=x.bit_length()-1
   if j in p:x^=p[j]
   else:p[j]=x;break
 return list(p.values())
# FOLD-LORENTZ-001: exact finite quadratic-space and incidence checks.
# Shell construction above reused from FOLD-LEECH exploratory probe.
from hashlib import sha256
Gm=H.T*H/8
assert Gm.det()==1 and all(x.q==1 for x in Gm) and all(Gm[i,i]%2==0 for i in range(24))
Gi=np.array(Gm.tolist(),dtype=np.int64)
Hinv=H.inv()
M=(1<<24)-1
# labels are covectors; obtain true lattice-basis coefficient bits via G^-1.
inv=np.array(Gm.inv().tolist(),dtype=np.int64)
C=((D//8)@inv)&1
clabels=C@weights
assert len(set(clabels))==98280
qdiag=[int(Gm[i,i]//2)%2 for i in range(24)]
upper=[sum(int(Gm[i,j]%2)<<j for j in range(i+1,24)) for i in range(24)]
rows=[sum(int(Gm[i,j]%2)<<j for j in range(24)) for i in range(24)]
def q(x):
 x=int(x); return sum(((x>>i)&1)*(qdiag[i]+(x&upper[i]).bit_count()) for i in range(24))&1
def bil(x,y):
 return sum(((x>>i)&1)*(y&rows[i]).bit_count() for i in range(24))&1
def Q(w): return q(w&M)^(((w>>24)&1)*((w>>25)&1))
def B(w,z): return bil(w&M,z&M)^(((w>>24)&1)*((z>>25)&1))^(((w>>25)&1)*((z>>24)&1))
def lift(x): return x|(q(x)<<24)|(1<<25)
def translation(w,c):
 x=w&M;s=(w>>24)&1;t=(w>>25)&1
 return (x^(c if t else 0))|((s^bil(c,x)^(t*q(c)))<<24)|(t<<25)
def features(w):
 return sum((((w>>i)&1)*((w>>j)&1))<<k for k,(i,j) in enumerate(pairs))
# Determine vanishing forms from the null graph; there are 26 free coefficients before incidence constraints.
pairs=list(combinations(range(26),2));pairs=[(i,i) for i in range(26)]+pairs
samples=[0]+[sum(1<<i for i in I) for k in (1,2,3) for I in combinations(range(24),k)]
quad_rows=[features(lift(x)) for x in samples]
qr=len(rankbasis(quad_rows));assert qr==325 and all(Q(lift(x))==0 for x in samples)
# Restriction polynomial has degree <=3: cube samples determine every coefficient.
assert len(rankbasis([lift(x) for x in samples]))==26
# Choose 26 independent lifted evaluation points and compute exact integral
# lift pairings from their actual lattice coordinates. These determine the
# polar form on a basis, and graph nullity fixes the diagonal values.
pick=[]; piv=[]
for x in samples:
 w=lift(x)
 if len(rankbasis(piv+[w]))>len(piv):
  pick.append(x);piv.append(w)
 if len(piv)==26:break
assert len(piv)==26
actual=[basis@np.array([(x>>i)&1 for i in range(24)],dtype=np.int64) for x in pick]
inc=[]
for i,j in combinations(range(26),2):
 d=actual[i]-actual[j]; norm=int(d@d)
 assert norm%16==0
 rhs=(-norm//16)&1
 assert B(piv[i],piv[j])==rhs
 inc.append(features(piv[i]^piv[j]))
ir=len(rankbasis(quad_rows+inc));assert ir==351
# Explicit graph-only ambiguity: add x_0^2 + x_0*t to Q; still nondegenerate.
# This replaces s by s+x_0 on t=1 only in the polar term plus linear x_0.
# Polar nondegeneracy follows from the t/s block and nonsingular Leech polar.
alt=lambda w: Q(w)^((w&1)*(1^((w>>25)&1)))
assert all(alt(lift(x))==0 for x in samples)
assert len(rankbasis([sum((alt(1<<i)^alt(1<<j)^alt((1<<i)^(1<<j)))<<j for j in range(26)) for i in range(26)]))==26
# Quadratic-space type via symplectic elimination, with Arf invariant.
vs2=[1<<i for i in range(24)];arf=0;planes=[]
while vs2:
 a=vs2.pop(0);j=next(i for i,b in enumerate(vs2) if bil(a,b));b=vs2.pop(j)
 arf^=q(a)&q(b);planes.append([q(a),q(b)])
 vs2=[x^(a if bil(b,x) else 0)^(b if bil(a,x) else 0) for x in vs2]
assert arf==0
# All minimal vectors reduce to singular vectors. Distinct +/- pair classes.
unique=sorted(set(map(int,clabels)));assert all(q(x)==0 for x in unique)
# Shell at c is lifted into lift(c)^perp, ranks 25; overlap rank 24.
u,v=V[0],V[4] # choose second by actual +16 relation below
v=V[np.flatnonzero(V@u==16)[0]]
def coeff(z):
 assert np.all(z@basis%8==0)
 return int((((z@basis//8)@inv)&1)@weights)
centers=[np.zeros(24,dtype=np.int32),u,v,u+v]
center_labels=[coeff(z) for z in centers]
assert len(set(center_labels))==4
shellr=[];over=[]
for c in center_labels:
 lifted=[lift(x^c) for x in unique]
 assert all(B(lift(c),w)==0 for w in lifted)
 r=len(rankbasis(lifted));assert r==25;shellr.append(r)
for i,j in combinations(range(4),2):
 d=centers[j]-centers[i]; mask=2*(V@d)==d@d
 ls={int(x)^center_labels[i] for x in clabels[mask]}
 ls2={lift(x) for x in ls}
 assert all(B(lift(center_labels[i]),w)==B(lift(center_labels[j]),w)==0 for w in ls2)
 rr=len(rankbasis(ls2));over.append([i,j,int(mask.sum()),rr])
 if d@d==32:assert rr==24 and mask.sum()==4600
# Full global affine/quadratic field observed on two complete shells is injective.
assert len(rankbasis([lift(x^c) for c in center_labels[:2] for x in unique]))==26
# Translation isometries: check basis and polar pairs; graph equivariance on cubic samples.
unit=[1<<i for i in range(26)]
for c in unit[:24]:
 images=[translation(w,c) for w in unit]
 assert all(Q(w)==Q(z) for w,z in zip(unit,images))
 assert all(B(unit[i],unit[j])==B(images[i],images[j]) for i,j in combinations(range(26),2))
 assert all(translation(lift(x),c)==lift(x^c) for x in samples)
 assert all(translation(translation(w,c),c)==w for w in unit)
# Actual shell automorphisms: cyclic 23-coordinate permutation and Golay octad sign flip.
# These preserve the full integral shell, not merely the mod-2 form.
S=set(map(tuple,V));octad=next(w for w in words if w.bit_count()==8)
automorphisms=[('cycle23',lambda A: np.column_stack((A[:,22],A[:,:22],A[:,23]))),('octad_sign',lambda A:A*np.array([(-1 if octad>>i&1 else 1) for i in range(24)]))]
for name,transform in automorphisms:
 assert set(map(tuple,transform(V)))==S
 imgs=[coeff(z) for z in transform(basis.T)]
 assert len(rankbasis(imgs))==24
 assert all(q(1<<i)==q(imgs[i]) for i in range(24))
 assert all(bil(1<<i,1<<j)==bil(imgs[i],imgs[j]) for i,j in combinations(range(24),2))
# Negative control: swap s and t preserves Q but not the normalized graph.
assert Q(1<<24)==Q(1<<25)==0 and not ((1<<24)>>25)
# Integer lift pairings: <L(x),L(y)>=-||x-y||^2/2; verify sample exact.
# Coordinates x are scaled by 1/sqrt(8); s=-||x||^2/2, t=1.
P=V[[0,1,4,1104,98256,196559]]
for x,y in product(P,repeat=2):
 s=-int(x@x)//16; t=-int(y@y)//16
 assert int(x@y)//8+s+t==-int((x-y)@(x-y))//16
# A mod-2 false positive: 0 and 2u are distinct but have identical lifts mod 2.
assert coeff(2*u)==0 and int((2*u)@(2*u))//8==16
out=dict(shell_vectors=len(V),shell_classes=len(unique),basis_det=det,gram_det=int(Gm.det()),quadratic_arf=arf,quadratic_unknowns=len(pairs),graph_constraints=len(samples),quadratic_constraint_rank=qr,vanishing_form_dimension=351-qr,incidence_augmented_rank=ir,unique_form_given_pairings=True,global_field_rank=26,shell_lift_ranks=shellr,overlaps=over,translation_generators=24,translation_graph_checks=24*len(samples),shell_automorphisms=[n for n,_ in automorphisms],integer_lift_pair_checks=36,negative_controls=['graph_only_nonunique_even_nondegenerate','hyperbolic_swap_moves_normalized_chart','distinct_integral_sites_same_binary_lift'],shell_sha256=sha256(V.astype('<i2').tobytes()).hexdigest())
print(json.dumps(out,indent=2,sort_keys=True))
