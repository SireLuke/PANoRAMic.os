"""Exact residues for the local PAN-JANUS-MIRROR-002 model, SymPy 1.14.0."""
from functools import cache
from itertools import permutations, product
from fractions import Fraction
from collections import Counter
import json
import sympy as s

z, w, u, v, r = s.symbols("z w u v r")
U = (w, u, v, r)
a,b,c,d,e,f = s.symbols("a b c d e f")
y = c+a*z+d*z**2+b*z**3+e*z**4+f*z**5

def check(q, label):
    if not q:
        raise ArithmeticError(label)

def kernel(Y):
    return s.factor((1/(w+z)-1/(w-z))/(4*z*(Y-Y.subs(z,-z))))

K = kernel(y)
check(K == kernel(a*z+b*z**3+f*z**5), "even shift")
@cache
def W(g,n):
    if (g,n)==(0,2):
        return 1/(w-u)**2
    check(n<=len(U) and n>=1 and g>=0 and 2*g-2+n>0, "domain")
    def at(h,*args):
        return W(h,len(args)).xreplace(dict(zip(U,args)))
    tail = U[1:n]
    terms = [at(g-1,z,-z,*tail)] if g else []
    for h in range(g+1):
        for mask in range(1<<len(tail)):
            I = [p for i,p in enumerate(tail) if mask & (1<<i)]
            J = [p for p in tail if p not in I]
            if (h==0 and not I) or (g-h==0 and not J):
                continue
            terms.append(at(h,z,*I)*at(g-h,-z,*J))
    # Each term pulls back one differential d(-z) = -dz.
    return s.factor(sum(s.residue(-K*T,z,0) for T in terms))

forms = {}
for g,n in ((0,3),(1,1),(0,4),(1,2),(2,1)):
    F = W(g,n)
    check(not F.free_symbols.intersection({c,d,e}), "even terms")
    for P in permutations(U[:n]):
        check(s.cancel(F-F.xreplace(dict(zip(U,P))))==0, "symmetry")
    forms[f"W{g}{n}"]=str(F)

check(s.cancel(W(0,3)-1/(2*a*w**2*u**2*v**2))==0,"03")
check(s.cancel(W(1,1)-1/(16*a*w**4)+b/(16*a**2*w**2))==0,"11")
check(all(f not in W(*p).free_symbols for p in ((0,3),(1,1),(0,4))), "invisible f")
delta = s.cancel(W(1,2)-W(1,2).subs(f,0))
check(s.cancel(delta+5*f/(32*a**3*w**2*u**2))==0, "12 fifth degree")
check(s.cancel(W(2,1).subs({a:1,b:0,f:0})-105/(1024*w**10))==0,"Airy 21")

# Read observable Laurent coefficients from the computed forms.
def observed(F, **powers):
    for arg, power in powers.items():
        var = s.Symbol(arg)
        F = s.residue(var**(power-1)*F,var,0)
    return s.factor(F)

A=observed(W(1,1),w=4)
D=observed(W(1,1),w=2)
C=observed(W(1,2),w=2,u=2)
ar=s.cancel(1/(16*A))
br=s.cancel(-16*ar**2*D)
fr=s.cancel((6*br**2-32*ar**4*C)/(5*ar))
check((ar,br,fr)==(a,b,f),"recovery")
# Exact grid using the derived observables, not 12,500 separate residues.
base, more = Counter(), Counter()
for x in product(range(-2,3),repeat=6):
    i,j,k=x[1::2]
    if not i:
        continue
    key=(Fraction(1,16*i),Fraction(-j,16*i**2))
    base[key]+=1
    more[key+(Fraction(6*j**2-5*i*k,32*i**4),)]+=1
check(len(base)==20 and set(base.values())=={625},"base grid")
check(len(more)==100 and set(more.values())=={125},"extended grid")
grid=dict(regular=sum(base.values()),base_classes=len(base),extended_classes=len(more),
    base_size=min(base.values()),extended_size=min(more.values()))
print(json.dumps(dict(sympy=s.__version__,grid=grid,kernel=str(K),forms=forms,
    delta_W12=str(delta),observables=list(map(str,(A,D,C))),
    recovered=list(map(str,(ar,br,fr)))),indent=2))
