# DUAL-010 | Factorization through the audited binary form

This research starts from Diablo's O9 review on [PR #235](https://github.com/SireLuke/PANoRAMic.os/pull/235) and uses Val's implementation and hashes at commit `005eacc631fdd3fe98b298a282623534b88ef05f` as references. The branch base is `c44de448b9f8b81980b279a9d746b1c169353ca4`. Scope is the pinned E8, order-7, negative-cut construction. DUAL-009 certification is separate. Literature novelty remains undetermined.

## Exact form and fiber count

For mask m and the 18 antipodal orbit pairs, choose the base orbit on bit
0 and its negative on bit 1. In a fixed simple-root lattice basis, write
c(v) for the integral root coordinates. O9's exact form is

```text
Q_i = sum_{v in base orbit i} (c(v) mod 2)(c(v) mod 2)^t
T(m) = sum_i m_i Q_i
```

The choice of sign for a root in Q_i is immaterial. A lattice basis change
acts by invertible congruence and preserves the fibers. The script rebuilds
the 240 roots in doubled Euclidean coordinates, takes the pinned cyclic
action and mask order, and solves integral coordinates in the Bourbaki
simple basis. Elimination of the 18 packed 8x8 generators gives rank 6.
The basis indices are 0, 1, 2, 4, 8, 9. The script prints a basis of the
12-dimensional mask kernel. Rank-nullity gives 64 forms and 4096 masks in
each coset.

## A finite algebraic proof of both label factorizations

All matrices below are binary, except the integral coordinates, their
Gram matrix G and the inputs to the binomial coefficient. For integer c
define the 44 features

```text
ell(c) = (C, H, P) = (c_i, binom(c_i,2), c_i c_j for i<j) mod 2.
```

Let L have the selected root features as its columns. There is a fixed
symmetric matrix J with ell(c)^t J ell(d) = binom(c^t G d,2) mod 2.
To see this, expand binom(sum_i a_i d_i,2) with a = G c using
binom(x+y,2) = binom(x,2) + binom(y,2) + xy and
binom(xy,2) = x^2 binom(y,2) + y binom(x,2) modulo 2.
The same identities express binom(a_i,2) in the features of c.
The verifier reconstructs J by interpolation on e_i, 2e_i and e_i+e_j,
whose feature vectors form a basis.

The inner product on selected roots is 2 on the diagonal and is -1,
0 or 1 off it. Therefore the negative-cut matrix B = I + L^t J L.
Set M = L L^t and R = J^-1 + M. The map y -> L^t y gives an
isomorphism ker R -> ker B. Indeed, y = J M y on ker R, so
L^t y = 0 there implies y = 0. Conversely, x in ker B satisfies
x = L^t J L x and y = J L x belongs to ker R. The map is equivariant
for the cyclic action on coefficient vectors, which is the inverse
transpose of its action on features.

Sign change sends (C,H,P) to (C,H+C,P). Thus M, and hence R, is affine
in the mask bits. The script checks the following block form from the
base matrix and the 18 flip matrices. The C-H block A is affine in T,
and W is fixed and invertible.

```text
          C    H    P
R = C [   0    A    0  ]
    H [   A^t  D    E  ]
    P [   0    E^t  W  ]

U = ker A
S_U = (D + E W^-1 E^t) restricted to U x U.
```

The C-rows force h in U and the P-rows determine p = W^-1 E^t h.
The H-rows can then be solved for c exactly when h belongs to the
radical of S_U. Projection to H has kernel ker A^t in the C coordinates.
The cyclic action preserves the C subspace and the subspace h=0,
so the projection uses a fixed action on H. The resulting short exact
sequence gives additive component dimensions for ker B because 7 is odd.

On a fiber, U is fixed and each entry of S_U is a polynomial of degree
at most two in the 12 binary coordinates of the mask kernel. The verifier
compares the restriction at the representative, at each of the 12 unit
offsets and at each of the 66 two-unit offsets. These evaluations determine
all square-free coefficients through degree two. All 64 sets pass, which
proves S_U is constant on every fiber. This is a finite, exact matrix
certificate for this E8 instance.

### The two functional quotients

Root parity functionals are L^t z for z = (G c(root), 0, 0), since
the dot product modulo 2 is 1 at exactly the roots with absolute inner
product 1. The root coordinate vectors span the 8-dimensional C
coefficient subspace, and L^t is injective on it for every mask because
the C features are sign invariant. For a C-vector z, Rz = (0,A^t z,0).
Also J takes the H subspace to C by the binomial identity. Thus
B L^t z = L^t J Rz vanishes exactly when A^t z = 0, using the
invertibility of J and injectivity on C.

- F_ind uses the span of the specific root z vectors satisfying A^t z = 0.
- F_int uses the whole ker A^t in the C coefficient subspace.

Both spaces and their component dimensions therefore factor through T
separately. Subtract their dimensions from those of K component by
component to compute the two quotient labels.

## Product formula for the census

The 64 form evaluations below also have an independent counting derivation.
Run `python experiments/dual_010/count_classes.py` from the repository root.
It checks fixed matrices, affine generators and the root functional set
using exact binary arithmetic, then counts products of strata.

The projector 1+g+...+g^6 splits each 8-dimensional coefficient block
into a 2-dimensional fixed part and two 3-dimensional cubic parts.
The C-H pairing A from the Schur argument respects this splitting, with
cubic sources pairing only with their reciprocal targets. Its fixed
block, in the bases constructed by the checker, is

