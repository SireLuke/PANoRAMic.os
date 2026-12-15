# Cosmo audit record — relayed by maintainer, 2026-12-15 ~14:55 CST

Reported verdict PASS, no defects. This is an attributed summary of the audit in chat, not a GitHub review or independent-checks.py archive.

Environment Python 3.12.3, NumPy 1.26.4, SymPy 1.12, g++ 13.3.0 with BMI2/POPCNT. Bundle SHA-256 85665f7e4029116f4bb1baeb7e2a3b005b7d2259e4af760398ff75eb809b1ded. Auditor reports manifest clean; original historical archive unchanged; corrected C++ runner replay byte-identical (be86b88dc06674260928d501c1c8595bf5b0948690a25dd7a0f6054eb5bef70a); crosscheck replay byte-identical. Runtime ~17.9 s on auditor machine, not controlled benchmark.

Independent combinatorial accounting: even candidates 414944016, odd 254373888; even rejections 207394544, odd 46919680. Even accepted [98256,8384512,199066704], odd [98304,8388608,198967296]. All twelve even patterns and five admissible odd families checked for completeness. Sampled 40 from each odd family via independent Golay/HNF route, 200/200 membership and norm/residue checks. Impossible families (0,0),(2,0),(4,0),(1,1) rejected. Concrete missing three-positive-three antipode now generated; old odd true counts short by 0,4145152,181091328. Norm-8 example five +3 and nineteen -1 gives scaled norm64, not144.

Scope: replay plus independent arithmetic, combinatorics and sampled geometry, not independent reimplementation of full 415M-vector census. Per-candidate and per-residue asserts are load-bearing and held. Even branch previously clean. Historical census FAIL remains recorded. Corrected enumeration now verifies all residue populations. Rank-four proof independent of census. Higher.py coefficients through norm14 independently reported PASS; 49/49 reconstruction checks. Maintainer certification remains separate.
