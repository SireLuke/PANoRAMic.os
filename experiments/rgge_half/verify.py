"""HALF-001/002 deterministic control; standard library only."""
from fractions import Fraction as F
from pathlib import Path
import sys
import json
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "rgge_001"))
from rgge import ROOTS

def main():
    assert len(set(ROOTS)) == 240
    assert all(sum(x*x for x in r) == 8 for r in ROOTS)
    assert all(tuple(-x for x in r) == ROOTS[239-i] for i,r in enumerate(ROOTS))
    for d in range(129):
        assert 240**d == 120**d * 2**d
        assert (240**(d+1)-1)//239 == sum(240**k for k in range(d+1))
    q = F(2,5)
    total2 = total4 = 0
    for a in ROOTS:
        for b in ROOTS:
            n = sum((5*x+2*y)**2 for x,y in zip(a,b))
            total2 += n
            total4 += n*n
    m2 = F(total2, 200*240**2)
    m4 = F(total4, 200**2*240**2)
    assert m2 == 1+q*q == F(29,25)
    assert m4 == F(5,4)*(1+q*q)**2-F(1,4)*(1+q**4) == F(891,625)
    moments = [F(sum(r[0]**(2*k) for r in ROOTS),240*8**k) for k in range(1,5)]
    assert moments == [F(1,8),F(3,80),F(1,64),F(19,2560)]
    for i in range(8):
        for j in range(8):
            assert F(sum(r[i]*r[j] for r in ROOTS),240*8) == F(int(i==j),8)
    print(json.dumps({"depth2_pairs":57600,"m2":str(m2),"m4":str(m4),"coordinate_moments":list(map(str,moments)),"status":"PASS"},sort_keys=True))
if __name__ == "__main__":
    main()
