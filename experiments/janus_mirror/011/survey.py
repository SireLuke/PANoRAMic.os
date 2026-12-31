"""Enumerate all minimum-size station sets for degree four. Run with one BLAS thread."""
import runpy
from itertools import combinations, islice
from math import comb
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
pilot = runpy.run_path(str(ROOT/'Janus-011-24POV.py'))
C = np.array([[1.,-1,0],[1,1,-2]]) / np.sqrt([[2],[6]])

def design(l, roll=60, radius=15):
    return pilot['design'](pilot['frame'](radius,roll),l).reshape(24,3,-1)

def survey():
    B = C @ design(4)[:,:,1:]
    sets = combinations(range(24),12)
    counts = np.zeros(25,dtype=int)
    best, worst = 0, np.inf
    near = []
    while group := list(islice(sets, 2048)):
        A = B[np.array(group)].reshape(-1,24,24)
        s = np.linalg.svd(A,compute_uv=False)
        rank = (s>1e-9).sum(axis=1)
        counts += np.bincount(rank,minlength=25)
        k = s[:,-1].argmax()
        if s[k,-1] > best:
            best, pick = s[k,-1],group[k]
        j = np.where(rank==24,s[:,-1],np.inf).argmin()
        if rank[j]==24 and s[j,-1]<worst:
            worst, weak = s[j,-1],group[j]
        near.extend(sum(1<<i for i in group[k]) for k in np.flatnonzero(s[:,-1]<1e-8))
    assert sum(counts)==comb(24,12)
    print('Rank histogram', {i:int(n) for i,n in enumerate(counts) if n})
    print('Strong example',pick,format(best,'.9g'))
    print('Weak full-rank example',weak,format(worst,'.9g'))
    print('Below 1e-8',len(near))
    assert counts[22]==52 and counts[24]==2704104 and len(near)==52
    for mask in near:
        print('Exception', ' '.join(str(i) for i in range(24) if mask & (1<<i)))
    bad = set(near)
    for size in range(13,25):
        # A singular superset must have all its one-station deletions singular.
        candidates = {m | (1<<i) for m in bad for i in range(24) if not m & (1<<i)}
        candidates = [m for m in candidates if all((m^(1<<i)) in bad for i in range(24) if m&(1<<i))]
        bad = {m for m in candidates if np.linalg.svd(B[[i for i in range(24) if m&(1<<i)]].reshape(-1,24),compute_uv=False)[-1]<1e-8}
        print('Size',size,'candidates',len(candidates),'below 1e-8',len(bad))
        if not bad: break
    assert size==13 and not bad

if __name__=='__main__':
    survey()
