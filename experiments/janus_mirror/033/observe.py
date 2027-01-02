"""Exact finite observers. State zero is the designated initial state."""
from collections import deque
from functools import lru_cache
from typing import NamedTuple


class Device(NamedTuple):
    alphabet: str
    rows: tuple
    lamps: tuple

    def step(self,i,t):
        return self.rows[i][self.alphabet.index(t)]

    def state(self,w,i=0):
        for t in w:
            i=self.step(i,t)
        return i

    def __call__(self,w):
        return self.lamps[self.state(w)]


def paired(a,b,code):
    """Reachable pairs and shortest joint histories. code gives images in a order."""
    assert sorted(code)==sorted(b.alphabet) and len(a.alphabet)==len(code)
    seen={(0,0):''}
    todo=deque(seen)
    while todo:
        i,j=todo.popleft()
        for t,u in zip(a.alphabet,code):
            pair=a.step(i,t),b.step(j,u)
            if pair not in seen:
                seen[pair]=seen[i,j]+t
                todo.append(pair)
    return seen


def mismatch(a,b,code):
    return next((w for (i,j),w in paired(a,b,code).items() if a.lamps[i]!=b.lamps[j]),None)


def learn(keys,query,compare):
    """Closed table of distinct representatives, refined with counterexample suffixes."""
    read=lru_cache(None)(query)
    reps=['']; tests=['']; failures=[]
    def row(w):
        return tuple(read(w+e) for e in tests)
    while True:
        ids={row(w):i for i,w in enumerate(reps)}
        assert len(ids)==len(reps)
        edges=[]
        for w in reps:  # intentionally include newly reached representatives
            moves=[]
            for t in keys:
                r=row(w+t)
                if r not in ids:
                    ids[r]=len(reps)
                    reps.append(w+t)
                moves.append(ids[r])
            edges.append(tuple(moves))
        model=Device(keys,tuple(edges),tuple(read(w) for w in reps))
        bad=compare(model)
        if bad is None:
            return model,dict(queries=read.cache_info().currsize,comparisons=len(failures)+1,
                              failures=failures,reps=reps,tests=tests)
        assert read(bad)!=model(bad)
        failures.append(bad)
        old=len(tests)
        for i in range(len(bad)):
            if bad[i:] not in tests:
                tests.append(bad[i:])
        assert old<len(tests)


def train(plant):
    model,log=learn(plant.alphabet,plant,lambda m:mismatch(plant,m,plant.alphabet))
    assert len(model.rows)==len(plant.rows)
    assert all(model.state(w)==i for i,w in enumerate(log['reps']))
    assert len({tuple(model.lamps[model.state(e,i)]
                      for e in log['tests']) for i in range(len(model.rows))})==len(model.rows)
    return model,log


def ring(m,r,labels='abcd'):
    """Labels in physical order tick, reflect, home the dial, advance private phase."""
    assert len(set(labels))==4
    edges=[]; lamps=[]
    for x in range(m):
        for y in range(r):
            edges.append((((x+1)%m)*r+y,((-x)%m)*r+y,y,x*r+(y+1)%r))
            lamps.append(int(x==y==0))
    alphabet=''.join(sorted(labels))
    return Device(alphabet,tuple(tuple(row[labels.index(t)] for t in alphabet) for row in edges),
                  tuple(lamps))
