"""Rational interpolation bounds for the fixed 19-tick design."""
from itertools import combinations
from fractions import Fraction as Q
from functools import lru_cache
from scan import design,invert,ROBUST,KEYS,dot

D=design(ROBUST)
ids=[[k for k,r in enumerate(D) if r[i*4]] for i in range(3)]


@lru_cache(None)
def fit(i,group):
    return invert([D[t][i*4:i*4+4]+([D[t][-1]] if len(group)==5 else []) for t in group])


def sensitivity(skip,i,j):
    # Bound K_ij - d. Use five local rows, or four plus a separate d estimate.
    remaining=[[t for t in group if t not in skip] for group in ids]
    cost=lambda v:sum(map(abs,v))
    drift=best=None
    for k in range(3):
        for group in combinations(remaining[k],5):
            matrix=fit(k,group)
            if matrix is None:
                continue
            c=cost(matrix[4])
            drift=min(drift,c) if drift is not None else c
            if k==i:
                c=cost([x-y for x,y in zip(matrix[j+1],matrix[4])])
                best=c if best is None else min(best,c)
    assert drift is not None
    for group in combinations(remaining[i],4):
        v=fit(i,group)[j+1]
        c=cost(v)+abs(1+dot(v,[D[t][-1] for t in group]))*drift
        best=c if best is None else min(best,c)
    return best


# Candidate directions found with a numerical LP. All claims below use exact fractions.
WITNESSES=[
    '-31/9,-4/9,22/9,2/9,-1,52/3,-46/3,-3,-29/3,4/3,4,-2,-22/3',
    '-19/6,-1/6,13/6,1/12,1,-7/2,3/2,3,-119/2,25/2,67/4,-75/4,-13/2',
    '-31/9,-4/9,22/9,2/9,103/3,-70/3,-10,82/3,-29/3,4/3,4,-2,-22/3']


def twins(z,i):
    # Split any parameter difference into two legal one-private-channel worlds.
    a=z.copy()
    b=[Q(0)]*13
    l,_=[k for k in range(3) if k!=i]
    for j in range(1,4):
        a[4*l+j]=z[4*i+j]
        b[4*l+j]=a[4*l+j]-z[4*l+j]
    for t in [a,b]:
        assert all(sum(t[4*k+j]!=t[4*i+j] for k in range(3))<=1 for j in range(1,4))
    assert [x-y for x,y in zip(a,b)]==z
    return a,b


def main():
    from scan import effects
    for j in range(3):
        bound,i,skip=max((sensitivity(skip,i,j),i,skip) for i in range(3)
                         for skip in combinations(range(18),2))
        z=list(map(Q,WITNESSES[j].split(',')))
        assert max(abs(dot(row,z)) for h,row in enumerate(D) if h not in skip)<=1
        a,b=twins([2*x for x in z],i)
        ya,yb=[[dot(row,t) for row in D] for t in (a,b)]
        # Both worlds see the same transcript with one gross error each.
        y=[(p+q)/2 for p,q in zip(ya,yb)]
        y[skip[0]]=ya[skip[0]]
        y[skip[1]]=yb[skip[1]]
        for path in [ya,yb]:
            assert sum(abs(x-w)>1 for x,w in zip(path,y))<=1
        assert effects(a)[j]-effects(b)[j]==2*bound
        print(KEYS[j],'radius / epsilon',bound,'diameter',2*bound,
              'common channel',KEYS[i],'omissions 1-based',*(x+1 for x in skip))
    print('1377 interpolation bounds, three exact attaining pairs PASS')


if __name__=='__main__':
    main()
