"""Exact DUAL-010 reconstruction. Python 3.10+, standard library only."""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product

N = 8
PAIRS = list(combinations(range(N), 2))
UNITS = [tuple(int(i == j) for i in range(N)) for j in range(N)]
PROBES = UNITS + [tuple(2*x for x in v) for v in UNITS] + [
    tuple(x+y for x, y in zip(UNITS[i], UNITS[j])) for i, j in PAIRS
]
D = len(PROBES)

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def choose2(x):
    return x*(x-1)//2

def pack(values):
    return sum((v & 1) << i for i, v in enumerate(values))

def bits(v):
    while v:
        low = v & -v
        yield low.bit_length()-1
        v ^= low

def apply(columns, v):
    result = 0
    for j in bits(v):
        result ^= columns[j]
    return result

def apply_power(matrix, v, exponent):
    for _ in range(exponent):
        v = apply(matrix,v)
    return v

def basis(vectors):
    pivots = {}
    for v in vectors:
        while v:
            j = v.bit_length()-1
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return list(pivots.values())

def inverse_images(columns):
    pivots = {}
    kernel = []
    for j, v in enumerate(columns):
        preimage = 1 << j
        while v:
            lead = v.bit_length()-1
            if lead not in pivots:
                pivots[lead] = v, preimage
                break
            old, old_preimage = pivots[lead]
            v ^= old
            preimage ^= old_preimage
        else:
            kernel.append(preimage)
    return kernel

def columns(vectors, width):
    return [pack((v >> j) & 1 for v in vectors) for j in range(width)]

def cov(vectors, width):
    rows = [0]*width
    for v in vectors:
        for j in bits(v):
            rows[j] ^= v
    return tuple(rows)

def xor(a, b):
    return tuple(x^y for x, y in zip(a,b))

