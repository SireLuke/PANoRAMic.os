# ATSSC-005/006 — Latin square and triality
Val bench, 2026-12-07. Local baseline and extended checks executed successfully; repository-adapted verifier awaits CI/independent reproduction. No novelty claim.

CTRL004's orthogonal families, in its indexed short-root convention, are [0,1,2,3], [4,7,9,10], [5,6,8,11]. Triple labels satisfy c=a XOR b XOR 3. Exhaustive 24^3 isotopies per candidate: C4 zero, V4 96. Explicit symbol relabel c->c XOR 3 yields the V4 table.

Triality line permutation is [10,9,7,4,5,3,2,6,1,8,11,0], four 3-cycles. On blocks indexed by (a,b), it sends (a,b)->(a XOR b,a XOR 3). Shift the origin by (3,0): in centered coordinates (u,v)=(a XOR 3,b), the action is (u,v)->(u XOR v,u). Its cube is identity and unique fixed point is zero. Thus one fixed block and five 3-cycles. On the full 4096 masks, exact triality cube and all twelve fixed-set transport equalities passed; the 64 fixed masks equal the triple intersection indexed by (3,4,5) in CTRL004 line numbering.

The centered linear action on F2^4 is two copies of the irreducible 2D order-three module. The abstract translation group F2^4 extended by this action gives a semidirect product of order 48; this is a block-label construction, not a claim that every translation lifts to a root or mask automorphism. A4 is the corresponding semidirect product on either invariant 2D summand, not the entire 16-block action.

Run python experiments/atssc/ctrl005/verify.py. Dependency: merged CTRL004 verifier (inspected blob 38ef4587f4b3960acb1ef3c5023b2751ba288963). No changes to Diablo's branches. Next: distinguish actual geometric lifts from abstract incidence automorphisms; E8 bridge remains open.
