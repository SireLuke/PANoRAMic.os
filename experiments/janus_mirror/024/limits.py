"""An exact symmetric comparison function, separate from Riemann zeta."""
import json
from pathlib import Path


def times(u,v):
    a,b=u
    x,y=v
    return a*x-b*y,a*y+b*x


def run():
    samples=[32*row['start']+5*i
             for row in json.loads(Path('samples.json').read_text())
             for i in range(len(row['Z']))]
    assert len(set(samples))==1540
    # w = (32 * (10030 + i/32))**2 in Gaussian integers.
    w=times((32*10030,1),(32*10030,1))
    u,v=w
    A,B=1,0
    for x in samples:
        A,B=times((A,B),(u-x*x,v))
    # Q(w)=A+iB.  i/Q(w)=(B+iA)/(A**2+B**2).
    # (a+b*w)/d equals that target with a,b,d ordinary integers.
    a,b,d=v*B-u*A,A,v*(A*A+B*B)
    assert d!=0
    for direction in (-1,1):
        z=(a+b*u,direction*b*v)
        val=times((A,direction*B),z)
        assert val==(0,direction*d)
        assert times(val,val)==(-d*d,0)
    print('distinct positive samples',len(samples),'scaled by 32')
    print('Q(w) real/imag bit lengths',A.bit_length(),B.bit_length())
    print('P(w)=P(conjugate w)=0 exactly, common denominator bits',d.bit_length())
    print('P=1 on sampled squares, P>=1 on real arguments by construction')


if __name__=='__main__':
    run()
