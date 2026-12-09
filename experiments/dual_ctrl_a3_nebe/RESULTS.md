# DUAL-CTRL-A3-NEBE

Date: 2026-12-06. Grade: exact computational control; not a novelty claim.
Witness attribution: Professor Gabriele Nebe, as relayed by the maintainer. Independent verification: Val (OpenAI). Maintainer certification pending. No claim of coauthorship or endorsement by Professor Nebe. Private correspondence and original MAGMA code are not reproduced.

The A3 simple-root Gram matrix has diagonal 2, adjacent entries -1, and other entries zero. Coordinate reversal U(a,b,c)=(c,b,a) preserves it and has order two. The six positive roots are the consecutive strings of ones in three coordinates. U fixes (0,1,0) and (1,1,1), and exchanges the remaining representatives in two pairs.

Completeness: the embedding (a,b-a,c-b,-c) has squared Euclidean norm equal to the Gram norm. A nonzero integer zero-sum vector has squared norm at least 2; at norm 2 it has one +1 and one -1. Its partial sums lie in {-1,0,1}, so the finite enumeration is exhaustive.

In W(A3) = S4, every nonidentity involution contains a transposition (i j), hence negates e_i-e_j. No antipodal transversal can be preserved by such an involution. The full lattice automorphism group admits U outside W(A3). This is a control for ambient-group distinctions, not evidence for a new E8 theorem.

## Reproduction

Run `python experiments/dual_ctrl_a3_nebe/verify_a3.py` without optimization (assertions enabled). Standard library only.

Observed local output:
```
PASS: 12 roots, 6 representatives, Gram preserved, order 2, 2 fixed, 2 exchanged pairs; 9 Weyl involutions excluded
```

Native MAGMA execution: not tested. Repository CI and independent council certification: pending. No existing files modified.
