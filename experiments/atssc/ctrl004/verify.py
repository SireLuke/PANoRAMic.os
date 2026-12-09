from itertools import combinations, product
from collections import Counter
from fractions import Fraction as Q
R=sorted({tuple(s[i] if i in (a,b) else 0 for i in range(4)) for a,b in combinations(range(4),2) for s in product((-1,1),repeat=4)})
neg=lambda v:tuple(-x for x in v)
B=[v for v in R if v>neg(v)]
n=len(B)
assert len(R)==24 and n==12
idx={v:(i,b) for i,r in enumerate(B) for v,b in ((r,0),(neg(r),1))}
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
S=[tuple(2*int(i==j) for i in range(4)) for j in range(4)]+[(1,)+s for s in product((-1,1),repeat=3)]
def reflect(r,s):
    d=dot(r,s); assert d%2==0
    return tuple(x-d*y//2 for x,y in zip(r,s))
def action(f):
    a=[idx[f(r)] for r in B]; assert len({i for i,b in a})==n
    return a
def equations(a):return [((1<<i)^(1<<j))|(b<<n) for i,(j,b) in enumerate(a)]
def solve(rows):
    piv={}
    for a in rows:
        while a&((1<<n)-1):
            k=(a&((1<<n)-1)).bit_length()-1
            if k not in piv:piv[k]=a;break
            a^=piv[k]
        else:
            if a:return (len(piv),False,0)
    return len(piv),True,1<<(n-len(piv))
def fixed(rows):return {x for x in range(1<<n) if all(((x&r).bit_count()&1)==(r>>n) for r in rows)}
E=[equations(action(lambda r,s=s:reflect(r,s))) for s in S]; F=[fixed(e) for e in E]
for k in (1,2,3,4):
    hist=Counter(); geometry=Counter()
    for I in combinations(range(12),k):
        rows=sum((E[i] for i in I),[]); rank,ok,c=solve(rows); actual=len(set.intersection(*(F[i] for i in I))); assert c==actual
        hist[(rank if ok else None,c)]+=1
        if k==2:geometry[(abs(dot(S[I[0]],S[I[1]])),c)]+=1
    print(k,dict(hist),dict(geometry))
print('cover',Counter(sum(x in f for f in F) for x in range(4096)))
A=[(1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,1,1)]
def trial(r):
    a,b,c,d=r; coeff=(Q(a),Q(a+b),Q(a+b+c-d,2),Q(a+b+c+d,2)); perm=(2,1,3,0)
    v=tuple(sum(coeff[i]*A[perm[i]][j] for i in range(4)) for j in range(4)); assert all(x.denominator==1 for x in v);return tuple(map(int,v))
assert all(trial(trial(trial(r)))==r for r in R)
T=equations(action(trial)); TF=fixed(T);print('trial',solve(T),len(TF));h=Counter()
for e,f in zip(E,F):
    rank,ok,c=solve(T+e);assert c==len(TF&f);h[(rank if ok else None,c)]+=1
print('trial intersections',h)
triples=[I for I in combinations(range(12),3) if len(set.intersection(*(F[i] for i in I)))==64]
assert all(sum(set(p)<=set(t) for t in triples)==1 for p in combinations(range(12),2) if F[p[0]]&F[p[1]])
assert all(sum(i in t for t in triples)==4 for i in range(12))
classes=[]; left=set(range(12))
while left:
 i=min(left); C={j for j in range(12) if j==i or dot(S[i],S[j])==0}; assert len(C)==4 and all(dot(S[a],S[b])==0 for a,b in combinations(C,2));classes.append(sorted(C));left-=C
assert len(classes)==3 and all(all(len(set(t)&set(c))==1 for c in classes) for t in triples)
print('orthogonal classes',classes); print('triples',triples)
assert len({frozenset(set.intersection(*(F[i] for i in t))) for t in triples})==16
print('PASS: transversal design TD(3,4), 16 distinct 64-point blocks')
