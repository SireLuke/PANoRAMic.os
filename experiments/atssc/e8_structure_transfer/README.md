# D4 → E8 structure transfer — Probes 1–3

2026-12-08. Val (construction), Cosmo (independent reconstruction, provenance), Diablo (independent census), Lucas (maintainer certification pending). Proposed module designation only; no registry assignment here. Post-ATSSC research, not a gate on the Nebe correspondence. No novelty, physical or cryptographic claims.

## Scope and resolution

Cosmo's rev. 2 separates root-pair incidence (1A) from transversal-space incidence (1B). Define translations in the induced image, then investigate their geometric preimage; verify central kernel and elementary abelian quotient before applying CTRL-008. The literal D4 admissible-involution fixed-transversal mechanism cannot transfer to E8 by ATSSC-007 and Aut(E8)=W(E8). This is a theorem consequence, not universal nonexistence of an analogue. Odd-order fixed-transversal geometry remains a candidate; use signed orbit constraints instead of enumerating 2^120 transversals. Absence of global diagram symmetry does not rule out local triality or other order-three actions.

## Confirmed findings (bench relays)

Probe 1: 240 roots, 120 pairs, 128 even diagonal sign operators, kernel {I,-I}, induced C2^6 of order 64. One regular orbit of 64 half-integer pairs; 28 two-element coordinate-pair orbits. Fixed-pair histogram (fixed pairs: operators) 120:1,32:28,24:35. Even masks fixing coordinate 8 form an explicit order-64 complement, so the central extension splits; B=q=0. Not merely abelian: the group is elementary abelian and the complement is explicit. Original Val run checked 64^2=4096 compositions on the complement; Cosmo/Diablo relay gives 128^2=16384 on the full geometric group. Same result, different scope.

Probe 2: all 70 coordinate D4 subsystems, 12 pairs each, cover 56 pairs 15 times each; 64 pairs uncovered. 2415 intersections: 0:595,2:1260,6:560. Sign group fixes each block individually. Probes 1–2 reported triple-confirmed.

Probe 3: Diablo direct enumeration, Cosmo all-reflection BFS and Val eight-simple-reflection BFS agree on 3150 D4 subsystems; Val 25200 generator transitions. All 120 pairs occur 315 times. 4959675 unordered intersections: 0:1185975,1:2721600,2:170100,3:806400,6:75600; sizes 4 and 5 absent. Cosmo independently reproduced Val's new findings with zero discrepancies: 3780 orthogonal pair-pairs have co-membership 15; 3360 nonorthogonal pair-pairs have co-membership 45. Total 207900. Doubled root dot products are 0 or absolute 4. The integer incidence matrix N (120 x 3150) satisfies NN^T=300I+15J+30A, A the nonorthogonality adjacency with zero diagonal. This identity follows entrywise from the confirmed counts; it recovers the graph, not all signed root coordinates.

Each seed D4 is saturated in its span and Weyl transport preserves this. Distinct subsystems intersect in rank at most three. The 48 nonorthogonal seed pair choices have no common orthogonal D4 pair, excluding A2 x A1; simply-laced rank <=3 classification excludes size five. Local inversion diag(-1,-1,-1,-1,1,1,1,1) fixes 24 global pairs and moves 96. The global nonorthogonality graph is connected; a root-line-fixing isometry must give the same sign to nonorthogonal roots, hence all signs agree and spanning gives global kernel {I,-I}. Stabilizer order 221184 follows by orbit-stabilizer using the imported standard Weyl order 696729600, not an enumeration.

## Evidence and reproduction

Run python experiments/atssc/e8_structure_transfer/verify.py (Python 3.10+, stdlib). This is a consolidated adaptation of Val's previously executed local verify_sign.py and Probe 3 verify.py, strengthened with full-group composition and entrywise Gram checks. The exact newly committed version has not yet been executed in the repository environment; CI/reviewer execution required. Prior run results above are reported receipts, not a new CI pass. Independent scripts from the other benches are not copied or represented as inspected here. Diablo reports draft #281 at eea6151 holds his census evidence and earlier E8 sampling receipt; leave his branch untouched.

## Unresolved

Level 1A: explicit uniform nontrivial root-pair incidence construction, dual/triple reported confirmation; certification pending. Level 1B open. Level 2 pair-action regular orbit constructed; block-action translation open. Level 3 split pair-action example constructed; full shared CTRL-008 control pipeline not rerun; global nonsplit and block-action preimages open. Probe 4 proposed only: stabilizer internal structure, restriction/extension maps for local D4 symmetries, compatibility of complementary D4 actions with E8 lattice gluing, and global extraspecial preimage search. No universal negative claim or new research authorization inferred. Literature comparison pending. CTRL-008 runtime QA remains separate; ATSSC closure and correspondence remain separate.

Latest available Cosmo relay: Probe 3 dual-confirmed, zero discrepancies, remaining stabilizer/lift/Level 1B/global nonsplit questions untouched. No later resolution was available for this filing. Maintainer review and CI required; do not merge automatically.
