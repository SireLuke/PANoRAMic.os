"""Synthetic worlds and evaluator. Learner code does not import this module."""
from collections import deque
from itertools import product
from pathlib import Path
import json

def period(seq):
    return next(k for k in range(1,len(seq)+1) if seq[k:]+seq[:k]==seq)


def make(n,g,w,mask=None):
    assert n>=3 and 0<=g<n and w[0]=='0' and set(w)<=set('01')
    r=len(w)
    return [((q if mask is None else int(mask[q])),
             ((q+(1 if w[h]=='0' else -1))%n)*r+h,
             q*r+((h+int(q==g))%r))
            for q in range(n) for h in range(r)]


def run(model,word,state=0):
    for a in word:
        state=model[state][1 if a=="X" else 2 if a=="M" else 3]
    return model[state][0]


def oracle(graph):
    # The caller gets the terminal symbol of a word run from reset.
    def ask(word):
        return run(graph,word)
    return ask


def compare(a,b):
    # Breadth first over the reachable product. Return a shortest discrepancy.
    todo=deque([(0,0,'')])
    seen={(0,0)}
    while todo:
        i,j,path=todo.popleft()
        if a[i][0]!=b[j][0]:
            return path
        for col,letter in enumerate('XMS',1):
            if col>=len(a[i]):
                break
            pair=a[i][col],b[j][col]
            if pair not in seen:
                todo.append((*pair,path+letter))
                seen.add(pair)
    return None


def classes(graph):
    # Offline partition refinement on the actual reachable machine.
    old=[v[0] for v in graph]
    while True:
        lookup={}
        new=[lookup.setdefault((v[0],old[v[1]],old[v[2]]),len(lookup)) for v in graph]
        if len(lookup)==len(set(old)):
            return len(lookup)
        old=new


def seeds():
    path=Path(__file__).resolve().parent.parent/'029'/'worlds.json'
    for row in json.loads(path.read_text()):
        for key,ids in zip('CD',row['marks'],strict=True):
            gaps=[(v-ids[j-1])%768 for j,v in enumerate(ids)]
            # Use parity relative to the first gap, so the first command X advances.
            w=''.join(str((a^gaps[0])&1) for a in gaps)
            yield str(row['start'])+key,7,3,w


def schedules():
    for k in range(5):
        for tail in product('01',repeat=k):
            yield '0'+''.join(tail)
