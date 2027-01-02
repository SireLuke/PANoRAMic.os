"""Support probes on the prior planar fibers and a synthetic network test."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from network import sign, bfs, graph, local, nested

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'035'))
from fiber import vertices, minors, image, lift, pentagon


def width(d):
    return 14*d/(15*(d+8)*(3*d+16))


def check(d):
    poly = vertices(d)
    assert len(poly) == (5 if d else 4)
    lo, hi = (4-d)/(80+15*d), (6-d)/(120+15*d)
    points = {(a,(1+a)/7) for a in (lo, hi)}
    assert {p for p in poly if 7*p[1]-p[0] == 1} == points
    for a, b in poly:
        assert min(minors(lift(a,b,d)).values()) == 0
        assert image(lift(a,b,d)) == image(lift(0,0,d))
    left, normal, right = [max(7*b-a+t*a for a,b in poly) for t in (-1,0,1)]
    assert (left, normal, right) == (1-lo, 1, 1+hi)
    assert left+right-2 == hi-lo == width(d)
    return len(poly), left, normal, right, width(d)


def threshold(edges, target, w):
    g = graph(8, edges)
    d = bfs(g, (0,0))
    D = d[target]
    e = w/(2*D)
    worlds = []
    for s in (-1, 1):
        field = {v: w/2+s*sign(target)*sign(v)*min(r,D)*e for v,r in d.items()}
        assert field[0,0] == w/2
        assert min(field.values()) >= 0 and max(field.values()) <= w
        assert max(abs(field[x]+field[y]-w) for x,y in edges) == e
        worlds.append(field)
    assert [x[target] for x in worlds] == [0,w]
    return D, e


if __name__ == '__main__':
    pentagon()
    print('delta vertices left normal right width')
    for d in [Q(0), Q(1,10**8), Q(1,4), Q(1,2), Q(99,100)]:
        print(d, *check(d))
    values = [check(Q(i,128)) for i in range(128)]
    assert all(a[1] < b[1] and a[4] < b[4] for a,b in zip(values, values[1:]))
    print('128 rational slices, strict monotonicity sampled')
    w = width(Q(1,2))
    assert w == Q(4,1275)
    for design in (local,nested):
        edges = design(8)
        for v in graph(8, edges):
            if v != (0,0):
                threshold(edges, v, w)
        D,e = threshold(edges, (5,5), w)
        trial = Q(1,5000)
        assert (trial >= e) == (design == local)
        print(design.__name__, '63 exact threshold pairs, target (5,5), distance', D,
              'critical error', e, 'at', trial, 'ambiguous' if trial >= e else 'separated')
