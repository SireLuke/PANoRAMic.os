"""Active lineage checks with unknown readout orientations and passive recursion."""
from itertools import product,combinations
from math import comb


def label(k,t):
    return 1 if t==0 or not (k>>(t-1))&1 else -1


def identify(trace):
    return sum((trace[0]!=x)<<i for i,x in enumerate(trace[1:]))


def recover(n,edges,anchor=None):
    # Propagate relative signs until a fixed point. New origins need new anchors.
    adj=[[] for _ in range(n)]
    for a,b,s in edges:
        adj[a].append((b,s))
        adj[b].append((a,s))
    x=[0]*n
    c=0
    for i in range(n):
        if x[i]:
            continue
        c+=1
        x[i]=1
        q=[i]
        for j in q:
            for k,s in adj[j]:
                if x[k] and x[k]!=x[j]*s:
                    return None
                if not x[k]:
                    x[k]=x[j]*s
                    q.append(k)
    if anchor is not None:
        assert c==1
        x=[v*anchor for v in x]
    return x,2**(c-int(anchor is not None))


def run():
    n=24
    for source,sign in product(range(n),(-1,1)):
        trace=[sign*label(source,t) for t in range(6)]
        assert identify(trace)==source and trace[0]==sign
    assert len({tuple(label(k,t) for t in range(5)) for k in range(n)})==16
    print('signed origins resolved 48/48, five slots only 16 relative signatures')
    parent=[0,1,2]+[0]+list(range(3,23))
    assert len(parent)==24
    roots=[0,1,2]
    for i in range(3,n):
        roots.append(roots[parent[i]])
    traces=[]
    for t in range(6):
        x=[label(i,t) for i in range(3)]
        for i in range(3,n):
            x.append(x[parent[i]]*(-1 if i%3==1 else 1))
        traces.append(x)
    assert list(map(identify,zip(*traces)))==roots
    print('24 reported paths, recovered origin sizes',*[roots.count(i) for i in range(3)])
    # Shared coding before the actual origin cannot be separated by these challenges.
    common=[[label(2,t)*polarity for t in range(6)] for polarity in (1,-1)]
    assert [identify(x) for x in common]==[2,2]
    print('two labels with identical upstream challenge trace remain indistinguishable')
    ring=[(i,(i+1)%n,1) for i in range(n)]
    assert recover(n,ring)[1]==2 and recover(n,ring,-1)[1]==1
    for i in range(n):
        assert recover(n,ring[:i]+ring[i+1:])[1]==2
        assert recover(n,ring[:i]+[(i,(i+1)%n,-1)]+ring[i+1:]) is None
    for i,j in combinations(range(n),2):
        assert recover(n,[r for k,r in enumerate(ring) if k not in (i,j)])[1]==4
        assert recover(n,[(a,b,-1 if a in (i,j) else s) for a,b,s in ring])[1]==2
    print('ring: single erasures tolerated 24, single inversions detected 24')
    print('double erasures yield four worlds, double inversions undetected',comb(n,2))
    for n in (4,8,12):
        for x in product((-1,1),repeat=n):
            edges=[(i,i+1,x[i]*x[i+1]) for i in range(n-1)]
            assert recover(n,edges,x[0])==(list(x),1)
            assert recover(n,edges)[1]==2
    print('anchored path recoveries',sum(2**n for n in (4,8,12)))


if __name__=='__main__':
    run()
