# Val bench discovery artifact, 2026-12-14.
# Archived from local find_bridge.py; explicit Counter import added for replay.
# Discovery process was not independently audited.
from collections import Counter
from golay_coordinate_bridge import *
a=expand([(1<<(23-i))|r for i,r in enumerate(ROWS)])
g=sum(1<<i for i in (0,1,5,6,7,9,11)); b=expand([(g<<i)|((g.bit_count()%2)<<23) for i in range(12)])
A=sorted(w for w in a if w.bit_count()==8); B=sorted(w for w in b if w.bit_count()==8)
def graph(O):
    return [[24+k for k,w in enumerate(O) if w>>i&1] for i in range(24)]+[[i for i in range(24) if w>>i&1] for w in O]
G,H=graph(A),graph(B)
def solve(pairs):
    x=[0]*24+[1]*759;y=x.copy()
    for k,(i,j) in enumerate(pairs,2):x[i]=y[j]=k
    while True:
        sx=[(c,tuple(sorted(x[j] for j in ns))) for c,ns in zip(x,G)];sy=[(c,tuple(sorted(y[j] for j in ns))) for c,ns in zip(y,H)]
        d={s:i for i,s in enumerate(sorted(set(sx+sy)))};xx=[d[s] for s in sx];yy=[d[s] for s in sy]
        if Counter(xx)!=Counter(yy):return
        if len(set(xx))==len(set(x)):x,y=xx,yy;break
        x,y=xx,yy
    groups={c:[i for i in range(24) if x[i]==c] for c in set(x[:24])}
    if len(groups)==24:
        p=[y.index(c) for c in x[:24]]
        if {sum(((w>>i)&1)<<j for i,j in enumerate(p)) for w in a}==b:return p
        return
    c=min((c for c in groups if len(groups[c])>1),key=lambda c:(len(groups[c]),c));i=groups[c][0]
    for j in range(24):
        if y[j]==c:
            p=solve(pairs+[(i,j)])
            if p:return p
p=solve([]);print(p)
