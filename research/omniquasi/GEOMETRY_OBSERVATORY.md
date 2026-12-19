# Geometry Observatory — maintainer-directed adoption
2026-11-30. Direction: Lucas (maintainer); filed by Veldora. Adoption of computation-driven visualization for geometric modules wherever feasible, subject to repository review. No claim-grade changes.

Every new geometric module should provide a reproducible visualizer or document a concrete feasibility blocker. Existing modules are retrofitted incrementally. Every view names projection, numerical source, parameters and run provenance; distinguish state dynamics from geometry motion. Static illustrations are not evidence. Keep raw data and independent tests accessible. Interactive controls must recompute or explicitly select precomputed states. No silent interpolation of evidence.

Leech tiers from Cosmo's supplied Live Module Portraits brief: seven-orbit quotient census [1,4600,47104,93150,47104,4600,1]; local shell 4600; full 196560 offline projected stills. Never allocate dense global adjacency. Live node cap 20000; quotient target >=10 fps, still target <=60 s on maintainer hardware, unverified targets. Validate census and Gosset transfer peak with Hamiltonian convention stated. Start with existing RGGE visualizer and extend rather than replace. Godot is optional, not a dependency. No performance or physical claims.

## Research queue (references, not duplicate specifications)
- RGGE: ../../experiments/rgge_001, ../../experiments/rgge_002, ../../experiments/rgge_e2a.
- FKC-001: ../../experiments/fkc_001/README.md — proposed cryptanalysis fixture.
- DHN-LAT-001: ../../drafts/spec-dhn-lattice-kink.md — benchmark draft, unrun.
- GCAS-001: ../../drafts/spec-graph-casimir.md — finite model draft, unrun.
- Recursive Embankment: ../../drafts/recursive-embankment-fault-tolerance-map.md — Analogy, B-1 proposed.
- Existing module context: ../../drafts/module-lattice-geometry.md and ../../drafts/README.md.
Filing this index does not authorize the separate experimental runs or certify archived claims.

## PAN-VL-003 runtime assurance (2026-12-18)

The versioned exact root snapshot is available from the E₈, A₃, D₄ and F₄ registry. The View Ladder smoke fixture loads these exported snapshots and renders them in Chromium with fixed projection axes and measured bounds. Exact geometry and browser runtime have separate CI jobs. The evidence file records the projection, test outputs, allocation footprint, and serialization sizes. [Geometry contract and runtime evidence](../../docs/PAN_VL_003_GEOMETRY.md).
