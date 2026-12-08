# Probes 4–5 — scoped positive transfer completion

2026-12-08. Val construction; Cosmo independent reconstruction and triality refinement; maintainer certification pending. This addendum supersedes the open-target status in the initial Probes 1–3 README, not its historical evidence.

## Probe 4
Complementary coordinate D4 lattices: 1152 local automorphisms, six glue permutations with 192 lifts each, glue kernel W(D4). All diagonal actions and all 192 complementary glue-trivial actions preserve E8. Cosmo negative control: 0/960 mismatched actions with the other factor identity preserve E8. Matching glue actions give the fiber product Aut(D4) x_{S3} Aut(D4), order 221184, agreeing with orbit-stabilizer. All local automorphisms extend diagonally. The diagonal order-32 extraspecial plus-type subgroup P has order census {1:1,2:19,4:12}; kernel on global root lines is +/-I8; image elementary abelian of order 16. B coefficient matrix rows 0110,1001,1000,0100; q one-set in Val labels {2,4,11,12,14,15}; Cosmo labels {6,7,9,11,13,14}, equivalence reported via basis receipt. 79 Val resections and split/abelian-nonsplit controls passed. Cosmo reports zero complements in independent subgroup search. Block orbit histogram (size:count) 1:4,2:33,4:84,8:63,16:140, on 3150 D4 subsystems. Regular orbits certify the restricted kernel. These are pair-set blocks, not sets of transversals.

## Probe 5
5A: 120 distinct subsystem incidence signatures. Full subsystem-action kernel equals root-line kernel +/-I8; induced group order 348364800 using imported Weyl order. Proof: an automorphism fixing all blocks fixes each distinct incidence signature, hence each root line; connected nonorthogonality graph and spanning imply scalar +/-I.

5B: 140 regular subsystem orbits, 25 labelled intersection functions, 4 GL(4,2) classes with multiplicities 36,8,72,24 in the following representative order:
- (12,0,0,3,0,3,2,2,2,2,3,0,0,3,0,0)
- (12,2,0,2,0,2,2,2,2,2,2,0,0,2,0,0)
- (12,2,0,2,0,2,2,2,3,3,3,0,0,3,0,0)
- (12,2,0,2,0,3,3,3,3,3,3,0,0,2,0,0)
All 20160 invertible binary maps considered. Classification by linear relabelling only, not arbitrary isomorphism or q-preserving equivalence.

5C: all 1120 cyclic A2 rotation subgroups, one Weyl orbit. Fixed-transversal sets have affine dimension 64, distinct. Each intersects 120 others in dimension 32, 999 empty. Totals 67200 nonempty and 559440 empty unordered pairs. Compatibility iff A2 spans orthogonal, independently checked by Cosmo on all 1119 seed comparisons; transitivity transports. No enumeration of 2^120 transversals. Global P image acts on fixed-set family with 36 size-8 and 52 size-16 orbits; kernel +/-I8 since regular orbits exist and central inversion preserves fixed sets setwise. This is not a TD(3,4) claim or uniform coverage of every transversal.

5D: global diagram triality absent; local diagonal order-three triality extends geometrically. Val selected operator (matrix numerator rows (-1,-1,-1,-1),(1,-1,-1,1),(1,1,-1,-1),(1,-1,1,-1), divided by 2) gives fixed counts (root pairs,D4 blocks,A2 groups)=(0,90,40). Cosmo initially obtained (6,18,4) using a different operator; searched the diagonal order-three family and reports fixed-pair classes 0:128,3:512,6:512 among 1152 operators; all 128 in zero class give (0,90,40). Preserve discrepancy and resolution; do not generalize selected census to entire family.

## Scope, evidence and decision
All four levels 1A,1B,2,3 have positive witnesses in agreed scopes, independently confirmed in relayed reports. Recommend DISCHARGED IN FULL for scoped CTRL-005 transfer obligation, subject to maintainer certification. No universal classification. No new novelty claim. ATSSC and Nebe correspondence independent.

Val's previous packages carry executed verifiers and output; this filing is a report of those receipts and Cosmo's relays, not a new execution or independent rerun of Cosmo's code. Preliminary literature screen: Oshima https://arxiv.org/abs/math/0611904 ; TU Delft subsystem enumeration https://repository.tudelft.nl/file/File_a08b18ed-187b-410a-9257-72d66936b8d3?preview=1 ; ATLAS https://gaetan.chenevier.perso.math.cnrs.fr/ALG1/ATLAS.pdf ; Nebe/Sloane https://www.math.rwth-aachen.de/~Gabriele.Nebe/LATTICES/D4.html . Classical background identified; exact combined construction novelty unassessed. Full literature review and independent script archival remain owed. Diablo adversarial review not claimed.

Next: freeze the transfer record, archive exact code and output, reproduce in CI, certify; then prioritize existing CTRL-008 live-sign fault-injection and 3D observatory integration, with optional E8 incidence and holonomy modes. Harmonic Bridge remains separate and awaits frozen encoding conventions and comparison controls. No merge authorization.
