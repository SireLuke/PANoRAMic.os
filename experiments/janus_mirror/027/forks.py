"""Identical handoff, incompatible origins, and the value of one independent record."""
from math import prod
import json,sys
from pathlib import Path
from event import L,CAP,pack,unpack,windows,offsets,move
from relay import inspect,tags,roll


def fork(ids):
    # Two responses from each original triplet. First 15 are disputed.
    ps=tuple(p for i,p in enumerate(tags()[:24]) if i%3!=2)
    a=pack(ids)
    d=prod(ps[:13])
    # Search the integer envelope, preferring equal counts where possible.
    start=offsets(L,CAP)[len(ids)]//d
    for j in range(start,start+500):
        b=(a%d)+j*d
        alt=unpack(b)
        if not alt or b==a or pack(alt)!=b:
            continue
        assert all(a%p==b%p for p in ps[:13])
        assert all(a%p!=b%p for p in ps[13:])
        common=tuple((p,(b if i==14 else a)%p) for i,p in enumerate(ps[:15]))
        answers=inspect(common)
        if set(answers)=={a,b}:
            assert answers[a]==ps[14] and answers[b]==ps[13]
            return ps,a,b,common
    raise AssertionError('missing twin')


def from_branch(x):
    # Same public next-cohort tags for either branch.
    return tuple((p,x%p) for p in tags()[24:48])


def check(t,ids):
    ps,a,b,rows=fork(ids)
    alt=unpack(b)
    extra=ps[-1]
    for x in (a,b):
        full=rows+((extra,x%extra),)
        assert list(inspect(full))==[x]
        assert all(sum(y!=k%p for p,y in rows)==1 for k in (a,b))
    # Duplicated reports are not additional origins.
    try:
        inspect(rows+rows[:1])
    except ValueError:
        pass
    else:
        raise AssertionError('duplicate treated as independent')
    # Both later cohorts are equally consistent if a choice is forced.
    # No later participant sees the original sixteen tags.
    for x in (a,b):
        state=from_branch(x)
        for step in range(2,10):
            state,_=roll(state,step,24)
        assert list(inspect(state[:16]))==[x]
    assert move(unpack(a),0,1)!=alt
    # A stale sixteen-word reply is algebraically valid. There is no
    # freshness input in inspect(). A two-error input can also pass.
    fake=rows+((extra,b%extra),)
    assert sum(w!=a%p for p,w in fake)==2
    assert list(inspect(fake))==[b]
    print(t,'counts',len(ids),len(alt),'joint candidates 2 -> 1, both continuations pass')
    return dict(start=t,tags=ps,dispute=[w for p,w in rows],original=str(a),
                alternative=str(b),shape=list(unpack(a)),other=list(alt),
                extra=[a%extra,b%extra])


if __name__=='__main__':
    data=[check(t,ids) for t,ids in windows()]
    assert sum(len(r['shape'])==len(r['other']) for r in data)==5
    print('eight disputes, five equal-count pairs, sixteen branch continuations')
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(data,indent=1)+'\n')
