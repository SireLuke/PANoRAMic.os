"""Replay 030's schedules with an untrusted reset target."""
import csv
from pathlib import Path
from itertools import product,combinations
from collections import Counter,deque


def step(n,g,w,state,owner,targets,key):
    q,b,h=state
    if key=='S':
        if owner in targets:
            h=0
    if key=='M' and (q+b)%n==g:
        h=(h+1)%len(w)
    if key=='X':
        reverse=2*int(w[h])
        q=(q+1-(reverse if owner=='B' else 0))%n
        if owner=='R':
            b=(b-reverse)%n
    return q,b,h


def separate(n,g,w,L,R):
    queue=deque([((0,0,0),(0,0,0),0)])
    seen=set()
    while queue:
        u,v,d=queue.popleft()
        if (u,v) in seen:
            continue
        seen.add((u,v))
        if (u[0]+u[1]-v[0]-v[1])%n:
            return d
        for t in 'XMS':
            queue.append((step(n,g,w,u,*L,t),step(n,g,w,v,*R,t),d+1))
    return None


def main():
    tally=Counter()
    worlds=list(product('BR',['','B','R','BR']))
    with (Path(__file__).resolve().parent.parent/'030'/'bench.csv').open() as f:
        for row in csv.DictReader(f):
            n,g,w=int(row['n']),int(row['gate']),row['schedule']
            active='1' in w
            tally['cases']+=1
            tally['active']+=active
            for L,R in combinations(worlds,2):
                length=separate(n,g,w,L,R)
                contrast=(L[0] in L[1])!=(R[0] in R[1])
                assert length==(g+w.index('1')+2 if active and contrast else None)
                tally['indistinguishable' if length is None else 'separated']+=1
    print('cases',tally['cases'],'active',tally['active'],'worlds per case',len(worlds))
    print('all-word indistinguishable',tally['indistinguishable'],'separated',tally['separated'])
    print('active class sizes 4 + 4, each has two body and two reader worlds')


if __name__=='__main__':
    main()
