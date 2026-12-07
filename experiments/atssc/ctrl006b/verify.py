from itertools import permutations,product
from collections import Counter
from pathlib import Path
import runpy,contextlib,io
import sys
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'ctrl004'/'verify.py'
with contextlib.redirect_stdout(io.StringIO()): n=runpy.run_path(str(base))
S,C,T,R,trial,dot=map(n.get,['S','classes','triples','R','trial','dot'])
I=tuple(range(24)); index={r:i for i,r in enumerate(R)}
A=n['A']; gram=[[dot(a,b) for b in A] for a in A]
G=[]
for imgs in product(R,repeat=4):
 if any(dot(imgs[i],imgs[j])!=gram[i][j] for i in range(4) for j in range(i)):continue
 def f(r):
  a,b,c,d=r; co=(2*a,2*(a+b),a+b+c-d,a+b+c+d)
  v=tuple(sum(co[i]*imgs[i][j] for i in range(4)) for j in range(4))
  assert all(x%2==0 for x in v)
  return tuple(x//2 for x in v)
 g=tuple(index[f(r)] for r in R); assert len(set(g))==24
 lines=tuple(next(i for i,w in enumerate(S) if f(s)==w or f(s)==tuple(-x for x in w)) for s in S)
 G.append((g,lines))
assert len(G)==len({g for g,l in G})==1152
blocks=[tuple(sorted((C[0][a],C[1][b],C[2][a^b^3]))) for a,b in product(range(4),repeat=2)]
assert set(blocks)==set(T)
lookup={t:i for i,t in enumerate(blocks)}
images={}; kernel=[]
for g,l in G:
 p=tuple(lookup[tuple(sorted(l[i] for i in t))] for t in blocks)
 images.setdefault(p,[]).append(g)
 if p==tuple(range(16)):kernel.append(g)
print('Aut',len(G),'line image',len({l for g,l in G}),'block image',len(images),'kernel',len(kernel),'fiber histogram',Counter(map(len,images.values())))
assert Counter(map(len,images.values()))=={2:576}
translations=[tuple(((a^u)*4+(b^v)) for a,b in product(range(4),repeat=2)) for u,v in product(range(4),repeat=2)]
print('translations lifted',sum(p in images for p in translations))
linear=set()
for p in images:
 q=tuple(x^p[0] for x in p); cols=[q[1<<i] for i in range(4)]
 for x in range(16):
  y=0
  for i in range(4):
   if x>>i&1:y^=cols[i]
  assert q[x]==y
 linear.add(q)
print('linear image',len(linear),'affine offsets',len({p[0] for p in images}))
minus=tuple(index[tuple(-x for x in r)] for r in R)
assert set(kernel)=={I,minus}
assert len(images)==576 and all(p in images for p in translations) and len(linear)==36
family={i:k for k,c in enumerate(C) for i in c}; fam={}
for g,l in G:
 p=tuple(lookup[tuple(sorted(l[i] for i in t))] for t in blocks)
 q=tuple(family[l[c[0]]] for c in C)
 assert all(family[l[i]]==q[k] for k,c in enumerate(C) for i in c)
 assert p not in fam or fam[p]==q
 fam[p]=q
print('family quotient',Counter(fam.values()))
assert len(Counter(fam.values()))==6 and set(Counter(fam.values()).values())=={96}
GL=[p for p in permutations(range(4)) if p[0]==0]
expected=set()
for h in GL:
 for k in GL:
  c,d=k[1],k[2]
  expected.add(tuple((((h[a] if c&1 else 0)^(h[b] if d&1 else 0))*4+((h[a] if c&2 else 0)^(h[b] if d&2 else 0))) for a,b in product(range(4),repeat=2)))
assert linear==expected
print('PASS: block action = F2^4 semidirect (GL(2,2) x GL(2,2)); kernel +/-I')
