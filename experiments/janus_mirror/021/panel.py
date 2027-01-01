"""Build a 24-device intervention schedule and check exact identifiability."""
from itertools import combinations
from random import Random
import json
from pathlib import Path
import numpy as np
from sympy import Matrix

N = 24
K = 3*(N-1)+2
IDENTITY = list(range(N))
ROOT = Path(__file__).resolve().parent


def schedule():
    rng = Random(210024)
    rounds = []
    for kind in 'PAJPAJPAJ':
        if not rounds:
            line,site = IDENTITY.copy(),IDENTITY.copy()
        else:
            site = IDENTITY.copy()
            if kind=='A':
                while site[0]==0:
                    rng.shuffle(site)
            else:
                site[1:] = rng.sample(site[1:],N-1)
            line = IDENTITY.copy()
            while line[0]==0 or line.index(0)==site.index(0):
                rng.shuffle(line)
        rounds.append(dict(kind=kind,sign=-1 if kind=='J' else 1,line=line,site=site))
    return rounds


def read():
    return json.loads((ROOT/'schedule.json').read_text())


def block(r):
    # Effect values at index 23 are fixed to zero by convention.
    a = np.zeros((N,K),dtype=int)
    for i,(p,q) in enumerate(zip(r['line'],r['site'])):
        for j,k in enumerate((i,p,q)):
            if k<N-1:
                a[i,j*(N-1)+k] = r['sign'] if j==2 else 1
        if i==q==0:
            a[i,-2:] = [1,r['sign']]
    return a


def centered(r):
    a = block(r)
    return a[:-1]-a[-1]


def assembled(rounds,ids):
    return np.vstack([centered(rounds[t]) for t in ids])


def exact_rank(mat):
    # Row space over the rationals, using SymPy's integer domain matrix.
    return Matrix(mat.tolist()).to_DM().rank()


def main():
    rows = schedule()
    assert read()==rows
    for r in rows:
        assert sorted(r['site'])==sorted(r['line'])==IDENTITY
        assert (r['site'][0]==0)==(r['kind']!='A')
        assert (r['sign']==-1)==(r['kind']=='J')
    print('order',''.join(r['kind'] for r in rows),'seed 210024')
    print('round device holding line 0, device at site 0')
    for i,r in enumerate(rows):
        print(i,r['line'].index(0),r['site'].index(0))
    ranks = []
    for ids in combinations(range(9),7):
        rank = exact_rank(assembled(rows,ids))
        ranks.append(rank)
        assert rank==K
    print('seven-round subpanels',len(ranks),'minimum and maximum exact rank',min(ranks),max(ranks))
    for missing in 'PAJ':
        ids = [i for i,r in enumerate(rows) if r['kind']!=missing]
        mat = assembled(rows,ids)
        witness = np.zeros(K,dtype=int)
        witness[[0,-2,-1]] = {'P':(0,1,1),'A':(1,-1,0),'J':(0,1,-1)}[missing]
        assert not (mat@witness).any()
        print('all',missing,'removed, exact rank',exact_rank(mat),'null device0 contact signed',*witness[[0,-2,-1]])
    for label,control in [('unchanged',[rows[0]]*9),
                          ('line tied to device',[dict(r,line=IDENTITY) for r in rows]),
                          ('no reversal',[dict(r,sign=1) for r in rows])]:
        print(label,'exact rank',exact_rank(assembled(control,range(9))))
    print('all rounds, contrast variables',K,'raw readings',N*len(rows))


if __name__=='__main__':
    main()
