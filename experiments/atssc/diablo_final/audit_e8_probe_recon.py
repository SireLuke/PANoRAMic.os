# Diablo seat: independent exact reconstruction of Val's D4->E8 Probes 1 and 2 (written WITHOUT Val's package; expectations from the relayed table only).
# Exact integer arithmetic on doubled coordinates. Stdlib only.
import itertools
from collections import Counter, defaultdict
# E8 roots, doubled coordinates (so half-integers become odd integers)
R=[]
for i in range(8):
    for j in range(i+1,8):
        for a in (2,-2):
            for b in (2,-2):
                v=[0]*8; v[i]=a; v[j]=b; R.append(tuple(v))
for s in itertools.product((1,-1),repeat=8):
    if s.count(-1)%2==0: R.append(tuple(s))
assert len(R)==240 and len(set(R))==240
neg=lambda v: tuple(-x for x in v)
ip=lambda u,v: sum(a*b for a,b in zip(u,v))   # 4x true inner product
assert all(ip(r,r)==8 for r in R)
assert all(ip(u,v) in (-8,-4,0,4,8) for u in R for v in R)
pairs=sorted({min(r,neg(r)) for r in R}); assert len(pairs)==120
pid={}
for k,p in enumerate(pairs): pid[p]=k; pid[neg(p)]=k
Rset=set(R)
# ---- Probe 1: even diagonal sign group
G=[e for e in itertools.product((1,-1),repeat=8) if e.count(-1)%2==0]
assert len(G)==128
def act(e,v): return tuple(a*b for a,b in zip(e,v))
for e in G: assert all(act(e,r) in Rset for r in R)
def pairperm(e): return tuple(pid[act(e,p)] for p in pairs)
perm={e:pairperm(e) for e in G}
kernel=[e for e in G if perm[e]==tuple(range(120))]
image=set(perm.values())
print("roots",len(R),"pairs",len(pairs),"|G|",len(G),"kernel",kernel==[(1,)*8,(-1,)*8] and "{I,-I}",len(kernel),"|image|",len(image))
assert len(kernel)==2 and len(image)==64
comp=lambda p,q: tuple(p[q[i]] for i in range(120))
hom=sum(1 for a in G for b in G if perm[tuple(x*y for x,y in zip(a,b))]==comp(perm[a],perm[b]))
print("homomorphism checks passed:",hom,"of",len(G)**2); assert hom==len(G)**2
# commutator and squares of lifts (as signed matrices acting on roots: diagonal, so exact)
mul=lambda a,b: tuple(x*y for x,y in zip(a,b))
I8=(1,)*8
comm_nonid=sum(1 for a in G for b in G if mul(mul(a,b),mul(a,b))!=I8 or mul(a,b)!=mul(b,a))
print("nonabelian pairs / nonidentity squares in lifted group:",comm_nonid); assert comm_nonid==0
comp_sub=[e for e in G if e[7]==1]
print("complement (eighth coordinate fixed): order",len(comp_sub),"meets kernel trivially:",not any(k in comp_sub for k in kernel if k!=I8),"maps onto image:",len({perm[e] for e in comp_sub})==64)
assert len(comp_sub)==64 and len({perm[e] for e in comp_sub})==64 and (-1,)*8 not in comp_sub
# orbits on pairs
seen=set(); orbs=[]
for k in range(120):
    if k in seen: continue
    o={perm[e][k] for e in G}; seen|=o; orbs.append(len(o))
print("pair-orbit sizes:",dict(Counter(orbs)))
half=[k for k,p in enumerate(pairs) if any(abs(x)==1 for x in p)]
assert len(half)==64
# regularity on half-integer pairs
reg=all(len({perm[e][k] for e in G})==64 for k in half[:1])
print("half-integer pairs 64, single orbit size",len({perm[e][half[0]] for e in G}),"stabilizer in image trivial:",reg)
assert dict(Counter(orbs))=={64:1,2:28}
# ---- Probe 2: coordinate-supported D4 subsystems
subs=[]
for S in itertools.combinations(range(8),4):
    ks=frozenset(pid[r] for r in R if all(r[i]==0 for i in range(8) if i not in S) and all(abs(r[i]) in (0,2) for i in range(8)))
    assert len(ks)==12; subs.append(ks)
print("coordinate D4 subsystems",len(subs),"pairs each",12)
cov=Counter(k for s in subs for k in s)
print("distinct pairs covered",len(cov),"memberships per covered pair",set(cov.values()))
inter=Counter(len(a&b) for a,b in itertools.combinations(subs,2))
print("pairwise comparisons",sum(inter.values()),"intersection sizes",dict(sorted(inter.items())))
pres=all(frozenset(perm[e][k] for k in s)==s for e in G for s in subs)
print("sign group preserves each coordinate D4 subsystem:",pres)
# ---- Extra (Diablo, not in Val's table): ALL D4 subsystems of E8 and pair coverage
idx={r:i for i,r in enumerate(R)}
nb=lambda c:[r for r in R if ip(c,r)==-4]
found=set()
for c in R:
    N=nb(c)
    for a in range(len(N)):
        for b in range(a+1,len(N)):
            if ip(N[a],N[b])!=0: continue
            for d in range(b+1,len(N)):
                if ip(N[a],N[d])==0 and ip(N[b],N[d])==0:
                    gens=(c,N[a],N[b],N[d])
                    # roots in the 4-dim span: r with r in span -> test via rank-free method: closure by reflections
                    A1,A2,A3=N[a],N[b],N[d]
                    add=lambda *vs: tuple(sum(t) for t in zip(*vs))
                    pos=[c,A1,A2,A3,add(c,A1),add(c,A2),add(c,A3),add(c,A1,A2),add(c,A1,A3),add(c,A2,A3),add(c,A1,A2,A3),add(c,c,A1,A2,A3)]
                    S=set(pos)|{neg(x) for x in pos}
                    assert len(S)==24 and S<=Rset
                    found.add(frozenset(idx[x] for x in S))
print("distinct D4 subsystems generated:",len(found),"root counts",set(len(f) for f in found))
dsub=[frozenset(pid[R[i]] for i in f) for f in found]
c2=Counter(k for s in dsub for k in s)
print("pairs covered by all D4 subsystems:",len(c2),"memberships per pair",set(c2.values()))
print("RECON DONE")
