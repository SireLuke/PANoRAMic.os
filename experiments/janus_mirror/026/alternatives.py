"""Exhibit a different abstract map matching each individual and all seven traces."""
from itertools import combinations,product,chain
from math import comb,isqrt,prod
from bisect import bisect_left
from panel import simulate,windows,G
from witness import read_sector,store,layout


def changes(s):
    return tuple(i for i in range(G) if s[i]!=s[i+1])


def signs(ids,initial):
    y=[initial]
    for k in range(G):
        y.append(y[-1] if k not in ids else ('+' if y[-1]=='-' else '-'))
    return ''.join(y)


def alternatives(ids,observed,home,p):
    # Changes inside an unobserved gap preserve both endpoint signs and the
    # sorted position numbers used in every later gap's binomial rank.
    groups=[[],[]]
    sizes=[1,1]
    for a,b in zip(observed,observed[1:]):
        if a//96==home:
            continue
        i,j=bisect_left(ids,a),bisect_left(ids,b)
        if not (0<j-i<b-a):
            continue
        v=tuple(ids[i:j])
        options=[]
        ref=sum(comb(z,i+k+1) for k,z in enumerate(v))
        for w in combinations(range(a,b),j-i):
            delta=sum(comb(z,i+k+1) for k,z in enumerate(w))-ref
            options.append((delta%p,v,w))
        g=int(sizes[0]>sizes[1])
        groups[g].append(options)
        sizes[g]*=len(options)
        if min(sizes)>6*isqrt(p):
            break
    assert min(sizes)>6*isqrt(p)
    left={}
    for row in product(*groups[0]):
        if any(a!=b for _,a,b in row):
            left[sum(v for v,_,_ in row)%p]=row
        if len(left)>4*isqrt(p):
            break
    for row in product(*groups[1]):
        match=left.get((-sum(v for v,_,_ in row))%p)
        if match:
            result=set(ids)
            for _,a,b in chain(match,row):
                result.difference_update(a)
                result.update(b)
            return tuple(sorted(result))
    raise AssertionError('no witness found')


def check():
    receipts=['window,observer,home,removed_bins,added_bins']
    for t,s,N in windows():
        ids=changes(s)
        schedules=[simulate(s,q) for q in range(7)]
        positions=sorted(set().union(*(x['points'] for x in schedules)))
        words=[read_sector(s[i:i+97]) for i in range(0,G,96)]
        saved,prefix=store(words,N)
        _,_,P=layout(N)
        sizes=[]
        for i,p in enumerate(P):
            home=i//3
            new=alternatives(ids,positions,home,p)
            assert len(new)==N and ids!=new
            other=signs(set(new),s[0])
            assert changes(other)==new
            assert all(s[j]==other[j] for j in positions)
            assert s[home*96:home*96+97]==other[home*96:home*96+97]
            assert all(simulate(other,q)==record for q,record in enumerate(schedules))
            moved=[read_sector(other[k:k+97]) for k in range(0,G,96)]
            alt,starts=store(moved,N)
            assert starts==prefix and saved[i]==alt[i] and alt!=saved
            diff=sorted(set(ids)-set(new))
            add=sorted(set(new)-set(ids))
            sizes.append(len(diff))
            receipts.append(f'{t},{i},{home},'+ ' '.join(map(str,diff))+','+' '.join(map(str,add)))
        print(t,'positions',len(positions),'individual alternatives',len(sizes),'moves',min(sizes),max(sizes))
    return '\n'.join(receipts)+'\n'


if __name__=='__main__':
    import sys
    from pathlib import Path
    receipt=check()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(receipt)
