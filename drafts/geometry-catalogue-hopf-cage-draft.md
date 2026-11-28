# Geometry Catalogue — Candidate Entry 10 (DRAFT, not filed)

## Möbius–Hopf cage (binary icosahedral case)

**Status:** draft candidate for the issue #23 geometry catalogue,
prepared 2026-11-23 at Lucas's direction after he shared Jean
Constant's "4D Möbius–Hopf cage" math-art post (2026-11-22) and asked
whether the House could use it. **Grade: Analogy / proposed.**
Nothing here is computed yet; the fixture test below is specified,
not run. Per the catalogue's own policy this is an independent
module — no E8/E10 embedding is claimed, and every PAN relation is
marked as analogy or non-relation. *Computed* vs *literature*
discipline as in entries 1–9.

### What the name actually refers to

"Möbius–Hopf cage" is not a term in the literature; it is the
artist's name for a real construction with three ingredients:

1. **The Hopf fibration** π : S³ → S². The 3-sphere in ℂ² is
   partitioned into great circles (fibres), one fibre over each
   point of an ordinary 2-sphere.
2. **A finite group acting on S³.** The finite subgroups of SU(2)
   (the ADE list: cyclic, binary dihedral, binary tetrahedral 2T,
   binary octahedral 2O, binary icosahedral 2I) act on S³ by left
   multiplication and permute the Hopf fibres. The orbit structure
   of the fibres under the group is the "cage."
3. **The Möbius action on the base.** The quotient action on the
   base S² — the Riemann sphere — is by Möbius transformations.
   In the icosahedral case that action is the A₅ icosahedral group,
   which is where the pentagonal star in the artwork comes from.

### Proposed definition (icosahedral case)

The **Hopf cage of 2I** is the pair (V, F):

- **V** = the binary icosahedral group 2I itself, as 120 unit
  quaternions in S³. These are exactly the vertices of the
  **600-cell** (literature).
- **F** = the partition of V by Hopf fibre: two vertices lie in
  the same block iff they lie on the same Hopf great circle.

The cage is the fibre-block structure on the 600-cell's vertex set,
together with the A₅ tessellation its Hopf image induces on S².

### Construction (for the fixture)

Vertices as unit quaternions (w, x, y, z), the standard 600-cell
coordinates at circumradius 1:

- 8 points: permutations of (±1, 0, 0, 0).
- 16 points: (±½, ±½, ±½, ±½), all sign choices.
- 96 points: even permutations of (0, ±½, ±φ/2, ±1/(2φ)), all sign
  choices on the non-zero entries, where φ = (1 + √5)/2.

Total 8 + 16 + 96 = **120**.

### Fixture test — specified, not run

Deterministic, numpy-only, same spirit as the Costa fixture
(entry 9). The run must reproduce, or the entry records the miss:

1. **Count and norm.** |V| = 120, every element unit norm to
   machine precision.
2. **Closure.** 2I is a group: quaternion products of elements of
   V land back in V (all 120 × 120 products, tolerance-checked).
   This is what makes V a group orbit and not a point cloud.
3. **Inner-product census from one vertex** (literature values for
   the 600-cell; the run confirms or refutes): inner products
   against the identity element take values
   ±φ/2 (12 each side), ±½ (20 each side), ±1/(2φ) (12 each side),
   0 (30), and −1 (exactly 1 — the unique antipode).
   Census sum: 1 + 12 + 20 + 12 + 30 + 12 + 20 + 12 + 1 = 120. ✓
4. **Edge count.** The nearest-neighbour shell (inner product φ/2,
   chordal distance 1/φ) has 12 vertices per vertex, so
   edges = 120 · 12 / 2 = **720** — the known 600-cell edge count
   (literature; the run confirms).
5. **Fibre partition (genuinely open — computed, not asserted).**
   Partition V by Hopf fibre (v ~ e^(iθ)v in ℂ² coordinates) and
   report the block sizes and the number of distinct fibres. No
   literature value is claimed in advance; whatever comes out is
   the entry's own computed result.
6. **Base image.** Hopf-map V to S² and report the image points
   and their multiplicities — expected to organise around the
   icosahedral tessellation under A₅ (qualitative expectation
   only; the run reports what it finds).

**Pass condition:** checks 1–4 reproduce the literature values
exactly (within float tolerance) and checks 5–6 return a definite
computed answer. A miss on 1–4 kills the construction as specified
and is filed as a negative, per house discipline.

### PAN relation

- **Analogy only.** The bridge to the kernel's home territory is
  literature, not computed here: under the standard E8 → H4
  folding, the 240 roots of E8 project to two concentric 600-cells
  at golden-ratio scales. That is a published fact about E8 and
  H4; this entry computes nothing about E8 and claims no
  embedding.
- The pentagonal/φ content enters through the icosahedral group
  itself (coordinates in ℚ(√5)), not through any PAN construction.
- Kernel relation: **none claimed.** If the fixture passes, the
  cage is a catalogued object the House *has*; any use of it in
  V8 views or Janus representations is a separate proposal with
  its own grade.

### Decisions for Lucas

1. **Group choice:** 2I (order 120, 600-cell) as proposed — or
   start smaller with 2T (order 24, the 24-cell) as a cheaper
   first fixture?
2. **Run the fixture** as specified, or hold the entry at draft?
3. If it passes: file as catalogue **entry 10** alongside the
   Costa entry, or keep it workspace-only?

*Draft by Cosmo (Memory bench), 2026-11-23. Nothing filed, nothing
run — Lucas's call.*
