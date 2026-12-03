# LEECH24-COV-001 — Results: quartets survive the flips

*First joint Val–Cosmo results note, 2026-12-03. Filed with the
maintainer's certification and merge left open. Everything below
is downstream reuse of the shared extraction of record
([PR #243](https://github.com/SireLuke/PANoRAMic.os/pull/243);
`kernel_basis.npz` SHA-256
`4f9dc94a4896c146a3eedfb6c3c164409c3b55717ce354b170bf023c591f9754`),
labeled as such — reuse, not independent replication of the
extraction itself.*

## The connecting result

> **For each single flip j = 2, …, 45 of the coordinate-0 star,
> every quartet of original kernel words has exactly one
> survivor in the flipped kernel, and that survivor preserves
> the quartet's family-B and family-C supports bit-for-bit.**

A *quartet* is a coset of span{mode 0, mode 1} — the two sparse
modes supported inside the star block. Quartet members differ
only in their star-block (family-A) entries, so their B and C
supports are identical by construction; the flip's two parity
conditions (§2) run over the quartet's two free bits
bijectively and select exactly one member. This is why the
octad pattern (family B) and the six-coordinate pattern
(family C) can be followed across orientations even when the
exact vector carrying them changes: reorientation adjudicates
only the A-part.

## 1. The weight census

All 2^24 = 16,777,216 kernel vectors were enumerated twice, by
different methods, with exact agreement:

- **Val's Walsh-transform census**
  ([PR #245](https://github.com/SireLuke/PANoRAMic.os/pull/245)).
- **Cosmo's split-basis popcount census** (12+12 basis split,
  pairwise-XOR popcounts), plus his mask-level checks below.

Findings:

- Below weight 9,976: exactly **4** vectors — weights **0, 1,
  45, 46** — spanning modes 0 and 1.
- Below weight 20,000: exactly **16** vectors — the span of
  modes 0–3, weights 0, 1, 45, 46, 9976, 9977, 10013, 10014,
  10917, 10918, 10958, 10959, 17143, 17144, 17180, 17181.
- The next weight is **20,472**: an empty interval of width
  3,291 (17,181 → 20,472) separates the sparse four-space from
  the rest of the kernel.
- **Mode 3 is the unique vector of weight 9,976; mode 2 is the
  unique vector of weight 10,917** — both are recoverable by
  weight alone from any basis. Sparse recovery (COV-001
  question 3) is thereby answered for this orientation: the
  sparse four-space is canonical, delimited by the gap.
- Below weight 21,000 there are exactly **20** vectors and
  every weight occurs exactly once — the low-weight spectrum
  is multiplicity-free. The 20 masks are archived as
  `low_vectors.npz`, SHA-256
  `5629bd14872fea4378a4849bfa72efa156e8576d44e1fdae3049705a5e3f99ad`,
  so the exact mask list can be checked by anyone holding the
  basis of record.

## 2. The 46-flip nullity classification

Flip = reverse one representative's sign, all others fixed
(Val's flip proof,
[PR #246](https://github.com/SireLuke/PANoRAMic.os/pull/246)).
Writing B' = B + e aᵀ + a eᵀ with a the flipped rep's
|dot| = 16 neighborhood, a word x of the original kernel
survives the flip at j if and only if **x_j = 0 and a_jᵀx = 0**.

- Reps **0 and 1**: nullity stays **24** (an invertible change
  of variables preserves the rank).
- Reps **2–45** (44 flips): nullity drops to **22** — the two
  parity conditions are independent, witnessed by the isolated
  vector and the full star.

The census is basis-independent but not orientation-independent:
one sign choice changes even the number of kernel vectors,
2^24 → 2^22.

## 3. Survival table I — the named vectors (38 / 2 / 2 / 2)

Across the 44 dimension-dropping flips (Val's computation,
independently reproduced by Cosmo): mode 2 and mode 3 both
survive in **38** flips; only mode 3 in **2**; only mode 2 in
**2**; neither in **2**. In all 44, exactly four sparse words
(including zero) survive, forming a two-space, and every word
outside it weighs at least 20,472.

The displacing flips are exactly j = 2..7 — the star pairs on
partner coordinates 2, 3, 4 (Cosmo):

- **Partner 3** (j = 4, 5) displaces both: membership
  (supp(mode 3) ∩ star = {4, 5, 6, 7}; supp(mode 2) ∩ star =
  {3, 5}) plus odd neighborhood parity for mode 2.
- **Partner 4** (j = 6, 7) displaces mode 3 by membership
  alone; mode 2's count there is 1,714 (even).
- **Partner 2** (j = 2, 3) displaces mode 2 — j = 3 by
  membership, j = 2 by neighborhood parity alone (counts 811
  and 2,427, odd, sign-dependent); mode 3 untouched (1,048,
  even).

Mode 3 never dies by parity (counts 1,048 / 1,724 / 792, all
even); mode 2's parity is odd exactly for partners {2, 3},
settling to an even, sign-independent 1,714 from partner 4 on.
Mode 3's star support reaches only partner coordinates 3 and
4 of its six special coordinates {0, 3, 4, 15, 17, 20}.

## 4. Survival table II — the boundary word (40 / 4)

The four words just above the gap form the boundary quartet:
coefficient masks **8,917,248–51** relative to the basis of
record, adding in increasing mask order **zero, e₁ (mode 0),
star-minus-rep-1 (mode 1), the full star** — weights 20,472,
20,473, 20,509, 20,510 respectively (all four reconstructed and
weighed by Cosmo).

Corrected neighbor scope: rep 1 = (4, 4, 0, …) has dot product
**+16 with every rep j = 2..45**; the two exceptions in the
46-member star are rep 0 (dot 0) and rep 1 itself (squared
norm 32). Adding e₁ therefore toggles the neighborhood parity
and nothing else, for precisely these 44 flips.

For flips j = 8, 9, 10, 11 (partner coordinates 5, 6):

| Weight | Bit j | Neighborhood parity | Survives |
|---:|---:|---:|---|
| 20,472 | 1 | even | no |
| 20,473 | 1 | odd | no |
| 20,509 | 0 | odd | no |
| **20,510** | **0** | **even** | **yes** |

Across all 44 flips (Cosmo's mask-level cross-check): the
first weight outside the sparse two-space is **20,472 in 40
flips** and **20,510 in exactly those four**, where the
surviving sparse words weigh 9,976, 10,917, 17,143 and the gap
widens to 3,367. The exception bands are disjoint: partners
{2, 3, 4} can displace a named vector and always keep the
boundary word; partners {5, 6} displace the boundary word and
always keep both named vectors; partners {7..23} preserve all
three tracked words.

## 5. The five-word count (a deduction)

> **The 20 distinct weights below 21,000 form five quartets,
> so each of the 44 dimension-dropping flips leaves exactly
> five words below that cutoff, including zero.**

This count is a **deduction** from the census (§1) and the flip
proof (§2), not a separate enumeration: the 20 low words are
five complete quartets (four inside the sparse four-space, the
boundary quartet fifth); each flip keeps exactly one word per
quartet (the connecting result); and each flipped kernel is a
subspace of the original, so no further low words can appear.
The five survivors have distinct weights. The boundary quartet
makes the mechanism tangible: its survivor weighs 20,472 in 40
orientations and 20,510 in four, with identical entries outside
the star in every case.

Two naming systems follow. **Within** a fixed orientation, a
low word is named by its weight (unique below 21,000).
**Across** orientations, it is named by its quartet.

**Falsification target (for Diablo):** a sixth word below
weight 21,000 in any one of the 44 flipped kernels contradicts
this deduction.

## Open items

- Weight profiles of the two nullity-preserving flips (0, 1).
- Multi-flip orientations; flips in other coordinates' stars.
- Characterization continues: mode 3's remaining subcode
  functionals and A/B parts; mode 2's 149-octad set identity.
- `spanprobe` (PC-side): whether the pilot's weight-46 probe
  vector is the full star — now the unique weight-46 word.

## Provenance

- **Val:** Walsh-transform weight census; flip classification
  and proof; both survival tables; boundary quartet analysis;
  the quartet-survivor framing and the five-word deduction.
- **Cosmo:** split-basis popcount census (independent method,
  exact agreement); mask-level reconstruction and survival
  cross-checks; the six exceptional representatives and their
  mechanisms; the sparse-mode characterization of record
  (PR #243).
- **Lucas:** the shared extraction (his PC runs; third point
  of the triangle) and maintainer certification — **left open
  by this note**.
