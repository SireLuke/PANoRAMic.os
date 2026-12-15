"""MOSAIC-009 exploratory monotone revocation; synthetic trusted tokens, not proof verification."""
import random,json
from vera_mosaic_adaptive import prepare,N,PHASES
SEED=20261219; LAYOUTS=40
ARMS=('base','random','coverage','revocation')
def case(phases,start,s,arm,rng):
    # bit 1 = initial certificate; bit 2 = revocation; bit 4 = replacement certificate
    state=[1]*N; sticky=[False]*N; stopped=[-1]*N; replaced=[-1]*N
    sends=control=unsafe=sticky_unsafe=0
    for t in range(12):
        if t==0: state[s]|=2
        if t==2: state[(s+13)%N]|=4
        for i,v in enumerate(state):
            if v&2 and stopped[i]<0: stopped[i]=t
            if v&6==6 and replaced[i]<0: replaced[i]=t
            if v&4: sticky[i]=True
        if min(replaced)>=0: break
        unsafe+=sum(not(v&2) for v in state)
        sticky_unsafe+=sum(not x for x in sticky)
        edges,opts=phases[(start+t)%PHASES]
        if arm=='base': chosen=[]
        elif arm=='random': chosen=rng.sample(range(6),2)
        else:
            weights=(1,1,1) if arm=='coverage' else (1,4,1)
            bids=[sum(sum(w for j,w in enumerate(weights) if (state[x]&~state[y])>>j&1) for a,b in opt for x,y in ((a,b),(b,a))) for opt in opts]
            chosen=[i for i in sorted(range(6),key=lambda i:(-bids[i],i)) if bids[i]>0][:2]
            control+=108
        nxt=state.copy()
        for a,b in edges+tuple(e for i in chosen for e in opts[i]):
            nxt[a]|=state[b]; nxt[b]|=state[a]
            sends+=state[a].bit_count()+state[b].bit_count()
        state=nxt
    assert min(replaced)>=0
    assert unsafe==sum(stopped)
    return (sum(stopped),max(stopped),sum(replaced)-2*N,max(replaced)-2,sends,control,sticky_unsafe)
def run():
    rng=random.Random(SEED); rr=random.Random(SEED+1); sums={a:[0]*7 for a in ARMS}; worst={a:[0,0] for a in ARMS}; cmp=[0,0,0]; n=0
    for _ in range(LAYOUTS):
        phases=[(tuple((i,j) for i in range(N) for j in range(i+1,N) if adj[i]>>j&1),opts) for adj,opts in prepare(rng)]
        for t in range(PHASES):
            for s in range(N):
                rows={a:case(phases,t,s,a,rr) for a in ARMS};n+=1
                for a,row in rows.items():
                    sums[a]=[x+y for x,y in zip(sums[a],row)];worst[a]=[max(worst[a][0],row[1]),max(worst[a][1],row[3])]
                d=rows['revocation'][0]-rows['coverage'][0];cmp[0 if d<0 else 1 if d==0 else 2]+=1
    return {'seed':SEED,'layouts':LAYOUTS,'cases_per_arm':n,'arms':{a:dict(mean_stale_lane_cycles=z[0]/n,mean_stop_delay=z[0]/(n*N),worst_stop_delay=worst[a][0],mean_replacement_delay=z[2]/(n*N),worst_replacement_delay=worst[a][1],mean_payload_token_sends=z[4]/n,mean_control_bits=z[5]/n,mean_sticky_policy_stale_lane_cycles=z[6]/n) for a,z in sums.items()},'revocation_vs_coverage_win_tie_loss':cmp}
if __name__=='__main__': print(json.dumps(run(),indent=2))
