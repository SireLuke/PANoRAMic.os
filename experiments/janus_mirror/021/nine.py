"""Three different three-round groups for a radius-five estimator."""
from itertools import combinations
from random import Random
import numpy as np
from panel import N,K,IDENTITY,assembled,block,exact_rank,read


def design():
    rng = Random(21909)
    rows = []
    for g in range(3):
        k,m = 2*g+1,2*g+2
        for kind,sign in [('P',1),('J',-1),('A',1)]:
            # P and J hold k,m at sites k,m. A moves site 0 to k and k to m.
            site = IDENTITY.copy()
            if kind=='A':
                site[0],site[k],site[m] = m,0,k
            rest = [j for j in IDENTITY if j not in (0,k,m)]
            for j,v in zip(rest,rng.sample(rest,len(rest))):
                site[j]=v
            rows.append(dict(line=read()[3*g]['line'],site=site,sign=sign,kind=kind))
    return rows


def weights(g):
    k,m = 2*g+1,2*g+2
    w = np.zeros((3,N),dtype=int)
    w[0,[0,m]]=[1,-1]
    w[1,[0,k,m]]=[-1,2,-1]
    w[2,[k,m]]=[-2,2]
    return w


def main():
    rows = design()
    assert all(sorted(r['site'])==sorted(r['line'])==IDENTITY for r in rows)
    for g in range(3):
        mat = np.vstack([block(r) for r in rows[3*g:3*g+3]])
        w = weights(g)
        target = np.zeros(K,dtype=int)
        target[-1]=2
        assert np.array_equal(w.flatten()@mat,target)
        assert np.all(w.sum(axis=1)==0) and abs(w).sum()==10
    ranks = [exact_rank(assembled(rows,ids)) for ids in combinations(range(9),7)]
    print('nine redesigned, three contrasts of absolute weight sum 5')
    assert min(ranks)==K
    print('seven-round subpanels',len(ranks),'minimum and maximum rank',min(ranks),max(ranks))
    for s in (-1,1):
        for k in range(1,N):
            for t in (-1,1):
                # Joint visits, signed pair coefficient 5 and display k offset 2s.
                y = [2*s*int(i==k)+(s+t)*int(i==0)-s for i in IDENTITY]
                assert max(map(abs,y))==1
            y = [2*s*int(i==k)-4*s*int(i==k)+s for i in IDENTITY]
            assert max(map(abs,y))==1
    print('single remaining away visit, +/-5 lower witnesses',2*(N-1))


if __name__=='__main__':
    main()
