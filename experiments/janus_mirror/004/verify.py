"""Check archived rational interval witnesses without importing placement.py."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json

base=Path(__file__).resolve().parent
covers=json.loads((base/'covers.json').read_text())
results=json.loads((base/'results.json').read_text())

def need(ok):
    if not ok:
        raise ValueError("invalid certificate")

def y(p,t):
    return (p[2]*t+p[1])*t+p[0]

def interval(p,a,b):
    v=[y(p,a),y(p,b)]
    if p[2]:
        t=F(-p[1],2*p[2])
        if a<t<b:
            v.append(y(p,t))
    return min(v),max(v)

def inside(p,n):
    return len(p)==3 and all(type(i) is int and -n<=i<=n for i in p)

last=0
ties=set()
nom=covers['nominal']
for start,stop,p in nom['pieces']:
    a,b=F(start,nom['N']),F(stop,nom['N'])
    need(a==last and a<b and inside(p,4) and any(p))
    need(max(map(abs,interval(p,a,b)))<=F(1,25))
    if p[2] and a<F(-p[1],2*p[2])<b:
        need(abs(y(p,F(-p[1],2*p[2])))<F(1,25))
    for t in [a,b]:
        if abs(y(p,t))==F(1,25): ties.add(t)
    last=b
need(last==1 and ties=={F(i,5) for i in (1,2,3,4)})
grid=list(product(range(-2,3),repeat=3))
for t in ties:
    ordered=sorted(y(p,t) for p in grid)
    need(min(b-a for a,b in zip(ordered,ordered[1:]))==F(1,25))
print("PASS nominal continuum cover and equality set")

for name,r,limit in [('outer_fixed',F(1,200),F(3,200)),('outer_collision',F(928,100000),0)]:
    data=covers[name]
    need(r==F(data['radius']) and F(data['upper_bound'])==limit)
    last=r
    skipped=False
    for start,stop,p,q in data['pieces']:
        a,b=F(start,data['N']),F(stop,data['N'])
        if last==F(395,1000) and a==F(405,1000):
            last=a
            skipped=True
        need(a==last and a<b and b-r<=a+r and p!=q and inside(p,2) and inside(q,2))
        L,U=interval(p,b-r,a+r)
        l,u=interval(q,b-r,a+r)
        need(max(l-U,L-u)<=limit)
        last=b
    need(skipped and last==1-r)
    print("PASS",name,"complete outside [0.395,0.405]")

# Check the exact central contacts by interval containment and
# comparisons to the two bounding polynomial functions.
def boxed(row,key):
    a,b=map(F,row[key])
    need(0<=b-a<F(1,10**16))
    return a,b

def fall(l,h): return 1-2*h-2*h*h+l*l
def rise(l): return 4*l*l+l-1
for name,target in [('fixed',None),('joint',F(1,64)),('collision',0)]:
    row=results[name]
    l,L=boxed(row,'lower_position')
    h,H=boxed(row,'upper_position')
    need(F(39,100)<l<L<h<H<F(41,100))
    need(F(395,1000)<(l+h)/2<(L+H)/2<F(405,1000))
    need(boxed(row,'center')==((l+h)/2,(L+H)/2))
    need(boxed(row,'radius')==((h-L)/2,(H-l)/2))
    if target is None:
        need(h-l==H-L==F(1,100))
        need(F(1,64)<rise(l)<fall(l,h) and rise(L)>fall(L,H))
        need(boxed(row,'gap')==(rise(l),rise(L)))
        top=rise(L)
    else:
        need(rise(l)<target<rise(L) and fall(l,h)>target>fall(L,H))
        need(boxed(row,'gap')==(target,target))
        need((h-L)/2>(F(1,200) if target else F(928,100000)))
        top=target
    # Enlarge the true window outwards. Strict neighbors must still clear
    # the upper bound. Resolve contacts by symbolic endpoint identities.
    seq=sorted((interval(p,l,H),p) for p in grid)
    cnt=[0,0]
    for ((_,upper),p),((lower,_),q) in zip(seq,seq[1:]):
        if lower-upper>top: continue
        def effect(poly,maximum):
            c,d,e=poly
            choose_left=(d+2*e*l<0)==maximum
            need((d+2*e*l)*(d+2*e*H)>0)
            return (c,d,e,0,0) if choose_left else (c,0,0,d,e)
        coeff=tuple(v-u for u,v in zip(effect(p,True),effect(q,False)))
        i=[(1,0,1,-2,-2),(-1,1,4,0,0)].index(coeff)
        cnt[i]+=1
    need(cnt==[8,16])
    print("PASS",name,"root enclosure and 124 neighboring gaps")
