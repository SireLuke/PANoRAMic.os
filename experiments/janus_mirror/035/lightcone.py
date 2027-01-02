"""Minimax cost with requests sent from the central observer at light speed."""
from itertools import permutations
from functools import lru_cache
from diamond import sites,replies


def solve(n,lag=False):
    Q=sites(n)
    panels=list(permutations(range(1,n+1)))
    data=[replies(p) for p in panels]
    allmask=(1<<len(Q))-1
    def mask(test):
        return sum(1<<i for i,q in enumerate(Q) if test(q))
    # A simultaneous group has the same latest dispatch time. Diagonal
    # questions are local and can be answered before launching remote ones.
    events=[]
    for t in range(1,n):
        events.extend([(mask(lambda q:max(q)==t and min(q)<t),mask(lambda q:q==(t,t))),
                       (mask(lambda q:q==(t,t)),mask(lambda q:min(q)==t and max(q)>t))])
    if lag:
        # Positive turnaround less than one tick. Incoming responses at tick t
        # are usable for deadlines t+1, never for deadline t.
        events=[(mask(lambda q:max(q)==t-1),mask(lambda q:min(q)==t))
                for t in range(1,n+1)]
    events=[(a,b) for a,b in events if a or b]
    future=[sum(b for a,b in events[t:]) for t in range(len(events))]
    inf=len(Q)+1
    @lru_cache(None)
    def separate(S,m):
        if not m:
            return (S,)
        groups={}
        inds=[i for i in range(len(Q)) if (m>>i)&1]
        for p in S:
            key=tuple(data[p][i] for i in inds)
            groups.setdefault(key,[]).append(p)
        return tuple(tuple(group) for group in groups.values())
    strategy={}
    @lru_cache(None)
    def cost(S,pending,stage):
        if len(S)<2:
            return 0
        if stage==len(events):
            return inf
        incoming,canbuy=events[stage]
        if len(separate(S,pending|future[stage]))<len(S):
            return inf
        groups=separate(S,pending&incoming)
        leftover=pending&~incoming
        best=0
        for group in groups:
            if len(group)<2:
                continue
            local=inf
            buy=canbuy
            while True:
                if buy.bit_count()<local:
                    trial=buy.bit_count()+cost(group,leftover|buy,stage+1)
                    if trial<local:
                        local=trial
                        strategy[group,leftover,stage]=buy
                if not buy:
                    break
                buy=(buy-1)&canbuy
            best=max(local,best)
        return best
    assert sum(a for a,b in events)==sum(b for a,b in events)==allmask
    optimum=cost(tuple(range(len(data))),0,0)
    # Execute the chosen policy from scratch against each history.
    worst=0
    for p,row in enumerate(data):
        S=tuple(range(len(data)))
        spent=pending=0
        for t,(deliver,open_now) in enumerate(events):
            read=pending&deliver
            pending^=read
            for j in range(len(Q)):
                if read>>j&1:
                    S=tuple(k for k in S if data[k][j]==row[j])
            if len(S)==1:
                break
            buy=strategy[S,pending,t]
            assert buy&~open_now==0
            spent+=buy.bit_count()
            pending|=buy
        assert S==(p,)
        worst=max(worst,spent)
    assert optimum==worst
    return optimum


if __name__=='__main__':
    for n in range(2,7):
        print('n',n,'live immediate',solve(n),'positive lag',solve(n,True),flush=True)
