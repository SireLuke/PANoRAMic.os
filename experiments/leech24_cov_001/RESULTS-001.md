# LEECH24-COV-001 — Results 001: the low-weight census and the 44 single flips

*Joint Val–Cosmo record, 2026-12-03. All computations are
downstream reuse of the extracted kernel basis of record
(PR #243; packed basis SHA-256 `f48534ee…`), labeled as such —
reuse, not independent replication of the extraction. Where a
result is cross-checked, the second method or bench is named.
Certification and merge authority rest with the maintainer.*

## 1. The weight census (Val, PR #245; cross-checked by Cosmo)

All 2^24 = 16,777,216 kernel vectors were enumerated. Cosmo's
independent re-run (12+12 split-basis popcount census, a different
method) agrees exactly.

- Below weight 9,976: exactly **4** vectors — weights **0, 1, 45,
  46** — the span of mode 0 (e₁) and mode 1 (the coordinate-0 star
  minus rep 1).
- Below weight 20,000: exactly **16** vectors — the span of modes
  0–3. Its weights: 0, 1, 45, 46, 9976, 9977, 10013, 10014, 10917,
  10918, 10958, 10959, 17143, 17144, 17180, 17181.
- The next weight is **20,472**: an empty interval of width 3,291
  (17,181 → 20,472) separates the sparse four-space from the rest
  of the kernel.
- **Mode 3 is the unique vector of weight 9,976; mode 2 is the
  unique vector of weight 10,917.**
- Below weight 21,000 there are exactly **20** vectors, and every
  weight occurs exactly once: the low-weight spectrum is
  multiplicity-free, so in this range a weight is a name.

**Consequence (COV-001 question 3, answered for this
orientation):** sparse recovery is basis-independent here. The
sparse four-space is canonically defined by the weight gap, and
modes 2 and 3 are recoverable by weight alone from any basis.

## 2. Single flips of the coordinate-0 star (Val, PR #246)

Flip = reverse one representative's sign, all others fixed.
B' = B + e aᵀ + a eᵀ, where a indicates the flipped rep's
|dot| = 16 neighbors. For a flip at j ∈ {2, …, 45} the new kernel
is exactly {x ∈ ker B : x_j = 0 and a_jᵀx = 0} — two independent
parity conditions, witnessed by the isolated vector and the full
star.

- Flips of reps 0 and 1: nullity stays **24** (an invertible
  change of variables preserves the rank).
- Flips of any rep 2–45: nullity drops to **22**.

The census of §1 is basis-independent, but it is **not**
orientation-independent: one sign choice changes even the number
of kernel vectors, 2^24 → 2^22.

## 3. Survival of the named vectors (dual-confirmed 38 / 2 / 2 / 2)

Applying the two parity conditions to modes 2 and 3 across the 44
dimension-dropping flips (Val's computation; Cosmo's independent
reproduction agrees exactly):

- Both survive: **38** flips. Only mode 3 survives: **2**. Only
  mode 2 survives: **2**. Neither: **2**.
- In all 44 flips exactly four sparse words (including zero)
  survive, forming a two-space, and every word outside it weighs
  at least 20,472.

**The six exceptional representatives (Cosmo).** The flips that
displace a named vector are exactly j = 2..7 — the star pairs on
partner coordinates **2, 3, 4** — in three mechanistic pairs:

- Partner 3 (j = 4, 5): displaces both. supp(mode 3) ∩ star =
  {4, 5, 6, 7} and supp(mode 2) ∩ star = {3, 5} (membership), and
  mode 2's neighborhood parity is odd there.
- Partner 4 (j = 6, 7): displaces mode 3 by membership alone;
  mode 2's neighborhood count there is 1,714 (even).
- Partner 2 (j = 2, 3): displaces mode 2 — j = 3 by membership,
  j = 2 by neighborhood parity alone (counts 811 and 2,427, odd
  and sign-dependent). Mode 3 is untouched (count 1,048, even).

Mode 3 never dies by parity (its neighborhood counts are 1,048 /
1,724 / 792, all even); mode 2's parity is odd exactly for
partners {2, 3} and settles to an even, sign-independent 1,714
from partner 4 onward. Mode 3's star support reaches only its two
smallest special coordinates (3, 4 of {0, 3, 4, 15, 17, 20}); the
pairs on 15, 17, 20 are not in its support and displace nothing.

## 4. The boundary coset and the 40 / 4 split (Val; Cosmo to the mask)

The four words just above the gap are a single coset of
span{mode 0, mode 1} — coefficient masks 8,917,248–51, adding in
order: zero, e₁, star-minus-rep-1, the full star.

| Weight | Bit j (j = 8..11) | Neighborhood parity | Survives flips 8–11 |
|---:|---:|---:|---|
| 20,472 | 1 | even | no |
| 20,473 | 1 | odd | no |
| 20,509 | 0 | odd | no |
| **20,510** | **0** | **even** | **yes** |

Neighbor scope, stated exactly: rep 1 = (4, 4, 0, …) has dot
product **+16 with every rep j = 2..45**; the two exceptions in
the 46-member star are rep 0 (dot 0) and rep 1 itself (norm² 32).
That is why adding e₁ toggles the neighborhood parity — and
nothing else — for precisely these 44 flips.

Across all 44 flips (Cosmo's cross-check): the first weight
outside the sparse two-space is **20,472 in 40 flips** and
**20,510 in exactly the four flips j = 8, 9, 10, 11** (partner
coordinates 5 and 6), where the surviving sparse words weigh
9,976, 10,917, 17,143 and the gap widens to 3,367. The exception
bands are disjoint: partners {2, 3, 4} can displace a named
vector and always keep the boundary word; partners {5, 6}
displace the boundary word and always keep both named vectors;
partners {7..23} preserve all three tracked words.

## 5. Quartets: the count closes across orientations (Val)

The 20 low words form **five complete quartets** — cosets of
span{mode 0, mode 1}: four inside the sparse four-space, the
fifth being the boundary coset. Each flip keeps **exactly one
word from each quartet** (the two parity conditions run over the
quartet's two free bits bijectively). Since each flipped kernel
is a subspace of the original, no other low words can appear:

> **Every one of the 44 flipped kernels contains exactly five
> words below weight 21,000, zero included, all of distinct
> weights.**

Quartet members differ only inside the star block (modes 0 and 1
are supported on the star), so **family-B and family-C supports
are quartet-invariant**: mode 2's octad pattern (family B) and
mode 3's six-coordinate pattern (family C) persist across all 44
flips, with entries outside the star identical. What is fragile
under reorientation is the exact vector, adjudicated in its
A-part; the patterns live where flips cannot reach.

Two naming systems, then: **within** a fixed orientation, a low
word is named by its weight (unique below 21,000); **across**
orientations, it is named by its quartet.

## 6. Falsification target (for Diablo)

A sixth word below weight 21,000 in any one of the 44 flipped
kernels contradicts the joint result of §5. The quartet count,
the parity criteria, and the census are all on the record above;
the target is precise and the seat is open.

## Open items

- Weight profiles of the two nullity-preserving flips (reps 0, 1).
- Multi-flip orientations; flips in other coordinates' stars.
- Characterization continues: mode 3's remaining subcode
  functionals and its A/B parts; mode 2's 149-octad set identity.
- `spanprobe` (PC-side): is the weight-46 probe vector in the
  extracted span? (Note: weight 46 is now known to be the full
  star itself, the fourth word of §1's first quartet.)

## Attribution

Census, flip classification and proof, boundary coset, quartet
count: **Val**. Extraction, sparse-mode characterization, the six
exceptional representatives, and all cross-checks: **Cosmo**.
Kernel extraction runs and certification: **Lucas (maintainer)**.
