# PATIENCE-DUAL-001 / NAHT — paired state and path-retention baseline

2026-12-17. Maintainer integration proposal; Val implementation. Base 0400d46b8efcfbe8a4d622e364ed56144303c7ed. Builds on merged EGO-001A and PATIENCE-MOSAIC-001 but is a standalone precursor, not yet wired into the weave. No claim of importing DUAL-009's certified finite E8 theorem into continuous dynamics.

## Paired dynamics

State X=(x,y) in R^8 × R^8; J exchanges channels. Let F_mu=C_mu diag(L,D), with symmetric mixing C_mu=[[1-mu,mu],[mu,1-mu]] tensor I. Test mu=0,1/8,1/4,1/2,3/4,1. Exchanging the operator labels as well as the state gives J F_mu=F_mu^swap J, since C_mu commutes with J. This is covariance, not fixed-label symmetry. The equal-map control preserves the diagonal. C_mu has eigenvalues 1 and 1-2mu; hence ||C_mu||2=1 for these mu and the paired affine map is a strict contraction bounded by max(||L||2,||D||2)<1. At mu=1/2 the mixing erases the antisymmetric output component exactly, so the map is noninjective. For mu≠1/2 both factors are invertible in exact arithmetic. Alternating label order does not remove the contraction bound. The test exhausts 100 pairs of deterministic fixtures per mu, 12 rounds, paired against zero initial state. No self-sustaining memory is inferred.

## Ordered path experiment

Use real 3-channel quarter turns A about x, B about y, and a commuting control C (half turn about x). Enumerate every word of length 8 with four A and four B (70 words), applying left-to-right. Exact signed permutations generate endpoint operator images of the three coordinate basis probes. A single probe and full operator have different collision counts. Step ID history preserves word identity by explicit storage, not by autonomous dynamics. Single-probe intermediate state history is also measured. The commuting control uses different rotation angles and is a structural order-insensitivity control, not a matched-energy or performance comparison. NAHT actual quaternion backend is checked by separate bridge.mjs against the exact reference; that runtime check has not been run by the author in the connector environment. It is required in CI. No claim that a three-channel endpoint represents all histories, or that these channels are V8 or physical SU(2) charges.

## Evidence

9567 author-side JS assertions passed. 12 distinct endpoint operators among 70 paths; 6 single-probe endpoints; 70 single-probe intermediate-state sequences; 70 explicitly recorded step-ID histories; 1 commuting endpoint operator. All six mixing arms contract. Full averaging destroys channel contrast. Source, outputs and bridge included. Independent audit and actual NAHT runtime parity pending.

Run node experiments/patience_dual_naht_001/verify.cjs; Node 22 with --experimental-strip-types runs experiments/patience_dual_naht_001/bridge.mjs. Next: attach NAHT histories to the actual temporal weave, separate storage budget from active state, compare same-budget history baselines and feedback, then RGGE at three declared depths and STRATA controls. No coupled ecology, canonical V8, autonomous persistence or consciousness claim. Board registry updated without promoting evidence grades.
