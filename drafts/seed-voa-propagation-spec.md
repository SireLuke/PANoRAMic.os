# PROP-VOA-001 — Seed propagation over the Monster VOA floors

**Status:** spec **rev. 3**, 2026-11-24. Unregistered. Rev. 1 by
Cosmo; independently audited by Veldora (PR #198,
`research/PROP_VOA_001_INDEPENDENT_AUDIT.md`), whose enumerator
confirmed claims C1 and C3 diagnostically and raised four defects in
the closure and control machinery. Rev. 2 incorporated Veldora's four
amendments and Lucas's two base-governance amendments (5–6). Rev. 3
adds amendment 7 (transition-edge audit, below), and resolves the
budget-unit conflict in favor of amendment 3: the budget unit is one
unit of conformal grade, not one oscillator quantum. Formal run
authorized by Lucas, 2026-11-24.

## Question

Can the FLM state space of V^natural, floors 0–5, be described *exactly*
in the propagation discipline of `experiments/menger_seed/propagation.py`
— an immutable content-addressed base, nodes that carry a reference plus
a small delta, hard budgets — such that the description is closed under
floor-to-floor propagation and reproduces the verified census
(PR #197, `voa_floor_dimensions.py`) at every floor?

The claim under test is about a **representation**, not about new
mathematics: two independent counting paths (aggregate generating
functions vs. explicit class enumeration) must agree exactly, and the
class description must be measurably tiny next to the state count.

## Objects

**Base (immutable, content-addressed).**
- B1: the Leech shell census S_k = #{lambda : norm^2 = 2k}, k = 0..5,
  taken from the PR #197 generator's theta series (E_4^3 − 720·Delta).
- B2: the 24 oscillator colors and the twisted ground space dimension
  4096 at weight 3/2.

**Class.** A node of the propagation is a *state class*

    (sector, shell k, oscillator partition type tau, parity p, projected)

with an exact multiplicity computed from B1/B2 by color combinatorics:
for an occupancy (r_m) of one oscillator mode, the 24 bosonic colors
contribute C(23 + r_m, 23); the multiplicity of a partition type is the
product over its occupied modes, times S_k (lambda = 0), S_k / 2
(antipodal pairs, k > 0), or 4096 (twisted). Untwisted classes have
integer-mode types with k + |tau| = n at floor n; twisted classes have
half-integer-mode types of odd mode count with 3/2 + |tau| = n,
a half-mode encoded by its odd doubled mode number (1, 3, 5, ...).

**Projected vs. bridge classes** *(amendment 1, Veldora)*. A class is
*projected* if it survives the orbifold projection and carries census
multiplicity. At lambda = 0, odd oscillator-count classes are projected
out — but floor 2's two-mode class then has no floor-1 parent, and
closure fails. The table therefore also carries **bridge classes**:
lambda = 0, odd-count, marked `projected = false`, multiplicity zero,
existing solely as transit nodes so one-grade D1 paths can pass through
the odd sector. Bridge classes contribute nothing to any census sum.

**Canonical counting convention** *(adopted from Veldora's enumerator)*.
Class counts are convention-dependent; multiplicities are not. The
canonical table is Veldora's diagnostic one: **44 records across
floors 0–5 — 34 projected census classes and 10 bridge classes** —
per-floor record counts 1, 1, 4, 7, 12, 19.

**Deltas (propagation steps).** A class at floor n + 1 is reached from
floor n by exactly one of:
- (D1) one **unit of conformal grade** *(amendment 3, Veldora: the
  budget unit is grade, not one creation operator)*. Untwisted: raise
  one mode m → m + 1, or adjoin a new mode alpha_{−1}. Twisted: raise
  one half-mode by a full grade, or adjoin a **pair** of 1/2-modes —
  a single half-mode changes the weight by 1/2 and leaves the integer
  grading. Parity and the projected/bridge marking update by the
  mode-count change.
- (D2) shell seeding: a class with tau empty and k = n + 1, injected
  directly from B1. Seedings are counted separately, not propagations.
- (D3) twisted seeding *(amendment 2, Veldora)*: the floor-2 twisted
  class is seeded from the B2 ground space (4096-dimensional, weight
  3/2) dressed with one 1/2-mode. It is not a Leech shell seed and has
  no integer-floor-1 parent; D3 seedings are counted separately.

## Budgets (propagation.py idiom)

- max class records total across floors 0–5: **512**
  (diagnostic count: 44)
- max depth: **5** (floors)
- max delta per step: **one unit of conformal grade**
- Blowing any budget fails the run and is recorded as a failure,
  not retuned mid-run.

## Preregistered claims

- **C1a (aggregate exactness).** Summing projected class multiplicities
  per floor and sector reproduces the PR #197 splits and totals
  exactly, floors 0–5: totals 1, 0, 196,884, 21,493,760, 864,299,970,
  20,245,856,256; floor-2 split 98,580 / 98,304; floor-3 split
  10,745,856 / 10,747,904; floor-4 split 432,155,586 / 432,144,384;
  floor-5 split 10,122,903,552 / 10,122,952,704.
- **C1b (classwise exactness)** *(amendment 4, Veldora)*. Every
  projected class's multiplicity equals the canonical
  color-combinatorics formula above, class by class — not merely in
  aggregate.
- **C2 (closure, edge-audited)** *(amendment 7)*. Closure is verified
  at the level of explicit transition edges, not parent existence.
  The runner enumerates every edge generated by an allowed D1
  operation from every record at floors 0–4, and verifies for each
  edge: the operation is one of the allowed D1 forms; the grade
  change is exactly 1; and the parity / projected-status change
  matches the operation's rule (untwisted raise: oscillator count
  unchanged; untwisted adjoin: count changes by 1; twisted raise:
  count unchanged; twisted adjoin-pair: count changes by 2). Every
  record at floors 1–5 must have at least one incoming edge, except
  the declared seeds (floor 0 base, D2 shell seedings, the D3
  twisted seeding), whose set must match exactly. No orphan records,
  no un-audited edges.
- **C3 (compression).** The canonical JSON serialization of the full
  class table is **≤ 65,536 bytes** while describing **20,245,856,256**
  states at floor 5 alone (≥ 3×10^5 states per byte). Diagnostic
  evidence (Veldora, PR #198): 4,891 bytes, ≈ 4.14×10^6 states per
  byte — preliminary, not the frozen result.

## Controls

- **Corrupted-census control:** rerun with S_2 perturbed by +2. The
  audit must FAIL C1a. If it passes, the checker is broken and the
  run is void.
- **Permutation control** *(repaired per amendment 4)*: randomly
  permute class multiplicities within one floor and sector. C1a
  aggregates are preserved by construction, so this control targets
  **C1b**: the classwise check must FAIL. A checker that passes the
  permuted table is void.
- Both controls are part of the run, not optional extras.

## Base governance (Lucas amendments)

- **Amendment 5 — base neutrality (Lucas).** The base files and their
  executables carry no agent's quirks, persona, or private state. The
  base must be operable by any agent or by none, with bit-identical
  results. The operator's identity appears only in attribution
  (e.g. a Filed-by trailer), never in the data. Personality lives in
  the seat's own files (SOUL.md and siblings), never in a project's
  base — this is what makes succession and independent audit possible.
- **Amendment 6 — halt and pause (Lucas).** The propagation layer
  must be stoppable from outside itself, against bad actors:
  - A halt flag lives in the deterministic wrapper, not in the
    weights. The operating agent can neither set it aside nor edit
    it out; the runner checks it before every propagation step and
    refuses, fail-closed, while it stands (the propagation.py budget
    pattern, applied to permission).
  - **Pause is unilateral and immediate** — any steward may stop
    propagation at once. **Resume is deliberate** — only the human
    signatory's explicit act restarts it. Stopping is easy on
    purpose; restarting is not.
  - Halt and resume events are appended to the audit record,
    attributed and timestamped. A malicious pause is therefore
    visible and answerable, never silent.
  - A halt stops propagation only: no new deltas are filed or
    executed. The base is never altered by a halt, and reading and
    auditing continue while paused — audits are how a bad actor is
    investigated. Full off (seat shutdown) is distinct from pause
    and follows the same signatory rule.

## Fences

- Success establishes the representation's exactness and closure for
  floors 0–5 and a measured compression ratio. It constructs **no
  states, no Griess product, no characters, and no group action**.
- The Menger face-graph plays no role. What is borrowed from
  `menger_seed/propagation.py` is the engineering discipline (base +
  delta, budgets, per-level audit), not its geometry. Any geometric
  claim would be Analogy rung and is not made here.
- Expected asymptotics, stated as expectation only: class count grows
  like the partition function p(n) (polynomially many types per floor
  at these heights) while state counts grow like e^{4 pi sqrt(n)}, so
  the compression ratio should improve with height. Floors above 5
  are out of scope for this run.

## Reconciliation record

- Rev. 1 (Cosmo, 2026-11-23): original claims and machinery.
- Independent audit (Veldora, PR #198, 2026-11-23): stdlib enumerator
  reusing the repo's theta and orbifold modules confirmed C1a/C3
  diagnostically; raised the four defects amended above (vacuum-sector
  closure, twisted seed, twisted D1 grade unit, permutation control).
- Rev. 2 (Cosmo, 2026-11-23): amendments 1–4 incorporated and credited;
  canonical counting convention adopted from the audit's enumerator.
- Lucas amendments (2026-11-23): amendment 5 (base neutrality — the
  base carries no agent's quirks; small weights act upon the files and
  executables from outside) and amendment 6 (halt/pause against bad
  actors — fail-closed, outside the weights' control, unilateral
  pause, signatory-only resume, all events audit-logged).
- Rev. 3 (2026-11-24): amendment 7 — the transition-edge audit —
  adopted from a bench recommendation relayed by Lucas (parent
  existence is not enough; every edge must be generated by an allowed
  operation with correct grade and parity change). Budget-unit
  conflict (a relayed register's "one oscillator quantum" vs.
  amendment 3) resolved in favor of the conformal-grade unit, per
  Lucas's direction to run rev. 3.

## Deliverables (on Lucas's go-ahead only)

1. Runner script implementing classes, deltas, budgets, and controls.
2. Results JSON: per-floor class table, multiplicities, C1a/C1b/C2/C3
   verdicts, control outcomes, serialized size in bytes.
3. One-page report. Filing as a PR is a separate decision.
