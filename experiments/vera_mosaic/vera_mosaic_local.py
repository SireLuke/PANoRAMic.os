"""MOSAIC-006 exploratory local endpoint bidding; no free global receipt mask.
A central budget arbiter sees only per-junction scores, not lane identities/status.
Charge 4 endpoint bits + 2 bid bits per candidate and 6 grant bits per round.
Counts are idealized logical bits, excluding framing, latency, routing and IDs.
"""
import random,json,itertools
from vera_mosaic_adaptive import prepare,spread,gain,run_case,N,ALL,PHASES
SEED=20261216; TRIALS=100

def local_case(phases,t,s,policy,rng):
    seen=1<<s; prev=seen; total=rounds=payload=control=0
    for k in range(1,25):
        adj,options=phases[(t+k-1)%PHASES]
        base=spread(seen,adj)
        if policy=='base': sel=[]
        elif policy=='random': sel=rng.sample(range(6),2)
        elif policy in ('local','stale'):
            status=seen if policy=='local' else prev
            # Candidate receives only status of its four endpoints, not neighbors.
            bids=[sum(((status>>a)^(status>>b))&1 for a,b in opt) for opt in options]
            sel=sorted(range(6),key=lambda i:(-bids[i],i))[:2]
            control+=42
        elif policy=='oracle':
            masks=[gain(seen,o)&~base for o in options]
            sel=max(itertools.combinations(range(6),2),key=lambda ij:(masks[ij[0]]|masks[ij[1]]).bit_count())
        else: raise ValueError(policy)
        edges=[e for i in sel for e in options[i]]
        new=base|gain(seen,edges)
        # Potential one-way token sends, including duplicates, baseline + extra.
        payload+=sum((adj[i]&~(1<<i)).bit_count() for i in range(N) if seen>>i&1)
        payload+=sum(((seen>>a)&1)+((seen>>b)&1) for a,b in edges)
        total+=k*(new^seen).bit_count(); prev,seen=seen,new
        if seen==ALL:return total,k,payload,control
    raise RuntimeError('not reached')

def run():
    rng=random.Random(SEED); rr=random.Random(SEED+1); policies=['base','random','local','stale','oracle']; sums={p:[0,0,0,0,0] for p in policies}; compare={p:[0,0,0] for p in ['local','stale','oracle']}; layoutwins={p:[0,0,0] for p in compare}
    for _ in range(TRIALS):
        phases=prepare(rng); totals={p:0 for p in policies}
        for t in range(PHASES):
            for s in range(N):
                rows={p:local_case(phases,t,s,p,rr) for p in policies}
                for p,(a,k,pl,ct) in rows.items():
                    z=sums[p];z[0]+=a;z[1]=max(z[1],k);z[2]+=k;z[3]+=pl;z[4]+=ct;totals[p]+=a
                for p in compare:
                    d=rows[p][0]-rows['random'][0];compare[p][0 if d<0 else 1 if d==0 else 2]+=1
        for p in compare:
            d=totals[p]-totals['random'];layoutwins[p][0 if d<0 else 1 if d==0 else 2]+=1
    n=TRIALS*N*PHASES
    return {'seed':SEED,'layouts':TRIALS,'cases_per_arm':n,'arms':{p:{'mean_arrival':z[0]/(n*(N-1)),'worst':z[1],'mean_rounds':z[2]/n,'mean_payload_sends':z[3]/n,'mean_control_bits':z[4]/n} for p,z in sums.items()},'case_comparison_win_tie_loss':compare,'layout_comparison_win_tie_loss':layoutwins}
if __name__=='__main__':print(json.dumps(run(),indent=2))
