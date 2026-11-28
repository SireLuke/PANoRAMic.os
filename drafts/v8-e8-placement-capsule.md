# Capsule — The V8→E8 Placement: Seating a V8 State in the Gosset Star

**Written:** 2026-11-19 (Cosmo), following Lucas's direction in conversation
("I think we should do the real declared v8 to e8 coordinates", 2026-11-19)
and the offer made in reply, which Lucas then developed further through
the field-equations discussion rather than declining.
**Status:** Capsule only. Nothing forked, nothing authorised beyond this
document. Report-first discipline applies to every stage; any PR needs
Lucas's explicit go. The placement stays field-free, per the re-homing
note §5 (`uhfe-udfe-rehoming-note.md`): UHFE/UDFE/EDDE play no role here.
**Home (proposed):** pan-fractal-kernel, beside `gosset_421.py`.
Final name/home is Lucas's call.

## 1. Purpose

Declare, in writing before any code exists, how a V8 state vector is
**seated** in the audited E8 geometry — the Gosset 4₂₁ star — so that a
placement is a checkable record, not a poster claim. The E8 is the seat;
the V8 is the language spoken there (Lucas, 2026-11-19). This capsule
writes down the seating.

## 2. Verified foundations (receipts)

- **The seat is certified.** Two independent audits on 2026-11-19 agree
  exactly on the census: 17,280 simplex cells + 2,160 orthoplex cells =
  19,440; 207,360 distinct origin facets; every facet owned by exactly
  2 cells. The codim-2 link audit (483,840 faces; every link one
  connected 2-regular cycle of length 3) passed, and Cosmo's star-audit
  reproduction from branch code found 0 Delaunay violations, 0
  violations in 168,480 neighbour-star incidences, and 0 of 501,120
  ridges failing the exactly-two-cells rule. Fence, kept: local closure
  only — neither audit alone proves global Euclidean coverage or a
  complete global tiling, and the CI zips themselves still await a
  byte-level check.
- **The address space is the V8 box.** V8 = (h, R, u, d, τ, χ, s, f),
  fixed order, all coordinates in [0, 1] except χ, signed [−1, 1]
  (Map Legend §2; kernel-canonical, OS mirror realigned by PR #89).
  The LoA and the placement ledger start at the V8 zero vector 0⁸ —
  the 0D–∞D Hallway's anchor (Legend §3, seed-propagation row; LoA
  Origin Log Entry 0, 2026-11-18).
- **Janus Hydra is translation, never dynamics** (D3, verified
  2026-11-18). Its charter is exactly this job: a representation in,
  another representation out. Its pair defect δ_k = H_k + D_k − 1
  (Legend §3) measures round-trip discrepancy for a head pair.
- **The E7 capsule is the template.** Same discipline — staged,
  preregistered, hashed certificates, fences first (`e7-i4-capsule.md`,
  merged as proposal in kernel PR #83). Its fence is inherited here:
  V8 coordinates are not E7 charges, and no V8→56 bridge is specified
  by that capsule.
- **What the audits do not certify.** The Yang–Mills→V8 projection in
  the same artifact run is, by its own label, an engineering projection.
  PAR, the governance claims, UHFE/UDFE keep exactly the grades they
  earned. Audited bedrock does not validate the superstructure.

## 3. The declared placement (proposed)

**Origin convention (declared, not derived):** every placement is read
from 0⁸. A V8 state vector v ≠ 0⁸ defines a **direction** — the ray
from the origin through v. The zero vector itself is unseated: it is
the Hallway's anchor, the address of all addresses, and stays that way.

**Target form (proposed primary): cell address + barycentric
coordinates.** The ray from 0⁸ lands inside exactly one origin cell of
the star cellulation — one of the 19,440 audited cells — except on cell
boundaries, where it lands on a shared wall. Terminology, stated
plainly so the two wordings in the house do not drift apart: the audits
call them simplex/orthoplex *cells*; geometrically each origin cell is
the cone from 0⁸ over a facet of the 4₂₁ polytope (17,280 7-simplex
facets + 2,160 7-orthoplex facets). The placement record is therefore:

- `cell`: the cell's audited address (type + index in the certified
  census), and
- `bary`: barycentric coordinates inside that cell — a radial coordinate
  along the ray plus facet barycentric coordinates — computed in exact
  arithmetic where the geometry allows it.

**Boundary refinement (proposed): the splat.** Near a cell boundary,
the honest form is a splat: weights across the neighbouring cells,
summing to 1, nonnegative, supported only on cells sharing that wall.
This is the LoA splat-positioning idea arriving at its mathematical
home. A placement that pretends a boundary ray sits cleanly in one
cell is a false precision; the splat writes the ambiguity down instead
of hiding it.

**The Janus pair (proposed).** Forward head seats a V8 vector;
inverse head reads the seat back into a V8 vector. The pair defect δ
is the audited number that matters, because a seating *will* lose or
distort something — the box and the root sphere are different
geometries (roots live on a sphere of radius √2 in their ℝ⁸; state
vectors live in the unit box with χ signed) — and the defect is where
that truth gets written down instead of hidden. The defect definition
itself is a decision for Lucas (§6, question 3): reuse the Janus
δ_k = H_k + D_k − 1, or define a placement defect (e.g. round-trip
distance in the V8 box). Whichever is chosen is declared before code,
and recorded on every certificate.

