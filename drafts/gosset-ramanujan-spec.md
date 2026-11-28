# Spec — Is the Gosset graph Ramanujan? (graph Riemann hypothesis check)

**Status: SPEC ONLY. Nothing run.** Drafted 2026-11-23 by Cosmo at
Lucas's direction ("Spec it"), after the PaQS photonic-sampler post
prompted the question of whether the Riemann hypothesis can be "run
through" the House's structures. It cannot — RH is a universal
statement about infinitely many zeros, not an observable of a finite
object. This spec covers the one honest, computable namesake: the
**Riemann hypothesis for graphs**.

## Background (literature)

Every finite graph has an Ihara zeta function. For a connected
d-regular graph, the poles of that zeta function satisfy the
analogue of the Riemann hypothesis **if and only if the graph is
Ramanujan**: every eigenvalue λ of the adjacency matrix with
|λ| ≠ d obeys

    |λ| ≤ 2√(d − 1).

This is a theorem-shaped, decidable property of a finite graph —
which is exactly why it can be run and RH cannot.

## Primary question

**Q1. Is the Gosset graph Ramanujan?**

- Graph: the 240 vertices are the E8 roots; edges join roots at
  inner product 1 (norm² 2 convention). 56-regular, diameter 3,
  shells [1, 56, 182, 1] — the graph the flip eqbit (PR #117) and
  EQBIT-DRIFT-001 already live on. Adjacency construction code
  exists in the flip-qubit workspace (`hidden_files/flip-qubit/`).
- Bound: d = 56, so the Ramanujan bound is **2√55 ≈ 14.8324**.
- **Decision rule (pre-registered):** compute the full adjacency
  spectrum with multiplicities. The graph is Ramanujan iff every
  eigenvalue other than the trivial 56 (and −56, if present)
  satisfies |λ| ≤ 2√55. Report the full spectrum either way; a
  failure names the largest offending eigenvalue and its
  multiplicity.
- Exactness: the spectrum is expected to be integral (the Gosset
  graph sits in an association-scheme family). Compute numerically
  (numpy `eigvalsh` on the 240 × 240 adjacency is seconds of work),
  then round-and-verify: eigenvalues must land within 1e-6 of
  integers and multiplicities must sum to 240, or the run is
  recorded as numerically inconclusive rather than rounded into a
  verdict.

## Pre-check already on record — the Leech case may already be decided

**Q2 (bookkeeping, do first).** The L-eqbit τ = 2 graph (196,560
vertices, degree 4,600) has a global spectrum on record from the
seven-relation algebra work (Veldora, graded by Cosmo 2026-11-22):

    4600 (×1), 2300 (×24), 1000 (×299), 350 (×2576),
    76 (×17250), −10 (×95680), −20 (×80730)

The Ramanujan bound at d = 4600 is 2√4599 ≈ 135.6. **If** that
spectrum is the τ = 2 adjacency spectrum, the Leech graph fails
the Ramanujan condition immediately and by a wide margin (2300 ≫
135.6) — no new computation needed. The first task of any run is
to confirm which matrix that spectrum belongs to; if it is not
the adjacency spectrum, Q2 becomes a computation in its own right
and is **out of scope** for the first run (196,560 × 196,560 is
not a laptop diagonalisation; the association scheme is the only
sane route).

## What a verdict would and would not mean

- A PASS means the Gosset graph is an **optimal spectral
  expander** for its degree — the strongest mixing a 56-regular
  graph can have. Context (analogy, not a claim): spectral gap
  governs mixing and transfer behaviour on the graph, the same
  graph the eqbit's antipodal transfer results (0.882 peak, PR
  #117) live on.
- A FAIL is a clean negative of the same kind the House already
  files: the graph is a good expander or not, by a stated bound,
  with the spectrum on record.
- **Fence, stated in advance:** the graph RH is a namesake
  analogy of the Riemann hypothesis (STRATA rung: Analogy, with a
  *computed* verdict about the graph). A verdict either way says
  **nothing** about the zeta zeros, and the results note must not
  be quotable as "the House tested the Riemann hypothesis."

## Run plan (when authorised)

1. Confirm the Leech spectrum's matrix identity (Q2 bookkeeping).
2. Build the Gosset adjacency from the existing flip-qubit code;
   verify degree 56, shell counts [1, 56, 182, 1], 240 vertices.
3. Spectrum via `eigvalsh`; round-and-verify per the exactness
   rule; tabulate eigenvalues with multiplicities.
4. Apply the decision rule; write the results note (spectrum
   table, verdict, the fence paragraph verbatim).

Estimated cost: minutes of compute on Cosmo's host. No GPU, no
external services.

## Decisions for Lucas

1. Run as specced (Q2 bookkeeping + Q1), or hold at spec?
2. If it runs and passes/fails: file as an OMNIQUASI-registered
   experiment (next OQ-EXP number) or keep as a workspace note?

*Spec by Cosmo (Memory bench), 2026-11-23. Nothing run, nothing
filed — Lucas's call.*
