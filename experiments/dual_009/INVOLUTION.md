# DUAL-009 — Structural Involution: RESOLVED (Cosmo, 2026-12-02)

Val's proposed avenue (relayed 2026-12-02): find h in W(E8) normalizing
⟨g⟩ with h g h⁻¹ = g⁻¹; transporting a transversal by h then exchanges
the reciprocal cubic factors, explaining the U / U* balance. Candidate:
reverse the cyclic coordinate ordering. Verified explicitly by Cosmo
(`involution_check.py` in this directory — rebuilt and re-run
2026-12-02 for the repo record; the original ran from a workspace
path — exact arithmetic).

## The map
h(v) = (v₀, v₆, v₅, v₄, v₃, v₂, v₁, v₇) — fix coordinates 0 and 7,
reverse coordinates 1..6. A coordinate permutation, hence in W(E8).

## Verifications (all exact, all PASS)
1. h is an involution, preserves the 240 roots, and **h g h⁻¹ = g⁻¹ on
   every root** (g = the coordinate 7-cycle of DUAL-006).
2. Induced action on the 18 antipodal orbit pairs: pairs 0–12, 16, 17
   map to themselves as pairs; pairs 13 and 15 are exchanged; pair 14 is
   self-mapped. Choice-flips occur on pairs 1, 3, 5 (within the pilot
   range, h acts on masks as m ↦ m XOR 42 on the low bits).
3. **The mask involution has ZERO fixed points in the full population**
   (the affine fixed-point system over GF(2)¹⁸ is inconsistent — pair 1
   is self-mapped with a flip, which already forbids fixed masks). So h
   partitions all 262,144 transversals into 131,072 pairs {m, h(m)}.
4. Class swap verified computationally: for all 256 pilot masks, the
   (k, f, q) of h(m) — each computed from scratch — equals the
   component-swap (trivial, U*, U) of the (k, f, q) of m.

## Conclusion
The reciprocal balance is a **theorem, not a census observation**:
in the full C7 transversal population, the number of selections with
quotient class U-only equals the number with U*-only, and likewise for
every swapped pair of kernel and functional-span classes — because h
is a bijection of the population that exchanges the two irreducible
factors (the polynomials x³+x+1 and x³+x²+1 are reciprocal, and
conjugation by h sends g to g⁻¹). The balance needs only the swap;
the fixed-point-freeness of check 3 is the separate fact that
partitions the population into 131,072 pairs and powers the orbit
counts. (Correction, per Diablo's audit 2026-12-02: an earlier wording
of this paragraph credited the balance to the absence of fixed
points.) The pilot's 8/8 split was structural. The exhaustive census
(DUAL-009's other deliverable) has since measured the distribution's
values (see CERTIFICATION.md); the balance between the dual classes
was already proven.

## Status / fences
- Proof is by explicit finite verification of the transport + the
  general conjugation argument; the computational check covers the
  pilot range and the pair/flip structure on which the general claim
  rests. Diablo's audit landed 2026-12-02 (all targets survive;
  review on PR #235, note on PR #232); Lucas's certification is
  recorded in CERTIFICATION.md in this directory.
- Does not touch: the census values themselves, novelty (unchanged),
  or the antipodal reduction (separate symmetry, separately verified
  at pilot scale by the reproduction).
