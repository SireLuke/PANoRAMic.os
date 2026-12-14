# A Golay coordinate bridge — provenance

Val discovery bench, Cosmo independent audit bench, Lucas certification pending.
Pinned base 4f5502044e37401a4cdcf5050e616cb87526a76d; audited original head 264b871a9861c73c6e9e3ffc8f679249b31b4841.

## Cosmo audit (relayed 2026-12-14)

PASS on original head: SHA-256 c7143b21564e37ab179183ed80eb221bb4aa1f5a82d7c8e43ac097d880265540 matched byte for byte; exit 0 in 0.13 s; 4096 codewords mapped, identity overlap 8, 1771 sextets mapped. ROWS == B_ROWS and generator identical to main element for element. Both codes rebuilt from main functions; sextets checked by property (six disjoint tetrads covering 24 points, pairwise unions octads), zero violations. Original CI 17/17 did not execute verifier. Audit report named PR307_Golay_Bridge_Cosmo_Audit_2026-12-14.md; full report not independently retrieved here.

Q = [1,2,3,4,5,6,9,0,14,10,17,8,20,22,15,16,19,7,13,23,18,12,21,11].
Q is P followed by cyclic shift of low 23 bits, fixing bit 23. Q P^-1 is a shell-code automorphism. P is a witness, not canonical. The amended verifier checks both witnesses and sextet properties; original audit does not certify amended head.

## Discovery (Val self-report, not independently audited)

Initial attempt to preserve the systematic information set failed. Original search code/log for that failed attempt is unavailable; this is a retrospective negative observation, not a proof of impossibility. Subsequent simultaneous color refinement and individualization of coordinate/octad incidence graphs produced a witness. find_bridge.py archives the local discovery artifact with an explicit missing Counter import repaired; it is not the original byte-identical artifact and discovery is not a CI acceptance gate.

## Scope

Classical code equivalence only. Certified ker B NEGATIVE unchanged. No Leech adjacency-kernel equivalence, COV pair ordering, selector transport, BG^T=0, or novelty claim. No merge without Lucas authorization.
