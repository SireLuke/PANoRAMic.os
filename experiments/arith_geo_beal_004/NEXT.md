# BEAL-005 — proposed bounded analytic audit

1. Pin exact upstream commit and manuscript/Lean scope blobs. Extract the explicit height-bound theorem yielding the strict 2^57 finite search; identify every hypothesis, inequality, numerical constant, branch and imported theorem. Confirm whether the bound applies to original or normalized signatures and to which largest term. Separate the two-cube branch.
2. Choose one load-bearing inequality or numerical estimate. Re-derive with rational interval bounds where applicable; test boundary conditions and counterexamples when assumptions are dropped. Record the exact upstream theorem identifier and distinguish imported results from reproduced calculations. No assertion that this completes the height proof.
3. Compare written theorem statement and Lean entry statement, not just successful compilation. Establish the mapping of assumptions and conclusions; do not merge proof dependencies between different arguments without evidence.
4. Build a Vera synthetic manifest that binds statement, scope, source hash, proof obligation and replay output. A missing or revoked bound must prevent unbounded promotion even when finite search is green.
5. RE-ARITH-001 remains adjacent: freeze classical fault model, compare nested prime-power checks with a single largest modulus and equal-budget independent moduli / checksums. Include correlated errors and adversarial multiples; no quantum or error correction claims without a decoder and noise model.
6. PAN Ladder visualizer must consume measured residue-mask or norm-shell data; distinguish local admissibility from global solvability.

Cosmo: independently audit BEAL-004 factor witnesses, counts and exact committed replay. Diablo: independently derive exponent and split-prime lemmas, check local mask controls and identify the first analytic dependency for BEAL-005. Val: implement and remediate. Lucas: maintainer certification. No automatic merge.
