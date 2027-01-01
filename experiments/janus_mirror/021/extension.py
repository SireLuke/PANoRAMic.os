"""Contrast coverage for more than one arbitrary round, targeting X alone."""
from itertools import combinations
from math import comb
import numpy as np
from panel import N,K,IDENTITY,block
from paired import contrast
from nine import weights


def layout(kind,k=0):
    mapping = IDENTITY.copy()
    if kind=='A':
        mapping[0],mapping[1],mapping[2] = 2,0,1
    if kind=='swap':
        mapping = [16]+[j^k for j in range(16)]+list(range(17,N))
    return dict(line=IDENTITY,site=mapping,sign=-1 if kind=='J' else 1)


def main():
    P,J,A = [layout(k) for k in ('P','J','A')]
    goal = np.zeros(K,dtype=int)
    goal[-1]=2
    assert np.array_equal(weights(0).flatten()@np.vstack([block(r) for r in (P,J,A)]),goal)
    away = [layout('swap',k) for k in range(16)]
    comparisons = 0
    for a,b in combinations(range(16),2):
        ref = a^b
        mats = [P,J,away[a],away[b]]
        w = np.array([s*contrast(r,ref) for s,r in zip((1,-1,-1,-1),mats)])
        assert np.array_equal(w.flatten()@np.vstack(list(map(block,mats))),goal)
        assert abs(w).sum()==8 and not w.sum(axis=1).any()
        comparisons+=1
    print('16 away layouts, valid pair contrasts',comparisons)
    print('bad rounds, minimum rounds at radius 5, minimum at radius 4, removal sets covered at radius 4')
    for f in range(8):
        g = 2*f+1
        # Count deletions by joint visits removed. At most one intact
        # reversal pair is lost per joint deletion.
        count = 0
        for j in range(2*f+1):
            left_joint = g-j
            left_away = (g+1)-(2*f-j)
            assert left_joint>=1 and left_away>=2
            count += comb(2*g,j)*comb(g+1,2*f-j)
        assert count==comb(3*g+1,2*f)
        print(f,3*g,3*g+1,count)


if __name__=='__main__':
    main()
