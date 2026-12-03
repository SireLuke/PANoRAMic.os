"""A product count for DUAL-010 using fixed and cubic cyclic components."""
from collections import Counter
from functools import reduce
from operator import xor as xor_bits

from verify import (
    choose2, D, N, PROBES, SIMPLE, UNITS, apply, apply_power, basis, columns,
    combine, coords, cov, dims, dot, feature, g, gram, interpolate,
    inverse_images, label, orbits, pack, xor,
)

def solve(columns, target):
    """A preimage of target, or None if the affine equation is inconsistent."""
    relations = inverse_images(list(columns) + [target])
    return next((v ^ (1 << len(columns)) for v in relations if v >> len(columns)), None)

def in_span(v, span):
    return solve(span, v) is not None

def projection(action, v):
    return reduce(xor_bits, (apply_power(action, v, i) for i in range(7)))

def main():
    orbits_by_pair = [[coords(v) for v in orbit] for orbit in orbits()]
    roots = [c for orbit in orbits_by_pair for c in orbit]
    transfers = [coords(g(v)) for v in SIMPLE]
    action = interpolate([feature(tuple(dot(p,col) for col in zip(*transfers))) for p in PROBES])
    transposed = columns(action, D)
    coeff = [apply_power(transposed, 1 << i, 6) for i in range(D)]
    assert all(apply_power(action, 1 << i, 7) == 1 << i for i in range(D))

    J0 = [interpolate([choose2(gram(p,q)) & 1 for p in PROBES]) for q in PROBES]
    J = interpolate([pack(col) for col in J0])
    assert J == columns(J, D)
    J_inv = [solve(J, 1 << i) for i in range(D)]
    assert all(v is not None for v in J_inv)
    base = xor(J_inv, cov([feature(c) for c in roots], D))
    flips = [
        xor(cov([feature(c) for c in orbit], D),
            cov([feature(tuple(-x for x in c)) for c in orbit], D))
        for orbit in orbits_by_pair
    ]
    assert all(not (v >> N) for v in coeff[:N])
    assert all(not ((v >> N) & 255) for v in coeff[2*N:])
    # The congruence is checked for the affine base and each direction.
    for R in [base, *flips]:
        assert all(
            (rx & y).bit_count() % 2 == ((column >> i) & 1)
            for i,rx in enumerate(apply(R,x) for x in coeff) for column,y in zip(R,coeff)
        )

    def A(R):
        return tuple(row & 255 for row in R[N:2*N])  # H -> dual C

    old_C, old_H = coeff[:N], [(v >> N) & 255 for v in coeff[N:2*N]]
    def cyclic_basis(matrix):
        fixed = [projection(matrix, 1 << i) for i in range(8)]
        assert fixed[:2] == [1,2]
        result = fixed[:2] + [(1 << i) ^ fixed[i] for i in range(2,8)]
        assert len(basis(result)) == 8
        return result

    C_basis, H_basis = cyclic_basis(old_C), cyclic_basis(old_H)
    coord_basis = C_basis + [v << 8 for v in H_basis] + [1 << i for i in range(16,D)]
    def congruence(R):
        return tuple(pack((rv & w).bit_count() for w in coord_basis)
                     for rv in (apply(R,v) for v in coord_basis))

    base, flips = congruence(base), [congruence(flip) for flip in flips]
    A0, changes = A(base), [A(flip) for flip in flips]
    C_act = [solve(C_basis,apply(old_C,v)) for v in C_basis]
    H_act = [solve(H_basis,apply(old_H,v)) for v in H_basis]
    assert all(not (v >> 2) for a in [A0,*changes] for v in a[:2])
    assert all(not (v & 3) for a in [A0,*changes] for v in a[2:])
    assert (A0[0] >> 1) ^ (A0[1] & 1) == 1
    assert all((a[0] >> 1) == (a[1] & 1) for a in changes)
    assert len(basis(a[0] | (a[1] << 2) for a in changes)) == 3

    hs = [1 << i for i in range(2,N)]
    cubic_h = [[apply(hs,v) for v in inverse_images([
        h ^ apply_power(H_act,h,k) ^ apply_power(H_act,h,3) for h in hs
    ])] for k in (1,2)]
    assert [len(v) for v in cubic_h] == [3,3]
    # Each cubic block is affine in the same three mask coordinates.
    # A nonzero vector in either irreducible source generates its block.
    observed = [[apply(a,vectors[0]) for a in changes] for vectors in cubic_h]
    assert len(basis(x | (y << 8) for x,y in zip(*observed))) == 3
    assert all(len(basis(block)) == 3 for block in observed)
    assert len(basis((a[0] | (a[1] << 2)) | (p << 4)
                     for a,p in zip(changes, observed[0]))) == 6
    exception = [solve(block,apply(A0,vectors[0]))
                 for block,vectors in zip(observed,cubic_h)]
    assert all(mask is not None for mask in exception)
    assert apply(observed[0],exception[0]) != apply(observed[0],exception[1])

    # The restricted Schur form is invariant. Its only possible entry
    # is on a fixed line: at most one cubic occurs, and it has no dual here.
    W = [row >> 16 for row in base[16:]]
    W_inv = [solve(W, 1 << i) for i in range(28)]
    assert all(v is not None for v in W_inv)
    assert all(not row >> 16 for flip in flips for row in flip[16:])
    assert all(not (row & ~0xff00) for R in [base,*flips] for row in R[:N])

    def diagonal(R,h):
        values = apply(R,h << N)
        e = values >> 16
        return ((values & (h << N)).bit_count() ^
                (e & apply(W_inv,e)).bit_count()) & 1

    tested = 0
    for h in (1,2,3):
        equations = [apply(a,h) for a in changes]
        origin = solve(equations,apply(A0,h))
        assert origin is not None
        R = xor(base,combine(flips,origin))
        assert diagonal(R,h) == 0
        tested += 1
        for v in inverse_images(equations):
            assert diagonal(xor(R,combine(flips,v)),h) == 0
            tested += 1

    # Inspect root generators once per stratum in which a cubic C kernel
    # exists. The fixed part of every eligible root must be in the fixed
    # kernel line, whose possibilities are 0, <1>, <2>, <3>.
    root_vectors = [solve(C_basis,pack(gram(e,c) for e in UNITS)) for c in roots]
    pure_fixed = [v for v in root_vectors if v < 4]
    assert pure_fixed == [3]
    exception_components = []
    for mask in exception:
        a = A(xor(base,combine(flips,mask)))
        block = inverse_images(columns(a,N)[2:])
        block = [v << 2 for v in block]
        assert len(block) == 3
        active = [v for v in root_vectors if v >> 2 and in_span(v & ~3,block)]
        assert len(active) == 7
        assert all((v & 3) == 3 for v in active)
        assert len(basis(v & ~3 for v in active)) == 3
        recovered = dims(block,C_act)
        assert recovered in ((0,3,0),(0,0,3))
        exception_components.append(recovered)
    assert set(exception_components) == {(0,3,0),(0,0,3)}

    # Products of stratum sizes give form multiplicities directly.
    fi, ft = Counter(), Counter()
    for distinct_fixed, fixed_kernel, root_line in [(2,0,0),(4,1,0),(2,1,1)]:
        for distinct_cubic, (zero,u,v) in [(6,(0,0,0)),
                                          (1,exception_components[0]),
                                          (1,exception_components[1])]:
            k = (2*fixed_kernel, u+v, u+v)
            ind = (root_line,root_line*u,root_line*v)
            broad = (fixed_kernel,u,v)
            fi[label(k,ind)] += distinct_fixed*distinct_cubic
            ft[label(k,broad)] += distinct_fixed*distinct_cubic

    print('Fixed diagonal certificate evaluations:', tested)
    print('Exceptional cubic C types:', exception_components)
    for name,hist in [('F_ind',fi),('F_int',ft)]:
        assert sum(hist.values()) == 64
        print(name)
        for key,n in sorted(hist.items()):
            print(key, n, 4096*n)

if __name__ == '__main__':
    main()
