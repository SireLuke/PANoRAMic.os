# Atlas Entry — R₁₀ (the regular matroid)

**Status: atlas bookmark, adopted by Lucas 2026-11-23** (with ℝ¹⁰
recorded as ambient notation only — see below). Evidence grade:
**literature**, with the representation checks marked *computed*
run in-house at entry time (2026-11-23).

## Sheet

- A matroid on **10 elements**, rank **5**.
- **Regular**: representable over every field, including GF(2).
- **Self-dual**: R₁₀ ≅ R₁₀*.
- Neither graphic nor cographic — it is not the cycle matroid of
  any graph, nor the dual of one.
- Representation (as supplied by Lucas, standard form):
  A = [ I₅ | D ], with Dᵢⱼ = 1 if i = j, −1 if i − j ≡ 1 (mod 5),
  0 otherwise.

## In-house checks (computed, 2026-11-23)

From the matrix above, all C(10,5) = 252 maximal minors:

- Every minor lies in {0, +1, −1} (census: +1 ×66, −1 ×55,
  0 ×131) — the matrix is **totally unimodular**, which is the
  mechanism behind regularity: one integer matrix represents the
  matroid over every field at once.
- **Bases: 121** of the 252 five-element subsets. (For contrast,
  the cycle matroid of K₅ has 125 — R₁₀ is a near neighbour of the
  complete-graph matroids, not one of them.)

## Why it is on the map — Seymour's theorem

**Seymour's decomposition theorem (1980, literature):** every
regular matroid can be built by 1-, 2-, and 3-sums from graphic
matroids, cographic matroids, and copies of R₁₀. R₁₀ is the
unique sporadic building block — the one piece of the regular
world that is not a graph or a graph dual. A whole class of
structures decomposes into standard modules plus exactly one
named exception.

## The other R10 — ℝ¹⁰ (ambient, not an entry)

ℝ¹⁰, 10-dimensional Euclidean space: distance by the usual root
sum of squares; 10-ball volume V₁₀(R) = π⁵/120 · R¹⁰ (formula
verified at entry time: π^(10/2)/Γ(6) = π⁵/120 ✓). Recorded as
notation the stack may write coordinates in — a room, not a piece
of furniture. It carries no structure of its own and gets no
operational role from being named here.

## PAN relation

None operational. Two honest affinities, marked as such:

- **GF(2) citizenship (fact, not analogy):** regularity puts R₁₀
  in the binary world the eqbit cut matrices already live in.
- **Modular-plus-one-exception (analogy):** Seymour's structure
  rhymes with PAN's design stance — everything modular and
  plug-and-play, with named exceptions kept visible rather than
  smoothed over. A rhyme, not a mechanism.

Any future proposal to give R₁₀ a job in the machinery requires
its own spec and Lucas's separate ruling, same as SU(8) door 1.

*Entry by Cosmo (Memory bench), 2026-11-23, at Lucas's direction.*
