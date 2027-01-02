"""A standalone evidence record for review. No dependency on or write access to Vera."""
import json,sys
from collections import Counter
from itertools import permutations
from functools import lru_cache
from pathlib import Path
from diamond import replies,sites


def verdict(values):
    return {frozenset({True}):'TRUE',frozenset({False}):'FALSE',
            frozenset({True,False}):'UNRESOLVED',frozenset():'INCONSISTENT'}[frozenset(values)]


def inspect(readings,deadline,kept,missing,criterion=2,bag=None):
    """trusted verbatim threshold readings keyed by known coordinates or None"""
    keys=sites(4)
    target=keys.index((2,2))
    available={}
    log={}
    for k,q in enumerate(keys):
        if max(q)>deadline:
            label='not_yet_reachable'
        elif q in missing:
            label='erased'
        elif not kept:
            label='not_consulted'
        elif readings[k] is None:
            label='unlabeled'
        else:
            label='observed'
            available[k]=readings[k]
        log[str(q)]=dict(status=label,value=available.get(k))
    survivors=[]
    for p in permutations(range(1,5)):
        row=replies(p)
        if bag is not None and sorted(row)!=sorted(bag):
            continue
        if all(row[i]==v for i,v in available.items()):
            survivors.append((p,row[target]))
    claim=verdict(v>=criterion for _,v in survivors)
    w={}
    for p,v in survivors:
        w.setdefault(str(v>=criterion),dict(panel=p,answer=v))
    return dict(deadline_tick=deadline,anonymous_counts=sorted(bag) if bag else None,target='C(2,2) >= '+str(criterion),verdict=claim,
                feasible=len(survivors),witnesses=w,log=log)


def demo():
    cases={}
    a,b=(1,2,3,4),(1,3,2,4)
    for name,p in [('time',a),('space',b)]:
        for t in range(4):
            cases[name+str(t)]=inspect(replies(p),t,True,set())
        cases[name+'_erased']=inspect(replies(p),4,True,{(2,2)})
    assert cases['time1']==cases['space1']
    assert cases['time_erased']==cases['space_erased']
    cases['majority_only']=inspect(replies(a),4,False,set())
    cases['lost_names']=inspect((None,)*9,4,True,set(),1,replies((4,2,3,1)))
    assert cases['lost_names']['feasible']==3 and cases['lost_names']['verdict']=='UNRESOLVED'
    cases['invalid']=inspect((2,)+replies(a)[1:],4,True,set())
    statuses={r['verdict'] for r in cases.values()}
    assert statuses=={'TRUE','FALSE','UNRESOLVED','INCONSISTENT'}
    for name,r in cases.items():
        print(name,r['verdict'],r['feasible'])
    return cases


def optimal(n):
    panels=list(permutations(range(1,n+1)))
    rows=[replies(p) for p in panels]
    probes=list(zip(*rows))
    def split(S,col):
        groups={}
        for i in S:
            groups.setdefault(col[i],[]).append(i)
        return sorted(map(tuple,groups.values()),key=len,reverse=True)
    @lru_cache(None)
    def depth(S):
        if len(S)<=1:
            return 0
        parts=[split(S,col) for col in probes]
        parts.sort(key=lambda v:len(v[0]))
        best=len(S)
        for groups in parts:
            if len(groups)==1:
                continue
            cost=1+max(depth(g) for g in groups)
            best=min(best,cost)
        return best
    start=tuple(range(len(rows)))
    d=depth(start)
    c=Counter()
    for t in range(n):
        groups=Counter(tuple(row[i] for i,q in enumerate(sites(n)) if max(q)<=t) for row in rows)
        c[t]=(len(groups),max(groups.values()))
    print('n',n,'fixed',(n-1)**2,'adaptive retrievals',d,'classes/max by tick',dict(c))


if __name__=='__main__':
    for n in range(2,7):
        optimal(n)
    cases=demo()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(cases,indent=2)+'\n')
