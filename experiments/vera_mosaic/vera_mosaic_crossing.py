import math, random, json, statistics, itertools
N=24; ALL=(1<<N)-1; PHASES=6; SEED=20261214; TRIALS=200; PAIRS=6

def edge(a,b): return tuple(sorted((a,b)))
def phase(t):
    inner=set(); outer=set()
    for c in range(8):
        for i in range(3):
            inner.add(edge(3*c+i,3*c+(i+1)%3))
            if c<4: outer.add(edge(3*c+i,3*(c+4)+(i+t)%3))
            if c%2==0: outer.add(edge(3*c+i,3*((c+(3 if t%2==0 else 5))%8)+(i+2*t)%3))
    assert len(inner)==len(outer)==24
    return inner,outer

def crossing(e,f):
    a,b=e;c,d=f
    return len({a,b,c,d})==4 and ((a<c<b)!=(a<d<b))

def choose(t,rng,kind):
    inner,outer=phase(t); base=inner|outer; available=sorted(outer); swaps=[]; current=set(base); reserved=set(base)
    for _ in range(PAIRS):
        opts=[]
        for e,f in itertools.combinations(available,2):
            a,b=e;c,d=f
            if len({a,b,c,d})<4 or (kind=="crossing" and not crossing(e,f)) or (kind=="noncrossing" and crossing(e,f)): continue
            for g,h in [(edge(a,c),edge(b,d)),(edge(a,d),edge(b,c))]:
                if g!=h and g not in reserved and h not in reserved:
                    opts.append((e,f,g,h))
        if not opts: return None
        e,f,g,h=rng.choice(opts);available.remove(e);available.remove(f)
        current.difference_update((e,f));current.update((g,h));reserved.update((g,h));swaps.append((e,f,g,h))
    # Copy: retain the original path and duplicate each directed packet onto its selected alternate path.
    # Exactly two new undirected effective links per junction.
    copy=set(base)
    for e,f,g,h in swaps:
        copy.update((g,h))
    assert len(copy)==48+2*PAIRS
    assert len(current)==48 and all(sum(i in e for e in current)==4 for i in range(N))
    return current,copy,swaps

def adjacency(edges):
    a=[1<<i for i in range(N)]
    for u,v in edges:a[u]|=1<<v;a[v]|=1<<u
    return a

def metric(graphs):
    adj=[adjacency(g) for g in graphs]; count=len(adj); total=0; worst=0; done3=0; failures=0
    for t in range(count):
        for s in range(N):
            seen=1<<s
            for k in range(1,145):
                new=seen; x=seen; a=adj[(t+k-1)%count]
                while x:
                    bit=x&-x;x-=bit;new|=a[bit.bit_length()-1]
                total+=k*(new^seen).bit_count();seen=new
                if seen==ALL:
                    worst=max(worst,k);done3+=k<=3;break
            else:failures+=1
    return {'mean':total/(count*N*(N-1)) if not failures else None,'worst':worst if not failures else None,'within3':done3/(count*N),'failures':failures}

def run():
    rng=random.Random(SEED); baseline=[set.union(*phase(t)) for t in range(PHASES)]
    result={'seed':SEED,'trials':TRIALS,'pairs_per_phase':PAIRS,'baseline':metric(baseline),'frozen_phase0':metric(baseline[:1]),'arms':{}}
    for label in ("crossing","random","noncrossing"):
        all_swap=[];all_copy=[];cross=[]; extra=[]; max_swaps=[]
        for _ in range(TRIALS):
            trials=[]
            for t in range(PHASES):
                x=None
                for attempt in range(100):
                    x=choose(t,rng,label)
                    if x is not None:break
                if x is None:raise RuntimeError((label,t))
                trials.append(x)
            all_swap.append(metric([x[0] for x in trials]));all_copy.append(metric([x[1] for x in trials]));cross.extend(sum(crossing(e,f) for e,f,_,_ in x[2]) for x in trials);extra.extend(len(x[1])-48 for x in trials)
        for method,vals in [('swap',all_swap),('copy',all_copy)]:
            result['arms'][label+'_'+method]={'mean':statistics.mean(v['mean'] for v in vals if v['mean'] is not None),'mean_min':min(v['mean'] for v in vals if v['mean'] is not None),'mean_max':max(v['mean'] for v in vals if v['mean'] is not None),'worst':max(v['worst'] for v in vals if v['worst'] is not None),'within3':statistics.mean(v['within3'] for v in vals),'all_origins_within3_trials':sum(v['within3']==1 for v in vals),'failed_origins':sum(v['failures'] for v in vals),'mean_crossings_per_phase':statistics.mean(cross),'mean_extra_effective_edges':statistics.mean(extra) if method=='copy' else 0}
    return result
if __name__=='__main__': print(json.dumps(run(),indent=2))
