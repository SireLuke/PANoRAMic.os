"""GEO-LIGHT-001: exact E8 three-plane stabilizer and Fourier selection.
Standard scaled E8 roots (twice norm-sqrt(2) coordinates). No physics fit.
"""
from itertools import combinations, product
from fractions import Fraction
import json

def roots():
    d=set()
    for i,j in combinations(range(8),2):
        for a,b in product((-2,2),repeat=2):
            v=[0]*8;v[i]=a;v[j]=b;d.add(tuple(v))
    h={s for s in product((-1,1),repeat=8) if s.count(-1)%2==0}
    assert len(d)==112 and len(h)==128 and not d&h
    return d,h

def rotate(v,q):
    v=list(v)
    for i,n in enumerate(q):
        a,b=v[2*i:2*i+2]
        v[2*i:2*i+2]=[(a,b),(-b,a),(-a,-b),(b,-a)][n]
    return tuple(v)

def run():
    d,h=roots();r=d|h
    qs=list(product(range(4),repeat=3))
    stab=[q for q in qs if {rotate(v,q) for v in r}==r]
    ds=[q for q in qs if {rotate(v,q) for v in d}==d]
    assert len(r)==240 and all(sum(x*x for x in v)==8 for v in r)
    assert len(ds)==64
    assert set(stab)=={q for q in qs if sum(q)%2==0}
    assert len(stab)==32
    assert sum(all(x%2==0 for x in q) for q in stab)==8
    assert all(tuple((a+b)%4 for a,b in zip(q,p)) in stab for p in stab for q in stab)
    # Exact phase test: exp(i*pi/2 * k.q) = 1 iff dot is divisible by 4.
    tested=list(product(range(-6,7),repeat=3))
    invariant=[k for k in tested if all(sum(a*b for a,b in zip(k,q))%4==0 for q in stab)]
    predicted=[k for k in tested if all(x%4==0 for x in k) or all(x%4==2 for x in k)]
    assert invariant==predicted
    nonzero=[k for k in invariant if any(k)]
    minimum=min(sum(x*x for x in k) for k in nonzero)
    shortest=[k for k in nonzero if sum(x*x for x in k)==minimum]
    assert minimum==12 and len(shortest)==8
    return {'claim':'finite geometry only; no physical energy derivation',
            'root_count':len(r),'quarter_turn_candidates':len(qs),
            'stabilizer_order':len(stab),'stabilizer':stab,
            'D8_control_stabilizer_order':len(ds),'half_turn_subgroup_order':8,
            'flat_angular_volume_coefficients_of_pi_cubed':{
                'oriented_three_rotations':'8','half_turn_quotient':'1',
                'E8_unlabelled_shell_orbit':str(Fraction(8,len(stab))),
                'D8_unlabelled_shell_orbit':str(Fraction(8,len(ds)))},
            'fourier_modes_tested':len(tested),'fourier_invariant_count':len(invariant),
            'fourier_rule':'all coordinates 0 mod 4 or all coordinates 2 mod 4',
            'shortest_nonconstant_mode_squared_norm':minimum,'shortest_modes':shortest}
if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
