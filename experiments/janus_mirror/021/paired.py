"""Three four-round crossover blocks, with no trusted device or route."""
from itertools import combinations,product
from fractions import Fraction as F
from random import Random
import numpy as np
from panel import N,K,IDENTITY,assembled,block,exact_rank,read


def pairs():
    # Reuse the joint and away layouts of each triple. Reverse the source
    # holding the complete layout fixed. A block-specific reference site is allowed.
    rows = read()
    return [dict(rows[i],sign=s,kind=('joint' if rows[i]['site'][0]==0 else 'away'))
            for i in (0,1,3,4,6,7) for s in (1,-1)]


def contrast(r,ref=1):
    # Site 0 minus another site in that same round, in raw display units.
    w = np.zeros(N,dtype=int)
    w[r['site'].index(0)] = 1
    w[r['site'].index(ref)] = -1
    return w


def weights(group,ref=1):
    return np.vstack([s*contrast(r,ref) for r,s in zip(group,(1,-1,-1,1))])


def main():
    rows = pairs()
    groups = [rows[i:i+4] for i in range(0,12,4)]
    for group,ref in product(groups,range(1,N)):
        w = weights(group,ref)
        assert np.all(w.sum(axis=1)==0) and abs(w).sum()==8
        effect = w.flatten()@np.vstack([block(r) for r in group])
        target = np.zeros(K,dtype=int)
        target[-1] = 2
        assert np.array_equal(effect,target)
    print('exact four-round cancellations',len(groups)*(N-1),'coefficient gain 2, absolute weight sum 8')
    ranks = [exact_rank(assembled(rows,ids)) for ids in combinations(range(12),10)]
    assert min(ranks)==K
    print('ten-round subpanels',len(ranks),'min max exact rank',min(ranks),max(ranks))
    # Universal adversarial lower bound, all route/site permutations and either sign.
    # World + has S0=-2, X=4. World - is its negative. Common center is zero.
    for sign,device in product((-1,1),range(N)):
        value = sign*(-2+4*int(device==0))
        offset = -value//2
        x = [offset+value*int(j==device) for j in range(N)]
        assert set(x)=={-1,1}
    print('indistinguishable +/-4 worlds at unit radius, sign/device checks',2*N)
    rng = Random(210021)
    # Exact integer inputs. Each good reading has error at most one.
    maxerr = 0
    for trial in range(2400):
        params = np.array([rng.randrange(-30,31) for _ in range(K)])
        broken = trial%12
        estimates = []
        for g,group in enumerate(groups):
            reports = []
            for i,r in enumerate(group):
                y = block(r)@params + rng.randrange(-100,101)
                y += np.array([rng.choice([-1,1]) for _ in range(N)])
                if 4*g+i==broken:
                    y = np.array([rng.randrange(-10000,10001) for _ in range(N)])
                reports.append(y)
            estimates.append(int((weights(group)*np.array(reports)).sum()))
        twice_error = abs(sorted(estimates)[1]-2*int(params[-1]))
        assert twice_error<=8
        maxerr=max(maxerr,twice_error)
    print('single bad round trials',trial+1,'largest median error',F(maxerr,2))


if __name__=='__main__':
    main()
