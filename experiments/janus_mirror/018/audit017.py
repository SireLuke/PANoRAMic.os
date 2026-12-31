"""Alternative counts and high precision shape inversion. No code imported from 017."""
from pathlib import Path
from decimal import Decimal as D, getcontext
getcontext().prec=56
raw=(Path(__file__).resolve().parent.parent/'017'/'fields.txt').read_text()
tally=0
for r,which in [(120,[90,94,96,98]),(117,[90,98]),(123,[90,94,96,98])]:
    ticks=set()
    for line in raw.splitlines():
        n,c,w,*z=map(int,line.split())
        if n==2000 and c==r and w in which:
            ticks.update(t for t in z if 300000000<t<480000000)
    # Each feasible ordered cell pair is determined by the beginning of the
    # first cell and the end of the last cell. Count pairs of partition edges.
    edges=sorted(ticks|{300000000,480000000})
    bins=sum(b-a>=40000000 for a in edges for b in edges)
    N=2*bins*(1+(1+len(which))**2)
    tally+=N
    print('center',r,'cells',len(edges)-1,'admissible pairs',bins,'programs',N)
assert tally==4324
print('total',tally)
xs=list(map(D,('.8','1','1.2','1.4')))
def diff(y):
    z=[b-a for a,b in zip(y,y[1:])]
    return z[1]-z[0],z[2]-z[1]
def exp(beta):
    return [(beta*(f*f-1)).exp() for f in xs]
def invert(r):
    if r<=1: return D(0)
    l,h=D(0),D(20)
    for _ in range(125):
        mid=(l+h)/2
        a,b=diff(exp(mid))
        if b<a*r: l=mid
        else: h=mid
    return (l+h)/2
y=[D('.02')+D('.35')*x+D('.2')*q for x,q in zip(xs,exp(D('.5')))]
u,v=diff(y)
for e in map(D,('.0001','.0005','.001','.002','.003','.004','.005')):
    if 4*e>=u:
        assert v-u<=8*e
        print(e,'unbounded upper end')
    else:
        print(e,format(invert((v-4*e)/(u+4*e)),'.8f'),format(invert((v+4*e)/(u-4*e)),'.8f'))
a,b=diff([z+D('.2')*x*x for x,z in zip(xs,y)])
print('hidden path',format(invert(b/a),'.8f'))
