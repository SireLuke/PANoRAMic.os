"""Spacetime grid and k=1 map. Integer knots correspond to u=i/n and v=j/n."""
from itertools import combinations,permutations,product
from fractions import Fraction as Q
from collections import Counter
from math import factorial


def sites(n):
    return list(product(range(1,n),repeat=2))


def history(p):
    return list(enumerate(p,1))


def answer(p,i,j):
    return sum(x<=i and y<=j for x,y in history(p))


def replies(p):
    return tuple(answer(p,i,j) for i,j in sites(len(p)))


def reconstruct(n,record):
    values=dict(zip(sites(n),record,strict=True))
    for i in range(n+1):
        values[n,i]=values[i,n]=i
        values[0,i]=values[i,0]=0
    return tuple(tuple(values[i,j]-values[i-1,j]-values[i,j-1]+values[i-1,j-1]
                       for j in range(1,n+1)) for i in range(1,n+1))


def mixed(F,i,j):
    return F[i-1][j-1]-F[i][j-1]-F[i-1][j]+F[i][j]


def identifiability(n):
    # An adjacent swap in a permutation panel singles out each threshold.
    for i,j in sites(n):
        rest=iter(v for v in range(1,n+1) if v not in (j,j+1))
        p=tuple(j if a==i else j+1 if a==i+1 else next(rest) for a in range(1,n+1))
        q=p[:i-1]+(j+1,j)+p[i+1:]
        delta=tuple(x-y for x,y in zip(replies(p),replies(q)))
        assert delta==tuple(int((a,b)==(i,j)) for a,b in sites(n))
    for p in permutations(range(1,n+1)):
        R=reconstruct(n,replies(p))
        assert all(R[i-1][j-1]==int(p[i-1]==j) for i,j in product(range(1,n+1),repeat=2))
    print('n',n,'panels recovered',factorial(n),'essential thresholds',(n-1)**2)


def known_question(n):
    # All binary questions on a single event, summed over the panel.
    census=Counter()
    for mask in range(1<<(n*n)):
        f=[[mask>>(n*i+j)&1 for j in range(n)] for i in range(n)]
        support=[(i,j) for i,j in sites(n) if mixed(f,i,j)]
        deadline=max((max(i,j) for i,j in support),default=0)
        if n==3:
            states=list(permutations(range(1,n+1)))
            for cutoff in range(n):
                groups={}
                for p in states:
                    key=tuple(answer(p,i,j) for i,j in sites(n) if max(i,j)<=cutoff)
                    groups.setdefault(key,set()).add(sum(f[x-1][y-1] for x,y in history(p)))
                assert all(len(g)==1 for g in groups.values())==(cutoff>=deadline)
        census[deadline]+=1
    print('n',n,'binary event predicates by earliest deadline in ticks',dict(sorted(census.items())))


def twin():
    p,q=(1,2,3,4),(1,3,2,4)
    assert [(i,j) for i,j in sites(4) if answer(p,i,j)!=answer(q,i,j)]==[(2,2)]
    for world in (p,q):
        (a,b),(c,d)=history(world)[1:3]
        interval=Q((c-a)*(d-b),16)
        print('panel',world,'interval squared',interval,'record at (2,2)',answer(world,2,2))
    # The two-point ensembles differ in separation, not in the centroid.
    assert sum(p)==sum(q)
    for i,j in product(range(1,33),repeat=2):
        time,space=Q(i+j,2),Q(i-j,2)
        assert time+abs(space)==max(i,j)
    print('return time identity 1024 sites PASS')


def square():
    # Columns in cyclic order 00,10,11,01. The 4 ordered 3x3 minors are +1.
    points=[(0,0),(1,0),(1,1),(0,1)]
    for (x,y),(a,b),(c,d) in combinations(points,3):
        assert (a-x)*(d-y)-(b-y)*(c-x)==1
    samples=0
    for i,j in product(range(1,20),repeat=2):
        u,v=Q(i,20),Q(j,20)
        lo,hi=max(0,u+v-1),min(u,v)
        for h in range(5):
            z=lo+(hi-lo)*h/4
            weights=(1-u-v+z,u-z,z,v-z)
            assert min(weights)>=0 and sum(weights)==1
            assert tuple(sum(w*b for w,b in zip(weights,col)) for col in zip(*points))==(u,v)
        # Rational canonical form coefficients. Avoid poles in individual terms.
        if u!=v and u+v!=1:
            form=1/(u*(1-u)*v*(1-v))
            assert form==1/((1-u)*v*(u-v))+1/(u*(1-v)*(v-u))
            assert form==1/(u*v*(1-u-v))+1/((1-u)*(1-v)*(u+v-1))
            samples+=1
    print('square positive minors 4, weights 1805, two triangulations',samples,'points PASS')


if __name__=='__main__':
    twin()
    square()
    for n in range(2,8):
        identifiability(n)
    known_question(3)
    known_question(4)
