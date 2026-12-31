"""Alternative counting argument for the specific 015 masks, plus direct comparisons."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'015'))
import channels

def majority(k,e):
    return sum(comb(k,i)*(1-e)**i*e**(k-i)*(1 if 2*i>k else F(1,2) if 2*i==k else 0)
               for i in range(k+1))

def score(n,p,e,f):
    # Known constant or alternating masks let any delivered A align all n samples of B.
    if f in (0,1):
        return F(1,2)+(majority(n,e)-F(1,2))*(1-(1-p)**n)
    assert f==F(1,2)
    return sum(comb(n,k)*p**k*(1-p)**(n-k)*majority(k,e) for k in range(n+1))

if __name__=='__main__':
    count=0
    for i in range(11):
        p=F(i,10)
        for n in (1,2,3,4):
            for f in (0,F(1,2),1):
                e=F(1,10)
                assert score(n,p,e,f)==channels.success([p]*n,e,f,'joint')
                count+=1
    print(count,'joint scores agree with majority counting')
    for f in (0,F(1,2),1):
        print('mask flip',f,'joint',*[score(n,F(1,2),F(1,10),f) for n in range(1,5)])
