from itertools import product, permutations
G = ((2,-1,0),(-1,2,-1),(0,-1,2))
def norm(v):
    return sum(v[i]*G[i][j]*v[j] for i in range(3) for j in range(3))
def u(v): return v[::-1]
# A3 embeds as (a,b-a,c-b,-c); norm 2 forces one +1 and one -1.
roots = {v for v in product(range(-1,2), repeat=3) if norm(v)==2}
S = {v for v in roots if all(x>=0 for x in v)}
assert len(roots)==12 and len(S)==6
assert roots == S | {tuple(-x for x in v) for v in S}
assert all(G[i][j]==G[2-i][2-j] for i in range(3) for j in range(3))
assert {u(v) for v in S}==S and all(u(u(v))==v for v in S)
assert any(u(v)!=v for v in S)
fixed = sum(u(v)==v for v in S)
assert fixed==2
# Weyl group S4: every nonidentity involution reverses a root.
P = [p for p in permutations(range(4)) if p!=tuple(range(4)) and all(p[p[i]]==i for i in range(4))]
assert len(P)==9 and all(any(p[i]==j and p[j]==i for i in range(4) for j in range(i+1,4)) for p in P)
print('PASS: 12 roots, 6 representatives, Gram preserved, order 2, 2 fixed, 2 exchanged pairs; 9 Weyl involutions excluded')
