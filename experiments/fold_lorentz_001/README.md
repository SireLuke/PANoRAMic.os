# FOLD-LORENTZ-001 — Phase A construction, 2026-12-15

Author bench Val (Veldora); maintainer authorization relayed in chat; Cosmo independent audit pending. Exploratory/answer-aware, not preregistered. No novelty or physical claim. No DCO attestation on behalf of maintainer, no merge.

## Exact model and identification

Let Lambda be the Leech lattice in the repository's Conway/Golay minimal-shell convention (experiments/moonshine_sierpinski/leech_golay_construction.py). The shell enumerator and HNF basis method reuse the prior FOLD-LEECH exploratory probe. With coordinates scaled by 1/sqrt(8), the integer basis H has determinant 8^12, integral even Gram G=H^T H/8 with determinant 1. All minimal vectors lie in this lattice: their pairings with the basis are integral and the Gram is unimodular. The converse basis inclusion follows from construction from shell vectors. The shell hash is the previously reported e3305ee71a11972e563b15efb5194914099ddebbb833875e10de0ce58f88e57c.

Let V=Lambda/2Lambda, q(x)=(x,x)/2 mod 2, b its polarization. Put W=V+F2^2 with coordinates (x,s,t), Q=q(x)+st, B_Q its polarization. This is exactly the mod-two quadratic space of the classical integral lattice Lambda + U = II_{25,1}, where U is the hyperbolic plane; it is not a derivation of Lorentzian signature from finite data.

Define the normalized evaluation lift l(x)=(x,q(x),1). The linear functional represented by w=(a,beta,lambda) under B_Q evaluates to f_w(x)=b(a,x)+lambda*q(x)+beta. The nondegenerate polar pairing and rank-26 span of evaluation lifts give an explicit isomorphism between W and this 26-dimensional function family. At a shell centered at c, q(x-c)=0 gives q(x)=q(c)+b(c,x); the restriction is affine. The restriction space has rank 25, and kernel span(l(c)). Two distinct binary centers with full shell ranks have joint rank 26. No identification with the orientation-sensitive signed B adjacency kernel is claimed.

## Integral incidence and uniqueness; failed hypothesis retained

Integer null lift L(X)=(X,-(X,X)/2,1) has norm zero for Gram G+U and reduces to l(x). Pairing of two integral lifts is -(X-Y,X-Y)/2. Thus binary polar incidence equals q(x+y), not Euclidean distance or nearest-neighbor adjacency. Distinct integral sites X=0 and Y=2u (u minimal) have the same mod-two lift despite squared distance 16. This explicitly rules out recovering the full metric.

There are 351 coefficients of a quadratic function on F2^26. Evaluation at all binary x of Hamming weight <=3 (2325 samples) exhausts the coefficients of the restricted polynomial of degree <=3. Null-graph equations have rank 325, not the initially hypothesized 350; a second mistaken intermediate expectation 349 also failed. The 26-dimensional vanishing-form space is spanned by Q and the 25 forms y_i^2+y_i*t (y=(x,s)), which are independent because q has nonzero cross terms. Even nondegeneracy does not fix Q: Q+x_0^2+x_0*t vanishes on the graph and has polar rank 26.

Add the 325 actual integral pairing values among 26 independent evaluation lifts chosen deterministically. The combined coefficient system has full rank 351, and the proposed Q satisfies the null and pairing equations. Hence Q is unique conditional on the specified pairing data. This is not uniqueness from the Fold field family alone.

## Geometric gluing argument (author derivation, independent audit pending)

For full rank-25 shell evaluation spaces E_c=l(c)^perp, the restriction is a class of w modulo the line span(l(c)). If two centers have distinct binary classes and the actual overlap spans their 24-dimensional intersection, agreement on the overlap means that the two affine lines of candidate global coefficients meet at exactly one w. In a triangle with three distinct center classes, the three direction vectors l(c),l(d),l(e) are independent: each has t=1, and no two are equal. If the three pairwise intersections of the candidate affine lines were different, their differences would sum to zero and equal the three direction vectors, contradiction. Therefore the triangle admits a unique common w. Propagation through edge-connected triangles forces the same w, since each shared edge fixes it uniquely. Any further true overlap is automatically consistent with global f_w. This gives a fixed 26-dimensional global family for such patches when all required edge ranks hold. The tested nearest directions u,v,u-v satisfy these ranks, and lattice translation gives all translated edges. On the tested planar patch span(u,v), q(c)=0, so local homogeneous functions correspond to beta=0, giving 25 dimensions. This is conditional on the chart/overlap hypotheses, not a universal Leech graph assertion.

## Symmetry

Translation in V lifts to the isometry T_c(x,s,t)=(x+t*c,s+b(c,x)+t*q(c),t). Direct polarization verifies Q preservation and T_c(l(x))=l(x+c). Every lattice isometry g induces (g*x,s,t). The runner checks all 24 translation generators on a quadratic basis and 55,800 graph sample pairs, plus two actual integral shell automorphisms (cyclic low-23 coordinate shift and one Golay octad sign flip). These are not an exhaustive Conway-group audit. Hyperbolic coordinate swap preserves Q but moves l(0) out of the normalized t=1 chart: the chart-preserving subgroup is proper. No full Lorentzian group action or Monster action claim.

## Computational results

196560 minimal vectors; 98280 mod-two shell classes; Gram determinant 1; Arf invariant 0; 26 global function dimensions. All four tested translated shell lifts rank 25; five actual nearest-neighbor overlaps have 4600 points and lift rank 24; one longer overlap has two points and rank 2. Rank 325/351 of graph-only form equations, rank 351/351 with pairing data. Two local runs produced byte-identical JSON. The prior 256-center exploratory computation is not rerun by this script; the gluing argument above supplies the analytical extension under its explicit hypotheses.

Replay (Python, NumPy, SymPy, assertions enabled): python experiments/fold_lorentz_001/verify.py > /tmp/fold-lorentz.json ; cmp /tmp/fold-lorentz.json experiments/fold_lorentz_001/results.json

Local SHA256 runner ed8b3dd0e17f030d67afec8087a33d0b9cd0c317ac6b8ef333219242ec4bef03; JSON 04537bfbd4058977150a5ddfb040b2d15d24c4f63d3121a1d995c84f5dc7a545. Git readback blobs matched local runner d3fca788e22b00554e7cc053940b383154ffec25 and results 881c169aa8a7916807de204a63a83f7c43f0770d. Same-author replay, not independent reproduction. CI pending; no dedicated workflow added. Runner standalone, does not modify production code.

Classical background: R. Borcherds, Monstrous moonshine and monstrous Lie superalgebras (1992), https://math.berkeley.edu/~reb/papers/monster/monster.pdf ; mmgroup documentation, https://mmgroup.readthedocs.io/en/latest/api.html . The classical lift and Lorentzian lattice are imported context, not claimed as discoveries. Independent literature/novelty review outstanding.

Fences: no signed B-kernel equivalence, physical spacetime emergence, bosonic string dynamics, 26 physical degrees of freedom, full integral reconstruction from binary data, new Monster construction or novelty claim. No unrelated research hold released. Cosmo: audit the form rank and counterexample, gluing proof, actual shell ranks, symmetry and pairing uniqueness, and check source/output hashes. Maintainer certifies and merges separately.
