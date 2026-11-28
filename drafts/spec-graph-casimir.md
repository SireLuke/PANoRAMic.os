# Spec GCAS-001 — Spectral vacuum energy of a toy scalar on Gosset and Leech graphs

Status: DRAFT (Cosmo, 2026-11-24, at Lucas's request). Not filed,
not run. Running it is Lucas's separate call.
STRATA position: exact model computation; any reading for PAN is
Analogy. This is not the continuum Casimir effect and not a
measurement of physical zero-point energy — it is the finite,
exactly computable graph analogue: a massive scalar living on a
finite graph has vacuum energy (1/2)Σ√(λᵢ + m²), and on a finite
graph every term is finite and checkable.

## Purpose

Compute the per-vertex spectral vacuum energy density

    ε_G(m) = (1 / 2N) Σᵢ √( λᵢ + m² ),

λᵢ the Laplacian eigenvalues of the graph, for the house's two
lattice graphs, and ask the one question that makes it more than
arithmetic: **is ε(m) for the highly symmetric lattice graphs
extremal among regular graphs of the same size and degree?**
The answer is preregistered as unknown — the table is the
deliverable either way; a non-extremal result is a result.

## Graphs

- **Gosset graph** (240 vertices, 56-regular): adjacency spectrum
  by exact diagonalization of the in-repo E8 root construction.
- **Leech graph** (196,560 vertices, 4600-regular): full spectrum
  from the association-scheme eigenmatrix and multiplicities
  already on record in the merged Leech audit work — no
  196,560 × 196,560 matrix is ever formed.
- **Controls:**
  - Ring C₂₄₀ and the 240-vertex path: closed-form spectra
    (pipeline exactness witnesses).
  - Random 56-regular simple graphs on 240 vertices, 8 seeded
    draws (configuration model with rejection), same pipeline.

For a k-regular graph, Laplacian eigenvalues are λᵢ = k − aᵢ
from adjacency eigenvalues aᵢ, so everything reduces to adjacency
spectra (with multiplicities for Leech).

## Mass grid

m ∈ {0, 0.1, 0.5, 1, 2, 5} (lattice units). At m = 0 the single
zero mode of a connected graph contributes 0; no term is singular.

## Claims (pass/fail fixed in advance)

- **C1 — trace witnesses (Gosset).** The diagonalized spectrum
  satisfies, to rounding: Σaᵢ = 0; Σaᵢ² = N·k = 13,440;
  Σaᵢ³ = 6·(#triangles), with #triangles counted independently
  from the construction.
- **C2 — trace witnesses (Leech, from scheme data).**
  Σ mult = 196,560; Σ a·mult = 0; Σ a²·mult = N·k
  = 196,560 · 4,600 = 904,176,000.
- **C3 — pipeline exactness.** ε(m) for C₂₄₀ from the pipeline
  matches the closed-form spectrum's ε(m) to 1e−12 relative at
  every grid mass.
- **C4 — the table.** ε_G(m) reported for Gosset, Leech, C₂₄₀,
  and the 8 random-regular controls (mean ± spread) at every
  grid mass. Extremality of Gosset relative to its controls is
  reported as observed — min, max, or interior — with no claim
  pre-registered about which.

## Outputs

- `gcas_001_results.json`: spectra summaries (distinct eigenvalues
  + multiplicities for Gosset and Leech), trace-witness values,
  the ε(m) table, control seeds.
- A short run report beside it, including any failed witness,
  unedited.

## Fences

- Finite toy model. ε_G(m) is a property of a graph and a chosen
  mass, not of the physical vacuum; no continuum limit is taken
  and none is implied.
- "Casimir" is used in the restricted sense of *spectral vacuum
  energy of a field constrained to a geometry* — the same
  difference-based bookkeeping as DHN-LAT-001, not a force
  between plates.
- An extremal result, if one appears, is a fact about these
  graphs' spectra. Promoting it to a claim about why nature
  would care is a separate argument at Analogy rung, to be made
  explicitly or not at all.
