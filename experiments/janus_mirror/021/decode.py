"""Bound X under one arbitrary round. Never remove a candidate by majority vote."""
from itertools import combinations
from fractions import Fraction as F
import numpy as np
from panel import N,K,block
import nine
import ten


def votes(rows):
    masks = []
    for p in (0,2,4):
        for a,b in combinations(range(6,10),2):
            ids = (p,p+1,a,b)
            masks.append((ids,ten.estimator(rows,ids).flatten()))
    return masks


def outer(values,masks,eps):
    # Values are twice the estimates. Intervals are in twice-X units.
    intervals = []
    for omit in range(10):
        kept = [int(y) for y,(ids,_) in zip(values,masks) if omit not in ids]
        lo,hi = max(kept)-8*eps,min(kept)+8*eps
        if lo<=hi:
            intervals.append((lo,hi))
    if not intervals:
        return None
    lower,upper = min(a for a,b in intervals),max(b for a,b in intervals)
    assert upper-lower<=16*eps
    return lower,upper


def main():
    rng = np.random.default_rng(21010)
    r9,r10 = nine.design(),ten.design()
    A = np.vstack([block(r) for r in r9])
    B = np.vstack([block(r) for r in r10])
    masks = votes(r10)
    W = np.vstack([w for _,w in masks])
    med = np.vstack([nine.weights(g).flatten() for g in range(3)])
    for eps in (0,1):
        err9 = err10 = 0
        signs = [0,0,0]
        for trial in range(3600):
            params = rng.integers(-10,11,K)
            target = int(params[-1])
            def sample(M,n):
                y = (M@params).reshape(n,N)+rng.integers(-50,51,(n,1))
                y += eps*rng.choice([-1,1],(n,N))
                y[trial%n] = rng.integers(-10000,10001,N)
                return y
            estimates = (med*sample(A,9).reshape(3,-1)).sum(axis=1)
            err9 = max(err9,abs(int(sorted(estimates)[1])-2*target))
            vals = W@sample(B,10).flatten()
            lo,hi = outer(vals,masks,eps)
            assert lo<=2*target<=hi
            err10 = max(err10,abs(lo+hi-4*target))
            verdict = 0 if lo>0 else 1 if hi<0 else 2
            assert verdict==2 or (target>0 if verdict==0 else target<0)
            signs[verdict] += 1
        assert err9<=10*eps and err10<=16*eps
        print('radius',eps,'trials per design',trial+1,'max errors nine ten',F(err9,2),F(err10,4))
        print('ten positive negative unresolved',*signs)
    assert outer([0]*18,masks,1)==(-8,8)
    # Two large failures in separate joint pairs can leave no possible omission.
    bad = np.zeros((10,N),dtype=int)
    bad[0,0],bad[2,0] = 100,-100
    assert outer(W@bad.flatten(),masks,1) is None
    print('all zero reports, outer interval [-4,4] at unit radius')
    print('two conflicting joint failures, no surviving interval')


if __name__=='__main__':
    main()
