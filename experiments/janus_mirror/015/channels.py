"""015. Exact finite-use calculations for stipulated channels. No horizon dynamics."""
from fractions import Fraction as F
from itertools import product
from math import comb
from collections import defaultdict
import numpy as np

def success(ps,e,flip,mode):
    # X is chosen once with uniform prior. S is an independent hidden binary mask.
    # A records X xor S or erasure. B samples S with error e. No feedback.
    dist=[{(s,()):F(1,2) for s in range(2)} for _ in range(2)]
    for p in ps:
        for x in (0,1):
            nxt=defaultdict(F)
            for (s,record),prob in dist[x].items():
                for r,w in ((-1,1-p),(x^s,p)):
                    for b,v in ((s,1-e),(1-s,e)):
                        obs={'A':r,'B':b,'copy':(r,r),'joint':(r,b),'unmasked':(-1 if r<0 else x)}[mode]
                        for h,t in ((s,1-flip),(1-s,flip)):
                            if prob*w*v*t:
                                nxt[h,record+(obs,)]+=prob*w*v*t
            dist[x]=nxt
    out=[]
    for d in dist:
        marginal=defaultdict(F)
        for (_,r),w in d.items(): marginal[r]+=w
        assert sum(marginal.values())==1
        out.append(marginal)
    a,b=out
    return sum(max(a[r],b[r]) for r in set(a)|set(b))/2

def discrimination(ps):
    # One + probe per use. Compare coherent success vs Z measurement/repreparation.
    # X measurement yields + always on coherent success, unbiased otherwise.
    return 1-F(1,2)*np.prod([1-p/2 for p in ps],dtype=object)

def matrix_checks():
    I=np.eye(2,dtype=complex)
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1.,-1.])
    bell=np.array([1,0,0,1])/np.sqrt(2)
    state=np.outer(bell,bell)
    for p in np.linspace(0,1,101):
        # Unflagged replacement by a maximally mixed qubit on loss.
        J=p*state+(1-p)*np.eye(4)/4
        assert np.linalg.eigvalsh(J).min()>-1e-12
        assert np.allclose(J.reshape(2,2,2,2).trace(axis1=1,axis2=3),I/2)
        pt=J.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
        assert abs(np.linalg.eigvalsh(pt).min()-(1-3*p)/4)<1e-12
        if p<=1/3:
            Jmp=sum((state+np.kron(I,M)@state@np.kron(I,M))/6 for M in (X,Y,Z))
            assert np.allclose(J,3*p*Jmp+(1-3*p)*np.eye(4)/4)
        # Local trace-preserving operations on the interior half alone.
        kraus=[np.diag([1,np.sqrt(1-p)]),np.array([[0,np.sqrt(p)],[0,0]])]
        after=sum(np.kron(K,I)@state@np.kron(K,I).conj().T for K in kraus)
        assert np.allclose(after.reshape(2,2,2,2).trace(axis1=0,axis2=2),I/2)
    print('101 unflagged Choi matrices and local-operation controls passed')

def main():
    matrix_checks()
    e=F(1,10)
    cases=0
    for k in range(11):
        p=F(k,10)
        for n in (1,2,3,4):
            ps=[p]*n
            for flip in (F(0),F(1,2),F(1)):
                scores=[success(ps,e,flip,m) for m in ('A','B','copy','joint','unmasked')]
                assert scores[:3]==[F(1,2)]*3
                assert scores[3]<=scores[4]==1-(1-p)**n/2
                if n==2 and flip==F(1,2):
                    assert scores[3]==F(1,2)+(F(1,2)-e)*(1-(1-p)**2)
                assert discrimination(ps)==1-sum(comb(n,i)*p**i*(1-p)**(n-i)/2**i for i in range(n+1))/2
                cases+=1
    print(cases,'matched-resource and discrimination tests')
    for p in [F(0),F(1,100),F(1,10),F(1,2),F(1)]:
        ps=[p,p]
        print('p',p,'joint %.6f unmasked %.6f X-test %.7f'%(
            success(ps,e,F(1,2),'joint'),1-(1-p)**2/2,discrimination(ps)))
    for flip in (F(0),F(1,2),F(1)):
        print('mask flip',flip,'joint',*[str(success([F(1,2)]*n,e,flip,'joint')) for n in (1,2,3,4)])
    for ps in ([F(0),F(1)],[F(1,2)]*2):
        print('schedule',*ps,'joint',success(ps,e,F(1,2),'joint'),'X-test',discrimination(ps))
    assert success([F(1)]*2,F(1,2),F(1,2),'joint')==F(1,2)

if __name__=='__main__':
    main()
