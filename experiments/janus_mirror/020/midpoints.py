"""Indistinguishable common time warps and recursive midpoint error."""
from fractions import Fraction as F
from itertools import product
from witness import fields


def warp(t):
    return t-t*(1-t)/3


def records(times):
    return tuple(tuple(7*i+F(50+i,50)*t for t in times) for i in range(24))


def shared():
    for n,r in product((500,1000,2000),(117,120,123)):
        u = fields(n,r)
        v = tuple(map(warp,u))
        # World I applies the same nonlinearity before each affine display.
        first = tuple(tuple(7*i+F(50+i,50)*(t-t*(1-t)/3) for t in u) for i in range(24))
        # World II has different physical spacing and affine displays.
        second = records(v)
        assert first==second and u!=v
        print(n,r,'matching readings',sum(map(len,first)),
              'largest normalized displacement',f'{float(max(a-b for a,b in zip(u,v))):.9f}')
    # An independent equal-duration midpoint vs a midpoint defined in display units.
    assert F(1,2)-warp(F(1,2))==F(1,12)
    print('independent midpoint displays',warp(F(1,2)),'identity discrepancy',F(1,12))
    print('per-reading radius for an affine display at known midpoint',F(1,24))
    # With no independent relation, the common labels can be equally spaced by construction.
    print('self-timed midpoint displays 1/2, true fraction sqrt(5/2)-1',
          f'{(2.5**.5-1):.9f}')


def build(depth,delta,signs=None):
    row = [F(0),F(1)]
    idx = 0
    for _ in range(depth):
        nxt = [row[0]]
        for a,b in zip(row,row[1:]):
            s = 1 if signs is None else signs[idx]
            nxt.extend(((a+b)/2+s*delta,b))
            idx += 1
        row = nxt
    return row


def factor(depth):
    return 2*F(depth,3)+F(2,9)*(1-F(-1,2)**depth)


def deviation(row):
    return max(abs(y-F(i,len(row)-1)) for i,y in enumerate(row))


def main():
    shared()
    delta = F(1,8192)
    for d in range(1,13):
        row = build(d,delta)
        assert all(a<b for a,b in zip(row,row[1:]))
        assert deviation(row)==delta*factor(d)
        i = max(range(len(row)),key=lambda i:row[i]-F(i,1<<d))
        print('depth',d,'midpoints',2**d-1,'factor',factor(d),
              'witness',F(i,1<<d),'error',f'{float(deviation(row)):.10f}')
    count = 0
    for depth in (1,2,3,4):
        # Exact integer recursion in units of delta/2**depth.
        largest = 0
        for choices in product((-1,1),repeat=2**depth-1):
            it = iter(choices)
            row = [0,0]
            for level in range(depth):
                nxt = [row[0]]
                for a,b in zip(row,row[1:]):
                    assert (a+b)%2==0
                    nxt.extend(((a+b)//2+next(it)*2**depth,b))
                row = nxt
            largest = max(largest,max(map(abs,row)))
            count += 1
        assert F(largest,2**depth)==factor(depth)
    print('exhaustive signed midpoint trees through depth 4',count)


if __name__=='__main__':
    main()
