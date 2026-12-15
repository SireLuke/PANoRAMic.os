"""MOSAIC-007: event notification vs polling, ideal reliable synchronous slots."""
import random,json
from vera_mosaic_adaptive import prepare,spread,gain,N,ALL,PHASES
SEED=20261217; TRIALS=100
ARMS=('base','random','poll','pulse','event')
def case(phases,t,s,arm,rng):
    seen=1<<s; changed=seen; arrival=payload=control=slots=acts=0
    cache=0
    # Each candidate has four endpoint incidences. Phase-specific subscriptions.
    subs=[sum(1 for _,opts in phases for opt in opts for e in opt for a in e if a==i) for i in range(N)]
    for k in range(1,25):
        adj,opts=phases[(t+k-1)%PHASES]
        if arm=='base': sel=[]
        elif arm=='random': sel=rng.sample(range(6),2)
        else:
            if arm=='event':
                control+=sum(subs[i] for i in range(N) if changed>>i&1)
                cache|=changed; status=cache
            else: status=seen
            bids=[sum(((status>>a)^(status>>b))&1 for a,b in opt) for opt in opts]
            order=sorted(range(6),key=lambda i:(-bids[i],i))
            sel=order[:2] if arm=='poll' else [i for i in order if bids[i]>0][:2]
            if arm=='poll': control+=42; slots+=42
            else:
                # Dedicated slots: silence means zero, positive bid uses two bits.
                if arm=='pulse': control+=sum((seen>>a)&1 for opt in opts for e in opt for a in e); slots+=24
                control+=2*sum(b>0 for b in bids)+len(sel)
                slots+=18
        edges=[e for i in sel for e in opts[i]]
        new=spread(seen,adj)|gain(seen,edges)
        payload+=sum((adj[i]&~(1<<i)).bit_count() for i in range(N) if seen>>i&1)
        payload+=sum(((seen>>a)&1)+((seen>>b)&1) for a,b in edges)
        acts+=len(sel); changed=new^seen; arrival+=k*changed.bit_count(); seen=new
        if seen==ALL:return arrival,k,payload,control,slots,acts
    raise RuntimeError('not reached')
def run():
    rng=random.Random(SEED); rr=random.Random(SEED+1)
    sums={a:[0]*6 for a in ARMS}; worst={a:0 for a in ARMS}; cmp={a:[0,0,0] for a in ('pulse','event')}; exact=0
    for _ in range(TRIALS):
        phases=prepare(rng)
        for t in range(PHASES):
            for s in range(N):
                rows={a:case(phases,t,s,a,rr) for a in ARMS}
                for a,row in rows.items():
                    sums[a]=[x+y for x,y in zip(sums[a],row)];worst[a]=max(worst[a],row[1])
                assert rows['pulse'][:3]==rows['event'][:3]
                exact+=rows['pulse'][0]==rows['poll'][0] and rows['pulse'][1]==rows['poll'][1]
                for a in cmp:
                    d=rows[a][0]-rows['random'][0];cmp[a][0 if d<0 else 1 if d==0 else 2]+=1
    n=TRIALS*N*PHASES
    return {'seed':SEED,'layouts':TRIALS,'cases_per_arm':n,'arms':{a:dict(mean_arrival=z[0]/(n*(N-1)),worst=worst[a],mean_rounds=z[1]/n,mean_payload_sends=z[2]/n,mean_emitted_control_bits=z[3]/n,mean_scheduled_control_slots_excluding_async_events=z[4]/n,mean_activations=z[5]/n) for a,z in sums.items()},'pulse_poll_arrival_and_completion_equal_cases':exact,'vs_random_win_tie_loss':cmp}
if __name__=='__main__':print(json.dumps(run(),indent=2))
