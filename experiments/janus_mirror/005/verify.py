"""Independent code path for the 005 lower bound and exact examples. No generator imports."""
from itertools import product,combinations
from fractions import Fraction as F
from pathlib import Path
import json

def check(ok,label):
    if not ok:
        raise ArithmeticError(label)

grid=list(product(range(-2,3),repeat=3))
record=json.loads(Path(__file__).with_name('results.json').read_text())
# On each placement window its endpoints are x=(b+m*r)/2.
# At 0 <= r <= 9/200 the three windows lie respectively within
# [0,.09], [.32,.50], [.91,1]. Vertices are multiples of 1/4.
windows=[((0,0),(0,4)),((1,-8),(1,-4)),((2,-4),(2,0))]
def poly(p,endpoint):
    c,d,e=p
    b,m=endpoint
    return 4*c+2*d*b+e*b*b, 2*d*m+2*e*b*m, e*m*m

def nonnegative(a,b,c,start):
    # a + b*r + c*r^2 >= 0 on [start/200,9/200], tested at endpoints and vertex.
    if a*40000+b*200*start+c*start*start<0 or a*40000+b*1800+c*81<0:
        return False
    return not (c>0 and 2*start*c < -200*b < 18*c and 4*a*c < b*b)

def dominates(p,q,w,start=0):
    for x,y in product(w,repeat=2):
        u,v=poly(p,x),poly(q,y)
        # subtract 4*(1/4 - 6*r + 8*r^2)
        if not nonnegative(u[0]-v[0]-1,u[1]-v[1]+24,u[2]-v[2]-32,start):
            return False
    return True

counts=[0]*3
for a,b in combinations(grid,2):
    slot=0 if a[0]!=b[0] else 2 if sum(a)!=sum(b) else 1
    w=windows[slot]
    check(dominates(a,b,w) or dominates(b,a,w),(a,b,slot))
    counts[slot]+=1
print("PASS continuous three-probe lower bound over all 7750 pairs",counts)
# A second design reaches the same bound throughout [8/200,9/200].
# No allowed quadratic has a vertex in [.705,.795].
two_windows=[windows[1],((F(3,2),-2),(F(3,2),2))]
for _,d,e in grid:
    check(not e or not F(705,1000)<=F(-d,2*e)<=F(795,1000),"vertex")
for a,b in combinations(grid,2):
    check(any(dominates(a,b,w,8) or dominates(b,a,w,8) for w in two_windows),(a,b))
print("PASS continuous two-probe lower bound on [0.04,0.045] over 7750 pairs")
# Cross-check upper bound coefficients at three points each in t and rho.
# Both sides are polynomials of degree at most two in each variable.
for t,r in product((F(0),F(1,3),F(1)),(F(0),F(1,50),F(1,2))):
    l,h=t-r,t+r
    check(2*l+l*l-h-2*h*h==F(1,4)-6*r+8*r*r-(t-F(1,2)+3*r)**2,'upper identity')

# Check all subset counts by solving p(s)=reading exactly on each closed window.
def possible(p,m,t,r):
    c,d,e=p
    L,H=t-r,t+r
    def val(s):
        return c+s*d+s*s*e-m
    if val(L)*val(H)<=0:
        return True
    if not e:
        return False
    v=F(-d,2*e)
    return L<=v<=H and val(v)*val(L)<=0

for case in ('witness','unanimous','inconsistent'):
    row=record[case]
    for subset,ref in row['sets'].items():
        js=['ABC'.index(z) for z in subset]
        actual=[list(p) for p in grid if all(possible(p,F(row['readings_in_thousandths'][j],1000),
                    F(row['center_ticks'][j],100),F(row['radius_ticks'],100)) for j in js)]
        check(actual==ref and len(actual)==row['subset_counts'][subset],case)
    print('PASS',case,'all seven nonempty subsets')
# All candidate positive shift magnitudes below or at 1/2 are 1/4 or 1/2
# from the linear coefficient or, for lines, the constant coefficient.
for h,expected in ((F(1,4),0),(F(1,2),18)):
    shifted={(c+d*h+e*h*h,d+2*e*h,e) for c,d,e in grid if (d,e)!=(0,0)}
    check(len(set(grid)&shifted)==expected,'translated coincidence')
print('PASS shared-shift checks')