```text
A_fixed = [ u  v+1 ]
          [ v   w  ]
det A_fixed = uw.
```

The fixed part of the form parameter ranges over all 8 triples (u,v,w).
Two give rank 2. Six give rank 1, of which two have left kernel
containing the fixed root functional (1,1): the condition is u=v and
w=v+1. This gives fixed stratum sizes 2, 4, 2 for full rank, a kernel
line without the fixed root, and a kernel line containing the fixed root.

For an irreducible cubic source, an equivariant map is determined by the
image of any nonzero vector. The checker uses such a vector in each cubic.
The variation has rank 3 on each image and jointly, so both affine cubic
blocks are parameterized by the same 3 binary coordinates. Each block has
exactly one zero, and the checker solves the two affine equations and
verifies distinct solutions. This gives cubic strata of sizes 6, 1, 1.
The verified joint rank of the fixed and cubic variations is 6, making
the two choices independent. The variations depend on T through A.

Here S_U from the preceding argument is zero on the entire mask space.
To see this, lift h in U to a vector with P coordinate W^-1 E^t h.
Such lifts are orthogonal under R to the subspace h=0, and their pairing
is S_U. The cyclic action preserves the subspace h=0 and the bilinear
form R, so S_U is invariant. U contains at most one cubic summand,
which has no dual inside U, and at most one fixed line. Only the pairing
on that fixed line can be nonzero. For each of the three nonzero fixed h,
the scalar h^t(D + E W^-1 E^t)h is affine in the mask: symmetry cancels
the cross terms of the quadratic expression on the diagonal.
The checker evaluates this affine function at an origin and each basis
offset of the affine set Ah=0. All 51 checks vanish. Thus every h in U
lifts to ker R.

With full fixed rank, K has fixed dimension zero. With fixed rank one,
it has fixed dimension two, from the two sides of A. At either cubic
exception, K has one copy of each reciprocal cubic. The left kernel of A
gives F_int. For F_ind the checker tests the root generators in the
fixed and exceptional cubic subspaces. The only pure fixed root
functional is (1,1). For either exceptional cubic left kernel, exactly
seven root functionals with nonzero cubic projection qualify on the
cubic side. All seven project to (1,1) on the fixed side, and their cubic
projections span the cubic. They can enter F_ind precisely when the
fixed root enters as well.

The form multiplicities are products or sums of products of the fixed
and cubic stratum sizes. For example, the F_ind class with
K=(2,3,3) and F_ind=0 has 4*(1+1)=8 forms. Both exceptional cubics
with the fixed root give 2*1=2 forms each. Every product is weighted
by 4096 masks per form. The two reproduction scripts agree on all
seven F_ind counts and all six F_int counts.

## Census and reproduction

Run from the repository root with Python 3.10 or newer.

```text
python experiments/dual_010/verify.py
```

The verifier evaluates the algebraic labels for 64 forms and multiplies
each form tally by 4096. This recovers the census by finite exact algebra.
The product formula above recovers the same counts without iterating over
the form space. An
independent check inside the verifier constructs the original 120x120
matrix by signed dot products for every form representative and compares
K, F_ind and F_int component dimensions. It then expands the 64 labels in
mask order to check the full F_ind stream hash against PR #235. This
expansion performs only form lookups and hash input generation.

Labels list K, F and Q in that order. Within each triple the binary
dimensions correspond to x+1, x^3+x+1 and x^3+x^2+1.

```text
F_ind
K     | F     | Q     | Forms | Masks
0,0,0 | 0,0,0 | 0,0,0 |    12 | 49152
0,3,3 | 0,0,0 | 0,3,3 |     4 | 16384
2,0,0 | 0,0,0 | 2,0,0 |    24 | 98304
2,0,0 | 1,0,0 | 1,0,0 |    12 | 49152
2,3,3 | 0,0,0 | 2,3,3 |     8 | 32768
2,3,3 | 1,0,3 | 1,3,0 |     2 | 8192
2,3,3 | 1,3,0 | 1,0,3 |     2 | 8192

F_int
K     | F     | Q     | Forms | Masks
0,0,0 | 0,0,0 | 0,0,0 |    12 | 49152
0,3,3 | 0,0,3 | 0,3,0 |     2 | 8192
0,3,3 | 0,3,0 | 0,0,3 |     2 | 8192
2,0,0 | 1,0,0 | 1,0,0 |    36 | 147456
2,3,3 | 1,0,3 | 1,3,0 |     6 | 24576
2,3,3 | 1,3,0 | 1,0,3 |     6 | 24576
```

Exactly 147456 masks (56.25%) change joint label. The number of masks
with both cubic components in Q is 49152 for F_ind and zero for F_int.

```text
Python 3.14.7, Windows
Polynomial certificate evaluations: 5056
Direct signed-cut representative checks: 64
Masks expanded for each hash: 262144

F_ind label stream SHA-256
3c200de4e1995f2fe26e84d800185d926ca294b3fddf7895b1b85f27be48fd67
F_ind histogram SHA-256
3d9b9d6ea8ab2b900426f675b713daf0a3376acfe1d3acd4ad303be615b0550b
F_int label stream SHA-256
b5d30c97fd8f3a50185db0dd48ea667c316d8358dc1d07294658018e47580c6f
F_int histogram SHA-256
ff707fea9d90016141d4dc623a636865d3c832db74563c80ddad2fce41ace6df
```

Streams use ascending masks and one ASCII label (K|F|Q) per line with
final LF. Histogram hashes use sorted labels, a tab, counts and final LF.
