# Proposed incidence spectrum and representation research

Status: proposed, separate post-closure module; no registry ID, novelty or performance claim. Val construction, Cosmo independent reconstruction, Diablo adversarial review when available, Lucas certification.

Input: exact binary 120 x 3150 incidence N of E8 root lines versus D4 subsystems. Over integers NN^T=300I+15J+30A, where A is the zero-diagonal nonorthogonality adjacency. This recovers unsigned adjacency, not signed root coordinates or arbitrary orientations.

## Stage A: exact spectrum
Derive adjacency degree and common-neighbor parameters from root coordinates. Verify the polynomial relation and eigenvalue multiplicities by exact integer identities and traces. Derive Gram eigenvalues, rational rank, singular values and conditioning. Compare independent incidence generation. Distinguish derived expectations from executed evidence.

## Stage B: finite fields
Compute exact ranks of N, NN^T and A independently over GF(2), GF(3), GF(5), GF(7), GF(11) and rational numbers. Do not infer rank(N) from rank(NN^T) in finite characteristic. In characteristics 2,3,5 some Gram coefficients vanish; record lost relations and test actual reconstruction. Obtain nullspace bases, hashes and deterministic pivot convention. Compare rank and code properties against incidence-preserving relabellings and matched random matrices.

## Stage C: reconstruction and retention
Freeze seeds 0..19 and block-retention fractions 1/16,1/8,1/4,1/2,1 before execution. Compare uniform random columns, geometry-aware selection, degree-matched random incidence controls and direct adjacency storage. Measure exact pair-relation recovery, balanced accuracy, rank, memory bytes including metadata, runtime and reconstruction error on held-out root-pair relations. Report all seeds and failures. Prevent leakage by keeping held-out relations out of selection/tuning; report if exact geometry itself makes a held-out test vacuous. No claim of compression advantage unless equal-budget baselines are beaten. Full incidence is 378000 bits dense versus 7140 bits for symmetric adjacency, so any advantage requires demonstrated structure-aware encoding or another task, not raw storage.

## Stage D: observatory
Display exact Gram, adjacency, spectral subspaces and retained-column diagnostics generated from verified data. Live check and fault injection. Do not treat projection as proof. Optional comparison with existing heat-kernel retention work, with diffusion versus matched merge ablation and no commercial LLM claim.

Acceptance: reproducible exact results, independent reproduction, explicit resource and error accounting, negative results retained, literature comparison before novelty language. No security, physical or deployment claim. No implementation or execution asserted in this spec.
