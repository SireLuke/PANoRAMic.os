from itertools import permutations, product
from pathlib import Path
import runpy
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    ns=runpy.run_path(str(Path(__file__).resolve().parents[1]/"ctrl004"/"verify.py"))
C,T,F,S=map(ns.get,("classes","triples","F","S"))
trial=ns["trial"]
L=[[next(k for k,c in enumerate(C[2]) if tuple(sorted((a,b,c))) in T) for b in C[1]] for a in C[0]]
assert all(sorted(row)==list(range(4)) for row in L)
assert all(sorted(row)==list(range(4)) for row in zip(*L))
assert L==[[a^b^3 for b in range(4)] for a in range(4)]
P=list(permutations(range(4)))
for name,op,expected in [("C4",lambda a,b:(a+b)%4,0),("V4",lambda a,b:a^b,96)]:
    matches=sum(all(r[L[i][j]]==op(p[i],q[j]) for i,j in product(range(4),repeat=2)) for p,q,r in product(P,repeat=3))
    assert matches==expected
    print(name,matches)
m=[]
for s in S:
    v=trial(s)
    m.append(next(i for i,w in enumerate(S) if v==w or v==tuple(-x for x in w)))
assert len(set(m))==12 and all(m[m[m[i]]]==i and m[i]!=i for i in range(12))
assert {tuple(sorted(m[i] for i in t)) for t in T}==set(T)
act=ns["action"](trial)
def tr(x):
    return sum((((x>>i)&1)^b)<<j for i,(j,b) in enumerate(act))
assert all(tr(tr(tr(x)))==x for x in range(4096))
assert all({tr(x) for x in F[i]}==F[m[i]] for i in range(12))
for a,b in product(range(4),repeat=2):
    t=tuple(sorted((C[0][a],C[1][b],C[2][a^b^3])))
    assert tuple(sorted(m[i] for i in t))==tuple(sorted((C[0][a^b],C[1][a^3],C[2][b])))
fixed={x for x in range(4096) if tr(x)==x}
block=(C[0][3],C[1][0],C[2][0])
assert len(fixed)==64 and fixed==set.intersection(*(F[i] for i in block))
assert sum(tuple(sorted(m[i] for i in t))==t for t in T)==1
print("Latin square",L)
print("Triality lines",m,"fixed block",block)
print("PASS: exact mask transport; centered block action (a,b)->(a XOR b,a)")
