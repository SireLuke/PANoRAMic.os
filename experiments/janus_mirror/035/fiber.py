"""The A(7,2,4) map. Zero-based column indices. Exact rational certificates."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import prod

W=(1,-6,15,-20,15,-6,1)
T=range(7)
PAIRS=list(combinations(T,2))


def moment(row,d):
    return sum(y*i**d for i,y in enumerate(row))


def lift(a,b,d=0):
    return [[1+a*w for w in W],[i+int(i==3)*d+b*w for i,w in enumerate(W)]]


def image(C):
    return [[moment(row,k) for k in range(6)] for row in C]


def minors(C):
    x,y=C
    return {(i,j):x[i]*y[j]-x[j]*y[i] for i,j in PAIRS}


def inequalities(d):
    y=lift(0,0,d)[1]
    return {(i,j):(y[j]-y[i],y[j]*W[i]-y[i]*W[j],W[j]-W[i]) for i,j in PAIRS}


def cross(h,k):
    c,a,b=h
    f,r,s=k
    return a*s-b*r,b*f-c*s,c*r-a*f


def dot(h,z):
    return sum(a*b for a,b in zip(h,z,strict=True))


def vertices(d):
    h=inequalities(d)
    found=set()
    for row,col in combinations(h.values(),2):
        w,x,y=cross(row,col)
        if not w:
            continue
        if all(dot(f,(w,x,y))*w>=0 for f in h.values()):
            found.add((Q(x,w),Q(y,w)))
    return sorted(found)


def diamond(u,v):
    D=3-u-v
    a=Q(4*(u+v)-5,60*D)
    return a,3*a+Q(v-u,15*D)


def inverse(a,b):
    L=minors(lift(a,b))
    den=8+120*a
    assert den==5*L[4,5]+3*L[3,4]==5*L[1,2]+3*L[2,3]
    return 5*L[4,5]/den,5*L[1,2]/den


def controls():
    # Z rows (1,i,...,i^5). Ordered maximal minors are Vandermonde.
    for I in combinations(T,6):
        assert prod(j-i for i,j in combinations(I,2))>0
    assert [moment(W,d) for d in T]==[0]*6+[720]
    C0=lift(0,0)
    assert min(minors(C0).values())>0
    print('positive 6x6 minors 7, null moments 0..5, sixth moment 720')
    corners=[diamond(Q(u),Q(v)) for u,v in ((0,0),(1,0),(1,1),(0,1))]
    assert sorted(corners)==vertices(0)
    print('square corners mapped to',*(f'({a},{b})' for a,b in corners))
    exact=interior=0
    for i,j in product(range(33),repeat=2):
        u,v=Q(i,32),Q(j,32)
        a,b=diamond(u,v)
        C=lift(a,b)
        L=minors(C)
        assert image(C)==image(C0)
        assert min(L.values())>=0
        interior+=min(L.values())>0
        D=3-u-v
        assert D*L[1,2]==14*v/5 and D*L[4,5]==14*u/5
        assert D*L[2,3]==14*(1-v)/3 and D*L[3,4]==14*(1-u)/3
        assert inverse(a,b)==(u,v)
        if min(L.values())>0:
            jac=Q(7,450*D**3)
            poly=784*(8+120*a)/(L[1,2]*L[4,5]*L[2,3]*L[3,4])
            assert poly*jac==1/(u*v*(1-u)*(1-v))
        assert tuple((moment(row,6)-moment(ref,6))/720 for row,ref in zip(C,C0))==(a,b)
        exact+=1
    assert interior==31**2
    print('equal image, positivity, projective inverse, sixth-moment recovery',exact,'points,',interior,'strict with form pullback')


def pentagon():
    # For all 0<d<1 certify five successive vertices. Signed homogeneous
    # coordinates and slacks are polynomials of degree at most two.
    cycle=[(1,2),(3,4),(0,1),(2,3),(4,5)]
    count=0
    for i,j in zip(cycle[-1:]+cycle[:-1],cycle):
        def evaluate(d):
            H=inequalities(d)
            z=cross(H[i],H[j])
            return [z[0]]+[dot(row,z) for row in H.values()]
        start,mid,end=map(evaluate,(Q(0),Q(1,2),Q(1)))
        sign=1 if mid[0]>0 else -1
        for k,(p,q,r) in enumerate(zip(start,mid,end)):
            coeff=[sign*p,sign*(2*q-Q(p+r,2)),sign*r]
            assert min(coeff)>=0
            assert (max(coeff)==0)==(k>0 and PAIRS[k-1] in (i,j))
            if not k:
                assert min(coeff)>0
            count+=1
    print('pentagon for every 0 < delta < 1, Bernstein triples checked',count)
    for d in (Q(-1,100),Q(0),Q(1,10**8),Q(1,100),Q(1,2),Q(99,100)):
        found=vertices(d)
        assert len(found)==(4 if not d else 5)
        for a,b in found:
            assert min(minors(lift(a,b,d)).values())==0
            assert image(lift(a,b,d))==image(lift(0,0,d))
        print('delta',d,'vertices',len(found))


if __name__=='__main__':
    controls()
    pentagon()
