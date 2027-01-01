"""Sharp coefficient ambiguity for the nine-round design. LP locates active rows.
All bounds are checked again using integer matrix arithmetic.
"""
from itertools import combinations
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from sympy import Matrix
from panel import N,K,block,read


def raw(rows,ids):
    # Reintroduce a free baseline in every round so the unit box stays on raw readings.
    eye = np.eye(len(ids),dtype=int)
    return np.vstack([np.column_stack((block(rows[i]),np.tile(eye[j],(N,1))))
                      for j,i in enumerate(ids)])


def certify(a):
    m,n = a.shape
    c = np.zeros(n,dtype=int)
    c[K-1]=1
    mat = np.vstack((a,-a))
    lp = linprog(-c,mat,np.ones(2*m),bounds=(None,None),method='highs-ds')
    assert lp.success
    tight = np.where(lp.ineqlin.residual<1e-8)[0]
    assert len(tight)==n
    # Compute the basis inverse as an integer matrix divided by one integer.
    B = Matrix(mat[tight].tolist())
    num,den = B.to_DM().inv_den()
    den = int(den)
    num = num.to_Matrix()
    if den<0:
        den,num = -den,-num
    v = num*Matrix.ones(n,1)
    dual = num[K-1,:]
    A = Matrix(mat.tolist())
    # Primal feasibility, dual feasibility and matching objectives.
    assert max(A*v)<=den
    assert min(dual)>=0 and dual*B==den*Matrix([c.tolist()])
    assert sum(dual)==v[K-1]
    return F(int(v[K-1]),den),[F(int(z),den) for z in v]


def ambiguity(rows,ids,x):
    # +/- x agree with the same zero records on seven good rounds up to radius one.
    others = sorted(set(range(9))-set(ids))
    effects = Matrix(x[:K])
    data = []
    for j,r in enumerate(rows):
        arr = Matrix(block(r).tolist())*effects
        if j in ids:
            arr += Matrix.ones(N,1)*x[K+ids.index(j)]
            assert max(map(abs,arr))<=1
            y = Matrix.zeros(N,1)
        else:
            y = arr if j==others[0] else -arr
        data.append((arr,y))
    for sign in (-1,1):
        assert sum(1 for a,y in data if max(map(abs,sign*a-y))>1)<=1
    print('shared rounds',''.join(map(str,ids)),'other rounds',*others)
    print('possible signed coefficients at radius one',-x[K-1],x[K-1])


def main():
    rows = read()
    results = []
    for ids in combinations(range(9),7):
        v,x = certify(raw(rows,ids))
        print(''.join(map(str,ids)),v,f'{float(v):.8f}')
        results.append((v,ids,x))
    bound,ids,x = max(results)
    print('certified optima',len(results),'max coefficient radius per error unit',
          bound,f'{float(bound):.9f}')
    ambiguity(rows,ids,x)
    print('unit coefficient separation, first ambiguous error',1/(2*bound),
          f'{float(1/(2*bound)):.10f}')


if __name__=='__main__':
    main()
