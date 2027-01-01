"""Relative signs, sampling density, shared and private queues. No value magnitudes."""
from math import log, pi, ceil
from pathlib import Path
import json

G=768


def grid(n):
    assert 1<=n<=G
    return [(i*G+n//2)//n for i in range(n+1)]


def count(s,points):
    return sum(s[i]!=s[j] for i,j in zip(points,points[1:]))


def queue(s,blocks,phase=0,limit=96,goal=None,floor=1):
    # Start with six intervals per triplet. Private queues run in round-robin.
    assert blocks in (1,8) and 48<=limit<=G
    points=grid(48)
    observed={i:s[i] for i in points}
    scores=[count(observed,points)]
    while len(points)<=limit and scores[-1]!=goal:
        region=(len(points)-49)%blocks
        choices=[(observed[a]!=observed[b],a-b,(a-16*phase)%G,a,b)
                 for a,b in zip(points,points[1:]) if b-a>=2*floor and a//(G//blocks)==region]
        _,_,_,a,b=min(choices)
        c=(a+b)//2
        observed[c]=s[c]
        points.append(c)
        points.sort()
        scores.append(count(observed,points))
        assert scores[-1]-scores[-2] in (0,2)
    assert len(observed)==len(points)
    return points,scores


def records():
    for key,r in json.loads(Path('signs.json').read_text()).items():
        yield int(key),r['signs'],r['total']


def main():
    for t,s,N in records():
        assert len(s)==G+1 and count(s,grid(G))==N
        rho=log((t+30)/(2*pi))/(2*pi)
        density=[ceil(60*rho*k) for k in (1,2,3,4)]
        scores=[count(s,grid(n)) for n in density]
        print(t,'total',N,'fixed 96',count(s,grid(96)),'scaled budgets',*density,'changes',*scores)
        for blocks in (8,1):
            ids,seq=queue(s,blocks)
            assert len(ids)==97 and queue(s.translate(str.maketrans('+-','-+')),blocks)==(ids,seq)
            stops,curve=queue(s,blocks,limit=G,goal=N)
            assert curve[-1]==N
            tests=[queue(s,blocks,i)[1][-1] for i in range(48)]
            print(' queues',blocks,'at 97',seq[-1],'first exhaustion samples',len(stops),
                  'tie range',min(tests),max(tests),'saturations',tests.count(N))
    print('complete fine grid',sum(n for _,_,n in records()))


if __name__=='__main__':
    main()
