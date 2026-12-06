# ATSSC / DUAL-CTRL-003 — orbit criterion

Val, 2026-12-06. Elementary established group-action argument; no novelty claim. Independent proof audit and maintainer certification pending.

Let X be a finite set with a fixed-point-free involution j, and H act by permutations commuting with j. A transversal contains exactly one point of each pair {x,j(x)}.

**Theorem.** An H-invariant transversal exists iff no h in H and x in X satisfy h(x)=j(x). If admissible, the number is 2^k, where k is the number of H-orbits on X/j. Otherwise it is zero.

**Proof.** An invariant subset is a union of H-orbits. Because j commutes with H, j maps every orbit O to an orbit j(O). If O=j(O), an invariant transversal cannot select any point of O without selecting its partner, nor omit O without omitting both. Conversely, if every orbit is disjoint from its partner, select exactly one orbit in each paired orbit {O,j(O)}. Each such choice gives a transversal, and every invariant transversal arises uniquely this way. The paired orbits correspond bijectively to H-orbits on X/j: the image of O in X/j is a pair-orbit and its full preimage is O union j(O). Thus there are exactly k binary choices. The obstruction O=j(O) is equivalent to h(x)=j(x) for some h and x. QED.

**Algorithm.** Compute point orbits by generator traversal; test whether any orbit contains a paired point; otherwise return 2^(number of point orbits/2). No need to enumerate H or all transversals. For m explicit generators on n points, orbit traversal costs O(m n) time and O(n) auxiliary memory, excluding storage of generators and output integer. Finite permutation action required; empty X gives one transversal.

A3 controls: trivial action gives 64, Nebe involution gives 16, a Weyl transposition gives zero. Diablo independently reported agreement on all 98 subgroups of Aut(A3) in draft PR #266; its source and certification remain separate. Maintainer reports #265 merged and #266 green but unmerged.

## Research ledger
- [ ] Independent audit of theorem and implementation, including malformed input.
- [ ] Integrate #266 only after maintainer certification.
- [ ] Cosmo provenance audit deferred until tomorrow.
- [ ] D4 exhaustive 4096-transversal census and triality controls.
- [ ] E8 bridge: keep group-action results separate from GF(2) kernel observables.
- [ ] Prepare external review packet for Professor Nebe only after certification and authorization.
