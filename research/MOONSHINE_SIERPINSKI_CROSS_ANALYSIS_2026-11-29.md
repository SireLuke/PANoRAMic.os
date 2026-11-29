# Moonshine–Sierpiński cross-analysis and Leech evidence status

**Audit date:** 2026-11-29  
**Base inspected:** `main` at `13002747eca0c3a5e93a36d24914284de92779a8` (archive backup commit #211)  
**Purpose:** reconcile the research folder's evidence grades before the next constructive VOA milestone. This is a repository audit, not a new mathematical bridge.

## 1. Two different spectral objects

The repository contains two distinct constructions which must not be conflated.

### Finite Sierpiński gasket graph Laplacians

`experiments/moonshine_sierpinski/sierpinski_graph_spectrum.py` recursively builds the finite gasket graph and its combinatorial Laplacian. The tests record stage counts (3,3), (6,9), (15,27), (42,81), (123,243). Stages 0–3 compute floating-point eigenvalues with a cyclic Jacobi routine under the 64-vertex cap; stage 4 records graph counts and integer trace invariants only. These are spectra of finite gasket graphs, not Gosset graphs, Leech lattice operators, VOA operators, or Monster representations.

### Gosset 4_21 / E8 root graph and Coxeter-plane projection

`experiments/gosset_sierpinski_experiment.py` builds the 240 E8 roots, joins pairs with inner product 1, enumerates 6,720 edges and 60,480 equilateral triangular 2-faces, then projects them to a selected Coxeter plane. The recorded 2,160 projected equilateral faces form 72 C30 orbits. `fractal-kernel/geometries/sierpinski/GOSSET_COXETER_EXPERIMENT.md` explicitly says the recursively generated Sierpiński descendants are not additional Gosset vertices: the IFS is a new scale-recursive geometry seeded by a projected face.

The Gosset computation is finite root-polytope geometry with a 2D projection. It is not the finite gasket graph Laplacian calculation above. A comparison between their spectra would require first specifying which operator on which vertex/edge set, normalization, boundary conditions, and spectral statistic are meant. The present repository does not supply such a common operator or a tested map between the two graphs.

## 2. Modular forms and Moonshine data are a third evidence track

`lattice_modular_audit.py` computes exact integer q-series for E4, Delta, E8 products, and the Leech theta identity. The identity `Theta_Leech = E4^3 - 720 Delta` is a modular-form reference calculation; it is not the Leech coordinate construction and is not a Sierpiński spectral statement.

The Leech coordinate work is separately implemented by `leech_golay_construction.py` and `leech_unimodular_basis.py`. The latter checks 24 basis columns, exact coordinate determinant 2^36, and the scaled even-unimodular Gram determinant 1. Together with the Golay congruence/minimum-shell argument, this is a lattice construction/basis certificate. It still does not construct a VOA.

The orbifold character script computes fixed-sector graded dimensions by exact q-series projection. The Monster bridge compares those dimensions with published irreducible dimensions and published 2B character values. Those are exact arithmetic checks against imported reference data, not constructed Monster matrices or a derived Monster action.

No Sierpiński-to-VOA/Monster bridge is claimed or tested here. A numerical correlation, shared integer, or visual resemblance would not establish one.

## 3. Leech dark-mode / global-rank evidence boundary

The repository's Leech eqbit notes document a global-rank correction. The earlier 98,250 rank was a truncated packed-word result. The later global-rank audit reports **a provisional inference** of rank 98,256 and nullity 24 for a 98,280-dimensional matrix; it explicitly says corrected full elimination and an independent bench reproduction remain pending. The 24 independent full-kernel vectors were reportedly verified against all rows, giving a nullity lower bound of 24. The rank upper bound is therefore 98,256. The matching lower bound depends on reproducing the restricted rank 98,250 and its six independent omitted-row constraints on the rebuilt matrix. The repository audit does not claim that corrected full elimination has closed this bound.

The documented 24×30 omitted-row constraint map (equivalently its 30×24 transpose) has reported GF(2) rank 6. That rank statement and the proposed bridge test are not, by themselves, a substitute for the actual 24-vector payload.

A recursive tree-path audit of the inspected main commit found no committed `*.lanes` file, no `leech_full_kernel_24.lanes`, and no file named as the packed 24-vector payload. The previously reported SHA-256 digest is metadata, not vector data, and is deliberately not treated as payload. No vectors have been regenerated, inferred, or fabricated in this audit.

Therefore the preregistered test `rank[X | V] = 24` was **not run**: the actual 24 columns of V are unavailable in the repository snapshot. It must remain pending until the original packed lane file is supplied or recovered from the originating bench workspace and its digest independently verified. The test should then record the exact X source, field/bit ordering, matrix dimensions, rank implementation, and input/output hashes. A digest-only match or a reconstructed basis from a reported nullity is not acceptable.

## 4. Next constructive gate: G2a

The repository already has an exact Leech coordinate/basis foundation, an explicit untwisted lattice cocycle convention, a deterministic weight-two basis index certificate, an untwisted Heisenberg product kernel, and a G2 staged specification.

The 4,096 twisted ground-space labels remain formal. The next safe milestone is source/convention work for G2a: derive the FLM-compatible finite central extension, commutator form, quadratic refinement, lift, and central character from primary literature, then construct and test the exact irreducible 4,096-dimensional representation. Do not infer twisted lifts directly from the untwisted lattice cocycle.

The existing `research/GRIESS_G2_TWISTED_GROUND_SPACE_MILESTONE.md` is a contract, not evidence that the representation exists. Its own source gate requires precise FLM page/equation/theorem references before code freezes a convention. Until those references and independent fixtures are in hand, a read-only source audit is preferable to guessed representation code.

## 5. Evidence labels

- **Direct repository computation:** finite graph counts, low-stage floating-point gasket eigenvalues, E8/Gosset root/face enumeration, Golay code enumeration, Leech minimal-shell enumeration, exact basis determinant/Gram checks, exact q-series arithmetic.
- **Imported reference data:** Monster irreducible dimensions, 2B character values, normalized j-function coefficients, published Gosset face count.
- **Mathematical inference from checked data:** the stated lattice covolume/basis and minimum-norm certificate, subject to the documented coordinate congruence and Golay hypotheses.
- **Not performed / untested:** corrected full global-rank elimination and independent reproduction; `rank[X|V]=24` without the payload; any spectral map between Sierpiński and Gosset; any Sierpiński–VOA/Monster correspondence; G2a twisted-ground representation; G2b mixed action; G3 twisted intertwiner; G4 full Griess multiplication; G5 Monster generators/action.

Computational passes are audit results, not physical validation.
