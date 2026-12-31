"""A low-frequency ambiguity even with exact spectral truncation and no numerical aliasing."""
from fractions import Fraction as F
import json
from itertools import product

def check(ok,why):
    if not ok: raise ArithmeticError(why)

# Real Fourier coefficients for sin(mx) sin(ny).
def sins(m,n,amp):
    return {(a*m,b*n):-F(a*b,4)*amp for a,b in product((-1,1),repeat=2)}

def energy(psi):
    return sum((i*i+j*j)*v*v/2 for (i,j),v in psi.items())

def derivative(psi):
    result={}
    for (i,j),v in psi.items():
        result[i,j]=result.get((i,j),0)-F(1,20)*(i*i+j*j)**2*v
        for (k,l),u in psi.items():
            p=(i+k,j+l)
            result[p]=result.get(p,0)+(j*k-i*l)*(k*k+l*l)*v*u
    return {p:v for p,v in result.items() if v}

def observed(omega,K):
    keys=set(omega)|{(i,-j) for i,j in omega}
    def folded(i,j):
        return (omega.get((i,j),0)-omega.get((i,-j),0))/2
    return {(i,j):folded(i,j) for i,j in keys if max(abs(i),abs(j))<=K and folded(i,j)}

def curl(psi):return {(i,j):v*(i*i+j*j) for (i,j),v in psi.items()}

def main():
    # All dictionaries represent the actual infinite series, finitely supported at t=0.
    base={(1,0):F(1,2),(-1,0):F(1,2),(0,2):F(1,2),(0,-2):F(1,2)}
    tar=sins(1,2,F(6))
    check(energy(base)==F(5,4) and observed(curl(base),100)=={},'base energy')
    check(observed(derivative(base),100)==tar,'base derivative')
    out=[]
    for K in range(2,129):
        m=K+1
        psi=sins(m,m,F(2,m))|sins(m+1,m+2,-F(12,6*m+5))
        w=curl(psi)
        wt=derivative(psi)
        check(observed(w,K)=={} and observed(w,2*m+2)==w,'visible only')
        check(observed(wt,K)==tar,'matching full low derivative')
        check(observed(wt,m)!=tar and observed(w,m)!= {},'first separating shell')
        check(energy(psi)<F(5,2),'bounded family')
        # No resolved feedback at t=0. The discarded field explains the whole signal.
        naive=F(6,16)
        corrected=max(F(0),naive-energy(psi))
        check(corrected==0,'tail penalty')
        out.append(dict(K=K,m=m,total=energy(psi),hidden=0,naive=naive,corrected=corrected))
    return dict(identity='same folded value and first derivative on the retained square at t=0',
                checked=len(out),examples=[out[j] for j in (0,1,6,14,30,62,126)])
if __name__=='__main__': print(json.dumps(main(),default=str,indent=2))
