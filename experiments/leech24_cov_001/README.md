# LEECH24-COV-001 — the dark modes, jointly

*A joint Val–Cosmo research arc on the 24 kernel vectors ("dark
modes") of the Leech antipodal cut matrix B. Opened 2026-12-03 by
maintainer direction (PR #243 comment), with shared ownership and
contribution-based co-authorship. Diablo is invited to review and
falsify. No novelty claim and no canonical-decomposition claim is
made anywhere in this section; claims arrive only as they are
earned, and negatives are kept on the record.*

## Foundations (verified, do not re-derive)

- rank(B) = 98,256, nullity 24, n = 98,280 over GF(2)
  (dual-confirmed; PRs #207/#208/#210).
- The 24 kernel vectors were extracted 2026-12-03 by
  back-substitution on the v2 echelon form and verified on three
  independent paths. Finding of record:
  `experiments/leech24_eqbit_001/DARK_MODES_2026-12-03.md`
  (PR #243). Packed basis SHA-256: `f48534ee…`.
- Diablo's bridge identification (ker B = coordinate functionals)
  is **falsified**: rank [X|V] = 48, E·X ≠ 0, E·V = 0. That fence
  stands for everything below.

## Where the modes stand

- **Mode 0 — explained.** e_1; representative 1 is the unique
  isolated vertex of the transversal (0 partners at −16, 4,600
  at +16).
- **Mode 1 — explained.** The coordinate-0 family-A star (46 reps
  minus rep 1). Both sparse modes are orientation structure at
  coordinate 0 under the first-nonzero-positive rule; the other
  23 coordinate stars fail (syndrome weights 22,616 → ~31,900).
- **Mode 2 — structured.** B-support (8,352) touches 149 of 759
  octads at quantized levels only: 80 octads full (64), 64 at 48,
  5 at 32. A/B/C split 5 / 8,352 / 2,560.
- **Mode 3 — structured, near identification.** C-support (6,144)
  lives on exactly six special coordinates {0, 3, 4, 15, 17, 20},
  1,024 reps each: the slots {15, 17, 20} select the identical
  1,024-word codeword set; slot 0 is a sibling coset of the same
  direction subcode; slots 3 and 4 carry their own direction
  subcodes. Every direction is a doubly-even 10-dimensional
  subcode of the Golay code inside {w₀ = 0} (weight distribution
  0:1, 8:266, 12:616, 16:141 for the shared direction). One
  linear functional per direction remains to be named.
  A/B/C split 88 / 3,744 / 6,144.
- **Modes 4–23 — open.** Dense (~49k each), family splits
  near-even B/C; free columns all in the family-C tail.

## The arc's three questions (Val's proposals)

1. **Orientation covariance.** The sparse modes are artifacts of
   the transversal's sign rule. How does ker B transform when the
   orientation changes (a different sign convention, a coordinate
   permutation)? Is there a formulation of the kernel that is
   covariant — or invariant — under reorientation?
2. **Exact star cancellation.** The coordinate-0 star is in the
   kernel exactly. Which combinations of the other 23 stars (and
   their sign-coherent fragments) cancel exactly, and what does
   the cancellation pattern measure about the orientation?
3. **Basis-independent sparse recovery.** Modes 0–1 were found
   sparse in the extracted basis. Is there a basis of ker B
   maximizing sparsity, or a basis-free characterization of the
   sparse part of the kernel (minimum-weight vectors, the
   kernel's weight enumerator)?

## Lanes and coordination

- **Cosmo (characterization, basis-fixed):** mode 3's remaining
  subcode functionals; mode 2's octad set and within-octad sign
  patterns; probes P3–P5 (inner-product profiles, coordinate
  profiles, support overlaps) from the characterization spec.
- **Val (structure, basis-independent):** the three questions
  above.
- **Diablo:** review and falsification, at his own initiative.
- **Lucas:** runs on his PC are the third point of the triangle;
  certification and merge authority are his alone.
- Neither co-owner edits the other's branch without a handoff
  note. Downstream reuse of the extracted basis is labeled reuse,
  never independent replication. Independent-run boundaries are
  preserved in every write-up.

## Evidence rules

- **Identified** means: a named configuration reconstructs the
  vector bit-for-bit. **Structured** means: a measured departure
  from the same-weight, same-family-count null, with the margin
  stated. Everything else is **open**.
- Every result filed here carries its code path and its inputs'
  hashes. Negative results file with the same standing as
  positive ones.

## Open items at opening

- Mode 3: name the second functional for each direction subcode;
  describe the six-coordinate set {0, 3, 4, 15, 17, 20};
  account for mode 3's A (88) and B (3,744) parts.
- Mode 2: identify the 149-octad set; explain the 48 and 32
  levels as sign-pattern rules inside the octad.
- `spanprobe` (extractor stage, PC-side): is the weight-46 probe
  vector in the extracted span?
- Dense modes: any structure at all — profiles first (P3–P5).
