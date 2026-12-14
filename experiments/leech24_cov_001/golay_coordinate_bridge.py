"""Classical Golay coordinate bridge; source pins in accompanying PR.
Low bit = coordinate zero. P maps memory coordinates to shell coordinates.
"""
from itertools import combinations
from collections import defaultdict
import json
ROWS=[0b110111000101,0b101110001011,0b011100010111,0b111000101101,0b110001011011,0b100010110111,0b000101101111,0b001011011101,0b010110111001,0b101101110001,0b011011100011,0b111111111110]
P=[0,1,2,3,4,5,8,22,13,9,16,7,19,21,14,15,18,6,12,23,17,11,20,10]
def expand(rows):
    words=[0]
    for r in rows: words += [w^r for w in words]
    return set(words)
def perm(w): return sum(((w>>i)&1)<<j for i,j in enumerate(P))
def sextets(code):
    lookup={w>>12:w for w in code}
    assert len(lookup)==4096
    groups=defaultdict(list)
    for bits in combinations(range(24),4):
        w=sum(1<<i for i in bits)
        groups[w^lookup[w>>12]].append(w)
    assert len(groups)==1771 and all(len(v)==6 for v in groups.values())
    return {frozenset(v) for v in groups.values()}
def run():
    a=expand([(1<<(23-i))|r for i,r in enumerate(ROWS)])
    g=sum(1<<i for i in (0,1,5,6,7,9,11))
    b=expand([(g<<i)|((g.bit_count()%2)<<23) for i in range(12)])
    assert sorted(P)==list(range(24)) and len(a)==len(b)==4096
    assert {perm(w) for w in a}==b
    assert len(a&b)==8
    sa,sb=sextets(a),sextets(b)
    assert {frozenset(map(perm,s)) for s in sa}==sb
    print(json.dumps(dict(codewords=4096,identity_overlap=8,sextets=len(sa),permutation=P),sort_keys=True))
if __name__=='__main__': run()
