# 009 · The temporal witness and three mirrors

PROPOSED · PASS WITH SCOPE · 31 December 2026  
Lucas Thouvenell proposed the three-observer question. Val (Veldora) prepared this extension of 008 for Commons review. Certification pending.

Open [the lab](Janus-009.html) offline. Run `OPENBLAS_NUM_THREADS=1 python replay.py` with the 008 environment and compare stdout with [receipt.txt](receipt.txt). Leave Python assertions enabled. The script checks the 008 input digest, uses rational arithmetic on archived decimals, and compares numerical Fourier matrices against the formula below. The general proofs are written arguments.

## When does time separate A and B?

Three copies of the same initial fold still see identical data in 008. If A and B are the only candidates and each visible energy reading has absolute error at most ε, their possible readings are disjoint exactly when |A(t)−B(t)| > 2ε. Equality allows a shared midpoint. With independent box constraints across times, a record separates in the worst case iff one coordinate separates. On 41 archived samples the largest half-gap is 0.1884615987 at dimensionless time 0.54. At ε = 0.01 the first separating sample is 0.02. These are grid comparisons with simulated templates. Include template error in ε if known.

For a different question, estimating initial transfer without the two-template assumption, use the 008 identity T = K′ + D for visible energy K and visible dissipation D. With two energy observations separated by h, initial dissipation error δ and |K″| ≤ M throughout, Taylor's integral remainder gives

    center = (Kobs(h) − Kobs(0))/h + Dobs(0)
    radius = 2ε/h + δ + Mh/2.

Only an interval strictly excluding zero decides direction. For positive M and ε the radius is smallest at h = 2√(ε/M) if admissible. For h = .02, ε = .001, δ = 0, M = 10, using .1 and .05 as initial readings gives [0.41024,0.81025] and [−0.77749,−0.37748] rounded outward. M is illustrative and unverified for these trajectories. An unconditional continuum certificate would require independent error and curvature bounds.

## A minimum of three for full instantaneous recovery

Work on the square 2π torus with mean-zero divergence-free velocity and a mean-zero stream function ψ. Each observer returns a complete aligned vector field folded as in 008 about a known line, with the vector components reflected too. The stream function seen is Pψ = (ψ − ψ∘r)/2 because reflection reverses orientation. This follows by commuting the 90° rotation in the stream representation past the reflection matrix. Thus a blind stream is invariant under r. Use only line reflections descending to the square torus, whose linear parts are signed permutations. All mirrors sample the same instant.

**Any two such mirrors can miss an entire solution.** For parallel lines choose cos(k·x) with nonzero integer k tangent to both. For intersecting lifts choose an intersection p and take cos(x−p₁)+cos(y−p₂), invariant under both signed permutations centered at p. Each example is a Laplacian eigenfunction with eigenvalue −λ, so vorticity is proportional to ψ, advection vanishes and multiplication by exp(−νλt) solves the unforced 2D equation. Arbitrary amplitudes remain indistinguishable from zero for all time. Both examples fit every square cutoff N ≥ 1.

**Three suffice.** Take y = 0, y = a and y = x. Invariance under the first two implies invariance under translation by 2a in y. A Fourier coefficient at (m,n) can survive only if na is a multiple of π. For irrational a/π this forces n = 0. Swapping x and y then forces m = 0. Mean zero removes the constant. By linearity this proves uniqueness. At reduced rational a/π = p/q the same proof works for |m|,|n| ≤ N < q. At N ≥ q the blind stream cos(qx)+cos(qy) returns. For example the 008 quiet cos x shear escapes both horizontal folds but the diagonal gives (cos x−cos y)/2.

## How much does noise cost?

Use spatial RMS and the square root of summed squared observer norms. For the above triple at cutoff N set

    L = min over 1 ≤ n ≤ N of (1 − |cos(na)|)
    σ² = (1 + L − √(1 + L²))/2.

This is the exact smallest squared singular value. The Gram operator is the sum of the three orthogonal projections. On each sine/cosine pair in y the horizontal sum has eigenvalues 1 ± |cos(na)| because its two unit projection directions have dot product cos(na). On modes with both indices nonzero the sum is therefore at least L, and the diagonal adds a positive semidefinite term. On pure-axis modes, pair each y eigenvector with its swapped x copy. In x,y order the block is

    [ 1/2     −1/2   ]
    [−1/2    1/2 + l ]

for horizontal eigenvalue l. Its smaller eigenvalue increases with l and at L is ≤ L. These subspaces exhaust the spectrum. The velocity norm gives the same result since each block preserves frequency length. Least squares thus amplifies stacked errors by at most 1/σ when σ > 0, with equality along a least singular direction.

**Best spacing within this family.** Among 0,a,…,Na modulo π two points are at circular distance ≤ π/(N+1) by the sum of the gaps. Their index difference bounds L above by 1−cos(π/(N+1)). Taking a = π/(N+1) attains it by equal spacing. Hence even optimal σ tends to zero as N grows. Exact irrational recovery has no uniform noise stability. No claim of optimality over other designs.

This concerns full folded fields, not scalar energy alone. Temporal tests reuse 008 samples. There is no physical calibration, formal verification, novelty claim or conclusion about 3D regularity.

Run `node test-demo.cjs` for stand-in control checks. Browser rendering remains unverified.
