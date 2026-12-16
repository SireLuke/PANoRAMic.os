"""GEO-LIGHT-002: exact minimal-shell pair census + coupled Gibbs kernel.
Requires Python 3 and NumPy. No full theta-series or physical claim.
"""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import math, json
import numpy as np

def shell():
    g=sum(1<<i for i in (0,1,5,6,7,9,11)); words=[]
    for m in range(4096):
        w=0
        for j in range(12):
            if m>>j&1:w^=g<<j
        words.append(w|((w.bit_count()%2)<<23))
    assert Counter(w.bit_count() for w in words)=={0:1,8:759,12:2576,16:759,24:1}
    vs=[]
    for i,j in combinations(range(24),2):
        for a,b in product((-4,4),repeat=2):
            v=[0]*24;v[i]=a;v[j]=b;vs.append(v)
    for w in words:
        if w.bit_count()!=8:continue
        I=[i for i in range(24) if w>>i&1]
        for s in product((-2,2),repeat=8):
            if s.count(-2)%2:continue
            v=[0]*24
            for i,a in zip(I,s):v[i]=a
            vs.append(v)
    for j in range(24):
        for w in words:
            vs.append([(-3 if i==j else 1)*(-1 if w>>i&1 else 1) for i in range(24)])
    V=np.array(vs,dtype=np.int32)
    assert V.shape==(196560,24) and len(set(map(tuple,V)))==len(V)
    assert np.all((V*V).sum(1)==32)
    return V

def sphere_moment(p):
    # dot of two independent unit vectors in R^24
    if p%2:return F(0)
    z=F(1)
    for j in range(p//2): z*=F(2*j+1,24+2*j)
    return z

def main():
    V=shell();N=len(V); dots=[4,2,1,0,-1,-2,-4]
    # 12 deterministic representatives per construction family.
    refs=[int(i) for a,b in [(0,1104),(1104,98256),(98256,N)] for i in np.linspace(a,b-1,12,dtype=int)]
    h={4:1,2:4600,1:47104,0:93150,-1:47104,-2:4600,-4:1}
    for i in refs:
        D=V@V[i];assert np.all(D%8==0)
        assert Counter(map(int,D//8))==h
    # All rows follow using the established spherical 11-design theorem:
    # antipodes, dot alphabet, N, and unit-direction second/fourth moments uniquely fix counts.
    n2=N*sphere_moment(2)-2;n4=N*sphere_moment(4)-2
    # 2*a/4+2*b/16=n2; 2*a/16+2*b/256=n4
    a=(256*n4-16*n2)/24
    # Scaled equations: 8a+2b=16n2, 32a+2b=256n4
    b=(16*n2-8*a)/2
    assert a==h[2] and b==h[1] and N-2-2*a-2*b==h[0]
    moments=[]
    for p in range(0,15):
        d=sum(F(h[k],N)*F(k,4)**p for k in dots);s=sphere_moment(p)
        moments.append({'degree':p,'shell':str(d),'sphere':str(s),'difference':str(d-s)})
        if p<=11:assert d==s
    assert moments[12]['difference']!='0'
    P=[[1,4600,47104,93150,47104,4600,1],[1,2300,11776,0,-11776,-2300,-1],[1,1000,1024,-4050,1024,1000,1],[1,350,-704,0,704,-350,-1],[1,76,-320,486,-320,76,1],[1,-10,16,0,-16,10,-1],[1,-20,64,-90,64,-20,1]]
    mult=[1,24,299,2576,17250,95680,80730]
    # Recorded association eigenmatrix, not re-derived by this experiment.
    assert P[0]==[h[k] for k in dots]
    rows=[]
    for rho in [0,.1,.25,.5,.75,.83,.9,.99]:
        beta=1.;u=2*beta*rho
        w=[math.exp(u*k) for k in dots];den=math.fsum(h[k]*z for k,z in zip(dots,w))
        prob=[h[k]*z/den for k,z in zip(dots,w)]
        ev=[math.fsum(x*y for x,y in zip(row,w))/den for row in P]
        # Compare against the isotropic sphere at the same radius (series for E exp(s*T)).
        s=4*u;term=1.;total=1.;num=0.
        for j in range(1,100):
            term*=s*s/(2*j*(24+2*j-2));total+=term;num+=2*j*term
        sphere_alignment=num/(s*total) if s else 0.
        alignment=math.fsum(k*p/4 for k,p in zip(dots,prob))
        rows.append({'rho':rho,'shell_partition_ratio':den/N,'continuous_partition_ratio':(1-rho*rho)**-12,'mean_cosine':alignment,'sphere_mean_cosine':sphere_alignment,'shell_to_sphere_partition_ratio':den/N/total,'same_vector_probability':prob[0],'opposite_vector_probability':prob[-1],'normalized_kernel_eigenvalues':ev})
        assert abs(sum(prob)-1)<1e-12 and abs(ev[0]-1)<1e-12
        assert abs(sum(m*x for m,x in zip(mult,ev))-N*w[0]/den)<1e-9
        if rho>0:assert all(x>0 for x in ev)
    assert all(abs(x)<1e-14 for x in rows[0]['normalized_kernel_eigenvalues'][1:])
    # Exact sign symmetry of the pair partition, and pair-count conservation.
    pairs={str(k):N*h[k] for k in dots};assert sum(pairs.values())==N*N
    print(json.dumps({'claim':'minimal-shell restriction, not full discrete theta sum','shell_sha256_int8':sha256(V.astype('int8').tobytes()).hexdigest(),'vertices':N,'representatives':refs,'row_histogram':h,'ordered_pairs':pairs,'total_pairs':N*N,'moments':moments,'beta':1,'rows':rows,'kernel_multiplicities':mult},indent=2,sort_keys=True))
if __name__=='__main__':main()
