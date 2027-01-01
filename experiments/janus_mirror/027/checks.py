"""Exhaustive small receiver and concrete trust-boundary controls."""
from itertools import product
from collections import Counter
from math import prod
from event import offsets, pack, unpack, windows
from relay import tags, merge, inspect, boot, roll


def tiny():
    ps=(5,7,11,13)
    lim=offsets(5,3)[-1]
    assert lim<prod(ps[:2])
    valid=[x for x in range(lim) if unpack(x,5,3) is not None]
    for n in (3,4):
        states=Counter()
        for words in product(*(range(p) for p in ps[:n])):
            rows=list(zip(ps,words))
            direct={x for x in valid if sum(x%p!=r for p,r in rows)<=1}
            a,b=merge(rows)
            via={a%(b//p) for p,r in rows}
            via={x for x in via if unpack(x,5,3) is not None}
            assert direct==via
            states[len(via)]+=1
        assert n==3 or max(states)==1
        print(n,'small tags, exhaustive',sum(states.values()),'by list length',dict(sorted(states.items())))


def controls():
    (_,a),(_,b)=list(windows())[:2]
    old,new=boot(a),boot(b)
    assert [pack(a)]==list(inspect(old[:16]))!=list(inspect(new[:16]))
    # A stale snapshot given to a successor remains self-consistent.
    later,_=roll(old,1,24)
    assert list(inspect(later[:16]))==[pack(a)]
    assert pack(a)!=pack(b)
    for bad in (old[:14],old[:15]+old[:1],old[:15]+((1,0),),
                old[:15]+((old[15][0],1<<24),)):
        try:
            inspect(bad)
        except ValueError:
            continue
        raise AssertionError('invalid input accepted')
    for i in range(16):
        rows=list(old[:16])
        p=rows[i][0]
        rows[i]=(p,p)
        assert inspect(rows)=={pack(a):p}
        q=rows[i-1][0]
        rows[i-1]=(q,q)
        assert inspect(rows)=={}
    print('replayed stale cohort accepted, 4 malformed sets rejected')
    print('16 out-of-residue single words corrected, 16 double violations rejected')
    for bits in (24,26):
        minimum=prod(tags(bits)[:14])
        print(bits,'bit minimum product',minimum)


if __name__=='__main__':
    tiny()
    controls()
