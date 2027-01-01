"""Audit directly and with 022's decoder on matching visits."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations, combinations_with_replacement
from pathlib import Path
from random import Random
from hashlib import sha256
import sys
from policy import cells, request, collect, project
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'022'))
import mirror
assert sha256(Path(mirror.__file__).read_bytes()).hexdigest()=='cdc41ce5835e07b27d58eddcbe6069c3d0471b7808fc81bc261f878f953515fd'


def run(h,bad,flips,lie,values,noise,bogus,compare=False):
    theta=F(sum(values),4)
    def read(t,cell):
        r=request(cell)
        if t==bad:
            return lie*r,bogus
        s=-r if t in flips else r
        return s,r*values[cells.index(cell)]+(s-r)*theta+noise[t-1]
    rows,out,x=collect(read,h,1)
    assert x is not None and abs(x-theta)<=1
    assert any(a<=theta<=b for a,b in out) and len(rows)<=9+h
    if compare:
        kept=[v for v in rows if request(v[:3])==v[3]]
        left=int(len(rows)-len(kept)<=h)
        assert mirror.decode(kept,1,left)[0]==out
    return len(rows)


def upper():
    rng=Random(2301)
    for h in (0,1,2,3):
        tally=Counter()
        cap=9+h
        for bad in range(1,cap+1):
            for lie in (-1,0,1):
                for n in range(h+1):
                    for flips in combinations([i for i in range(1,cap+1) if i!=bad],n):
                        values=[rng.randint(-5,5) for _ in cells]
                        noise=[rng.choice((-1,0,1)) for _ in range(cap)]
                        k=run(h,bad,flips,lie,values,noise,rng.choice((-30,0,30)),True)
                        tally[k]+=1
        print('h',h,'padded fault scripts',sum(tally.values()),'stops',sorted(tally.items()))
    # Shift each initial pair to [0,spread]. Any pair except one must fit.
    # Third value may be arbitrary. Test a grid including large outliers.
    extra=early=0
    for ds in product((0,1,2,3,6),repeat=4):
        groups=[[0,z] for z in ds]
        out=project(groups,1,1)
        if not out:
            continue
        if out[-1][1]-out[0][0]<=2:
            early+=1
            continue
        j=ds.index(max(ds))
        for value in range(-8,10):
            other=[g[:] for g in groups]
            other[j].append(value)
            result=project(other,1,1)
            if result:
                assert result[-1][1]-result[0][0]<=2
                extra+=1
    print('spread grid early stops',early,'compatible third-value tests',extra)


def twins(cell,second):
    # World A with x=3 in the chosen cell and x=1 elsewhere, world B all -1.
    # All other b=+1 settings can report zero by centering their two levels.
    for theta,levels in [(F(3,2),[3 if c==cell else 1 for c in cells]),(-1,[-1]*4)]:
        a=cell[0]
        d=-a if theta>0 else 0
        for aa,b,m in product((-1,1),(-1,1),(0,1)):
            c=(aa,b,m)
            sign=request(c)
            offset=aa*(levels[cells.index((aa,-1,0))]-theta) if b==-1 else -aa*theta-F(d,2)
            y=offset+m*d+sign*theta
            if c in cells:
                assert y*sign==levels[cells.index(c)]
            if c!=cell:
                assert abs(y)<=1
            else:
                assert abs(y-2*sign*theta)<=1
                if second:
                    assert abs(y-sign*(2 if theta>0 else 0))<=1


def lower():
    # Check all command levels, including the positive B controls.
    for cell in cells:
        twins(cell,True)
    count=0
    commands=list(product((-1,1),(-1,1),(0,1)))
    for prefix in combinations_with_replacement(commands,7):
        cell=min(cells,key=prefix.count)
        assert prefix.count(cell)<=1
        for h in range(4):
            for ask in product((0,1),repeat=h+1):
                hits=prefix.count(cell)+max(0,sum(ask)-h)
                assert hits<=2
                if hits==2:
                    assert all(ask) and prefix.count(cell)==1
                count+=1
    print('prefix count profiles',3432,'profiles times reduced suffixes',count)
    for cell in cells:
        for h in range(4):
            prefix=[c for c in cells for _ in range(1 if c==cell else 2)]
            data=[(*c,request(c),0) for c in prefix]+[(*cell,-request(cell),0)]*h
            data.append((*cell,request(cell),2*request(cell)))
            out,_=mirror.decode(data,1,1,h)
            assert all(any(l<=x<=u for l,u in out) for x in (-1,F(3,2)))
    print('last-hit twins covered by 022',16,'response gap 5/2')


if __name__=='__main__':
    lower()
    upper()
