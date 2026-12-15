"""MOSAIC-008: synthetic contradictory claims A/B and trusted resolution W.
Two junctions max; synchronous send; local endpoint inventories.
No inference, cryptography, control latency, congestion, or biological model.
"""
import json, random, hashlib
from pathlib import Path
from vera_mosaic_adaptive import prepare, N, PHASES
SEED=20261218
LAYOUTS=40
ARMS=('base','random','coverage','conflict')
DELAYS={'simultaneous':(0,0,2),'staggered':(0,2,4)}

def run_case(phases, start, origins, releases, truth, arm, rng):
    state=[0]*N
    conflict=[-1]*N; certified=[-1]*N; first=[-1]*N
    sends=control=active=0
    for t in range(13):
        for j,r in enumerate(releases):
            if r==t: state[origins[j]]|=1<<j
        for i,v in enumerate(state):
            if first[i]<0 and v&3: first[i]=v&3
            if conflict[i]<0 and v&3==3: conflict[i]=t
            if certified[i]<0 and v==7: certified[i]=t
        if min(certified)>=0: break
        if t==12: raise AssertionError('unfinished')
        edges,opts=phases[(start+t)%PHASES]
        if arm=='base': chosen=[]
        elif arm=='random': chosen=rng.sample(range(6),2)
        else:
            bids=[]
            for opt in opts:
                score=0
                for a,b in opt:
                    for x,y in ((a,b),(b,a)):
                        new=state[x]&~state[y]; old=state[y]; merged=old|new
                        score+=new.bit_count()
                        if arm=='conflict' and new:
                            score+=2*(old&3!=3 and merged&3==3)+2*(old!=7 and merged==7)
                bids.append(score)
            chosen=[i for i in sorted(range(6),key=lambda i:(-bids[i],i)) if bids[i]>0][:2]
            # Fixed 3-bit endpoint inventory, 5-bit score, 1 grant bit per candidate.
            control+=6*(4*3+5+1)
        active+=len(chosen)
        nxt=state.copy()
        for a,b in edges+tuple(e for i in chosen for e in opts[i]):
            nxt[a]|=state[b]; nxt[b]|=state[a]
            sends+=state[a].bit_count()+state[b].bit_count()
        state=nxt
    assert min(conflict)>=0 and min(certified)>=0
    wrong=sum(x in (1,2) and x!=truth for x in first)
    early=sum(x in (1,2) for x in first)
    return (sum(conflict)-N*max(releases[:2]),sum(certified)-N*max(releases),t,sends,control,active,wrong,early)

def run():
    rng=random.Random(SEED); rr=random.Random(SEED+1)
    out={}
    for label,releases in DELAYS.items():
        sums={a:[0]*8 for a in ARMS}; worst={a:0 for a in ARMS}
        comparisons={a:[0,0,0] for a in ('coverage','conflict')}
        n=0
        for _ in range(LAYOUTS):
            phases=[(tuple((i,j) for i in range(N) for j in range(i+1,N) if adj[i]>>j&1),opts) for adj,opts in prepare(rng)]
            for start in range(PHASES):
                for s in range(N):
                    origins=(s,(s+7)%N,(s+13)%N); truth=1 if rng.randrange(2)==0 else 2
                    rows={a:run_case(phases,start,origins,releases,truth,a,rr) for a in ARMS}
                    n+=1
                    for a,row in rows.items():
                        sums[a]=[x+y for x,y in zip(sums[a],row)]; worst[a]=max(worst[a],row[2]-max(releases))
                    for a in comparisons:
                        d=rows[a][1]-rows['random'][1]; comparisons[a][0 if d<0 else 1 if d==0 else 2]+=1
        out[label]={'releases':releases,'cases_per_arm':n,'arms':{a:dict(mean_conflict_delay=z[0]/(n*N),mean_certificate_delay=z[1]/(n*N),worst_certificate_completion_delay=worst[a],mean_payload_token_sends=z[3]/n,mean_control_bits=z[4]/n,mean_junction_activations=z[5]/n,first_claim_wrong_fraction=z[6]/(n*N),first_claim_single_fraction=z[7]/(n*N)) for a,z in sums.items()},'certificate_vs_random_win_tie_loss':comparisons}
    return {'seed':SEED,'layouts_per_delay':LAYOUTS,'source_sha256':{p:hashlib.sha256(Path(__file__).with_name(p).read_bytes()).hexdigest() for p in ('vera_mosaic_adaptive.py','vera_mosaic_crossing.py')},'conditions':out}

if __name__=='__main__': print(json.dumps(run(),indent=2))
