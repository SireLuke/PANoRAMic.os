"""Cases that defeat several attractive shortcuts."""
from itertools import combinations,permutations,product
from common import shared,close
from observe import Device,paired,mismatch,ring


def switches(keys,visible):
    steps=[1<<visible.index(t) if t in visible else 0 for t in keys]
    states=range(2**len(visible))
    return Device(keys,tuple(tuple(x^s for s in steps) for x in states),
                  tuple(int(x==0) for x in states))


def transient():
    for n in range(2,7):
        keys='abcdef'[:n]
        d=switches(keys,keys)
        choices=list(map(''.join,permutations(keys)))
        assert all(mismatch(d,d,p) is None for p in choices)
        k,(a,b),_=shared(d,d,choices,False)
        q,(u,v),_=shared(d,d,choices)
        assert a==b and u==v
        assert all(a[i]==i.bit_count() and u[i]==i.bit_count()%2 for i in range(2**n))
        print(n,'switches',len(choices),'maps. Snapshot',k,'predictive',q)


def triangle():
    keys='xyz'
    devices=[switches(keys,s) for s in ('xy','yz','xz')]
    edges=[]
    for i,j in combinations(range(3),2):
        a,b=devices[i],devices[j]
        k,_,_=shared(a,b,[keys])
        assert k==2
        edges.extend((i,u,j,v) for u,v in paired(a,b,keys))
        print('pair',i,j,'common states',k)
    k,_,_=close(devices,[[keys]]*3,edges)
    assert k==1
    # Every pair of full local states determines the global state.
    states={tuple(d.state(''.join(t for t,b in zip(keys,bits) if b)) for d in devices)
            for bits in product(range(2),repeat=3)}
    assert len(states)==8
    assert all(len({(x[i],x[j]) for x in states})==8 for i,j in combinations(range(3),2))
    print('all three common states',k,'pooled states',len(states))


def anchors():
    a,b=ring(6,2),ring(6,3,'nmkl')
    codes=list(map(''.join,permutations(b.alphabet)))
    for n in range(5):
        results={}
        for group in combinations(range(4),n):
            allowed=[c for c in codes if all(c[i]=='nmkl'[i] for i in group)]
            k,_,_=shared(a,b,allowed)
            results[''.join('abcd'[i] for i in group) or 'none']=k
        print('trusted role matches',n,results)
        if n<2: assert max(results.values())==1
        if n==2: assert results['ac']==2 and sum(results.values())==7
        if n>=3: assert set(results.values())=={6}


def false_friend():
    def clocks(m,n):
        return Device('ab',tuple((((x+1)%m)*n+y,x*n+(y+1)%n)
                     for x in range(m) for y in range(n)),
                     tuple(int(i==0) for i in range(m*n)))
    a,b=clocks(2,3),clocks(3,2)
    for c in ('ab','ba'):
        k,_,_=shared(a,b,[c])
        w=mismatch(a,b,c)
        print('fixed physical names ab, proposed',c,'states',k,'mismatch',w)
        assert (k,w)==((1,'aa') if c=='ab' else (6,None))


if __name__=='__main__':
    transient()
    triangle()
    anchors()
    false_friend()
