"""Exact rational schedules and affine displays for every single removal."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

E = F(1,100)
ABC = ((-1,11,19,30), (-1,10,21,29), (1,9,20,31))


def fields(grid, radius):
    ticks = []
    for row in Path(__file__).with_name('fields.txt').read_text().splitlines():
        n,r,w,*values = map(int,row.split())
        if (n,r)==(grid,radius) and w in (90,94,98):
            ticks += [v for v in values if v>300000000][:2]
    assert len(set(ticks))==len(ticks)==6
    return tuple(F(v-min(ticks),max(ticks)-min(ticks)) for v in sorted(ticks))


def regular(k):
    return tuple(F(i,k) for i in range(k+1))


def panel(s,e):
    k = len(s)-1
    rows = []
    for i in range(1,k+1):
        row = list(s)
        if i<k:
            row[0] -= e
            row[i] += e
            row[i+1] -= e
        else:
            row[0] += e
            row[1] -= e
            row[k] += e
        rows.append(tuple(row))
    return rows


def removal(s,e,j):
    # One-based j denotes the observer left out.
    k = len(s)-1
    h = e/(8*k)
    delta = s[1]*h/4
    p = [0]+[-i if i<=j<k else k-i for i in range(1,k)]+[0]
    t = tuple(x*(1+h*v) for x,v in zip(s,p))
    fits = {}
    for i in range(1,k+1):
        if i==j:
            continue
        fits[i] = (-delta,s[i+1]/t[i+1]) if i<k else (delta,F(1))
    return t,fits,e-delta


def verify(s,e):
    k = len(s)-1
    assert s[0]==0 and s[-1]==1 and min(b-a for a,b in zip(s,s[1:]))>2*e
    rows = panel(s,e)
    assert all(max(abs(a-b) for a,b in zip(r,s))==e for r in rows)
    values = 0
    for j in range(1,k+1):
        t,fits,eps = removal(s,e,j)
        assert t[0]==0 and t[-1]==1 and all(a<b for a,b in zip(t,t[1:]))
        assert eps<e and set(fits)==set(range(1,k+1))-{j}
        for i,(a,b) in fits.items():
            assert b>0
            assert max(abs(y-a-b*v) for y,v in zip(rows[i-1],t))<=eps
            values += len(t)
    return values


def main():
    assert panel(regular(3),F(1,30))==[tuple(F(v,30) for v in r) for r in ABC]
    checked = removals = 0
    for k in range(2,25):
        checked += verify(regular(k),E)
        removals += k
    print('regular 3..25 events, removals',removals,'reading checks',checked)
    s = regular(24)
    t,_,eps = removal(s,E,1)
    print('24-clock critical radius',E,'all 23-clock panels fit at',eps)
    for j in (1,12,24):
        t,_,eps = removal(s,E,j)
        print('drop',j,'t1 t12 t23',t[1],t[12],t[23])
    checked = 0
    for grid,rad in product((500,1000,2000),(117,120,123)):
        s = fields(grid,rad)
        checked += verify(s,E)
        print(grid,rad,'5 clocks, any 4 fit at',f'{float(removal(s,E,1)[2]):.10f}')
    print('field 6 events, removals 45 reading checks',checked)


if __name__=='__main__':
    main()
