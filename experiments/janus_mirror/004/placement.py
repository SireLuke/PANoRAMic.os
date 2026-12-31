"""Janus 004 • exact finite-grid placement certificates. Python 3.10+, stdlib."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
import json

X = tuple(product(range(-2, 3), repeat=3))
D = tuple(p for p in product(range(-4, 5),repeat=3) if p > (0,0,0))
PEAKS = tuple(F(k,5) for k in range(1,5))
LEFT,RIGHT = F(395,1000), F(405,1000)
ODD = F(1,64)
R = F(1,200)
R0 = F(928,100000)
def check(ok, why):
    if not ok:
        raise ArithmeticError(why)

def ev(p,x):
    c,d,e=p
    return c+d*x+e*x*x

def span(p,l,h):
    _,d,e=p
    a,b=ev(p,l),ev(p,h)
    if e and l<F(-d,2*e)<h:
        v=ev(p,F(-d,2*e))
        return min(a,b,v),max(a,b,v)
    return min(a,b),max(a,b)

def gap(t,r):
    seq=sorted((*span(p,t-r,t+r),p) for p in X)
    # For positive separation the minimum is adjacent. Any overlap
    # implies an adjacent overlap in lower-endpoint order.
    return max(F(0),min(b[0]-a[1] for a,b in zip(seq,seq[1:])))

def nominal_cover():
    # Each piece uses one actual difference polynomial, with sign immaterial.
    # Integer arithmetic with denominator N^2. Include critical points.
    N=5000
    roots=set()
    groups=[]
    for i in range(N):
        for c,d,e in D:
            def val(j):
                return abs(c*N*N+d*j*N+e*j*j)
            a,b=val(i),val(i+1)
            if max(a,b)*25>N*N: continue
            if e and min(2*e*i,2*e*(i+1)) < -d*N < max(2*e*i,2*e*(i+1)):
                if 25*abs(4*c*e-d*d)>=4*abs(e): continue
            if a*25==N*N: roots.add(F(i,N))
            if b*25==N*N: roots.add(F(i+1,N))
            if groups and groups[-1][2]==(c,d,e):
                groups[-1][1]=i+1
            else: groups.append([i,i+1,(c,d,e)])
            break
        else: raise ArithmeticError(f"uncovered nominal cell {i}")
    check(roots==set(PEAKS),"equality set")
    check(all(gap(t,F(0))==F(1,25) for t in roots),"attainment")
    return dict(N=N,possible_equality=sorted(roots),pieces=groups)

def outer_cover(r,bound):
    # All centers in [i/N,(i+1)/N] share an interval of possible true t.
    # Its endpoint images suffice for an upper bound on separation.
    N=50000
    k=int(N*r)
    check(F(k,N)==r and (N*LEFT).denominator==(N*RIGHT).denominator==1,"mesh")
    limit=bound*N*N
    check(limit.denominator==1,"limit mesh")
    limit=int(limit)
    runs=[]
    i=k
    while i<N-k:
        if i==int(N*LEFT):
            i=int(N*RIGHT)
        end=min(N-k,int(N*LEFT) if i<int(N*LEFT) else N-k)
        # Greedily cover a block with a fixed pair. Halve if needed.
        size=min(end-i,2*k,500)
        while size:
            lo,hi=i+size-k,i+k
            a2,b2=lo*lo,hi*hi
            values=[]
            for c,d,e in X:
                a=c*N*N+d*lo*N+e*a2
                b=c*N*N+d*hi*N+e*b2
                values.append((min(a,b),max(a,b),(c,d,e)))
            values.sort()
            dist,p,q=min((v[0]-u[1],u[2],v[2]) for u,v in zip(values,values[1:]))
            if dist<=limit:
                runs.append((i,i+size,p,q))
                i+=size
                break
            size//=2
        else: raise ArithmeticError(f"uncovered robust cell {i}/{N}")
    return dict(N=N,radius=r,upper_bound=bound,pieces=runs)

def P(l,h):
    return 1-2*h-2*h*h+l*l

def Q(l):
    return -1+l+4*l*l

def bracket(fn):
    a,b=F(39,100),F(41,100)
    check(fn(a)<0<fn(b),"root bracket")
    for _ in range(60):
        m=(a+b)/2
        if fn(m)<0: a=m
        else: b=m
    return a,b

def certificate(target=None):
    # For the fixed radius solve P=Q. Otherwise solve Q=target, P=target.
    if target is None:
        L=bracket(lambda x:Q(x)-P(x,x+2*R))
        H=tuple(x+2*R for x in L)
        G=tuple(map(Q,L))
    else:
        L=bracket(lambda x:Q(x)-target)
        H=(bracket(lambda x:target-P(L[0],x))[0],
           bracket(lambda x:target-P(L[1],x))[1])
        G=(target,target)
    T=((L[0]+H[0])/2,(L[1]+H[1])/2)
    B=((H[0]-L[1])/2,(H[1]-L[0])/2)
    check(F(39,100)<L[0]<L[1]<H[0]<H[1]<F(41,100),"monotone window")
    check(LEFT<T[0]<T[1]<RIGHT,"central window")
    check(P(LEFT,LEFT)>0 and P(RIGHT,RIGHT)>0 and Q(LEFT)>0,"pair order")
    if target is None: check(G[0]>ODD,"even margin")
    elif target==ODD: check(R<B[0] and B[1]<R0,"joint radius")
    else: check(R0<B[0] and B[1]<F(1,100),"collision radius")
    # Coefficients of 1, l, l^2, h, h^2 for extrema of the 125 quadratics.
    def ends(p):
        c,d,e=p
        s0=39*e+50*d
        s1=41*e+50*d
        check(s0*s1>0 or d==e==0,"interior vertex")
        u,v=(c,d,e,0,0),(c,0,0,d,e)
        return (u,v) if s0>=0 else (v,u)
    ranges=[(F(1),F(1)),L,tuple(x*x for x in L),H,tuple(x*x for x in H)]
    def lower(coeffs):
        return sum(min(a*k,b*k) for k,(a,b) in zip(coeffs,ranges))
    order=sorted(X,key=lambda p:ev(p,F(2,5)))
    contacts=Counter()
    margin=F(100)
    for p,q in combinations(order,2):
        vec=tuple(b-a for a,b in zip(ends(p)[1],ends(q)[0]))
        if vec==(1,0,1,-2,-2): contacts["P"]+=1
        elif vec==(-1,1,4,0,0): contacts["Q"]+=1
        else:
            margin=min(margin,lower(vec)-G[1])
            check(margin>0,"unresolved pair")
            contacts["strict"]+=1
    check(contacts==dict(P=8,Q=16,strict=7726),"contact count")
    return dict(center=T,radius=B,gap=G,lower_position=L,upper_position=H,
                contacts=dict(contacts),other_margin_lower=margin,
                approximate={k:format(float(sum(v)/2),'.14f') for k,v in
                             [('center',T),('radius',B),('gap',G)]})

def main():
    proof={"nominal":nominal_cover(),"outer_fixed":outer_cover(R,F(15,1000)),
           "outer_collision":outer_cover(R0,F(0))}
    result={"fixed":certificate(),"joint":certificate(ODD),"collision":certificate(F(0))}
    # Recompute the odd gap directly from the 002 observables.
    odd=[(F(1,16*a),F(-b,16*a*a),F(6*b*b-5*a*f,32*a**4)) for a,b,f in X if a]
    check(min(max(abs(a-b) for a,b in zip(p,q)) for p,q in combinations(odd,2))==ODD,"odd gap")
    result["odd_gap"]=ODD
    result["pieces"]={k:len(v["pieces"]) for k,v in proof.items()}
    result["slider"]={}
    for r in (F(0),R,F(1,100)):
        row={i:gap(F(i,100),r) for i in range(101) if r<=F(i,100)<=1-r}
        best=max(row.values())
        result["slider"][str(r)]=dict(best=best,winners=[i for i,v in row.items() if v==best and v>0],
            full_joint_count=sum(v>=ODD for v in row.values()),positive_count=sum(v>0 for v in row.values()),
            examples={i:row[i] for i in [20,40,41,60,80]})
    check(result["slider"]["0"]["winners"]==[20,40,60,80],"exact slider")
    check(result["slider"]["1/200"]["winners"]==[40],"uncertain slider")
    check(result["slider"]["1/100"]["best"]==0,"failed grid")
    return result,proof

if __name__=="__main__":
    import sys
    data,covers=main()
    print(json.dumps(covers if "--covers" in sys.argv else data,indent=2,default=str))
