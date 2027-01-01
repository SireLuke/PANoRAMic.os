"""Let the embedded mirror and its two checks schedule the next observation."""
from collections import Counter
from itertools import product,combinations
from mirror import design,command,witness,decode,show,robust
from observers import taps
from census import margins

TASKS=tuple(design((1,0,1,0)))


def acquire(read, f, h):
    """read(i, setting) -> three pilot streams and one blinded target reading."""
    n=2*f+1
    cap=4*n+h+f
    rows=[]
    hits=[]
    for task in TASKS:
        success=0
        while success<n:
            if len(rows)>=cap:
                return rows,hits,False
            streams,y=read(len(rows)+1,task)
            s=witness(streams)
            rows.append((*task,s,y))
            if s==command(*task):
                hits.append(len(rows))
                success+=1
    return rows,hits,True


def experiment(bad,wrong,flips,f,h):
    def observe(i,r):
        a,b,m=r
        expected=command(*r)
        s=-expected if i in flips else expected
        votes=[s]*3
        votes[i%3]=-s
        y=4*a-2*b+7*a*b+5*m+3*s+(i%3-1)
        if i==bad:
            votes=[wrong*expected]*3
            y=-90
        return [taps(z) for z in votes],y
    rows,hits,ok=acquire(observe,f,h)
    assert ok and len(hits)==4*(2*f+1)
    accepted=[rows[i-1][:4] for i in hits]
    assert margins(accepted)[0]>=2*f+1
    return rows,hits


def main():
    for h in (0,1,2):
        cap=13+h
        tally=Counter()
        for bad in range(1,cap+1):
            for wrong in (-1,0,1):
                for n in range(h+1):
                    for flips in combinations([i for i in range(1,cap+1) if i!=bad],n):
                        rows,hits=experiment(bad,wrong,flips,1,h)
                        tally[len(rows)]+=1
        assert max(tally)==cap
        print('h', h,'fixed optimum',4*(3+h),'adaptive cap',cap,
              'padded scripts',sum(tally.values()),'stop counts',sorted(tally.items()))
    for wrong in (-1,0,1):
        rows,hits=experiment(7,wrong,(2,10),1,2)
        keep=[rows[i-1] for i in hits]
        out,_=decode(keep,1,1)
        assert robust([r[:4] for r in keep],1)==1
        assert any(a<=3<=b for a,b in out) and out[-1][1]-out[0][0]<=2
        print('round 7 relative vote',wrong,'kept',hits,'response',show(out))
    # Deliberate violation of delivery budget. Stop with no certificate.
    _,_,ok=acquire(lambda i,r: ([taps(-command(*r))]*3,0),1,2)
    assert not ok
    print('persistent failed switch: timeout')


if __name__=='__main__':
    main()
