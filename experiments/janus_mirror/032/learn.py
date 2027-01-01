"""Two learners with separate input functions, labels, and representations."""
from itertools import permutations
from collections import Counter
from machines import Machine, words, inverse, mm, indices, distinguish


def future(keys,ask):
    # A rectangular table of long experiments, padded at opposite ends.
    short=list(words(keys,2))
    pad=keys[0]*4
    left=[pad+p for p in short]
    right=[s+pad for s in short]
    table=[[ask(p+s) for s in right] for p in left]
    rows=indices(table)
    cols=indices(zip(*(table[i] for i in rows)))
    P=[left[i] for i in rows]
    S=[right[i] for i in cols]
    def block(k):
        return [[ask(p+k+s) for s in S] for p in P]
    inv=inverse(block(''))
    start=[ask(s) for s in S]
    moves={k:mm(inv,block(k)) for k in keys}
    finish=[r[0] for r in mm(inv,[[ask(p)] for p in P])]
    return Machine(start,moves,finish),P,S


def count(w,pattern):
    # Count increasing choices of positions matching pattern.
    v=[1]+[0]*len(pattern)
    for t in w:
        for i in range(len(pattern),0,-1):
            if t==pattern[i-1]:
                v[i]+=v[i-1]
    return v[-1]


def compile_counts(keys,weights):
    terms={''}
    for w in weights:
        terms.update(w[:i] for i in range(1,len(w)+1))
    labels=sorted(terms,key=lambda s:(len(s),s))
    moves={}
    for t in keys:
        moves[t]=[[int(u==v)+int(u+t==v) for v in labels] for u in labels]
    return Machine([1]+[0]*(len(labels)-1),moves,[weights.get(t,0) for t in labels]),labels


def align(keys,peer,ask,depth):
    # Greedy minimax on this candidate pool. Only predictions are enumerated.
    maps=[''.join(v) for v in permutations(peer.step)]
    pool=list(words(keys,depth))
    values={s:peer(s) for s in words(list(peer.step),depth)}
    tables={m:str.maketrans(keys,m) for m in maps}
    log=[]
    while len(maps)>1:
        def buckets(w):
            return Counter(values[w.translate(tables[m])] for m in maps)
        w=min(pool,key=lambda w:(max(buckets(w).values()),len(w),w))
        if len(buckets(w))==1:
            break
        obs=ask(w)
        maps=[m for m in maps if values[w.translate(tables[m])]==obs]
        log.append([w,obs,len(maps)])
        if not maps:
            raise ValueError('no proposed translation fits')
    return maps,log


def repair(keys,teacher,ask,depth):
    # Initially allow only the empty term and single keys.
    weights={'':ask('')}
    for k in keys:
        a=ask(k)-weights['']
        if a:
            weights[k]=a
    log=[]
    while True:
        student,labels=compile_counts(keys,weights)
        w,span=distinguish(student,teacher)
        if w is None:
            return weights,student,labels,log,span
        if len(w)>depth:
            raise ValueError('outside the training budget')
        y=ask(w)
        if y!=teacher(w) or w in weights or y==student(w):
            raise ValueError('inconsistent teacher or grammar')
        # All shorter words agree. This word's own subsequence count is one.
        weights[w]=y-student(w)
        log.append([w,student(w),y,weights[w]])
