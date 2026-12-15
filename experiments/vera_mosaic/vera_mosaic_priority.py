"""MOSAIC-010 exploratory: simultaneous revocation and competing new evidence."""
import random,json
from vera_mosaic_adaptive import prepare,N,PHASES
SEED=20261220; LAYOUTS=40
ARMS=('base','random','coverage','priority')
def case(phases,start,s,arm,rng):
    # R revokes old certificate; B and C are unrelated new evidence.
    state=[0]*N; state[s]=1; state[(s+7)%N]=2; state[(s+13)%N]=4
    stop=[-1]*N; complete=[-1]*N; payload=control=0
    for t in range(13):
        for i,v in enumerate(state):
            if v&1 and stop[i]<0: stop[i]=t
            if v==7 and complete[i]<0: complete[i]=t
        if min(complete)>=0: break
        edges,opts=phases[(start+t)%PHASES]
        if arm=='base': chosen=[]
        elif arm=='random': chosen=rng.sample(range(6),2)
        else:
            weights=(4,1,1) if arm=='priority' else (1,1,1)
            bids=[sum(sum(w for j,w in enumerate(weights) if (state[x]&~state[y])>>j&1) for a,b in opt for x,y in ((a,b),(b,a))) for opt in opts]
            chosen=[i for i in sorted(range(6),key=lambda i:(-bids[i],i)) if bids[i]>0][:2]
            control+=108
        nxt=state.copy()
        for a,b in edges+tuple(e for i in chosen for e in opts[i]):
            nxt[a]|=state[b]; nxt[b]|=state[a]
            payload+=state[a].bit_count()+state[b].bit_count()
        state=nxt
    assert min(complete)>=0
    return sum(stop),sum(complete),max(stop),max(complete),payload,control

def run():
    rng=random.Random(SEED); rr=random.Random(SEED+1)
    sums={a:[0]*6 for a in ARMS}; worst={a:[0,0] for a in ARMS}; cmp=[0,0,0]; layoutcmp=[0,0,0]; n=0
    for _ in range(LAYOUTS):
        phases=[(tuple((i,j) for i in range(N) for j in range(i+1,N) if adj[i]>>j&1),opts) for adj,opts in prepare(rng)]
        delta=0
        for start in range(PHASES):
            for s in range(N):
                rows={a:case(phases,start,s,a,rr) for a in ARMS}; n+=1
                for a,row in rows.items():
                    sums[a]=[x+y for x,y in zip(sums[a],row)]
                    worst[a]=[max(worst[a][i],row[i+2]) for i in range(2)]
                d=rows['priority'][0]-rows['coverage'][0]; delta+=d; cmp[0 if d<0 else 1 if d==0 else 2]+=1
        layoutcmp[0 if delta<0 else 1 if delta==0 else 2]+=1
    return {'seed':SEED,'layouts':LAYOUTS,'cases_per_arm':n,'arms':{a:dict(mean_stale_lane_cycles=z[0]/n,mean_complete_delay=z[1]/(n*N),worst_stop=worst[a][0],worst_complete=worst[a][1],mean_payload=z[4]/n,mean_control=z[5]/n) for a,z in sums.items()},'priority_vs_coverage_stale_win_tie_loss':cmp,'layout_win_tie_loss':layoutcmp}
if __name__=='__main__': print(json.dumps(run(),indent=2))
