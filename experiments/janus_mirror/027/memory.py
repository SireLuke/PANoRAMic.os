"""Carry the disputed transcript itself. Original tag order is public metadata."""
from math import comb,prod
from functools import lru_cache
from pathlib import Path
import json
from event import L,CAP
from relay import inspect,tags,merge

MAX=1<<360


def lower():
    # Each dihedral orbit has at most 2L labeled representatives.
    m=(comb(L,CAP)+2*L-1)//(2*L)
    bins=1<<(13*24)
    # lower bound on the number of lists, rounded upward
    lower=(m*m-bins*m+210*bins-1)//(210*bins)
    assert 1<<(14*24)<lower<=1<<(14*25)
    print('list lower bound bit length',lower.bit_length(),'at least 25 payload bits per observer')
    print('360-bit transcript bound',prod(tags(26)[:14])>=MAX,'26-bit slot sufficient')
    assert prod(tags(26)[:14])>=MAX


def encode(words):
    assert len(words)==15 and all(0<=w<1<<24 for w in words)
    return sum(w<<(24*i) for i,w in enumerate(words))


def extract(x):
    return [(x>>(24*i))%2**24 for i in range(15)]


def restore(rows):
    assert len(rows)==len(set(p for p,r in rows))==16
    assert all(0<=w<1<<26 and p in registry() for p,w in rows)
    z,modulus=merge(rows)
    choices={z%(modulus//p) for p,r in rows}
    choices={x for x in choices if x<MAX and sum(x%p!=w for p,w in rows)<=1}
    if len(choices)!=1:
        raise ValueError('unresolved transcript')
    return next(iter(choices))


@lru_cache(None)
def registry():
    return frozenset(tags(26))


def carry(words,rounds=32):
    # Only these fifteen disputed words enter the successor archive.
    seed=encode(words)
    state=[(p,seed%p) for p in tags(26)[:24]]
    del seed,words
    for g in range(1,rounds+1):
        new=[]
        for j,p in enumerate(tags(26)[24*g:24*(g+1)]):
            rows=[row for i,row in enumerate(state) if i%3!=(j+g+i//3)%3]
            bad=(g+3*j)%16
            q,w=rows[bad]
            rows[bad]=(q,w^1)
            x=restore(rows)
            new.append((p,x%p))
        assert len(new)==24
        state=new
    return extract(restore(state[:16]))


def main():
    lower()
    for row in json.loads(Path('disputes.json').read_text()):
        labels=row['tags']
        recovered=carry(row['dispute'])
        assert recovered==row['dispute']
        old=list(zip(labels[:15],recovered))
        a,b=int(row['original']),int(row['alternative'])
        assert set(inspect(old))=={a,b}
        for x,w in zip((a,b),row['extra']):
            assert list(inspect(old+[(labels[-1],w)]))==[x]
        print(row['start'],'32 replacements, both histories retained, either late observation resolves')
    print('successor transfers',8*32*24,'late resolutions tested',16)


if __name__=='__main__':
    main()
