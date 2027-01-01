"""Recover two quadratic paths despite a differential affine trend."""
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt
from pathlib import Path

TRIPLES = list(combinations(range(4), 3))


def schedule(n=2000, radius=120):
    # Same selection as 018/events.py. Endpoints are normalization markers.
    events = []
    for line in Path(__file__).with_name('fields.txt').read_text().splitlines():
        grid, r, w, *times = map(int, line.split())
        if (grid, r) == (n, radius) and w in (90, 94, 98):
            events.extend([v for v in times if v > 300000000][:2])
    assert len(set(events)) == len(events) == 6
    first, *middle, last = sorted(events)
    return tuple(F(v-first, last-first) for v in middle)


def q(t):
    return t*(1-t)


def data(u, a, gap, offset=F(1, 40), drift=F(-1, 9)):
    x = tuple(t-a*q(t) for t in u)
    z = tuple(gap*q(t)+offset+drift*v for t, v in zip(u, x))
    return x, z


def chord(x, z, triple):
    i, j, k = triple
    w = (x[j]-x[i])/(x[k]-x[i])
    return z[j] - ((1-w)*z[i]+w*z[k])


def bend(x, z, triple):
    i, j, k = triple
    return chord(x, z, triple)/((x[j]-x[i])*(x[k]-x[j]))


def inverse(x, a):
    return tuple(2*v/(1-a+sqrt((1-a)**2+4*a*v)) for v in x)


def ratio(x, a):
    p, r, s, t = [sqrt((1-a)**2+4*a*v) for v in x]
    return (s+t)*(r+t)/((p+r)*(p+s))


def recover(x, z):
    # For exact compatible synthetic inputs. No generating u or grid lookup.
    first, last = [bend(x, z, c) for c in (TRIPLES[0], TRIPLES[-1])]
    if first == last == 0:
        return None
    target = float(first/last)
    xx = tuple(map(float, x))
    lo, hi = -1., 1.
    for _ in range(60):
        mid = (lo+hi)/2
        if ratio(xx, mid) < target:
            lo = mid
        else:
            hi = mid
    a = (lo+hi)/2
    u = inverse(xx, a)
    gap = float(first)/bend(xx, tuple(map(q, u)), TRIPLES[0])
    rem = [float(v)-gap*q(t) for t, v in zip(u, z)]
    drift = (rem[-1]-rem[0])/(xx[-1]-xx[0])
    return (a, a+gap, rem[0]-drift*xx[0], drift, *u)


def main():
    grid = [F(i, 10) for i in range(-9, 10)]
    ok = ties = checks = 0
    for n, r in product((500, 1000, 2000), (117, 120, 123)):
        u = schedule(n, r)
        for a, b in product(grid, repeat=2):
            x, z = data(u, a, b-a)
            for i, j, k in TRIPLES:
                def sec(l, h):
                    return 1-a+a*(u[l]+u[h])
                assert bend(x, z, (i,j,k)) == (b-a)/(sec(i,j)*sec(i,k)*sec(j,k))
                checks += 1
            result = recover(x, z)
            if a == b:
                assert result is None
                ties += 1
                continue
            truth = a, b, F(1,40), F(-1,9), *u
            assert max(abs(v-float(t)) for v, t in zip(result, truth)) < 1e-11
            ok += 1
    print('9 schedules, exact triple identities', checks, 'recovered within 1e-11', ok, 'ties', ties)
    print('reference fractions', *(f'{float(v):.9f}' for v in schedule()))
    # Three labels, same x,z. A second admissible shape fits after changing drift.
    x = (F(1,5), F(1,2), F(4,5))
    z = tuple(q(v)/5 for v in x)
    for a in (0., .4):
        xx = tuple(map(float,x))
        u = inverse(xx, a)
        h = tuple(map(q, u))
        gap = float(bend(x,z,(0,1,2)))/bend(xx,h,(0,1,2))
        drift = (float(z[2]-z[0])-gap*(h[2]-h[0]))/(xx[2]-xx[0])
        base = float(z[0])-gap*h[0]-drift*xx[0]
        assert abs(a+gap)<1 and max(abs(base+drift*v+gap*t-float(y))
            for v,t,y in zip(xx,h,z)) < 1e-14
        print('three-point fit a b offset drift',*(f'{v:.8f}' for v in (a, a+gap, base, drift)))
    # At a=0 a quadratic differential error can exactly fake a nonzero gap.
    x, z = data(schedule(), 0, F(1,5))
    x0, z0 = data(schedule(), 0, 0)
    assert x == x0 and z == tuple(v+q(t)/5 for v,t in zip(z0,x0))
    print('quadratic nuisance twin: gap .2 and gap 0 give identical reports')


if __name__ == '__main__':
    main()
