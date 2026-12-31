"""C/E/F. Exact finite source model and rational depth experiments."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

def feasible(reports,k):
    # Source keys represent exact copies of one reading, not independent votes.
    sources={}
    for source,value in reports:
        if source in sources and sources[source]!=value:
            return ''
        sources[source]=value
    return ''.join(x for x in 'ABC' if sum(v!=x for v in sources.values())<=k)

def consensus():
    shared=[(0,'A')]*23+[(1,'B')]
    distinct=list(enumerate('A'*23+'B'))
    trials=[
        ('24 roots, one possible fault',distinct,1,'A'),
        ('two roots, one possible fault',shared,1,'AB'),
        ('two roots, no faults',shared,0,''),
        ('two roots, two possible faults',shared,2,'ABC'),
        ('one extra A',shared+[(2,'A')],1,'A'),
        ('one extra B',shared+[(2,'B')],1,'B'),
        ('three extra C',shared+[(i,'C') for i in range(2,5)],2,'C')]
    for name,rows,k,want in trials:
        got=feasible(rows,k)
        assert got==want
        print(name,'=>',got or 'INCONSISTENT')
    for d in range(65):
        # Arbitrary-depth exact relays inherit the original source label.
        assert feasible([(0,'A'),(1,'B')]+[(0,'A')]*d,1)=='AB'
    counts=Counter()
    for n in range(1,7):
        for raw in product('ABC',repeat=n):
            for k in range(n+1):
                rows=list(enumerate(raw))
                result=feasible(rows,k)
                # Enumerate the possible true roots of all compatible worlds.
                expected={x for x in 'ABC' if raw.count(x)>=n-k}
                assert set(result)==expected
                counts[len(result)]+=1
                for item in rows:
                    assert feasible(rows+[item],k)==result
    print('Exhaustive labeled-report/budget checks',sum(counts.values()),sorted(counts.items()))

def propagate(bounds,g,eta,reports=None):
    lo,hi=bounds
    x,y=sorted((1+g*(lo-1),1+g*(hi-1)))
    x,y=x-eta,y+eta
    if reports is not None:
        x,y=max(x,reports[0]),min(y,reports[1])
    return (x,y) if x<=y else None

def label(I):
    if I is None:
        return 'INCONSISTENT'
    if I[0]>0:
        return 'TRUE'
    return 'FALSE' if I[1]<=0 else 'UNRESOLVED'

def depth():
    eta=F(1,64)
    start=(1-F(1,16),1+F(1,16))
    for g,want in [(F(1,2),None),(F(1),60),(F(2),4)]:
        I=start
        first=None
        for d in range(81):
            radius=g**d/16+eta*sum(g**i for i in range(d))
            assert I==(1-radius,1+radius)
            if first is None and label(I)!='TRUE':
                first=d
            I=propagate(I,g,eta)
        assert first==want
        print('Gain',g,'first unresolved',first if first else 'none through 80')
    I=start
    for d in range(4):
        old=I
        I=propagate(old,2,eta)
    assert I==(F(-15,64),F(143,64))
    assert label(propagate(old,2,eta, (F(7,8),F(9,8))))=='TRUE'
    assert label(propagate(old,2,eta, (3,4)))=='INCONSISTENT'
    assert label(propagate(old,2,eta, (F(-1,8),0)))=='FALSE'
    print('Depth four endpoints',*I,'fresh interval can restore, reject, or contradict')
    # Reusing one offset b at every step differs from permitting fresh b_i.
    for d in range(1,11):
        shared=[sum((-1)**i*b for i in range(d)) for b in (-F(3,4),F(3,4))]
        fresh=[sum((-1)**i*b for i,b in enumerate(seq))
               for seq in product((-F(3,4),F(3,4)),repeat=d)]
        assert max(shared)==F(3,4)*(d%2) and max(fresh)==F(3,4)*d
    print('Alternating gain, depth two: shared radius 0, fresh radius 3/2')

if __name__=='__main__':
    consensus()
    depth()
