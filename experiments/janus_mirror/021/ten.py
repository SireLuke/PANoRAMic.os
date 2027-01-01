"""Four interchangeable away layouts plus three matched joint reversals."""
from itertools import combinations
import numpy as np
from panel import N,K,assembled,block,exact_rank,read
from paired import contrast


def design():
    old = read()
    joint = [dict(old[i],sign=s,kind='joint') for i in (0,3,6) for s in (1,-1)]
    away = []
    for k in range(4):
        site = [4] + [k^j for j in range(4)] + list(range(5,N))
        away.append(dict(line=old[1]['line'],site=site,sign=1,kind='away'))
    return joint+away


def estimator(rows,ids):
    p = next(i for i in (0,2,4) if i in ids and i+1 in ids)
    a,b = [t for t in ids if t>=6][:2]
    ref = (a-6)^(b-6)
    # Twice the desired estimate. Both away visits use the positive source.
    w = np.zeros((10,N),dtype=int)
    for i,s in ((p,1),(p+1,-1),(a,-1),(b,-1)):
        w[i] = s*contrast(rows[i],ref)
    return w


def main():
    rows = design()
    assert all(sorted(r['site'])==sorted(r['line'])==list(range(N)) for r in rows)
    for r in rows[6:]:
        print('away, first five sites',*r['site'][:5])
    A = np.vstack([block(r) for r in rows])
    target = np.zeros(K,dtype=int)
    target[-1]=2
    ranks = []
    for ids in combinations(range(10),8):
        w = estimator(rows,ids)
        assert all(not w[i].any() for i in range(10) if i not in ids)
        assert np.all(w.sum(axis=1)==0) and abs(w).sum()==8
        assert np.array_equal(w.flatten()@A,target)
        ranks.append(exact_rank(assembled(rows,ids)))
    print('eight-round subpanels',len(ranks),'min max exact rank',min(ranks),max(ranks))
    print('all',len(ranks),'signed coefficient contrasts have absolute weight sum 4')
    assert min(ranks)==K
    # A bad away visit can affect half the contrasts. Use the intersection
    # for each possible bad round, then retain all surviving intervals.
    for broken in range(10):
        unaffected = 0
        for p in (0,2,4):
            for a,b in combinations(range(6,10),2):
                ids = (p,p+1,a,b)
                w = estimator(rows,ids)
                assert np.array_equal(w.flatten()@A,target)
                unaffected += broken not in ids
        print('bad',broken,'unaffected estimates',unaffected,'of 18')


if __name__=='__main__':
    main()
