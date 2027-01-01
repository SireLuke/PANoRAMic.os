"""Exact row-state machines. No access to simulator or training transcripts."""
from fractions import Fraction as Q
from collections import deque
from itertools import product
from typing import NamedTuple


def words(keys, cap):
    for n in range(cap+1):
        for w in product(keys, repeat=n):
            yield ''.join(w)


def simple(x):
    return x.numerator if x.denominator == 1 else x


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def mul(row, matrix):
    return [dot(row,col) for col in zip(*matrix,strict=True)]


def mm(a,b):
    return [mul(row,b) for row in a]


def inverse(m):
    n=len(m)
    a=[list(map(Q,r))+[Q(i==k) for k in range(n)] for i,r in enumerate(m)]
    for i in range(n):
        k=next(j for j in range(i,n) if a[j][i])
        a[i],a[k]=a[k],a[i]
        v=a[i][i]
        a[i]=[x/v for x in a[i]]
        for j in range(n):
            if i!=j and a[j][i]:
                a[j]=[x-a[j][i]*t for x,t in zip(a[j],a[i])]
    return [[simple(x) for x in r[n:]] for r in a]


def extend(echelon,row):
    v=list(map(Q,row))
    for i,b in echelon:
        if v[i]:
            v=[x-v[i]*t for x,t in zip(v,b)]
    i=next((j for j,t in enumerate(v) if t),None)
    if i is None:
        return False
    echelon.append((i,[x/v[i] for x in v]))
    return True


def indices(matrix):
    echelon=[]
    return [i for i,row in enumerate(matrix) if extend(echelon,row)]


class Machine(NamedTuple):
    start: list
    step: dict
    finish: list

    def state(self,w):
        x=self.start
        for t in w:
            x=mul(x,self.step[t])
        return x

    def __call__(self,w):
        return dot(self.state(w),self.finish)

    def rename(self,table):
        return Machine(self.start,{t:self.step[u] for t,u in table.items()},self.finish)


def distinguish(a,b):
    """Shortest separating word, or None plus a spanning certificate."""
    queue=deque([('',a.start,b.start)])
    pivots=[]
    basis=[]
    while queue:
        w,x,y=queue.popleft()
        if dot(x,a.finish)!=dot(y,b.finish):
            return w,basis
        if extend(pivots,x+y):
            basis.append(w)
            for t in a.step:
                queue.append((w+t,mul(x,a.step[t]),mul(y,b.step[t])))
    return None,basis


def bridge(a,b):
    """Construct T with a.state(w) T = b.state(w) for every w."""
    queue=deque([('',a.start,b.start)])
    pivots=[]
    X=[]; Y=[]
    while queue:
        w,x,y=queue.popleft()
        if extend(pivots,x):
            X.append(x); Y.append(y)
            for t in a.step:
                queue.append((w+t,mul(x,a.step[t]),mul(y,b.step[t])))
    assert len(X)==len(a.start)
    T=mm(inverse(X),Y)
    assert mul(a.start,T)==b.start
    assert [dot(r,b.finish) for r in T]==a.finish
    assert all(mm(a.step[k],T)==mm(T,b.step[k]) for k in a.step)
    assert len(indices(T))==len(b.start)
    return T
