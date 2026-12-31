"""PAN-JANUS-MIRROR-005 | exact interval and bit-set calculations, Python 3.10+."""
from itertools import product, combinations
from fractions import Fraction as F
from math import comb
import json

X = tuple(product(range(-2, 3),repeat=3))
PAIRS = tuple(combinations(range(len(X)),2))
CAP = F(1,64)
# Every tick is a hundredth. Quadratic vertex positions are multiples of 1/4.
SCALE = 10000

def require(test,why):
    if not test:
        raise ValueError(why)

def span(p,t,r):
    c,d,e=p
    def y(s):
        return c*SCALE+100*d*s+e*s*s
    left,right=t-r,t+r
    a,b=y(left),y(right)
    v=y(max(left,min(right,-50*d//e))) if e else a
    return min(a,b,v),max(a,b,v)

def distances(t,r):
    intervals=[span(p,t,r) for p in X]
    return tuple(max(0,intervals[i][0]-intervals[j][1],intervals[j][0]-intervals[i][1])
                 for i,j in PAIRS)

def design_gap(rows,design):
    return min(map(max,zip(*(rows[t] for t in design))))

def masks(rows,threshold):
    # One bit per unordered pair. Set means insufficient separation.
    B={}
    for t,row in rows.items():
        buf=bytearray((len(row)+7)//8)
        for i,d in enumerate(row):
            if d<threshold:
                buf[i>>3]|=1<<(i&7)
        B[t]=int.from_bytes(buf,"little")
    return B

def count(B,k):
    if k==1:
        return sum(v==0 for v in B.values())
    if k==2:
        return sum((a&b)==0 for a,b in combinations(B.values(),2))
    return sum((a&b&c)==0 for a,b,c in combinations(B.values(),3))

def census(r):
    rows={t:distances(t,r) for t in range(r,101-r)}
    # min(max(d1,d2)) is attained at an entry of the distance matrix.
    # Search all integer thresholds monotonically, including the zero case.
    lo,hi=0,SCALE+1
    while hi-lo>1:
        mid=(hi+lo)//2
        if count(masks(rows,mid),2):
            lo=mid
        else:
            hi=mid
    B=masks(rows,lo)
    pair=next((i,j) for i,j in combinations(rows,2) if not B[i]&B[j])
    require(design_gap(rows,pair)==lo and count(masks(rows,lo+1),2)==0,"pair optimum")
    upper=max(0,2500-600*r+8*r*r)
    triple=(r,50-3*r,100-r)
    require(design_gap(rows,triple)==upper,"triple construction")
    difficult=PAIRS.index((X.index((0,1,2)),X.index((0,2,1))))
    require(max(row[difficult] for row in rows.values())==upper,"all-count upper bound")
    single=max(min(v) for v in rows.values())
    only=next(t for t in rows if min(rows[t])==single)
    pos=masks(rows,1)
    full=masks(rows,157) # ceil(10000/64)
    out={}
    for k,best,example in [(1,single,[only]),(2,lo,pair),(3,upper,triple)]:
        out[str(k)]={"tested":comb(len(rows),k),"positive":count(pos,k),
                     "full_joint":count(full,k),"best_even":F(best,SCALE),
                     "best_joint":min(CAP,F(best,SCALE)),
                     "example_ticks":example if best else None,
                     "maximizers":count(masks(rows,best),k) if best else None}
    if r==1:
        require([out[str(k)]["positive"] for k in (1,2,3)]==[0,4030,151975],"counts")
        require((lo,upper)==(1739,1908),"peak check")
    return out

def transcript(centers,values,r=1):
    # values in thousandths. Report candidate triples for each subset.
    fits=[]
    for t,y in zip(centers,values,strict=True):
        fits.append({x for x in X if (v:=span(x,t,r))[0]<=10*y<=v[1]})
    result={}
    for k in (1,2,3):
        for J in combinations(range(3),k):
            key=''.join('ABC'[j] for j in J)
            result[key]=sorted(set.intersection(*(fits[j] for j in J)))
    return dict(center_ticks=centers,readings_in_thousandths=values,radius_ticks=r,sets=result)

def translations():
    # Find all nonzero shifts h with p(s+h)=q(s) identically. Compare coefficients.
    hits=[]
    for i,j in PAIRS:
        c,d,e=X[i]
        C,D,E=X[j]
        if e!=E: continue
        if e:
            h=F(D-d,2*e)
        elif d==D and d:
            h=F(C-c,d)
        else: continue
        if h and c+d*h+e*h*h==C and d+2*e*h==D:
            hits.append((abs(h),X[i],X[j],h))
    m=min(hits)[0]
    require(m==F(1,2),"translation threshold")
    return dict(minimum_shift=m,critical_shared_radius=m/2,
                minimizing_pairs=sum(x[0]==m for x in hits),example=min(hits))

def main():
    first=transcript([1,49,95],[20,990,1881])
    agree=transcript([49,50,51],[0,0,0])
    disjoint=transcript([1,49,95],[-960,470,1810])
    rows={t:distances(t,1) for t in first['center_ticks']}
    for f in (first,agree,disjoint):
        f['subset_counts']={k:len(v) for k,v in f['sets'].items()}
    require(first['sets']['ABC']==[(0,2,0)],"unique survivor")
    require([first['subset_counts'][i] for i in ['A','B','C','AB','AC','BC']]==[8,3,3,2,2,2],"subsets")
    require(len(set.union(*(set(first['sets'][k]) for k in ('AB','AC','BC'))))==4,"different runners up")
    require(all(design_gap(rows,d)==0 for d in combinations(rows,2)),"pair collisions")
    first['even_gap']=F(design_gap(rows,rows),SCALE)
    require(first['even_gap']==F(119,625),"design")
    require({(0,0,0),(0,1,-2)}<=set(agree['sets']['ABC']),"false unanimity")
    require(not disjoint['sets']['ABC'] and all(len(disjoint['sets'][k])==1 for k in ['AB','AC','BC']),"inconsistent")
    return dict(even_triples=len(X),unordered_pairs=len(PAIRS),witness=first,
                unanimous=agree,inconsistent=disjoint,shared_shift=translations(),
                ticks_per_unit=100,census={str(r):census(r) for r in range(6)})

if __name__=="__main__":
    print(json.dumps(main(),indent=2,default=str))
