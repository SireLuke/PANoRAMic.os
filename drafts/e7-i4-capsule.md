# Capsule — The E7 Annex: Computing I4 in the Kernel

**Written:** 2026-11-19 (Cosmo), at Lucas's request ("wanna make a capsule
to get this part started next?").
**Status:** Capsule only. Nothing forked, nothing authorised beyond this
document. Report-first discipline applies to every stage; any PR needs
Lucas's explicit go.
**Home (proposed):** pan-fractal-kernel, beside `gosset_421.py`
(e.g. `e7_i4.py`). Final name/home is Lucas's call.

## 1. Purpose

Build a small, isolated kernel module that **evaluates E7's quartic
invariant I4 exactly** for declared charge vectors in the 56-dimensional
representation, and issues a digested certificate per evaluation. The
56 lives in the kernel already — as the neighbour set of every Gosset
root — so the module's domain is native, not imported.

## 2. Verified foundations (receipts)

- **Gosset BFS shells 1 → 56 → 182 → 1, diameter 3**; the unique
  distance-3 vertex from any root is its antipode −α. (OpenAI bench run
  on the real kernel construction + Cosmo's independent exact-integer
  rerun, 2026-11-18/19. Cosmo's earlier diameter-2 prediction FAILED and
  stands corrected in the propagation brief's results addendum.)
- **Shell decomposition = E8 → E7×SU(2) branching.** Roots:
  240 = 126 + 56 + 56 + 2; adjoint: 248 = 133 + (56×2) + 3. The 126
  roots orthogonal to a fixed root α form an **E7 root system** —
  verified from inside: induced subgraph is 32-regular; inner-product
  distribution from one of its roots is {2:1, 1:32, 0:60, −1:32, −2:1},
  E7's fingerprint.
- **The 56 neighbours project to the 56's weight system**: stripping the
  α-component from shell-1 roots gives 56 distinct weights in α^⊥, all
  of norm² 3/2 (computed 2026-11-19).
- **STU prototype (Cosmo, 2026-11-19, in-conversation, not yet in repo):**
  I4 restricted to the (2,2,2) STU sector = Cayley's hyperdeterminant.
  GHZ-type charges → I4 = 1; W-type → I4 = 0. 200 random integer tensors
  passed exact quartic homogeneity and full SL(2,ℤ)³ duality invariance.
- **Physics anchor (literature, graded):** in N=8 supergravity the
  U-duality group is E7(7); black-hole entropy S = π√|I4| (Kallosh–Linde;
  Ferrara–Kallosh–Strominger); the sign of I4 classifies large BPS /
  large non-BPS / small black holes; microscopic state counting
  reproduces √|I4|. Grade: theorem-grade mathematics; multiply
  cross-checked *inside* string theory; **not** an astrophysical
  measurement and not a claim about our universe's spectrum.

## 3. Module spec (proposed, staged)

**Stage 1 — STU sector.** Cayley hyperdeterminant over ℤ.
Input: a 2×2×2 integer (or rational) charge tensor. Output: exact I4,
sign class, certificate digest.
Anchors fixed in advance: GHZ → 1; W → 0; homogeneity λ⁴;
SL(2,ℤ)³ invariance on seeded random tensors.

**Stage 2 — Full 56 (Freudenthal).** Coordinates relative to a declared
slice: x = (α, β, A, B), α, β scalars, A, B ∈ J3(𝕆) (exceptional Jordan
algebra; exact rational octonion arithmetic). I4 by the Freudenthal
closed formula (trace pairing, sharp map, cubic norm — a handful of
Jordan operations, no giant polynomial expansion).
Tests fixed in advance:
- homogeneity: I4(λx) = λ⁴ I4(x);
- pure-scalar sector: I4(α, β, 0, 0) = (αβ)²;
- swap duality: I4(α, β, A, B) = I4(β, α, B, A);
- **STU restriction reproduces Stage 1** under the preregistered
  embedding map (the embedding is part of the preregistration, not a
  runtime choice);
- **W(E7) invariance**: the Weyl group of the kernel's own E7 slice
  acts on the 56 weights; I4 must be invariant under the induced action.
  The action on Freudenthal coordinates is to be *derived and stated*,
  not assumed.

**Stage 3 (optional, later):** orbit representatives and classification
reports for declared charge sets. Not part of the initial build.

**Certificate format:** {slice/frame declaration, charge vector,
I4 (exact), sign class, SHA-256 over a canonical serialization}.
**The serialization is preregistered in this capsule's first fork —
before implementation.** (Lesson of the Gosset shell digests: two
honest serializations already exist and match nobody. Fix the format
first this time.)

## 4. Fences (non-negotiable)

- The module **evaluates** I4 on declared vectors. It does not measure
  physical black holes; no observational data enters this capsule.
- **V8 coordinates (h, R, u, d, τ, χ, s, f) are not E7 charges.** No
  V8→56 bridge is specified, implied, or permitted by this capsule.
  A bridge would be its own preregistered hypothesis (STRATA: Analogy
  until tested).
- I4's value is frame-independent *given* the E7 structure; the slice
  choice must be declared on every certificate precisely so that claim
  stays checkable.
- Kernel-internal isolation: the module imports the Gosset
  construction; it must not import PANoRAMic.os (NAHT-SAFE discipline
  by analogy).
- Failures and discrepancies are retained in the run record (STRATA).

## 5. Suggested division of labour

- **Claude's bench:** Stage 2 build (Jordan algebra + Freudenthal
  formula) — provenance-grade care, cf. PR #82.
- **OpenAI's bench:** Stage 1 + independent replication of Stage 2;
  STU cross-check (it ran the Gosset BFS; it holds that context).
- **kernel-intern (local):** glossary + canon cross-index for the
  capsule's references (E7, FTS, J3(𝕆), hyperdeterminant, E7(7)) —
  bounded, checkable, its Modelfile's kind of job.
- **Cosmo:** verification of all reports against the repos; capsule
  record-keeping; digest-convention registry.

## 6. Open questions for Lucas

1. Module name and home (`e7_i4.py` beside `gosset_421.py`?).
2. Ship Stage 1 alone first (report → PR), or both stages report-first
   before any PR?
3. Slice convention: the canonical root from `gosset_421.py`'s
   construction as the default declared frame?
