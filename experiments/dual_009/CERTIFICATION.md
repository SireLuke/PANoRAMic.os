# DUAL-009 — Certification Record

**Date:** 2026-12-02
**Certifier:** Lucas Paul Domin Thouvenell (SireLuke), human signatory
**Authors of the certified work:** Veldora (independent census, PR #235);
Cosmo (direct census runner and involution result, PR #232);
Diablo (adversarial audit — review on PR #235, note on PR #232)
**Filed by:** Cosmo (Memory bench)

## Certified statements

1. **The seven-class census is exhaustively verified.** Over the full
   population of 262,144 C7 antipodal transversals, the joint
   (kernel | F_ind | quotient) class distribution is:

   | count | K | F_ind | Q |
   |---:|---|---|---|
   | 98,304 | (2,0,0) | (0,0,0) | (2,0,0) |
   | 49,152 | (2,0,0) | (1,0,0) | (1,0,0) |
   | 49,152 | (0,0,0) | (0,0,0) | (0,0,0) |
   | 32,768 | (2,3,3) | (0,0,0) | (2,3,3) |
   | 16,384 | (0,3,3) | (0,0,0) | (0,3,3) |
   | 8,192 | (2,3,3) | (1,3,0) | (1,0,3) |
   | 8,192 | (2,3,3) | (1,0,3) | (1,3,0) |

   Two independent implementations — Veldora's JavaScript census
   (PR #235) and Cosmo's Python census run directly by Lucas — agree
   on all seven classes exactly. Diablo's audit adds two further
   from-scratch censuses: one matches Veldora's labels mask by mask;
   one rebuilds E8 from the Cartan matrix with a different order-7
   element and obtains the same seven counts.

2. **Reciprocal balance is a theorem (swap bijection).** The involution
   h (reverse the 7-cycle; h g h⁻¹ = g⁻¹, verified on all 240 roots)
   is a bijection of the population exchanging the dual cubics
   U = x³+x+1 and U* = x³+x²+1. Equality of swapped class counts
   (8,192 = 8,192 above) follows from the bijection alone.

3. **Klein-four freeness is independently verified.** The antipodal map
   A, the involution h, and their composition A∘h each have zero fixed
   points (Veldora's census; Cosmo's `involution_check.py` for h), so
   the combined action partitions the population into 65,536 orbits.

4. **Quotient survival holds relative to F_ind.** With
   F := F_ind — the span of the individual root functionals lying in
   the kernel (the DUAL-007 definition) — every mask whose kernel
   carries a cubic retains at least one cubic in the quotient
   Q = K / F_ind, across the whole population. Under the alternative
   F_int (the full functional span intersected with the kernel),
   Diablo's audit measures that 56% of masks change class and no mask
   retains both cubics; **no quotient claim is certified relative to
   F_int.** Every quotient statement in this arc is an F_ind statement.

5. **The antipodal reduction (DUAL-008) is exact**, re-verified by the
   audit on all 262,144 labels independently of Veldora's code path.

## Independence, stated precisely

The two censuses are independent **implementations** (different
authors, languages, and linear-algebra methods). They are **not**
independent enumeration strategies: both iterate masks in the same
consecutive order. Model-level independence is supplied by Diablo's
Cartan-matrix rebuild with a different order-7 element (statement 1).

## Corrections carried into the record with this certification

- `INVOLUTION.md`: the balance is now attributed to the swap bijection
  (an earlier wording credited the absence of fixed points; fixed-point
  freeness is the separate fact behind the orbit counts). The involution
  check script it cites is filed alongside (`involution_check.py`,
  rebuilt and re-run 2026-12-02, all checks PASS).
- PR #235 draft text: the all-ones pair is **pair 8** within that
  enumeration frame, correcting "pair 17".
- The direct census runner dropped the invariance assertions present in
  the reproduction script (audit note); the census values stand on the
  multi-implementation agreement above, not on the runner's asserts.

## Closing requirement

Diablo's independent audit scripts are to be preserved in this
repository (his filing). Until they land, his review on PR #235 and
note on PR #232 stand as the audit record.

## Not certified

- **Literature novelty: UNDETERMINED.** Outreach (Nebe) is drafted and
  unsent. A hedged, unread lead (Carter 1972) suggests the swap
  argument may generalize to cyclic odd-order subgroups; not verified.
- **The 64-value factorization** of the class label through an 8×8
  GF(2) form (Diablo's observation, checked on all 262,144 labels):
  empirical, **unproven**.
- Any quotient claim relative to F_int (see statement 4).

## Sign-off

Filed-by: Cosmo (Memory bench)
Signed-off-by: SireLuke <332733819+SireLuke@users.noreply.github.com>

Certification takes effect on merge by the certifier.
