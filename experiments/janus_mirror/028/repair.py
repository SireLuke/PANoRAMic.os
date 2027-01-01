"""Archived disputes, wrong consensus, new observations, and re-encoding."""
from pathlib import Path
from itertools import combinations
from collections import Counter
from math import prod
import sys,json
root=Path(__file__).resolve().parent.parent/'027'
sys.path.insert(0,str(root))
from event import unpack,pack
from relay import inspect,tags,roll
from ancestry import cover


def relay(x,start,rounds):
    state=tuple((p,x%p) for p in tags()[24*(start-1):24*start])
    for step in range(start,start+rounds):
        state,_=roll(state,step,24)
    assert all(w==x%p for p,w in state)
    return next(iter(inspect(state[:16])))


def judge(options,views):
    return {x for x in options if cover([f for f,p,r in views if x%p!=r])<=1}


def outside(a,b,keys):
    # A third canonical event agrees with A on the first two checks.
    d=prod(keys[:2])
    for j in range(10000):
        x=(a%d)+d*j
        if x not in (a,b) and unpack(x) is not None and x%keys[2]!=a%keys[2]:
            assert pack(unpack(x))==x
            return x
    raise ValueError('no outside example')


def trial(row,stats):
    a,b=int(row['original']),int(row['alternative'])
    ps=row['tags']
    saved=list(zip(ps[:15],row['dispute'],strict=True))
    options=set(inspect(saved))
    assert options=={a,b}
    keys=ps[13:16]
    assert all((a%p==b%p)==(i<13) for i,p in enumerate(ps))
    c=outside(a,b,keys)
    # Even error-free C can look like one error on A.
    fresh=[(1<<h,p,c%p) for h,p in enumerate(keys)]
    assert judge(options,fresh)=={a}
    assert list(inspect([(p,c%p) for p in ps]))==[c]
    stats['third']+=1
    for inherited,true in ((a,b),(b,a)):
        old=relay(inherited,1,8)
        assert old==inherited and old!=true
        # The old claim carries no guarantee of a correct source.
        assert judge(options,[])==options
        for i,j in combinations(keys,2):
            assert judge(options,[(1,i,old%i),(2,j,true%j)])==options
            stats['split']+=1
        # Vary the bad location over three discriminating acquisitions.
        for bad in range(3):
            views=[(1<<h,p,(old if h==bad else true)%p) for h,p in enumerate(keys)]
            answer=judge(options,views)
            assert answer=={true}
            stats['triplet']+=1
            # Same testimony, but the agreeing pair share a possible fault.
            shared=[(1 if h==bad else 2,p,r) for h,(_,p,r) in enumerate(views)]
            assert judge(options,shared)==options
            stats['shared']+=1
        repaired=relay(next(iter(answer)),10,8)
        assert repaired==true
        stats['worlds']+=1
        for bad in range(16):
            blind=[(p,(true%p)^int(h==bad)) for h,p in enumerate(ps)]
            assert set(inspect(blind))=={true}
            stats['full']+=1
    print(row['start'],'both truth assignments repaired, outside example',c)


def main():
    stats=Counter()
    for row in json.loads((root/'disputes.json').read_text()):
        trial(row,stats)
    print('wrong worlds corrected',stats['worlds'],'receiver calls',stats['worlds']*16*24)
    print('two-way splits unresolved',stats['split'],'triplets corrected',stats['triplet'],
          'shared pairs unresolved',stats['shared'])
    print('full family corrections',stats['full'],'out-of-pair failures',stats['third'])


if __name__=='__main__':
    main()
