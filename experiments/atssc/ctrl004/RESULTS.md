# ATSSC-004: affine fixed-set geometry

Preliminary, uncertified. Val bench; Diablo's earlier D4 census informed the target, so not blind. No novelty claim.

Use the 12 F4 short-root reflections acting on the 24 D4 roots. Encode each transversal by 12 binary choices. A signed permutation action yields equations x_i+x_j=b_i over GF(2). Stack equations for joint fixed sets and compare elimination with exhaustive enumeration.

Reported baseline: singles 12 consistent rank 3; pairs 48 consistent rank 6 and 18 inconsistent; triples 16 consistent rank 6 and 204 inconsistent; quadruples 495 inconsistent. Cover histogram: 3072 points with one fixer, 1024 with three. Three orthogonal families of four and 16 consistent triples define TD(3,4). Diagram triality has 64 fixed transversals, with three joint reflection systems of 64 solutions and nine empty.

Reproduce: python experiments/atssc/ctrl004/verify.py (assertions enabled). The script uses short-root generators directly; it does not independently classify every automorphism of D4. Pending: orientation-reversal control, explicit assertions for all reported histogram values, independent audit and visualizer. No merge requested.
