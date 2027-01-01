"""Restore exact cancellation with adjustable coupling strengths on irregular sites."""
from fractions import Fraction as F
from itertools import combinations, product
from math import sin
from scipy.optimize import linprog
from paths019 import q, data, schedule


def vertices(x):
    # Two free coordinates are fixed by zero total weight and first moment.
    for i,j in combinations(range(4),2):
        k,l = sorted(set(range(4))-{i,j})
        for s,t in product((-1,1),repeat=2):
            w = [0]*4
            w[k], w[l] = s,t
            w[i] = ((s+t)*x[j]-s*x[k]-t*x[l])/(x[i]-x[j])
            w[j] = -s-t-w[i]
            if max(map(abs,w)) <= 1:
                assert sum(w)==sum(y*v for y,v in zip(x,w))==0
                yield tuple(w)


def main():
    count = 0
    grid = list(product((500,1000,2000),(117,120,123),[F(i,10) for i in range(-9,10)]))
    for n,r,a in grid+[(2000,120,F(1,4))]:
        u = schedule(n,r)
        x,_ = data(u,a,0)
        h = list(map(q,u))
        def response(w):
            return sum(y*v for y,v in zip(h,w))
        w = max(vertices(x),key=response)
        # Geometry alone selects one maximizer for every strictly concave profile.
        ratio = (x[3]-x[1])/(x[2]-x[0])
        direct = tuple(t/max(1,ratio) for t in (-ratio,1,ratio,-1))
        assert direct == w
        amp = response(w)
        assert amp>0
        lp = linprog([-float(y) for y in h],A_eq=[[1]*4,list(map(float,x))],
                     b_eq=[0,0],bounds=(-1,1))
        assert lp.success and abs(-lp.fun-float(amp))<1e-10
        # Verify the protected coherence directly for arbitrarily selected drift.
        for drift in (0.,-2.,5.):
            phases = [abs(float(v))*(.4+drift*float(y)+float(z)) for v,y,z in zip(w,x,h)]
            relative = sum(p if v>0 else -p for v,p in zip(w,phases))
            assert abs(relative-float(amp))<1e-12
        count += 1
        if (n,r,a)==(2000,120,F(1,4)):
            print('reference exact ratio',ratio)
            print('reference optimum coefficients', *(f'{float(v):.9f}' for v in w))
            print('reference response per unit signal', f'{float(amp):.9f}')
            print('success at +/-1 radian multiplier, no local noise',f'{(.5+sin(float(amp))/2):.9f}')
            rounded = [round(v,2) for v in w]
            print('rounded .01 weights, residual offset and slope coefficients',
                  *(f'{float(v):.9f}' for v in (sum(rounded),sum(v*y for v,y in zip(rounded,x)))))
    print('adjustable coupling, exact vertices vs LP',count,'schedules')


if __name__=='__main__':
    main()
