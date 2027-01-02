"""Direct 8x8 witness construction, independent of the shortest-path solvers."""
from fractions import Fraction as Q
from itertools import product

V = list(product(range(8),repeat=2))
E = [(x,y) for x in V for y in V if sum(abs(a-b) for a,b in zip(x,y))==1 and x<y]
assert len(E)==112
z, odd, even = (0,0),(7,6),(7,7)
M = 10
for anchors in ([z,odd],[z,odd,even]):
    values = []
    for s in (-1,1):
        if len(anchors)==2:
            bias = -s*Q(13,2)
            field = {v:M+s*(-1)**sum(v)*(Q(13,2)-min(sum(v),13)) for v in V}
        else:
            bias = -s*Q(1,2)
            field = {v:M-bias for v in V}
        assert min(field.values())>=0
        assert all(field[v]+bias==M for v in anchors)
        assert max(abs(field[u]+field[v]-2*M) for u,v in E)==1
        values.append(field[z])
    print('anchors',len(anchors),'all 112 reports 20, all anchors 10, X00 endpoints',*values)
    assert values == ([Q(7,2),Q(33,2)] if len(anchors)==2 else [Q(19,2),Q(21,2)])
print('sharp reduction factor',13)
