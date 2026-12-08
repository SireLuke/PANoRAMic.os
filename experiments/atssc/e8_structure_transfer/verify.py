"""Exact E8 transfer probes 1-3; stdlib, Python 3.10+."""
from itertools import combinations, product
from collections import Counter, deque

R=set()
for i,j in combinations(range(8),2):
    for a,b in product((-2,2),repeat=2):
        v=[0]*8; v[i]=a; v[j]=b; R.add(tuple(v))
R.update(v for v in product((-1,1),repeat=8) if v.count(-1)%2==0)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def canon(v): return max(v,tuple(-x for x in v))
P=sorted({canon(v) for v in R}); ix={v:i for i,v in enumerate(P)}
assert len(R)==240 and len(P)==120
G=[m for m in range(256) if m.bit_count()%2==0]
def sign(v,m): return tuple(-x if m>>i&1 else x for i,x in enumerate(v))
A={m:tuple(ix[canon(sign(v,m))] for v in P) for m in G}
I=tuple(range(120))
assert all(sign(v,m) in R for v in R for m in G)
assert [m for m in G if A[m]==I]==[0,255]
S=[m for m in G if not m&128]
assert len(S)==64 and len({A[m] for m in S})==64
assert all(A[a^b]==tuple(A[a][j] for j in A[b]) for a,b in product(G,repeat=2))
assert all(a^b in S for a,b in product(S,repeat=2))
assert all(a^a==0 for a in S)
assert all(a^b^a^b==0 for a,b in product(S,repeat=2))
seen=set(); orbits=[]
for i in I:
    if i in seen: continue
    O={A[m][i] for m in S}; seen.update(O); orbits.append(O)
assert Counter(map(len,orbits))=={2:28,64:1}
assert all(sum(A[m][i]==i for m in S)==1 for i in next(o for o in orbits if len(o)==64))
fix=Counter(sum(i==j for i,j in enumerate(A[m])) for m in S)
assert fix=={120:1,32:28,24:35}
assert sum(k*v for k,v in fix.items())==64*len(orbits)
print("Probe 1 PASS: 16384 geometric composition checks (4096 on complement), kernel +/-I, split, orbits 64 and 28x2",sorted(fix.items()))
C=[]
for J in combinations(range(8),4):
    B=frozenset(i for i,v in enumerate(P) if {j for j,x in enumerate(v) if x}<=set(J))
    assert len(B)==12; C.append(B)
assert len(set(C))==70
assert all(frozenset(A[m][i] for i in B)==B for B in C for m in S)
assert Counter(sum(i in B for B in C) for i in I)=={15:56,0:64}
assert Counter(len(a&b) for a,b in combinations(C,2))=={0:595,2:1260,6:560}
print("Probe 2 PASS: 70 coordinate D4, coverage 56x15 and 64x0, intersections 0:595, 2:1260, 6:560")
simple=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0)]
for i in range(1,6):
    v=[0]*8; v[i]=-2; v[i+1]=2; simple.append(tuple(v))
assert len(simple)==8 and all(s in R for s in simple)
def refl(v,s):
    d=dot(v,s); assert d%4==0
    return tuple(x-d*y//4 for x,y in zip(v,s))
assert all(refl(v,s) in R for v in R for s in simple)
gens=[tuple(ix[canon(refl(v,s))] for v in P) for s in simple]
def act(m,g):
    out=0
    while m:
        b=m&-m; m^=b; out|=1<<g[b.bit_length()-1]
    return out
seed=sum(1<<i for i,v in enumerate(P) if all(x==0 for x in v[4:]))
assert seed.bit_count()==12
blocks={seed}; Q=deque([seed]); edges=0
while Q:
    m=Q.popleft()
    for g in gens:
        n=act(m,g); edges+=1
        if n not in blocks: blocks.add(n); Q.append(n)
assert len(blocks)==3150 and edges==25200
assert all(sum(1<<i for i in B) in blocks for B in C)
bs=sorted(blocks); cover=Counter(); co=Counter()
for m in bs:
    ids=[i for i in I if m>>i&1]; assert len(ids)==12
    cover.update(ids); co.update(combinations(ids,2))
assert len(cover)==120 and set(cover.values())=={315}
hist=Counter((a&b).bit_count() for a,b in combinations(bs,2))
assert hist=={0:1185975,1:2721600,2:170100,3:806400,6:75600}
byip=Counter((abs(dot(P[i],P[j])),co[i,j]) for i,j in combinations(I,2))
assert byip=={(0,15):3780,(4,45):3360}
assert sum(co.values())==207900
# Entrywise Gram identity: NN^T = 300 I + 15 J + 30 A_nonorth.
assert all((cover[i] if i==j else co[min(i,j),max(i,j)]) ==
           300*(i==j)+15+30*(i!=j and dot(P[i],P[j])!=0)
           for i,j in product(I,repeat=2))
D=[P[i] for i in I if seed>>i&1]
nonorth=[(a,b) for a,b in combinations(D,2) if dot(a,b)!=0]
assert len(nonorth)==48
assert all(not any(dot(a,c)==dot(b,c)==0 for c in D) for a,b in nonorth)
assert sum(i==j for i,j in enumerate(A[15]))==24
connected={0}; Q=deque([0])
while Q:
    i=Q.popleft()
    for j in I:
        if j not in connected and dot(P[i],P[j]): connected.add(j); Q.append(j)
assert len(connected)==120
assert 696729600//3150==221184 and 696729600%3150==0
print("Probe 3 PASS:",len(bs),edges,sorted(hist.items()),sorted(byip.items()))
print("Gram identity PASS; local inversion 24 fixed, 96 moved; connected pair graph; stabilizer 221184 (imported Weyl order)")
