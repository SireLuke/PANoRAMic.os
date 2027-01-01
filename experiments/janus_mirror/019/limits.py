"""Bounded noise, independent linear programs and a third observer."""
from fractions import Fraction as F
from itertools import product
from math import prod
from scipy.optimize import linprog
from paths019 import TRIPLES, chord, data, q, schedule, recover


def radius(x, z):
    return max(abs(chord(x, z, c)) for c in TRIPLES)/2


def lp_radius(x, z):
    pairs = list(zip(map(float, x), map(float, z)))
    mat, rhs = [], []
    for t, y in pairs:
        for s in (-1, 1):
            mat.append([s, s*t, -1])
            rhs.append(s*y)
    result = linprog([0,0,1], mat, rhs, bounds=[(None,None)]*2+[(0,None)])
    assert result.success
    return result.fun


def interval(x, z, h, eps):
    # h is supplied only in the calibrated shape example.
    lower, upper = [], []
    for c in TRIPLES:
        value, weight = chord(x, z, c), chord(x, h, c)
        assert weight > 0
        lower.append((value-2*eps)/weight)
        upper.append((value+2*eps)/weight)
    return max(lower), min(upper)


def main():
    u = schedule()
    x, z = data(u, F(1,4), F(1,100))
    h = tuple(map(q, u))
    r = radius(x, z)
    print('reference a=.25 gap=.01, sharp vertical tolerance on z', f'{float(r):.12f}')
    print('chord residuals', *(f'{float(chord(x,z,c)):.12f}' for c in TRIPLES))
    # A best affine fit is the endpoint chord shifted up by half the bulge.
    line = tuple(z[0]+(t-x[0])*(z[-1]-z[0])/(x[-1]-x[0])+r for t in x)
    assert max(abs(v-w) for v,w in zip(line,z)) == r
    halfway = tuple((v+w)/2 for v,w in zip(line,z))
    assert radius(x, halfway) == r/2
    print('two-world ambiguity at half radius',f'{float(r/2):.12f}')
    for e in (F(0), F(1,5000), r, 2*r):
        low, high = interval(x,z,h,e)
        print('known a tolerance, gap interval', *(f'{float(v):.12f}' for v in (e,low,high)))
    count = 0
    for n, rad in product((500,1000,2000),(117,120,123)):
        t = schedule(n, rad)
        xx, zz = data(t, F(1,4), F(1,100))
        for perturb in product((-1,0,1), repeat=4):
            obs = tuple(v+F(p,1000) for v,p in zip(zz,perturb))
            assert abs(lp_radius(xx,obs)-float(radius(xx,obs))) < 1e-10
            count += 1
    print('arbitrary perturbations, LP vs exact radius within 1e-10', count)
    # A third reference is withheld entirely from the first two receivers.
    # Use its first two labels to estimate a one-parameter common warp,
    # and test predictions on the two previously unused reference readings.
    c = F(1,3)
    v = tuple(t-c*q(t) for t in u)
    xx, zz = data(v, F(1,4), F(1,100))
    decoded = recover(xx, zz)[4:]
    assert max(abs(d-float(t)) for d,t in zip(decoded,v)) < 1e-11
    # Use exact v below to isolate reference error from inversion roundoff.
    def audit(ref):
        fits = [(t-w)/q(t) for t,w in zip(ref[:2],v[:2])]
        assert fits[0] == fits[1]
        residuals = [abs(t-fits[0]*q(t)-w) for t,w in zip(ref[2:],v[2:])]
        return fits[0], max(residuals), max(abs(t-w) for t,w in zip(ref[2:],v[2:]))
    for name, ref in [('shared',v),('independent',u)]:
        est, err, diff = audit(ref)
        assert est == (0 if name=='shared' else c) and err == 0
        print('third', name, 'fit, held-out model error, held-out identity error',
              est, err, f'{float(diff):.12f}')
    # This quartic
    # vanishes on the two fitting labels and changes both validation labels.
    bad = tuple(w+q(t)*(t-u[0])*(t-u[1])/10 for w,t in zip(v,u))
    assert bad[:2] == v[:2]
    print('held-out errors under quartic contamination',
          *(f'{float(abs(b-w)):.12f}' for b,w in zip(bad[2:],v[2:])))
    # An increasing sixth-degree map fixes every sampled label and both endpoints.
    def hidden(t):
        return t+q(t)*prod(t-y for y in u)/10
    assert all(hidden(t)==t for t in (0,*u,1))
    print('invisible warp at 1/2', f'{float(hidden(F(1,2))-F(1,2)):.12f}')


if __name__ == '__main__':
    main()
