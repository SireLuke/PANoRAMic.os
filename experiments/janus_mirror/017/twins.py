"""Joint counterexample. Reuse clock histories at each synthetic mass on a common model axis."""
from fractions import Fraction as F
from bounce import F as mass, shape
from histories import TIMES, BAD, BIAS, Z, read
from clocks import A, ALL, U

if __name__=='__main__':
    # A normalized experiment. Each system has its own receiver intercept in [.4,.9].
    # The same reset table is stipulated for each. This is not four spacetime solutions.
    g=F(5,4)
    t=tuple(TIMES[i] for i in (1,0,2))
    lag=(0,70000000,30000000)
    # Round the exponential table to billionths and then use exact rational arithmetic.
    E=[F(round(float(v)*U)) for v in .02+.35*mass+.2*shape(.5)]
    diff=E[3]-3*E[2]+3*E[1]-E[0]
    d=diff/8
    Q=[v+sign*d for v,sign in zip(E,(1,-1,1,-1))]
    assert Q[3]-3*Q[2]+3*Q[1]-Q[0]==0 and Q[0]-2*Q[1]+Q[2]>0
    def reports(D,b,times):
        assert 400000000<=D<=900000000 and abs(b)<=10000000
        out=[]
        for u,j in zip(times,lag):
            assert A<=u<=480000000
            out.append((D+g*(u-A)+j,tuple(v+b for v in read(u,BAD))))
        assert out==sorted(out)
        return out
    print('f / E / Q / shifted emission / alternative bias / exact match')
    for f,e,q in zip(mass,E,Q):
        shift=(e-q)/g
        shifted=tuple(u+shift for u in t)
        assert all(not any(min(u,v)<=z<=max(u,v) for w in ALL for z in Z[w]) for u,v in zip(t,shifted))
        original=reports(e,BIAS,t)
        twin=reports(q,BIAS-shift,shifted)
        assert original==twin
        print(f,*['%.10f'%(v/U) for v in (e,q,shift,BIAS-shift)],original==twin)
    print('12 arrival stamps and 48 timer readings identical')
    print('third difference in billionths',diff,'distance in billionths',d)
    # Two known emission times with zero known lag make D and g measurable independently of b.
    def markers(D):
        x,y=60000000,120000000
        p,q=D+g*x,D+g*y
        slope=(q-p)/(y-x)
        assert slope==g and p-slope*x==D
        return p,q
    assert all(markers(e)!=markers(q) for e,q in zip(E,Q))
    print('ideal synchronized markers separate all four pairs')
    # Noisy reference signals. Errors in p and q add as 2*dp - dq.
    # The third difference weights have absolute sum 8. All extremes attainable.
    from itertools import product
    weights=(-1,3,-3,1)
    errors=[sum(w*(2*u-v) for w,u,v in zip(weights,tags[::2],tags[1::2]))
            for tags in product((-1,1),repeat=8)]
    assert min(errors)==-24 and max(errors)==24
    print('marker corners',len(errors),'largest error multiplier in contrast',max(errors))
    print('robust discrimination requires marker error below %.10f'%(diff/(48*U)))
