"""PAN-JANUS-MIRROR-003. Exact, standard-library-only replay. Python >=3.10."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
import json

Q = range(-2, 3)
X = tuple(product(Q, repeat=3))                           # c,d,e
Y = tuple(x for x in X if x[0])                           # a,b,f
half, fifth = F(1,2), F(1,5)
three = (F(0),half,F(1))
one = (fifth,)
def require(test, label):
    if not test:
        raise ArithmeticError(label)

def odd(p):
    a,b,f = p
    return F(1,16*a),F(-b,16*a*a),F(6*b*b-5*a*f,32*a**4)

def unodd(m):
    A,D,C = map(F,m)
    if not A:
        raise ValueError("singular reading")
    return 1/(16*A),-D/(16*A*A),(48*D*D-C)/(640*A**3)

def mean(p,t):
    c,d,e = p
    return c+d*t+e*t*t

def even(p,nodes):
    return tuple(mean(p,t) for t in nodes)

def unev(m):
    q,r,s = m
    return q, -3*q+4*r-s, 2*q-4*r+2*s

def digits(value):
    k = 25*value + 62
    if not (0<=k<=124 and int(k)==k):
        raise ValueError("off the exact grid")
    h,j = divmod(int(k),5)
    m,n = divmod(h,5)
    return m-2,n-2,j-2

def linfty(x,y):
    return max((abs(a-b) for a,b in zip(x,y,strict=True)), default=F(0))

def stats(L):
    distances = Counter(linfty(i,j) for i,j in combinations(L.values(),2))
    delta = min(distances)
    return dict(outputs=len(set(L.values())),pairs=sum(distances.values()),
                separation=delta,closest_pairs=distances[delta],half_gap=delta/2)

def feasible(L,m,bounds):
    # Closed independent intervals. Keep ties and reject inconsistent observations.
    return [p for p,v in L.items() if all(abs(a-b)<=r for a,b,r in zip(v,m,bounds,strict=True))]

def solve(m,q,nodes,odd_bounds,even_bounds):
    if any(r<0 for r in (*odd_bounds,*even_bounds)):
        raise ValueError("negative bound")
    left = feasible({p:odd(p) for p in Y},m,odd_bounds)
    right = feasible({p:even(p,nodes) for p in X},q,even_bounds)
    n = len(left)*len(right)
    return dict(state="INCONSISTENT" if not n else "UNIQUE" if n==1 else "UNRESOLVED",
                count=n,odd=left,even=right)

def interval_hull(m,errors):
    """Exact marginal hulls of (a,b,f) for a box away from A=0. No grid prior."""
    if any(r<0 for r in errors):
        raise ValueError("negative bound")
    A,D,C = [(F(v)-r,F(v)+r) for v,r in zip(m,errors,strict=True)]
    if A[0]<=0<=A[1]:
        raise ValueError("A interval meets zero")
    dvals = D + ((F(0),) if D[0]<=0<=D[1] else ())
    images = [unodd(p) for p in product(A,dvals,C)]
    return [(min(col),max(col)) for col in zip(*images)]

def main():
    O = {p:odd(p) for p in Y}
    designs = dict(no_mean=(),midpoint_only=(half,),one_fifth=one,
                   endpoints=(F(0),F(1)),three_means=three)
    E = {k:{p:even(p,T) for p in X} for k,T in designs.items()}
    S = {k:stats(v) for k,v in dict(odd=O,**E).items()}
    require([s["separation"] for s in S.values()]==[F(1,64),0,0,F(1,25),0,F(1,4)],"gaps")
    data = {k:set() for k in designs}
    # Cross-check all pair averages by reducing powers in z^2=t.
    # Represent a value at ±sqrt(t) by a pair of rational components.
    def eval_pair(poly,t,sign):
        u,v = F(0),F(0)
        for k in reversed(poly):
            u,v = k+sign*t*v,sign*u
        return u,v
    for p,q in product(Y,X):
        target = tuple(i for pair in zip(q,p) for i in pair)
        for t in three+one:
            l,r = eval_pair(target,t,1),eval_pair(target,t,-1)
            require(l[0]+r[0]==2*mean(q,t) and l[1]+r[1]==0,"paired values")
        require(unodd(O[p])==p and unev(E["three_means"][q])==q
                and digits(E["one_fifth"][q][0])==q,"round trip")
        for k,v in E.items():
            data[k].add(O[p]+v[q])
    counts = {k:len(v) for k,v in data.items()}
    require(list(counts.values())==[100,2900,12500,4500,12500],"class counts")
    P = (2,0,0)
    R = (2,1,1)
    mid = tuple((u+v)/2 for u,v in zip(O[P],O[R]))
    require(linfty(O[P],O[R])==F(1,64),"witness")
    def trial(m,q,T,ro,re):
        return solve(m,q,T,(ro,)*3,(re,)*len(T))
    boundary = F(1,128)
    checks = dict(
        clean=trial(O[P],(0,),one,0,0),
        at_odd_limit=trial(mid,(0,),one,boundary,boundary),
        below_for_same_midpoint=trial(mid,(0,),one,F(7,1024),F(7,1024)),
        at_one_mean_limit=trial(O[P],(F(1,50),),one,0,F(1,50)),
        at_three_mean_limit=trial(O[P],(0,F(1,8),0),three,0,F(1,8)),
        midpoint_alias=trial(O[P],(0,),(half,),0,0),
        unequal_bounds=solve(mid,(0,),one,(0,boundary,F(1,256)),(0,)))
    require([c["count"] for c in checks.values()]==[1,2,0,2,2,7,2],"closed intervals")
    require(checks["at_odd_limit"]["odd"]==[P,R],"two specified inputs")
    # Continuous box hull tests on both signs, including an interior D=0 extremum.
    for p,m in O.items():
        require(interval_hull(m,(0,0,0))==[(i,i) for i in p],"zero error")
        box = interval_hull(m,(F(1,1024),)*3)
        for offsets in product((-1,0,1),repeat=3):
            perturbed = tuple(x+F(k,1024) for x,k in zip(m,offsets))
            require(all(lo<=v<=hi for (lo,hi),v in zip(box,unodd(perturbed))),"box")
    try:
        interval_hull(O[P],(F(1,32),0,0))
    except ValueError:
        pass
    else:
        raise ArithmeticError("zero guard")
    # Sharp even-channel bounds by all sign corners.
    corners = [unev(x) for x in product((-1,1),repeat=3)]
    require([max(map(abs,col)) for col in zip(*corners)]==[1,8,8],"amplification")
    require(unev((1,-1,1))==(1,-8,8),"extremal polynomial")
    require(mean((0,1,-2),half)==0 and mean((0,1,-5),fifth)==0,"aliases")
    return dict(grid=len(Y)*len(X),class_counts=counts,channels=S,
                joint_half_gap=min(S["odd"]["half_gap"],S["one_fifth"]["half_gap"]),
                midpoint=mid,tests=checks,box_samples=len(Y)*27,
                odd_box_example=interval_hull(O[P],(F(1,1024),)*3),
                even_error_factors=[1,8,8])

if __name__=="__main__":
    print(json.dumps(main(),indent=2,default=str))
