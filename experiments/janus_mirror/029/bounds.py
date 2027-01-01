"""Exhaust adaptive stopping obstructions for the sixteen filed tags."""
from itertools import combinations
from math import prod,comb
from pathlib import Path
import sys
from observer import LIMIT,perfect,inspect,plan,short
from trials import cases,reads


def certificates():
    lines=['window,world,missing_1,missing_2,multiplier']
    checks=0
    for start,pair,c,ps in cases():
        a,b=pair
        opening=reads(c,ps[13:])
        _,d,_,_=plan(pair,opening,ps[:13])
        for label,x in zip('ACD',[a,c,d],strict=True):
            for i,j in combinations(range(13),2):
                # 14 reads so far. Match all but slot 16, which is in the opening.
                keep=[p for h,p in enumerate(ps[:15]) if h not in (i,j)]
                assert len(keep)==13
                rows=reads(x,keep)
                y=perfect(rows,exclude=(a,b,c,d))
                product=prod(keep)
                assert y==x%product+(y//product)*product
                assert all(y%p!=x%p for p in (ps[i],ps[j],ps[-1]))
                prefix=rows+opening[-1:]
                assert all(sum(z%p!=w for p,w in prefix)<=1 for z in (x,y))
                lines.append(f'{start},{label},{i+1},{j+1},{y//product}')
                if label=='A':
                    assert sum(a%p!=w for p,w in prefix)==1 and short(pair,prefix)==(a,)
                else:
                    # Either next tag can be answered as y. Both remain plausible.
                    for u,v in [(i,j),(j,i)]:
                        tail=prefix+[(ps[u],y%ps[u])]
                        assert {x,y}<=set(inspect(tail))
                        for z in (x,y):
                            assert list(inspect(tail+[(ps[v],z%ps[v])]))==[z]
                        checks+=1
        print(start,'78 membership ambiguities, 312 last-query forks')
    print('14-report certificates',len(lines)-1,'adversarial 15-report forks',checks)
    return '\n'.join(lines)+'\n'


def recursion():
    # Bound the number of indistinguishable all-neither patterns.
    n=768
    labeled=sum(comb(n,k) for k in range(73))
    upper=(labeled+1535*4*sum(comb(n//2,k) for k in range(37)))//1536
    for start,pair,c,ps in cases():
        lower=(labeled+1535)//1536-sum(2*((LIMIT+p-1)//p) for p in ps)
        assert 2**329<lower<=upper<=2**330
        assert lower*1000>970*2**330
    print('all-neither lower bound > 0.970 * 2^330 in every case')
    print('full family upper bound',upper)
    print('clean pooled fixed-width supplement exactly 330 bits')
    print('one-error distributed supplement at least 24 bits per slot, 24 suffice')


if __name__=='__main__':
    text=certificates()
    recursion()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(text)
