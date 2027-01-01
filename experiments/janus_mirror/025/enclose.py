"""Hardy sign enclosures and endpoint argument checks. Standard library only."""
from fractions import Fraction as F
from math import factorial
from intervals import I,C,S,P,PI,q,logn,root,theta,cis,up,B
import json,sys
from pathlib import Path

STARTS=(10,100,1000,10000,10060,10120,10180,10240)
GRID=768
D=84
assert 2**100<factorial(D+1)//13**(D+1)
COEF=[q(B[2*k]/factorial(2*k)) for k in range(1,23)]


def cutoff(t):
    return max(64,(t+46+2)//3)


def em(s,n,ns):
    # DLMF 25.2.9 with 22 corrections and N=n. The prefix excludes n.
    z=(s+(-1)).inv()*n+q(1)/2
    p=C(1)
    for j in range(43):
        p=p*(s+j)*(q(1)/n)
        if j%2==0:
            z=z+p*COEF[j//2]
    assert s.r.l>=S//2 and s.r.h<=2*S and s.i.mag()+46*S<=3*n*S
    # |s+j| <= 3n through j=44. Fourier bound and integral of x^(-sigma-45).
    error=up(4*n*S,44*(2**45))
    return (ns*z).widen(error)


def base(n,t):
    return cis(logn(n)*(-t))*(1/root(n))


def grid(start,steps,span):
    n=cutoff(start+span)
    assert steps<=4096
    dt=F(span,steps)
    re,im=[0]*(steps+1),[0]*(steps+1)
    for k in range(1,n):
        x,y=base(k,start).point()
        a,b=cis(logn(k)*(-dt)).point()
        for j in range(steps+1):
            re[j]+=x
            im[j]+=y
            x,y=(x*a-y*b)>>P,(x*b+y*a)>>P
    # Center error propagation justified in METHOD.md. 2^-90 per summand.
    err=n*(S>>90)
    ns=base(n,start)
    ratio=cis(logn(n)*(-dt)).point()
    x,y=ns.point()
    a,b=ratio
    result=[]
    for j in range(steps+1):
        t=start+j*dt
        s=C(F(1,2),t)
        term=C(I(x,x),I(y,y)).widen(S>>90)
        z=C(I(re[j],re[j]),I(im[j],im[j])).widen(err)+em(s,n,term)
        hardy=z*cis(theta(t))
        assert hardy.i.l<=0<=hardy.i.h
        assert hardy.r.l>0 or hardy.r.h<0,(t,hardy.r.l,hardy.r.h)
        result.append((hardy.r.l,hardy.r.h))
        x,y=(x*a-y*b)>>P,(x*b+y*a)>>P
    return result


def poly(coef,x):
    v=coef[-1]
    for k in range(len(coef)-2,-1,-1):
        v=v*x+coef[k]
    return v


def horizontal(t):
    # Coefficients of the prefix at 1/2+it+u for 0<=u<=1.5.
    n=cutoff(t)
    assert logn(n).h*3<26*S
    re,im=[0]*(D+1),[0]*(D+1)
    for k in range(1,n):
        a,b=base(k,t).point()
        assert logn(k).h-logn(k).l<S>>110
        l=-logn(k).mid()
        for j in range(D+1):
            re[j]+=a
            im[j]+=b
            a,b=(a*l)//(S*(j+1)),(b*l)//(S*(j+1))
    # Fixed-point recurrence error, before Taylor truncation.
    coeff=[C(I(x,x),I(y,y)).widen(n*(S>>92)) for x,y in zip(re,im)]
    expcoef=[q(1)]
    for j in range(1,D+1):
        expcoef.append(expcoef[-1]*(-logn(n))/j)
    last=base(n,t)
    tail=up(S*13**(D+1),factorial(D+1))

    # Translate the same interval polynomial to the center to limit wrapping.
    def shift(c):
        c=c[:]
        for j in range(len(c)-1):
            for i in range(len(c)-2,j-1,-1):
                c[i]=c[i]+c[i+1]*q(F(3,4))
        return c
    coeff=shift(coeff)
    expcoef=shift(expcoef)

    def evaluate(u):
        ns=last*poly(expcoef,u-F(3,4)).widen(tail)
        return poly(coeff,u-F(3,4)).widen(n*tail)+em(C(u+F(1,2),t),n,ns)

    stack=[(0,3*S//2,0)]
    leaves=depth=0
    while stack:
        a,b,d=stack.pop()
        z=evaluate(I(a,b))
        if z.r.l>0 or z.i.l>0 or z.i.h<0:
            leaves+=1
            depth=max(depth,d)
        else:
            assert d<30,('branch not excluded',t,a,b)
            m=(a+b)//2
            stack.extend([(a,m,d+1),(m,b,d+1)])
    z=evaluate(q(0))
    assert z.i.l>0 or z.i.h<0
    phase=theta(t)/PI+1
    box=phase+(I(0,S) if z.i.l>0 else I(-S,0))
    value=up(box.l,S)
    assert value==box.h//S
    return value,leaves,depth


def run(dest):
    output={}
    counts={}
    for t in sorted(set(STARTS)|{t+60 for t in STARTS}):
        counts[t],leaves,depth=horizontal(t)
        print('endpoint',t,'index',counts[t],'boxes',leaves,'depth',depth,flush=True)
    for start,steps,span in [(10,GRID,60),(100,GRID,60),(1000,GRID,60),(10000,5*GRID,300)]:
        data=grid(start,steps,span)
        for j in range(steps//GRID):
            t=start+60*j
            values=data[j*GRID:j*GRID+GRID+1]
            signs=''.join('+' if lo>0 else '-' for lo,hi in values)
            tally=sum(a!=b for a,b in zip(signs,signs[1:]))
            count=counts[t+60]-counts[t]
            width=max(b-a for a,b in values)
            gap=min(min(abs(a),abs(b)) for a,b in values)
            print('window',t,'changes / count',tally,count,'width upper in 1e-12',up(width*10**12,S),
                  'min |Z| lower in 1e-8',gap*10**8//S,flush=True)
            assert tally<=count and (count-tally)%2==0
            output[t]=dict(total=count,signs=signs)
    Path(dest).write_text(json.dumps(output,indent=1)+'\n')


if __name__=='__main__':
    run(sys.argv[1] if len(sys.argv)>1 else 'signs.json')
