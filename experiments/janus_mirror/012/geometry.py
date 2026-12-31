"""A/B/D. Reuse the versioned 011 measurement map. No signal values enter the selector."""
from itertools import combinations, permutations, product, islice
from pathlib import Path
from collections import Counter
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent/'011'
sys.path.insert(0, str(OLD))
from stress import take
from survey import pilot

def partner(octant, sign):
    x,y,z = octant>>2,(octant>>1)&1,octant&1
    return 4*(y^sign)+2*(x^sign)+z

def paired(pairs):
    return {tuple(sorted(n for i in selected for n in (3*i,3*partner(i,s)+1)))
            for s in (0,1) for selected in combinations(range(8),pairs)}

def exceptions():
    return {tuple(map(int,s.split()[1:])) for s in (OLD/'census.txt').read_text().splitlines()
            if s.startswith('Exception ')}

def act(ids,p):
    return tuple(sorted(int(p[i]) for i in ids))

def symmetries(misses):
    P = pilot['centers']
    rays = pilot['frame'](15,60)
    physical,labels = [],[]
    for perm in permutations(range(3)):
        for signs in product([-1,1],repeat=3):
            Q = np.eye(3)[list(perm)]*np.array(signs)[:,None]
            p = np.argmax(P@Q.T@P.T,axis=1)
            assert np.max(abs(P@Q.T-P[p]))<1e-10 and len(set(p))==24
            dist = np.linalg.norm((rays@Q.T)[:,:,None,:]-rays[p][:,None,:,:],axis=-1)
            if dist.min(axis=2).max()<1e-10:
                physical.append(p)
            if {act(c,p) for c in misses}==misses:
                labels.append(p)
    for group in (physical,labels):
        orbits = {frozenset(act(c,p) for p in group) for c in misses}
        assert set.union(*(set(o) for o in orbits))==misses
        print('Signed permutations',len(group),'orbits',len(orbits),
              'size histogram',sorted(Counter(map(len,orbits)).items()))
    assert (len(physical),len(labels))==(4,16)

def matrix(L,roll=0):
    return take(L,roll).reshape(24,2,-1)

def census3():
    X = matrix(3)
    predicted = paired(4)
    cases = combinations(range(24),8)
    counts = Counter()
    hits = set()
    minimum = 1.
    while batch:=list(islice(cases,2048)):
        s = np.linalg.svd(X[np.array(batch)].reshape(-1,16,15), compute_uv=False)
        r = (s>1e-9).sum(axis=1)
        counts.update(map(int,r))
        hits.update(batch[i] for i in np.flatnonzero(r<15))
        if (r==15).any():
            minimum = min(minimum,min(s[r==15,-1]))
    assert sum(counts.values())==735471 and predicted<=hits
    print('Degree 3, 8 sites',sorted(counts.items()),'predicted',len(predicted),
          'other misses',len(hits-predicted),'smallest passing sigma %.7g'%minimum)
    print('Other misses',sorted(hits-predicted))
    from witnesses import extra
    assert hits-predicted=={ids for ids,_ in extra()}
    return hits

def proof_checks():
    misses = paired(6)
    assert len(misses)==52 and misses==exceptions()
    symmetries(misses)
    for L,k in [(3,4),(4,6)]:
        X = matrix(L)
        ids = np.array(sorted(paired(k)))
        A = X[ids].reshape(len(ids),4*k,-1)
        ranks = np.linalg.matrix_rank(A,tol=1e-9)
        assert np.all(ranks==(14 if L==3 else 22))
        print('L',L,'paired sets',len(ids),'rank',int(ranks[0]))

if __name__=='__main__':
    proof_checks()
    census3()
