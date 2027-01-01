"""Feedback extension. Charge excess mismatches to the whole-round fault budget."""
from collections import Counter
from itertools import combinations
from feedback import TASKS
from mirror import command, witness, decode, show
from observers import taps
from census import margins


def run(read, f, h):
    cap=4*(2*f+1)+h
    hits=[]
    misses=[]
    counts=[0]*4
    for i in range(1,cap+1):
        j=counts.index(min(counts))
        r=TASKS[j]
        votes,y=read(i,r)
        s=witness(votes)
        if s==command(*r):
            hits.append((i,(*r,s,y)))
            counts[j]+=1
        else:
            misses.append((i,(*r,s,y)))
        left=f-max(0,len(misses)-h)
        if left<0:
            return hits,misses,None
        if min(counts)>=2*left+1:
            return hits,misses,left
    raise AssertionError('cap proof violated')


def check(f,h,bad,flips,blank=False):
    def read(i,r):
        sign=command(*r)
        a,b,m=r
        if i in bad:
            return [taps(0 if blank else -sign)]*3,90
        if i in flips:
            sign=-sign
        return [taps(-sign),taps(sign),taps(sign)],3*a+4*b+7*a*b+2*m+sign*3+(i%3-1)
    hits,misses,left=run(read,f,h)
    assert left is not None
    rows=[r for i,r in hits]
    assert margins([r[:4] for r in rows])[0]>=2*left+1
    return len(hits)+len(misses),left,rows


def main():
    # All admitted hit/miss strings up to the cap. A mismatch above h
    # must be paid for by one whole-round fault. Lies on hits cannot
    # change the stopping decision and are covered by the deletion bound.
    for f,h in [(1,0),(1,1),(1,2),(2,2),(3,1)]:
        cap=4*(2*f+1)+h
        counts=Counter()
        for n in range(h+f+1):
            for misses in combinations(range(1,cap+1),n):
                t,left,rows=check(f,h,misses[h:],misses[:h])
                counts[t]+=1
        assert max(counts)==cap
        print('f h',f,h,'padded binary scripts',sum(counts.values()),'stops',sorted(counts.items()))
    # A bad round that looks like a hit. Unused budget must protect it.
    for reported in (-1,0,1):
        def read(i,r):
            a,b,m=r
            sign=command(*r)
            if i==7:
                return [taps(sign*reported)]*3,-100
            if i in (2,10):
                sign=-sign
            return [taps(sign)]*3,3*a-4*b+2*m+sign*3
        hits,misses,left=run(read,1,2)
        out,_=decode([r for i,r in hits],1,left)
        assert any(l<=3<=u for l,u in out) and out[-1][1]-out[0][0]<=2
        print('relative vote',reported,'misses',[i for i,r in misses],
              'remaining budget',left,'kept',len(hits),'response',show(out))
    assert run(lambda i,r: ([taps(0)]*3,0),1,2)[2] is None
    print('four blanks: model rejected')


if __name__=='__main__':
    main()
