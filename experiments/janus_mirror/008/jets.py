"""Exact rational complex Fourier coefficients for Taylor derivatives at t=0.
No truncation at intermediate time orders. Read low modes only after computing.
"""
from fractions import Fraction as F
from itertools import product
import json

def check(ok,name):
    if not ok:raise ArithmeticError(name)

def seed(m,hidden=False,flip=False):
    out={}
    for p,q,C in [(m,m,F(2,m)),(m+1,m+2,F(12 if flip else -12,6*m+5))]:
        for i,j in product((-1,1),repeat=2):
            v=-i*C*(p*p+q*q)/4
            out[i*p,j*q]=(0,v) if hidden else (j*v,0)
    return out

def energy(w):
    return sum(F(a*a+b*b,2*(i*i+j*j)) for (i,j),(a,b) in w.items())

def enstrophy(w):
    return sum(F(a*a+b*b,2) for a,b in w.values())

def jets(w,order):
    # Coefficients of t^n (time derivatives divided by n!).
    series=[w]
    for n in range(order):
        res={}
        for (x,y),(a,b) in series[n].items():
            r=-F(x*x+y*y,20*(n+1))
            res[x,y]=(a*r,b*r)
        for j in range(n+1):
            for (x,y),(a,b) in series[j].items():
                norm=x*x+y*y
                for (u,v),(c,d) in series[n-j].items():
                    cross=y*u-x*v
                    if not cross:continue
                    l=x+u,y+v
                    f=F(cross,norm*(n+1))
                    A,B=res.get(l,(0,0))
                    res[l]=(A+f*(a*c-b*d),B+f*(a*d+b*c))
        series.append({k:v for k,v in res.items() if v!=(0,0)})
    return series

def audit(series):
    # Independent coefficient identities for d/dt mean kinetic energy = -nu <omega^2>.
    def quadratics(n):
        kin=ens=F(0)
        for j in range(n+1):
            u,v=series[j],series[n-j]
            for i,l in u.keys() & v.keys():
                a,b=u[i,l]
                c,d=v[i,l]
                cross=F(a*c+b*d,2)
                kin+=cross/(i*i+l*l)
                ens+=cross
        return kin,ens
    energies=[quadratics(n) for n in range(len(series))]
    for n in range(1,len(series)):
        check(n*energies[n][0]==-energies[n-1][1]/10,'exact energy law')

def low(w,K):
    return {k:v for k,v in w.items() if max(map(abs,k))<=K}

def main():
    output=[]
    for K,r in [(2,6),(4,5),(8,5),(16,4)]:
        m=K+2*(r+1)+1
        E,O=seed(m),seed(m,True)
        check(energy(E)==energy(O) and enstrophy(E)==enstrophy(O),'matched energy and enstrophy')
        check(all(E[i,-j]==(-a,-b) for (i,j),(a,b) in E.items()),'visible parity')
        check(all(O[i,-j]==(a,b) for (i,j),(a,b) in O.items()),'hidden parity')
        visible,hidden=jets(E,r),jets(O,r)
        audit(visible)
        audit(hidden)
        check(low(visible[1],K)=={(i,2*j):(-F(3*i*j,2),0) for i,j in product((-1,1),repeat=2)},'mixed derivative')
        # For mode (1,2), a cubic product cannot have balanced vertical signs.
        # The second derivative only differentiates the two seed decays and output diffusion.
        eigen_sum=2*m*m+(m+1)**2+(m+2)**2+5
        check(visible[2][1,2]==(F(3*eigen_sum,80),0),'analytic second coefficient')
        check(low(jets(seed(m,True,True),1)[1],K)!=low(visible[1],K),'flipped control')
        report=[]
        for n,(a,b) in enumerate(zip(visible,hidden)):
            check(low(a,K)==low(b,K),'low jet differs')
            check(all(b.get((-i,-j))==(s,-t) for (i,j),(s,t) in b.items()),'real field')
            report.append(dict(order=n,low_nonzero=len(low(a,K)),full_support=[len(a),len(b)],
                        mode_1_2=str(low(a,K).get((1,2),(0,0))[0])))
        check(low(E,m)!=low(O,m),'reveal at shell m')
        output.append(dict(cutoff=K,order=r,m=m,energy=str(energy(E)),enstrophy=str(enstrophy(E)),checked=report))
    return output
if __name__=='__main__':print(json.dumps(main(),indent=2))
