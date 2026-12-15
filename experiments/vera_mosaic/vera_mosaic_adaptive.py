"""MOSAIC-005 pilot: same six candidate junctions per phase; 2 active per round.
Global current receipt mask is assumed available at zero network cost. One token,
synchronous rounds, no congestion. Fixed seed; paired layouts across policies.
"""
import itertools, random, json, statistics, time, hashlib
from vera_mosaic_crossing import phase, choose, adjacency, N, ALL, PHASES
SEED=20261215; TRIALS=200; BUDGET=2

def spread(mask, adj):
    out=mask
    while mask:
        b=mask&-mask; mask-=b; out|=adj[b.bit_length()-1]
    return out

def gain(seen, edges):
    result=0
    for a,b in edges:
        if seen>>a&1: result|=1<<b
        if seen>>b&1: result|=1<<a
    return result

def prepare(rng):
    phases=[]
    for t in range(PHASES):
        for _ in range(100):
            x=choose(t,rng,'crossing')
            if x is not None: break
        else: raise RuntimeError('candidate generation failed')
        base=set.union(*phase(t)); options=[(g,h) for _,_,g,h in x[2]]
        assert len(set(itertools.chain.from_iterable(options)))==12
        assert not base.intersection(itertools.chain.from_iterable(options))
        phases.append((adjacency(base),options))
    return phases

def run_case(phases,t,s,policy,rng):
    seen=1<<s; arrivals=0; evaluations=0; activations=0
    for k in range(1,25):
        adj, options=phases[(t+k-1)%PHASES]; base=spread(seen,adj)
        if policy=='base': selected=(); new=base
        elif policy=='all': selected=range(6); new=base|gain(seen,itertools.chain.from_iterable(options))
        elif policy=='random': selected=rng.sample(range(6),BUDGET); new=base|gain(seen,itertools.chain.from_iterable(options[i] for i in selected))
        elif policy=='fixed': selected=range(BUDGET); new=base|gain(seen,itertools.chain.from_iterable(options[i] for i in selected))
        elif policy=='adaptive':
            masks=[gain(seen,o)&~base for o in options]
            selected=max(itertools.combinations(range(6),BUDGET),key=lambda ij:(masks[ij[0]]|masks[ij[1]]).bit_count())
            evaluations+=15; new=base|masks[selected[0]]|masks[selected[1]]
        else: raise ValueError(policy)
        activations+=len(selected); arrivals+=k*(new^seen).bit_count(); seen=new
        if seen==ALL: return arrivals,k,activations,evaluations
    raise RuntimeError('baseline should finish by three')

def run():
    layout_rng=random.Random(SEED); random_rng=random.Random(SEED+1)
    policies=['base','fixed','random','adaptive','all']; sums={p:[0,0,0,0,0,0] for p in policies}; per={p:[] for p in policies}; wins=ties=losses=0
    for trial in range(TRIALS):
        phases=prepare(layout_rng); trial_sums={p:0 for p in policies}
        for t in range(PHASES):
            for s in range(N):
                a={p:run_case(phases,t,s,p,random_rng) for p in policies}
                for p,(arr,k,act,ev) in a.items():
                    z=sums[p]; z[0]+=arr; z[1]=max(z[1],k); z[2]+=k<=2; z[3]+=act; z[4]+=ev; z[5]+=k; trial_sums[p]+=arr
                d=a['adaptive'][0]-a['random'][0]; wins+=d<0; ties+=d==0; losses+=d>0
        for p in policies: per[p].append(trial_sums[p]/(PHASES*N*(N-1)))
    n=TRIALS*PHASES*N
    return {'seed':SEED,'layouts':TRIALS,'origin_phase_cases_per_arm':n,'junction_budget_per_round':BUDGET,'baseline_source_sha256':hashlib.sha256(open(__file__.replace('adaptive.py','crossing.py'),'rb').read()).hexdigest(),'arms':{p:{'mean_arrival':z[0]/(n*(N-1)),'worst_full_spread':z[1],'within_two_fraction':z[2]/n,'mean_junction_rounds':z[3]/n,'mean_candidate_pair_evaluations':z[4]/n,'mean_full_spread':z[5]/n,'layout_mean_min':min(per[p]),'layout_mean_max':max(per[p])} for p,z in sums.items()},'adaptive_vs_random_case_counts':{'wins':wins,'ties':ties,'losses':losses},'adaptive_vs_random_layout_mean_counts':{'wins':sum(a<b for a,b in zip(per['adaptive'],per['random'])),'ties':sum(a==b for a,b in zip(per['adaptive'],per['random'])),'losses':sum(a>b for a,b in zip(per['adaptive'],per['random']))}}
if __name__=='__main__': print(json.dumps(run(),indent=2))
