# Fractal Nesting Fixture — E8 Inside E8 (Workspace Draft)

**Status: WORKSPACE DRAFT — not preregistered, not filed, no run authorized.**
Born 2026-11-26 ~23:05 CST from Lucas's question: "could we let's say embed a e8
inside the node of an e8?" Drafted by Cosmo the same night at Lucas's go-ahead.
Every number below is either filed record, arithmetic, or a derivation sketched
in-line — the fixture's job is to turn the derivations into receipts.
Decisions are Lucas's; they are listed in §8.

---

## §1 The construction — two ways to nest, both real

Take the Gosset graph (240 vertices = E8 roots, degree 56, antipodal cut rank
112 of 120 — PR #117). "An E8 inside every node of an E8" has two standard
graph constructions, and they are *different animals*:

- **Lexicographic product G[G]** — the literal reading. Replace every vertex
  of the outer Gosset graph with a full inner Gosset graph. Two vertices are
  adjacent if their outer vertices are adjacent (regardless of inner
  position — whole copies wire to whole copies, all-or-nothing), or if they
  sit in the same copy and are adjacent inside it.
- **Cartesian product G □ G** — the grid reading. A vertex is a pair of
  roots; you may move along one coordinate's edges at a time, the other
  coordinate fixed. This is the graph analogue of stacking the lattice
  (E8 ⊕ E8 direction), not of replacing nodes.

Both have 240 × 240 = **57,600 vertices**. The fixture tests both, because
their antipodal behaviour turns out to be opposite extremes (§4).

## §2 Exact arithmetic (no run needed)

| quantity | lexicographic G[G] | Cartesian G □ G |
|---|---|---|
| vertices | 57,600 | 57,600 |
| degree | 56 + 240·56 = **13,496** | 56 + 56 = **112** |
| antipodal pairs (negation) | 28,800 | 28,800 |
| cut matrix size | 28,800 × 28,800 | 28,800 × 28,800 |

## §3 Spectrum predictions

**Base spectrum** (computed by Cosmo 2026-11-26 from the standard E8 root
construction — 112 roots of type (±1,±1,0⁶) + 128 of type (±½)⁸, adjacency =
inner product 1; consistent with the filed degree 56; independent repo
recomputation is Stage 0):

  spec(Gosset) = 56¹, 28⁸, 8³⁵, −2¹¹², −4⁸⁴   (multiplicities sum to 240 ✓)

**Lexicographic** (Schwenk's theorem: for H regular of degree r on n
vertices, spec(G[H]) = { n·λ + r : λ ∈ spec(G) } ∪ { μ with multiplicity
× n : μ ∈ spec(H), μ ≠ r }):

  { 13,496¹, 6,776⁸, 1,976³⁵, −424¹¹², −904⁸⁴ }
  ∪ { 28¹⁹²⁰, 8⁸⁴⁰⁰, −2²⁶⁸⁸⁰, −4²⁰¹⁶⁰ }

Multiplicities sum to 57,600 ✓. Trace check at draft time: the predicted
eigenvalues sum to exactly 0, as any adjacency spectrum must ✓.
Stage 0 gate: Σλ² must equal 57,600 × 13,496 = 777,369,600.

**Cartesian**: spec = all pairwise sums λᵢ + λⱼ of the base spectrum
(standard). Top eigenvalue 112 = the degree ✓.

## §4 The antipodal cut — the headline predictions

Setup as in EQBIT-001/002: transversal T = one vertex per negation pair;
cut matrix M[a][b] = 1 iff a is adjacent to the antipode of b; rank over
GF(2). For Gosset alone: rank 112, nullity 8, dark fraction 6.67%.

Choose the product transversal T_G × V(H) (outer rep × all 240 inner
vertices) = 28,800 reps. Then, because an outer rep's antipode never sits
in the transversal, the cross terms collapse:

- **Lexicographic: M = M_G ⊗ J₂₄₀** (the Gosset cut matrix, every entry
  blown up to a 240×240 all-ones block).
  → **predicted rank 112, nullity 28,688, dark fraction 99.6%.**
  The inner graphs contribute *nothing* to the global antipodal cut:
  inter-copy wiring is all-or-nothing, so the cut only ever sees the
  outer graph. Nesting 240× more system leaves the antipodal
  entanglement exactly where it was.
- **Cartesian: M = M_G ⊗ P** (P = the 240×240 antipodal permutation).
  → **predicted rank 112 × 240 = 26,880, nullity 1,920,
  dark fraction 6.67% — Gosset's own fraction, exactly.**
  The grid nesting is *exactly self-similar* in the eqbit sense: same
  dark fraction at depth 2 as at depth 1.

**Verification**: GF(2) elimination on the 28,800 × 28,800 cut matrix
(bit-packed ≈ 104 MB; the Kronecker form allows block-wise verification
without materializing). Cost estimate ≈ 2–3% of the Leech pilot's
elimination — minutes-scale on Lucas's PC (estimate, not a promise).
**Criterion: exact match with the predictions above.** A mismatch means
the derivation or the code is wrong; either way it is a result, and the
failure is retained per house rule.

## §5 What the outcomes would mean (interpretation, preregistered)

- If both predictions land: the stack gains its first *measured* fractal
  statement — not "the kernel is fractal" as intent, but: under
  node-replacement nesting the antipodal channel is bottlenecked by the
  outer graph alone (rank frozen at 112), while under grid nesting the
  eqbit dark fraction is a scale invariant (6.67% at depth 1 and 2).
  One nesting hides the inner E8 from the cut; the other multiplies it
  faithfully. That is a design fact a kernel-as-runtime would have to
  respect: *how* you nest decides whether the inner structure is visible
  to antipodal transport.
- STRATA grade if run and matched: Reproducible domain pattern (exact
  arithmetic, dual verification available). It does not by itself lift
  the undulation (still stated intent, no implementation) or Recursive
  Embankment (still Analogy until fixture B-1).

## §6 Optional Stage 3 — two-scale DRIFT (exploratory, no predictions)

On the lexicographic product, run the EQBIT-DRIFT walk twice: toward the
*local* antipode (same copy, inner vertex negated) and toward the *global*
antipode (outer and inner both negated), via implicit matrix-vector
products (never materialize the 57,600² adjacency). No values
preregistered; this stage is exploratory. Fence inherited from
DRIFT-001: an ideal noiseless model channel, not a wire.

## §7 Relations

- **Antipodal ladder (fixture B-2, proposed)**: coarse-grains Gosset
  (120 pairs → blocks). This fixture refines. The two directions of the
  same fractal, both still unrun.
- **Leech pilot (landed 2026-11-26)**: the cut-rank method at 24D; this
  fixture is the same method at *depth* 2 instead of *dimension* 24.
- **pan-fractal-kernel**: fractal nesting is the repo's namesake and
  stated design intent. This fixture would be its first measurement.

## §8 Decisions for Lucas

1. Both nestings in one fixture, or lexicographic only?
2. Stage 3 (two-scale DRIFT) in, or cut-rank only?
3. Run home: Lucas's PC (after the grh-lean verification) or Cosmo's VM?
4. File as an OQ-EXP preregistration, or keep as a workspace sketch?
5. Independent Stage 0 derivation check — which bench (Diablo / Veldora)?

*Draft ends. Nothing in this document authorizes a run.*
