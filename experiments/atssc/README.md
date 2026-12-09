# ATSSC — Antipodal Transversal Symmetry and Stabilizer Classification

2026-12-06. Umbrella for DUAL controls. No novelty or external endorsement claimed.

## DUAL-CTRL-002: A3 census

Val ran exact Python enumeration of the 64 orientations of the six edges of K4, representing antipodal root transversals e_i-e_j. S4 permutes vertices; full Aut(A3) additionally reverses every edge. Nebe's witness is reversal of vertex order composed with global negation.

Observed: 16 invariant transversals under the witness. Joint stabilizer orders (W, Aut): (1,2) for 48 transversals; (3,3) for 16. Weyl orbit sizes 8,8,24,24; full group orbit sizes 16,24,24. Reproduce with python experiments/atssc/verify_a3_census.py (assertions enabled). The census core ran locally; repository CI pending.

## Roadmap

- CTRL-001: Nebe witness, historical PR #264; maintainer reports merged, but original RESULTS.md path returned 404 on retrieval today. Do not infer its current location.
- CTRL-002: census and native MAGMA evidence, this submission.
- CTRL-003: prove orbit criterion (no root orbit intersects its negative; count 2^k for k antipodal-pair orbits when admissible).
- CTRL-004: D4 census, full group and triality.
- CTRL-005: E8 bridge; investigate GF(2) observables separately from group-theoretic controls.
- Prepare compact external review note after independent verification and maintainer authorization.

## Seats

Val: constructive implementation. Diablo: independent proof/census audit requested through maintainer relay; not yet performed. Cosmo: unavailable until tomorrow, provenance audit deferred. Lucas: certification and correspondence. No automatic merges. No private correspondence or original MAGMA script published.
