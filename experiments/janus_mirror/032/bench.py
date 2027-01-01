"""Author's validation bench. Learners receive only a command list and an oracle."""
from itertools import product, permutations
from functools import lru_cache
from collections import Counter
from random import Random
import json,sys
from pathlib import Path
from machines import words,Machine,distinguish,bridge
from learn import future,align,repair,count

KEYS='cefr'
OTHER='klmn'
HIDDEN='frce'  # k means f, l means r, m means c, n means e
TRUE=''.join(OTHER[HIDDEN.index(t)] for t in KEYS)
DIRECT=(8,3,-2,4)
MASK=(3,3,3,3)


def apparatus(w,a,s,r,costs,offset=0):
    x=20
    b=0
    for k in w:
        x+=costs[KEYS.index(k)]
        if k=='c':
            b+=s
        if k=='e':
            b+=a+offset
        if k=='f':
            x+=b
        if k=='r':
            a+=r
    return x


def truth(a,s,r,costs):
    # Row state (one, A, B, endpoint).
    return Machine([1,a,0,20],{k:[
        [1,r*int(k=='r'),s*int(k=='c'),cost],
        [0,1,int(k=='e'),0],[0,0,1,int(k=='f')],[0,0,0,1]]
        for k,cost in zip(KEYS,costs)},[0,0,0,1])


def run(a,s,r,costs,seed):
    params=(a,s,r,costs)
    xset=set(); yset=set()
    @lru_cache(None)
    def ask(w):
        assert len(w)<=3
        xset.add(w)
        return apparatus(w,*params)
    @lru_cache(None)
    def remote(w):
        assert len(w)>=4
        raw=w.translate(str.maketrans(OTHER,HIDDEN))
        yset.add(raw)
        return apparatus(raw,*params)
    b,P,S=future(OTHER,remote)
    # Matcher sees only the learned machine and the short oracle.
    choices,history=align(KEYS,b,ask,3)
    translated=b.rename(dict(zip(KEYS,choices[0])))
    weights,student,labels,changes,span=repair(KEYS,translated,ask,3)
    T=bridge(student,translated)
    assert xset.isdisjoint(yset)
    # Independent all-length validation against a supplied realization.
    physical=truth(*params)
    assert distinguish(physical,student)[0] is None
    assert TRUE in choices
    expected=[]
    mismatch=[]
    for perm in permutations(OTHER):
        w,_=distinguish(physical,b.rename(dict(zip(KEYS,perm))))
        if w is None:
            expected.append(''.join(perm))
        else:
            mismatch.append(len(w))
    assert choices==expected
    assert len(b.start)==(4 if r else 3 if a or s else 2)
    # Held-out direct simulator checks. The learner sees no validation replies.
    rng=Random(seed)
    for i in range(64):
        w=''.join(rng.choices(KEYS,k=14+i))
        assert w not in xset|yset
        y=apparatus(w,*params)
        assert translated(w)==student(w)==y
        assert y==sum(v*count(w,t) for t,v in weights.items())
    return dict(parameters=params, rank=len(b.start), training=[len(xset),len(yset)],
                short=sorted(xset,key=lambda t:(len(t),t)), long_lengths=sorted(set(map(len,yset))),
                left=P,right=S,choices=choices,match=history,repairs=changes,weights=weights,
                states=labels,span=span,bridge=T,peer=b,wrong_lengths=dict(Counter(mismatch)))


def serialize(obj):
    from fractions import Fraction
    if isinstance(obj,Fraction):
        return int(obj) if obj.denominator==1 else str(obj)
    raise TypeError(str(obj))


def main():
    examples={}
    cases=[('continuation',3,2,4,DIRECT),('masked',3,2,4,MASK),('tie',2,2,4,MASK),
           ('symmetry',2,2,0,MASK),('silent',0,0,0,MASK)]
    for i,(name,*args) in enumerate(cases):
        d=run(*args,3200+i)
        examples[name]=d
        print(name,'training',d['training'],'rank',d['rank'],'maps',len(d['choices']))
        print('alignment',d['match'])
        print('repair',d['repairs'])
    ranks=Counter(); maps=Counter(); tests=Counter(); distinct=Counter()
    grid=[]
    for i,(a,s,r) in enumerate(product(range(-2,3),repeat=3)):
        d=run(a,s,r,MASK,3210+i)
        n=len(d['choices'])
        ranks[d['rank']]+=1; maps[n]+=1; tests[len(d['match'])]+=1
        distinct[len(d['short'])]+=1
        grid.append([a,s,r,d['rank'],n,len(d['match']),*d['training']])
    print('125 equal-cost systems. rank census',dict(sorted(ranks.items())))
    print('surviving dictionaries',dict(sorted(maps.items())))
    print('alignment queries',dict(sorted(tests.items())))
    print('total distinct short queries',dict(sorted(distinct.items())))
    print('125 x 24 = 3000 translation checks. 8000 held-out grid trials PASS')
    print('5 named runs x 64 = 320 further held-out trials PASS')
    if len(sys.argv)>1:
        folder=Path(sys.argv[1])
        (folder/'lesson.json').write_text(json.dumps(examples,indent=2,default=serialize)+'\n')
        (folder/'grid.csv').write_text('A,leak,rise,rank,translations,alignment,short,long\n'+
            ''.join(','.join(map(str,row))+'\n' for row in grid))


if __name__=='__main__':
    main()
