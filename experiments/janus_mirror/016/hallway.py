"""Finite toy channel. Exact rational and exhaustive checks, no random seed."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from collections import defaultdict
from math import lcm

def record(law, deadline):
    d=defaultdict(F)
    for t,p in law.items():
        d[t if t is not None and t<=deadline else None]+=p
    assert sum(d.values())==1
    return d

def silence():
    # One classical report buffered by t=2. Last possible generation t=2.
    late={2:F(1,4),8:F(3,4)}
    loss={2:F(1,4),None:F(3,4)}
    print('deadline / late delivery CDF / loss delivery CDF / TV / model accuracy')
    for h in range(10):
        a,b=record(late,h),record(loss,h)
        tv=sum(abs(a[k]-b[k]) for k in set(a)|set(b))/2
        assert tv==(0 if h<8 else F(3,4))
        print(h,1-a[None],1-b[None],tv,(1+tv)/2)
    # A partial identification check with quarters of mass, observed through H=2.
    possible=set()
    for i in range(4):
        alt={2:F(1,4),8:F(i,4),None:F(3-i,4)}
        assert record(alt,2)[2]==record(late,2)[2] and record(alt,2)[None]==F(3,4)
        possible.add(alt[None])
    assert possible=={F(i,4) for i in range(4)}
    print('compatible permanent loss on quarter grid',*sorted(possible))
    for n in (1,2,3,12,13,14,24,72):
        p=F(1,5)
        miss=(1-p)**n
        print('episodes',n,'no delivery independent %.8g shared %.3g'%(miss,1-p))
    assert F(4,5)**13>F(1,20)>F(4,5)**14
    print('first independent count below 5 percent',14)

def windows():
    # 24 possible shifts of a rectangular gate, width w. Each trial spends two slots.
    N=24
    count=0
    print('width / separation / any / both / masked 015 accuracy / independent any / independent both')
    for w,d in product(range(N+1),range(N)):
        flags=[(j<w,(j+d)%N<w) for j in range(N)]
        a=F(sum(any(f) for f in flags),N)
        b=F(sum(all(f) for f in flags),N)
        p=F(w,N)
        assert b==F(max(0,w-d)+max(0,w-(N-d)),N)
        assert a+b==2*p
        jitter=list(product(range(N),repeat=2))
        assert sum(i<w or j<w for i,j in jitter)==(2*p-p*p)*N*N
        assert sum(i<w and j<w for i,j in jitter)==p*p*N*N
        if w in (0,6,12,18,24) and d in (0,3,6,12):
            print(w,d,a,b,F(1,2)+F(2,5)*a,2*p-p*p,p*p)
        count+=1
    print('two-use schedules',count)
    # Three attempts on the same phase circle. All unordered schedules up to fixing first slot.
    for w in (1,6,8,12):
        def seen(S):
            return F(sum(any((j+d)%N<w for d in S) for j in range(N)),N)
        vals=[seen((0,i,j)) for i,j in combinations_with_replacement(range(N),2)]
        assert len(vals)==300 and max(vals)==seen((0,8,16))==min(1,F(3*w,N))
        assert min(vals)==seen((0,0,0))==F(w,N)
        print('width',w,'3 attempts locked / staggered / independent / 24 locked / 24 staggered',
              min(vals),max(vals),1-(1-F(w,N))**3,seen([0]*24),seen(range(24)))

def phase_clocks():
    print('periods / exact repeat / first ambiguous shift > 2 at +/-1 / shared reading')
    for periods in [(12,),(12,12,12),(12,18,24),(12,17,23),(12,16,20),(12,13,14)]:
        # Circular errors. Ignore shifts <=2 which already lie inside the timing resolution.
        def readings(d,e):
            return set(product(*[{(d+i)%p for i in range(-e,e+1)} for p in periods]))
        L=lcm(*periods)
        assert all(any(d%p for p in periods) for d in range(1,L))
        assert readings(0,0)==readings(L,0)
        zero=readings(0,1)
        first=next(d for d in range(3,L+1) if zero & readings(d,1))
        assert first==next(d for d in range(3,L+1) if all(min(d%p,(-d)%p)<=2 for p in periods))
        print(periods,L,first,min(zero & readings(first,1)))
    # Search all pairs in a declared box. The longest exact repeat need not win with noise.
    designs=[]
    for a,b in combinations_with_replacement(range(12,25),2):
        P=(12,a,b)
        d=next(d for d in range(3,lcm(*P)+1) if all(min(d%p,(-d)%p)<=2 for p in P))
        designs.append((d,lcm(*P),P))
    print(len(designs),'designs with first clock 12 and two periods in [12,24]')
    print('largest exact repeat, ties broken by noisy range then periods',max(designs,key=lambda v:(v[1],v[0],v[2])))
    print('largest noisy range, ties broken by exact repeat then periods',max(designs))

if __name__=='__main__':
    silence()
    windows()
    phase_clocks()
