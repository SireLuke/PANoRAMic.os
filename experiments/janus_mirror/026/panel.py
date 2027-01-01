"""Eight autonomous queues and a coordinator with a guaranteed local prefix."""
from pathlib import Path
from hashlib import sha256
import json

data=Path(__file__).resolve().parents[1]/'025'/'signs.json'
assert sha256(data.read_bytes()).hexdigest()=='d3101d20ef0abb5095fbfc7d7177c8fc8b51d87efaa7ee251c0f5e14e49d408d'
G=768
B=48


def windows():
    for key,row in json.loads(data.read_text()).items():
        s=row['signs']
        assert len(s)==G+1 and set(s)=={'-','+'}
        assert sum(a!=b for a,b in zip(s,s[1:]))==row['total']
        yield int(key),s,row['total']


class Region:
    """Only reads a new position after its bid is accepted."""
    def __init__(self,i,query,phase):
        self.i=i
        self.phase=phase
        self.query=query
        self.x=list(range(96*i,96*(i+1)+1,16))
        self.y={j:query(j) for j in self.x}
        self.bids=[]

    def bid(self):
        return min((int(self.y[a]!=self.y[b]),a-b,(a-16*self.phase)%G,a,b)
                   for a,b in zip(self.x,self.x[1:]) if b-a>1)

    def take(self,bid):
        _,_,_,a,b=bid
        mid=(a+b)//2
        assert mid not in self.y
        self.y[mid]=self.query(mid)
        self.x.append(mid)
        self.x.sort()
        self.bids.append(mid)

    def score(self):
        return sum(self.y[x]!=self.y[y] for x,y in zip(self.x,self.x[1:]))


def simulate(s,q,phase=0):
    assert 0<=q<=6
    cache={}
    def read(j):
        if j not in cache:
            cache[j]=s[j]
        return cache[j]
    teams=[Region(i,read,phase) for i in range(8)]
    log=[]
    counts=[0]*8
    locked=False
    common=0
    for step in range(B):
        bids=[r.bid() for r in teams]
        leader=min(range(8),key=bids.__getitem__)
        if sum(max(q,c+(i==leader)) for i,c in enumerate(counts))>B:
            locked=True
        if locked:
            j=min((i for i in range(8) if counts[i]<q),key=bids.__getitem__)
        else:
            j=leader
            common+=1
        teams[j].take(bids[j])
        counts[j]+=1
        log.append(dict(step=step+1,bids=bids,free=leader,choice=j,
                        protected=locked,point=teams[j].bids[-1],value=cache[teams[j].bids[-1]]))
    assert len(cache)==97 and min(counts)>=q
    return dict(log=log,regional=counts,free_prefix=common,
                score=sum(t.score() for t in teams),points=sorted(cache))


def oracle(s,q,phase):
    # Ex post only. Build independent return curves then maximize over allocations.
    cap=B-7*q
    best={0:0}
    for i in range(8):
        r=Region(i,s.__getitem__,phase)
        curve=[r.score()]
        for _ in range(cap):
            r.take(r.bid())
            curve.append(r.score())
        new={}
        for used,score in best.items():
            for k in range(q,min(cap,B-used)+1):
                new[used+k]=max(new.get(used+k,-1),score+curve[k])
        best=new
    return best[B]


def run():
    logs={}
    totals=[0]*7
    sums=[0]*7
    sweep=[[] for _ in range(7)]
    for t,s,n in windows():
        scores=[]
        bench=[]
        print('start',t,'total',n)
        for phase in range(48):
            base=simulate(s,0,phase)
            if phase==0:
                print('shared allocation',*base['regional'])
            for q in range(7):
                r=base if q==0 else simulate(s,q,phase)
                lost=sum(max(0,q-c) for c in base['regional'])
                assert len(set(base['points'])-set(r['points']))==lost
                assert r['score']<=n and (n-r['score'])%2==0
                assert all(x['point']==y['point'] for x,y in
                           zip(base['log'][:r['free_prefix']],r['log']))
                if lost:
                    k=r['free_prefix']
                    assert r['log'][k]['point']!=base['log'][k]['point']
                sweep[q].append(r['score'])
                if phase==0:
                    top=oracle(s,q,phase)
                    assert top>=r['score']
                    bench.append(top)
                    scores.append(r['score'])
                    totals[q]+=r['score']
                    sums[q]+=lost
                    if t==10000 and q in (0,3,6):
                        logs[str(q)]=r
        print('quota 0 to 6',*scores)
        print('oracle',*bench)
    print('totals',*totals)
    print('displaced requests across windows',*sums)
    print('48 phase totals by quota (min / sum / max)')
    for q,row in enumerate(sweep):
        by_phase=[sum(row[i::48]) for i in range(48)]
        print(q,min(by_phase),sum(by_phase),max(by_phase))
    print('overlap checks',sum(map(len,sweep)))
    return logs


if __name__=='__main__':
    import sys
    logs=run()
    # Compact public traces include all bids, with only two endpoints per pending bid.
    if len(sys.argv)>1:
        out=['quota,step,leader,chosen,protected,position,sign,'+
             ','.join('bid'+str(i) for i in range(8))]
        for q,r in logs.items():
            for x in r['log']:
                bids=['%d-%d/%d'%(a,b,d) for d,_,_,a,b in x['bids']]
                out.append(','.join(map(str,[q,x['step'],x['free'],x['choice'],
                           int(x['protected']),x['point'],x['value'],*bids])))
        Path(sys.argv[1]).write_text('\n'.join(out)+'\n')