# Bourbaki E8 simple roots, expressed in doubled Euclidean coordinates.
SIMPLE = [(1,-1,-1,-1,-1,-1,-1,1), (2,2,0,0,0,0,0,0)] + [
    tuple(-2 if j == i else 2 if j == i+1 else 0 for j in range(N))
    for i in range(6)
]
G = [[dot(a,b)//4 for b in SIMPLE] for a in SIMPLE]

def coords(v):
    first = v[7]
    residual = [v[i]-first*SIMPLE[0][i] for i in range(7)]
    assert all(x % 2 == 0 for x in residual)
    residual = [x//2 for x in residual]
    assert sum(residual) % 2 == 0
    second = sum(residual)//2
    residual[0] -= second
    residual[1] -= second
    c = (first, second, *(-sum(residual[:i+1]) for i in range(6)))
    assert tuple(dot(c, col) for col in zip(*SIMPLE)) == v
    return c

def feature(c):
    return pack((*c, *(choose2(x) for x in c), *(c[i]*c[j] for i,j in PAIRS)))

def g(v):
    return (*v[1:7], v[0], v[7])

def orbits():
    roots = []
    for i,j in PAIRS:
        for a,b in product((-2,2), repeat=2):
            roots.append(tuple(a if k == i else b if k == j else 0 for k in range(N)))
    for m in range(256):
        if m.bit_count() % 2 == 0:
            roots.append(tuple(-1 if m >> i & 1 else 1 for i in range(N)))
    seen = set()
    result = []
    for v in roots:
        if v in seen:
            continue
        orbit = []
        while v not in seen:
            orbit.append(v)
            seen.update((v, tuple(-x for x in v)))
            v = g(v)
        assert v == orbit[0]
        result.append(orbit)
    assert len(seen) == 240
    assert sorted(map(len, result)) == [1] + [7]*17
    return result

def interpolate(values):
    return [v ^ apply(values[:N], feature(p) & 255) if j >= N else v
            for j, (v,p) in enumerate(zip(values, PROBES))]

def gram(c,d):
    return dot(c, [dot(row,d) for row in G])

def dims(space, action):
    gx = [apply(action,x) for x in space]
    g2 = [apply(action,x) for x in gx]
    g3 = [apply(action,x) for x in g2]
    return tuple(len(space)-len(basis(v)) for v in (
        [a^b for a,b in zip(space,gx)],
        [a^b^c for a,b,c in zip(space,gx,g3)],
        [a^b^c for a,b,c in zip(space,g2,g3)]
    ))

def label(k,f):
    assert all(a >= b for a,b in zip(k,f))
    return '|'.join(','.join(map(str,t)) for t in (k,f,tuple(a-b for a,b in zip(k,f))))

def combine(matrices, mask):
    result = (0,)*D
    for i in bits(mask):
        result = xor(result,matrices[i])
    return result

def main():
    orbit_list = orbits()
    roots = [v for o in orbit_list for v in o]
    lattice = [coords(v) for v in roots]
    transfers = [coords(g(v)) for v in SIMPLE]
    action = interpolate([feature(tuple(dot(p,col) for col in zip(*transfers))) for p in PROBES])
    J0 = [interpolate([choose2(gram(p,q)) & 1 for p in PROBES]) for q in PROBES]
    J = interpolate([pack(col) for col in J0])
    assert J == columns(J,D)
    assert all(apply_power(action, 1 << i, 7) == 1 << i for i in range(D))
    plus = [feature(c) for c in lattice]
    assert [apply(action,x) for x in plus] == [feature(coords(g(v))) for v in roots]
    z = [pack(gram(e,c) for e in UNITS) for c in lattice]
    for i,v in enumerate(roots):
        for j,w in enumerate(roots):
            assert ((apply(J,plus[j]) & plus[i]).bit_count() & 1) == ((dot(v,w) == -4) ^ (i == j))
            assert ((z[i] & plus[j]).bit_count() & 1) == (abs(dot(v,w)) == 4)
    Tgen, Mgen = [], []
    for o in orbit_list:
        c = [coords(v) for v in o]
        Tgen.append(cov([pack(x) for x in c],N))
        Mgen.append(xor(cov([feature(x) for x in c],D),
                        cov([feature(tuple(-t for t in x)) for x in c],D)))
    all_mask = (1 << D)-1
    linear = (1 << N)-1
    quadratic_offset = 2*N
    coeff_action = columns(action,D)
    coeff_action = [apply_power(coeff_action, 1 << i, 6) for i in range(D)]
    assert all(not v >> N for v in coeff_action[:N])
    assert all(not (v >> N) & linear for v in coeff_action[2*N:])
    inverse_J = [x & all_mask for x in inverse_images(
        list(J) + [1 << j for j in range(D)])]
    assert len(inverse_J) == D
    assert all(apply(J,c) == 1 << j for j,c in enumerate(inverse_J))

    codes = [sum(row << (N*j) for j,row in enumerate(t)) for t in Tgen]
    null = inverse_images(codes)
    assert len(null) == 12
    assert len(basis(codes)) == 6
    independent = [i for i in range(18) if all(v.bit_length()-1 != i for v in null)]
    deltas = [combine(Mgen,v) for v in null]
    base = xor(cov(plus,D), inverse_J)
    assert all(not row & ~(linear << N) for row in base[:N])
    assert all(not row & ~(linear << N) for m in Mgen for row in m[:N])
    assert all(not row >> quadratic_offset for m in Mgen for row in m[quadratic_offset:])
    assert all(tuple(row >> N for row in m[:N]) == t for m,t in zip(Mgen,Tgen))
    assert all(not row for m in deltas for row in m[:N])
    W = [row >> quadratic_offset for row in base[quadratic_offset:]]
    w_size = len(W)
    w_mask = (1 << w_size)-1
    W_inv = [x & w_mask for x in inverse_images(W+[1 << i for i in range(w_size)])]
    assert all(apply(W,v) == 1 << i for i,v in enumerate(W_inv))

    def restriction(R, hs):
        # Restrict the Schur complement to the allowed H-subspace.
        es = [apply([row >> quadratic_offset for row in R[N:2*N]], h) for h in hs]
        bs = [apply([(row >> N) & linear for row in R[N:2*N]], h) for h in hs]
        return tuple(pack((h & b).bit_count() ^ (e & apply(W_inv,f)).bit_count()
                          for h,e in zip(hs,es)) for b,f in zip(bs,es))

    index = {v:i for i,v in enumerate(roots)}
    action120 = [1 << index[g(v)] for v in roots]
    functionals = [pack(abs(dot(v,w)) == 4 for w in roots) for v in roots]
    S = basis(functionals)
    assert len(S) == N

    states = {}
    hist_ind, hist_int, transitions = Counter(), Counter(), Counter()
    for selector in range(64):
        mask = sum(1 << independent[i] for i in bits(selector))
        R = xor(base,combine(Mgen,mask))
        hs = inverse_images([row & linear for row in R[N:2*N]])
        signature = restriction(R,hs)
        for d in deltas:
            assert restriction(xor(R,d),hs) == signature
        for d,e in combinations(deltas,2):
            assert restriction(xor(R,xor(d,e)),hs) == signature

        kernel = inverse_images(R)
        assert len(basis(kernel+[apply(coeff_action,x) for x in kernel])) == len(kernel)
        k = dims(kernel,coeff_action)
        f_ind_space = basis(x for x in z if not apply(R,x))
        f_int_space = inverse_images(R[:N])
        f_ind, f_int = dims(f_ind_space,coeff_action), dims(f_int_space,coeff_action)
        assert sum(k) == len(kernel)
        for space,f in [(f_ind_space,f_ind),(f_int_space,f_int)]:
            assert len(basis(space+[apply(coeff_action,x) for x in space])) == len(space)
            assert sum(f) == len(space)
        assert len(basis(f_ind_space+f_int_space)) == len(f_int_space)
        ind, broad = label(k,f_ind), label(k,f_int)
        # Independent direct signed-dot check at every form representative.
        signed = [tuple(-t for t in v) if mask >> i & 1 else v
                  for i,o in enumerate(orbit_list) for v in o]
        B = [pack(dot(v,w) == -4 for w in signed) for v in signed]
        direct_K = inverse_images(B)
        direct_ind = basis(v for v in functionals if not apply(B,v))
        direct_int = [apply(S,v) for v in inverse_images([apply(B,u) for u in S])]
        assert (k,f_ind,f_int) == tuple(dims(v,action120) for v in
                                         (direct_K,direct_ind,direct_int))
        code = apply(codes,mask)
        assert code not in states
        states[code] = ind,broad
        hist_ind[ind] += 1
        hist_int[broad] += 1
        transitions[ind,broad] += 1
    print("Generators:", independent)
    print("Fiber kernel basis:", [hex(v) for v in null])
    labels = [bytearray(),bytearray()]
    cells = Counter()
    forms = [0]*(1 << 18)
    for mask in range(1 << 18):
        if mask:
            low = mask & -mask
            forms[mask] = forms[mask ^ low] ^ codes[low.bit_length()-1]
        cells[forms[mask]] += 1
        for stream,text in zip(labels,states[forms[mask]]):
            stream.extend((text+'\n').encode('ascii'))
    assert len(cells) == 64 and set(cells.values()) == {4096}
    for name,stream,hist in zip(('F_ind','F_int'),labels,(hist_ind,hist_int)):
        print(name)
        canonical = ''.join(f'{text}\t{4096*n}\n' for text,n in sorted(hist.items()))
        print(canonical,end='')
        print("Label SHA-256:",sha256(stream).hexdigest())
        print("Histogram SHA-256:",sha256(canonical.encode('ascii')).hexdigest())
    assert sha256(labels[0]).hexdigest() == '3c200de4e1995f2fe26e84d800185d926ca294b3fddf7895b1b85f27be48fd67'
    changed = 4096*sum(n for (a,b),n in transitions.items() if a != b)
    assert changed == 147456
    print("Changed labels:",changed)
    print("Schur polynomial certificate checks:",64*(1+12+66))
    print("Direct 120-dimensional representative checks:",len(states))

if __name__ == '__main__':
    main()
