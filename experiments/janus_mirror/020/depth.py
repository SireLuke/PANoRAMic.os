"""Compare two dyadic schedules with exactly the same number of checks."""
from fractions import Fraction as F
from scipy.optimize import linprog
import numpy as np


def checks(d,mode):
    n = 2**d
    for j in range(1,d+1):
        stride = n//(2**j)
        for i in range(stride,n,2*stride):
            step = stride if mode=='local' else min(i,n-i)
            yield i-step,i,i+step


def solve(d,mode,p):
    n = 2**d
    error = [F(0)]+[None]*(n-1)+[F(0)]
    for l,i,r in checks(d,mode):
        assert l+r==2*i and error[i] is None
        error[i] = (error[l]+error[r])/2 + F(r-l,n)**p
    assert None not in error
    return error


def linear(d,mode,p):
    n = 2**d
    rows = np.zeros((n-1,n-1))
    budget = []
    for j,(l,i,r) in enumerate(checks(d,mode)):
        rows[j,i-1]=1.
        if l: rows[j,l-1]=-.5
        if r<n: rows[j,r-1]=-.5
        budget.append(((r-l)/n)**p)
    values = []
    for c in -np.eye(n-1):
        result = linprog(c, np.vstack((rows,-rows)),budget+budget,bounds=(None,None))
        assert result.success
        values.append(-result.fun)
    return values


def main():
    count = points = 0
    print('depth checks local-fixed long-fixed both-proportional local-squared long-squared')
    for d in range(1,13):
        n = 2**d
        peaks = []
        for p in (0,1,2):
            a,b = [solve(d,m,p) for m in ('local','long')]
            if p==0:
                assert max(a)==2*F(d,3)+F(2,9)*(1-F(-1,2)**d)
                assert max(b)==2*(1-F(1,n))
            if p==2:
                assert a==b==[F(4*i*(n-i),n*n) for i in range(n+1)]
            if p==1:
                assert a==b
                points += n-1
            for mode,row in zip(('local','long'),(a,b)):
                # These explicit extremizers preserve time order at delta=1/8192.
                assert all(y-x>F(-8192,n) for x,y in zip(row,row[1:]))
                if d<=5:
                    vals = linear(d,mode,p)
                    assert max(abs(float(f)-v) for f,v in zip(row[1:-1],vals))<1e-9
                    count += len(vals)
            peaks.extend([max(a)] if p==1 else [max(a),max(b)])
        print(d,n-1,*(f'{float(z):.8f}' for z in peaks))
    print('proportional and squared pointwise equalities each',points,'LP objectives',count)
    for p in (0,.5,1,1.5,2,3):
        a,b = [solve(3,m,p)[3] for m in ('local','long')]
        assert abs(a-b-(.5+.25**p-.75**p))<1e-12
        print('3/8 exponent',p,'local minus long',f'{float(a-b):.9f}')


if __name__=='__main__':
    main()
