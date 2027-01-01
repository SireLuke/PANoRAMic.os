"""Only the two buttons X, M, an endpoint oracle, and a search budget are given."""
from functools import lru_cache


def meter(ask):
    @lru_cache(None)
    def read(word):
        return ask(word)
    return read


def history(ask,budget,*,interior_only=False):
    # Start from equal-looking histories. Find equal rows with unequal
    # successors and add a suffix that exposes the contradiction.
    read=meter(ask)
    words={a*i+b*j+a*k for a,b in [('X','M'),('M','X')]
           for i in range(budget) for j in range(budget) for k in range(budget)}
    sample=sorted(words,key=lambda w:(len(w),w))
    probes=['']
    examples=[]
    # Include the fringe so a representative at the edge of the sample
    # can still be tested. The interior-only ablation omits this step.
    expanded=sample if interior_only else sample+sorted({h+a for h in sample for a in 'XM'}-words)
    labels={h:read(h) for h in expanded}
    while True:
        reps={}
        new=set()
        for h in sample:
            t=reps.setdefault(labels[h],h)
            if h==t:
                continue
            for a in 'XM':
                if h+a not in labels or t+a not in labels or labels[h+a]==labels[t+a]:
                    continue
                e=next(e for e in probes if read(h+a+e)!=read(t+a+e))
                new.add(a+e)
                if not examples:
                    examples.append((t,h,a+e,read(t+a+e),read(h+a+e)))
        if not new:
            break
        extra=sorted(new,key=lambda w:(len(w),w))
        assert not set(extra).intersection(probes)
        probes.extend(extra)
        ids={}
        for h in expanded:
            key=labels[h],tuple(read(h+e) for e in extra)
            labels[h]=ids.setdefault(key,len(ids))
    reps=list(reps.values())
    def signature(h):
        return tuple(read(h+e) for e in probes)
    lookup={signature(h):i for i,h in enumerate(reps)}
    model=[(read(h),lookup[signature(h+'X')],lookup[signature(h+'M')]) for h in reps]
    return model,read.cache_info().misses,examples


def future(ask,budget):
    # No history partition. Explore from reset and name a state by the
    # vector of readings after a bounded menu of future experiments.
    read=meter(ask)
    tests=sorted({'X'*i+'M'*j+'X'*k for i in range(budget)
                  for j in range(budget) for k in range(budget)},key=lambda s:(len(s),s))
    ids={}
    queue=[]
    def enter(h):
        signature=bytes(read(h+t) for t in tests)
        if signature not in ids:
            ids[signature]=len(queue)
            queue.append(h)
        return ids[signature]
    enter('')
    model=[]
    for h in queue:
        m=enter(h+'M')
        x=enter(h+'X')
        model.append((read(h),x,m))
    return model,read.cache_info().misses


def align(a,b):
    # A bijection preserving reset and both actions, ignoring output alphabets.
    ab={0:0}
    ba={0:0}
    todo=[(0,0)]
    for i,j in todo:
        for s,t in zip(a[i][1:],b[j][1:],strict=True):
            if s in ab or t in ba:
                if ab.get(s)!=t or ba.get(t)!=s:
                    return False
            else:
                ab[s]=t
                ba[t]=s
                todo.append((s,t))
    return len(ab)==len(a)==len(b)


def coordinate(model):
    # Use only inferred transitions. Identify the nontrivial M cycle,
    # then transport its index along X. Remain agnostic if none is visible.
    moving={i for i,row in enumerate(model) if row[2]!=i}
    if not moving:
        return 1,{}
    start=0
    for _ in model:
        if start in moving:
            break
        start=model[start][1]
    assert start in moving
    coord={}
    current=start
    for phase in range(len(moving)):
        s=current
        while s not in coord:
            coord[s]=phase
            s=model[s][1]
        assert s==current
        current=model[current][2]
    assert current==start and len(coord)==len(model)
    assert all(coord[model[u][1]]==coord[u] and
               coord[model[u][2]]==(coord[u]+int(u in moving))%len(moving) for u in coord)
    return len(moving),coord
