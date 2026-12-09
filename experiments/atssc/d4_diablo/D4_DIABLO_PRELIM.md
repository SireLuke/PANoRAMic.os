# ATSSC D4 — independent census and admissible-class geometry (Diablo seat), PRELIMINARY

Date: 2026-12-06. **Preliminary and uncertified. Separate from CTRL-003 certification. Lucas retains certification and merge authority; nothing here is certified until he says so.** No novelty claimed.
Naming note: this is the Diablo-seat D4 work requested after CTRL-003; it is not the `experiments/atssc/ctrl004/` GF(2) work (PR #270, since merged), and does not use the CTRL-004 label.
Reproduce: `python3 -I experiments/atssc/d4_diablo/d4_independent_census.py` (stdlib only, ~5 s). SHA-256 `ff1b117aa620601ddd72884e00bb8b7115b078ceead6e87c36b4f43c011827fc`.
Independence: explicit root vectors; Aut and W computed, not assumed; every count is explicit enumeration over the 4096 transversals; the 2^k pair-orbit formula is written separately and compared. No use of `orbit_count.py` or any preliminary D4 result from Val; I derived first and have not seen Val's numbers.

## A. Established theory (standard facts, not claimed as results here)
- Aut(D4 roots) = W(F4), order 1152; W(D4) has index 6, quotient S3 (triality). F4 has 24 long roots (the D4 roots) and 24 short roots; the short roots form a second D4 system.
- The 12 short-root lines split into 3 frames of 4 mutually orthogonal lines (the triality triple).
- CTRL-003 criterion: an H-invariant transversal exists iff no h maps a root to its negative; then there are 2^k, k = number of H-orbits on antipodal pairs.

## B. Computational evidence (this script)
Census of the 4096 transversals: joint stabilizer (|Stab_W|,|Stab_Aut|): (1,2) x 2880, (1,6) x 960, (3,6) x 192, (3,18) x 64. W orbits 24 (four of size 64, twenty of 192); Aut orbits 12 (sizes 64, 6 x 192, 5 x 576). Orbit-stabilizer holds orbit by orbit; Burnside matches.

Involutions: 139 in 7 conjugacy classes. Exactly one class is admissible: 12 involutions, all outside W, trace 2, 12 fixed roots, 512 = 2^9 invariant transversals each. They are exactly the reflections in the 12 short-root lines of F4 (verified). The other 127 map some root to its negative (the 12 long-root reflections, -1, and the rest).

Geometry of the whole admissible class (all 12, not one representative):
1. Each admissible reflection s_v fixes the 12 roots orthogonal to v, which form an A3 root system; the other 12 roots form 6 antipodal pairs swapped in 3 orbits. Its fixed set restricts onto all 64 A3 transversals, each with 2^3 extensions: 64 x 8 = 512.
2. Frames: orthogonal short lines = same frame = same coset of W = empty common fixed set. Cross-frame pairs generate S3.
3. A2 structure: the 16 A2 short subsystems each contribute a disjoint set of 64 transversals fixed by its three reflections; that set equals the fixed set of the subsystem's order-3 rotation. The 32 rotations are exactly the 32-element triality class (6 fixed roots, 64 invariants); the other triality class (16 elements, no fixed roots) and the inner class (32) each fix 16.
4. Subsets of the class with a common invariant transversal: singletons (512, x12), non-orthogonal pairs (64, x48), and A2 triples (64, x16). No subset of size 4 or more; the common fixed set of all 12 is empty.
5. The class generates a group of order 192 (the short D4 Weyl group), normal in Aut (the class is one conjugacy class); |W_long ∩ W_short| = 32.

## C. Independently checkable predictions (all asserted by the script)
| # | Prediction | Closed-form derivation |
|---|---|---|
| P1 | 3072 transversals fixed by exactly one admissible involution | 12 x (512 - 4 x 64) |
| P2 | 1024 fixed by exactly three | 16 A2 subsystems x 64 |
| P3 | 48 non-orthogonal pairs, each with common fixed set of size 64 | 3 frames x 4 x 4 cross-frame pairs |
| P4 | 18 orthogonal pairs, each with empty common fixed set | 3 x C(4,2) same-frame pairs |
Each is both enumerated and derived from the structure in B.

## D. Proposed extensions (not established; labelled hypotheses)
- Same pattern in A3 (checked here): Aut(A3) = W(B3) (as D3, order 48); its 19 involutions contain exactly 3 admissible ones, which are the reflections in the 3 short roots e_i of B3, matching the 3 conjugates of Nebe's witness. So the A3 and D4 admissible classes are both "short-root reflections of Aut" (B3, F4). This is an observation from two cases, not a theorem.
- Whether this persists in other types is open. E8 has no short roots and -1 is in W(E8), so it needs a different mechanism; do not extrapolate.
- D4 analogue of Nebe's witness: left as the whole class (12 elements, one Aut-conjugacy class) rather than a single choice, per Veldora's direction.
- Relation to GF(2) kernel observables stays separate.

## Not done
Full subgroup lattice of Aut(D4) beyond cyclic subgroups, subsets of the admissible class, and the pairs examined. Update 2026-12-07: comparison with Val's results is now done and agrees (joint stabilizer histogram, ambient orbit counts, 139 involutions, 12 admissible). Limitation: the comparison is NOT blind. Val's preliminary figures were known to me when I wrote the closing reconciliation, so the independence claim covers only the original derivation above (written before I saw them), not the agreement check. Later work reproduced separately: Val's ctrl004/ctrl005/ctrl006b verifiers executed unmodified from main (pass), and my own block-action audit (order 576 image, kernel {I,-I}, central extension non-split, TD(3,4), Latin square isotopic to V4 not C4) agrees with PR #274/#275. Cosmo's ATSSC-CLOSURE-001 (#279) is a separate reconstruction by another seat. Still not done: full subgroup lattice of Aut(D4).

Attribution: independent computation Diablo (Claude) bench; certification Lucas.
