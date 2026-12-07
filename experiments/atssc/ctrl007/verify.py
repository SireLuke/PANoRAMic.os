from itertools import combinations,product
from collections import Counter
R=set()
for i,j in combinations(range(8),2):
 for a,b in product((-2,2),repeat=2):
  v=[0]*8;v[i]=a;v[j]=b;R.add(tuple(v))
R.update(v for v in product((-1,1),repeat=8) if v.count(-1)%2==0)
neg=lambda v:tuple(-x for x in v)
B=sorted(v for v in R if v>neg(v));assert len(R)==240 and len(B)==120
idx={w:(i,b) for i,v in enumerate(B) for w,b in ((v,0),(neg(v),1))}
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def reflect(v,s):
 d=dot(v,s);assert d%4==0
 return tuple(x-d*y//4 for x,y in zip(v,s))
def action(f):
 a=[idx[f(v)] for v in B];assert len({j for j,b in a})==120;return a
def solve(acts):
 piv={};mask=(1<<120)-1;bad=False
 for a in acts:
  for i,(j,b) in enumerate(a):
   r=(1<<i)^(1<<j)^(b<<120)
   while r&mask:
    k=(r&mask).bit_length()-1
    if k not in piv:piv[k]=r;break
    r^=piv[k]
   else:bad|=bool(r)
 return len(piv),not bad,0 if bad else 1<<(120-len(piv))
H=Counter()
for k in range(0,9,2):
 for J in combinations(range(8),k):
  a=action(lambda v:tuple(-x if i in J else x for i,x in enumerate(v)))
  n=sum(i==j and b for i,(j,b) in enumerate(a));rank,ok,c=solve([a]);assert ok==(n==0)
  H[k,n,rank,ok]+=1
print('diagonal even sign census',sorted(H.items()))
S=[]
for i in range(0,8,2):
 for b in (-2,2):
  v=[0]*8;v[i]=2;v[i+1]=b;S.append(tuple(v))
assert all(dot(s,t)==0 for s,t in combinations(S,2))
H=Counter()
for k in range(9):
 for J in combinations(range(8),k):
  def f(v):
   for j in J:v=reflect(v,S[j])
   return v
  a=action(f);assert all(a[j][0]==i and a[j][1]==b for i,(j,b) in enumerate(a))
  n=sum(i==j and b for i,(j,b) in enumerate(a));rank,ok,c=solve([a]);assert ok==(k==0);assert n>=k
  H[k,n,rank,ok]+=1
print('orthogonal reflection frame census',sorted(H.items()))
print('PASS: 128 diagonal actions, 256 frame products; no nonidentity admissible involution in either family')