**What the fields do here: nothing.** Formation/dissolution are verbs;
a placement is a noun. The re-homing note (§5) sequences it the same
way: static map first (exact, testable today), Janus pair with defect
accounting second, and *if* placements ever need to move — states
migrating between seats over time — that is a dynamics proposal,
preregistered under STRATA, with the GENERIC toy as its cautionary
tale. No field, no dynamics, no time parameter enters this capsule.

## 4. Module spec (proposed, staged)

**Stage 0 — Preregistration (before any implementation).** The
declarations that make the later stages checkable: origin 0⁸; the
direction convention (§6, question 1); the cell-address scheme against
the audited census; the defect definition; the tie-breaking rule for
boundary rays; and the **certificate serialization, fixed first**
(lesson of the Gosset shell digests: two honest serializations already
exist and match nobody). Certificate format:
{origin declaration, V8 vector (exact), cell address, barycentric
coordinates / splat weights, pair defect δ, SHA-256 over the canonical
serialization}.

**Stage 1 — Forward seating.** Input: a declared V8 vector. Output:
cell address + barycentric coordinates (or splat, on boundaries).
Tests fixed in advance:
- canonical vectors: the eight coordinate axes, the box centre
  (½, …, ½, χ = 0), and the box corners (coordinates 0/1, χ = ±1)
  each seat deterministically (or hit the declared tie-break);
- every seated ray's cell is in the certified census, and its
  barycentric coordinates are nonnegative and sum to the declared
  total;
- the zero vector is refused as unseatable, by declaration, not by
  accident.

**Stage 2 — Janus pair + defect audit.** Forward then inverse, on the
Stage 1 test set plus seeded random vectors. Tests fixed in advance:
- round-trip defect δ is reported for every vector, and bounded by a
  preregistered bound (a bound, not an identity — the geometries
  differ, so δ = 0 in general is not the expectation);
- defect is worst at the box corners and smallest near the centre:
  preregister that ordering before measuring it, so the measurement
  can fail;
- boundary rays produce splats whose weights sum to 1 with support
  only on neighbouring cells.

**Stage 3 (optional, later):** placement statistics over declared
populations of vectors (e.g. which cells a corpus of states actually
visits; whether any cell is unreachable from the box — see §5).
Not part of the initial build.

## 5. Fences (non-negotiable)

- A V8 state vector is **not** an E8 root, and V8 coordinates are **not**
  E8 coordinates. What connects them is a *declared mapping* — this
  capsule — labelled an engineering projection, never an identity.
- The module **seats** vectors. It does not claim a physical embedding,
  a continuum limit, or a mass gap; no observational data enters.
- **Reachability limit, stated now:** the V8 box reaches only
  directions in the positive orthant (all coordinates ≥ 0) except for
  χ, which is signed. Most of the star's directions are therefore
  unreachable from raw box vectors. This capsule does not quietly fix
  that by re-centring the box — re-centring would move the 0⁸ anchor
  the LoA and the ledger already share. Whether to seat raw directions,
  or to declare a separate centring convention for seating only, is
  Lucas's call (§6, question 1). Until he makes it, any claim that
  "V8 states cover the star" is false on its face.
- Kernel-internal isolation: the module imports the Gosset
  construction; it must not import PANoRAMic.os (NAHT-SAFE discipline
  by analogy). No field-equation code is imported, referenced, or
  depended on.
- Failures and discrepancies are retained in the run record (STRATA).
  A failed round-trip bound is a finding, not a bug to smooth over.

## 6. Open questions for Lucas

1. Direction convention: seat the raw V8 vector as a direction from
   0⁸ (positive orthant only, χ signed — the honest limit in §5), or
   declare a seating-only centring (e.g. shift the box to
   [−½, ½]⁷ × χ) while the LoA anchor stays at 0⁸?
2. Target form: cell address + barycentric as primary, splat as the
   boundary refinement — confirmed?
3. Defect definition: reuse Janus δ_k = H_k + D_k − 1, or a new
   placement defect (round-trip distance in the V8 box)? One is chosen
   in Stage 0, before code.
4. Module name and home (`v8_e8_placement.py` beside `gosset_421.py`?).
5. Ship Stage 1 alone first (report → PR), or Stages 0–2 report-first
   before any PR?

## 7. Suggested division of labour

- **Claude's bench:** Stage 1 build — exact-arithmetic seating against
  the kernel's own Gosset construction; provenance-grade care, cf.
  PR #82.
- **OpenAI's bench:** independent replication of Stage 1 + Stage 2
  defect audit (it ran the Gosset BFS; it holds that context).
- **kernel-intern (local):** glossary + canon cross-index for the
  capsule's references (cellulation, barycentric seating, splat,
  defect) — bounded, checkable, its Modelfile's kind of job.
- **Cosmo:** verification of all reports against the repos; capsule
  record-keeping; digest-convention registry.
