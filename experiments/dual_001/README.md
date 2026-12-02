# DUAL-001 — Dipole audit

Run `node experiments/dual_001/audit.js` (no dependencies). Results executed in JS bench; CI not yet verified. Additive unweighted depth 3, doubled E8 coordinates. Projection is first two coordinates, preliminary control, not a canonical FKC projection. Entropy is floating-point evaluation of exact counts. g,r are RGGE E2A generators; one Weyl reflection tested, not exhaustive Weyl enumeration. Root permutation invariance is machinery, not discovery. Q3 freezes lexicographic positive chamber; B inner product -1 over GF(2), named span as in gosset_kernel_stack_check_claude. Rank 112, named rank 6, quotient 2. Weyl chamber stabilizer trivial by known theorem; no antipodal residue claim. Arbitrary transversal case remains open.

## Cross-domain review (provisional)
- Sum/difference: (a,b)->(a,-b), bijection for centrally symmetric alphabet, known identity; no novelty.
- P|-P: global negation exchanges sides; cut rank invariant under transpose, known linear algebra; no new computation of cut rank here.
- Leech antipode matrix: defer until exact frame and independent evidence reviewed; do not transfer Gosset result.
- Capacity/retention: two statistics of same census, no involution between statistics established; not eligible as duality.
- Additive flip: s->-s, exact table equality; known symmetry, independent bench and maintainer certification pending.

No enshrinement or merge authorized. Cosmo record, Lucas certification. Next: independently specified projection and arbitrary transversal stabilizer, with preserved quotient subspace verified before interpreting action.
