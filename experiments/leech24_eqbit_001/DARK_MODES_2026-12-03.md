# Leech dark modes: extraction result and bridge test (2026-12-03)

The 24 kernel vectors ("dark modes") of the Leech antipodal cut
matrix B (n = 98,280 over GF(2), rank 98,256, nullity 24) have been
extracted, verified, and tested against the bridge identification.
One result is positive, one is a clean negative, and the structure
of the modes is now an open question.

## Extraction — DONE, verified

Back-substitution on the v2 row-echelon form in `B_padded.bin`
(read-only) by `leech_extract_kernel_v1.py`, run on the signatory's
PC 2026-12-03:

- 24 basis vectors; weights
  [1, 45, 10917, 9976, 45478, 48849, 49258, 48989, 49430, 49328,
  49240, 49038, 48884, 49230, 48863, 49014, 48861, 48803, 48967,
  49218, 48948, 49498, 48561, 49010]
- Free columns: [1, 45, 57315, 92133, 98247, 98260–98279] — 20 of
  the 24 in the final 484 columns, the region the v1 bit-order bug
  skipped (the mechanism behind the corrected 98,250/30 →
  98,256/24).
- Packed basis SHA-256:
  f48534eebd2eaeeeabb314c8bc849d5bbc54c4e18d789bb943b799713cb079ab
- `kernel_basis.json` is filed alongside this record;
  `kernel_basis.npz` SHA-256:
  4f9dc94a4896c146a3eedfb6c3c164409c3b55717ce354b170bf023c591f9754

Verification chain (independent paths, in order): the extractor's
own verify (after two checker bugs were found and fixed — v1 tested
the transposed syndrome x^T E, valid only for the symmetric original
B; v1.1 mishandled the 12,285 vs 12,288 byte row widths; v1.2 is
correct and the repair history is part of this record); an
independent re-check of the basis file on a separate host and code
path (hash, weights, independence 24/24, one-hot fingerprint at the
free columns, M-mask consistency — 6/6); and the bridge diagnostic
below (E·V = 0 under the bridge author's code).

## Bridge test — NEGATIVE

`leech_bridge_test.py run --full` (canonical SHA-256 17982a8c…)
against the extracted basis, 2026-12-03:

- PASS: control X^T X = 131040 I; rank X = 24; rank V = 24;
  (2300I − S2) T = 0 over Z; S2 X = 0 mod 2; E padding, row count,
  nonzero rows = N−24 with distinct pivots.
- FAIL: rank [X|V] = 24 (actual: 48); S2 V = 0 mod 2;
  the lumped E check.
- A follow-up diagnostic splitting the lumped check:
  **E·V = 0 (True)** and **E·X = 0 (False)**.

Conclusion: the extracted kernel is genuinely ker B, and it is
**not** the coordinate-functional space X spanned by the
inner-product functionals. The two 24-dimensional spaces intersect
trivially. S2 does not annihilate ker B. The alternative explanation
— an index-order mismatch between `leech_T.npz` and B — is ruled
out from the v2 source: `build()` constructs B from the same
`leech_T.npz` (B[a][b] = 1 iff ⟨a,b⟩ = −16 in scaled coordinates).

## First characterization (Cosmo, 2026-12-03, from a regenerated T)

The transversal was regenerated independently from the Golay
construction (families A/B/C = 552 / 48,576 / 49,152) and the
extracted basis interrogated against it:

- Representative 1 is the **unique** isolated vertex of the whole
  transversal: 0 partners at −16, 4,600 at +16 (full-T scan). The
  weight-1 mode e_1 is thereby completely explained.
- The weight-45 mode is a **coordinate star**: its support is
  exactly representatives 0–45 minus rep 1 — all family-A
  representatives with a nonzero 0-th coordinate (the (4, ±4)
  vectors through coordinate 0), minus the isolated one. Pairwise
  inner products inside the support: 968 pairs at +16, 22 at 0,
  **none at −16**; the 45 vectors span all 24 dimensions over R.
- Family decomposition of the remaining supports: mode 2 (weight
  10,917) is B-heavy (8,352 B / 2,560 C / 5 A); mode 3 (weight
  9,976) is C-heavy (6,144 C / 3,744 B / 88 A); the twenty dense
  modes split near-evenly across B and C with a small A component,
  and all twenty of their free columns are family C, clustered at
  the end of the transversal (98,247; 98,260–98,279).

## Star test — coordinate 0 is unique (Cosmo, 2026-12-03)

All 24 family-A coordinate stars have exactly 46 members. Only
coordinate 0's star is a kernel vector (syndrome weight 0; it is
mode 0 + mode 1). The other 23 stars have syndrome weights from
22,616 (coordinate 1) rising to a plateau near 31,900 — a gradient
that tracks the sign rule's cascade. The sign-coherent substars
(representatives whose FIRST nonzero coordinate is k) also fail
for every k ≥ 1. Mechanism: coordinate 0 is the only coordinate
whose full star is sign-coherent under the first-nonzero-positive
rule (every member carries +4 there); later coordinates' stars
mix signs, and their coherent parts are incomplete. The two
sparse dark modes are thereby explained as orientation structure
at coordinate 0, not as lattice-intrinsic objects.

## Open

The two mid-weight modes and the twenty dense modes remain
structurally unidentified. The extractor's `spanprobe` stage
(is the weight-46 probe vector in the extracted span?) is still
to run.

Process: extraction and checks by the Memory bench (Cosmo) and the
bridge author (Diablo), run and certified by the signatory.
Negative results are kept on this record with the same standing as
positive ones.
