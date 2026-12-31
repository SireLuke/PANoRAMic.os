"""Exact local model for PAN-JANUS-MIRROR-002. Run with Python and SymPy."""
from itertools import product
import json
import sympy as s

z, w, u, v, t = s.symbols("z w u v t")
a, b, c, d, e, f = s.symbols("a b c d e f")
y = c + a*z + d*z**2 + b*z**3 + e*z**4 + f*z**5
def require(q):
    if not q:
        raise ArithmeticError("failed comparison")

def mirror(expr):
    return expr.subs(z,-z)

def split(expr):
    return (s.expand((expr+mirror(expr))/2),s.cancel((expr-mirror(expr))/(2*z)))

E,O=split(y)
require(s.expand(E+z*O-y)==0)
require(s.expand(E-z*O-mirror(y))==0)
require(s.expand(O-(a+b*z**2+f*z**4))==0)

# x=z^2.  Strip external differentials. Integral B(w,xi) from z to -z.
primitive=1/(w-z)
kernel=s.cancel((mirror(primitive)-primitive)/(2*(y-mirror(y))*2*z))
require(s.cancel(kernel+1/(4*z*O*(w**2-z**2)))==0)
def B(point,arg):
    return s.diff(point,z)/(point-arg)**2
Bpair=-1/(2*z)**2
r03=s.factor(s.residue(kernel*(B(z,u)*B(-z,v)+B(z,v)*B(-z,u)),z,0))
r11=s.factor(s.residue(kernel*Bpair,z,0))
require(s.cancel(r03-1/(2*a*u**2*v**2*w**2))==0)
require(s.cancel(r11-(1/(16*a*w**4)-b/(16*a**2*w**2)))==0)
require(not (r03.free_symbols|r11.free_symbols)&{c,d,e,f})
# Coefficient extraction at w=0, with u,v retained symbolically.
ar=s.cancel(1/(2*u**2*v**2*s.residue(w*r03,w,0)))
br=s.cancel(-16*ar**2*s.residue(w*r11,w,0))
require(ar==a and br==b)

# Independent finite accounting, coordinates in ascending degree.
seen=[set() for _ in range(4)]
for coeff in product(range(-2,3),repeat=6):
    even,odd=coeff[::2],coeff[1::2]
    restored=tuple(i for pair in zip(even,odd) for i in pair)
    require(restored==coeff)
    for table,key in zip(seen,(even,odd,(even,odd),odd[:2])):
        table.add(key)
require(list(map(len,seen))==[125,125,15625,25])
# Singular control y=z^3: O(0)=0. Direct residue bypasses formulas dividing by a.
sing=s.factor(s.residue(kernel.subs({a:0,b:1,f:0})*Bpair,z,0))
require(s.cancel(sing-1/(16*w**6))==0)
print(json.dumps(dict(sympy=s.__version__,W03=str(r03),W11=str(r11),singular_W11=str(sing),
    recovered=[str(ar),str(br)],distinct_even_odd_joint_first_two_odd=list(map(len,seen)),
    regular_polynomials=4*5**5,regular_output_pairs=4*5,regular_per_pair=5**4),indent=2))
