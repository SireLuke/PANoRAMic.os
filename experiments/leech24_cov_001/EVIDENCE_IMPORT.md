# Binary evidence preservation — P19 through P22-Q7

Status: **awaiting binary import**. This draft records the exact snapshot prepared on 2026-12-11. It does not claim that the payloads are already in GitHub.

The complete snapshot contains 18 original evidence ZIPs plus the original kernel_basis.npz, 3,572,745 payload bytes, 321 verified internal manifest entries. It includes scripts, binary words, residual arrays, certificates and reports as supplied inside the archives. The consolidated ZIP is separately saved to the maintainer's ChatGPT Library. No original archive was repacked. P21-E is recorded in the research notes; no separate P21-E archive was available. No unrelated dependency-audit CI artifact or full ambient matrix included.

## Expected repository destination

`experiments/leech24_cov_001/evidence/`

The Git bundle contains a standalone root commit c83cb2bbc625d41bc913cff06c5c3ac23a240ca4 on refs/heads/evidence-snapshot. Its SHA-256 is a251d0e52fe263b3d9dfe9d900bd54fb140722ce67decf4845e1447503fc6cd4. The alternative repository-relative ZIP has SHA-256 a87914d4253a8e88eeb2057bdf44e2a5f2bf874959250c923ba78e6d5915c06e.

Import into a clean local checkout (replace path with actual downloaded bundle path):
```sh
git fetch origin
git switch --track origin/research/leech24-evidence-through-q7
git fetch /path/to/PAN_Leech24_evidence_through_Q7.bundle refs/heads/evidence-snapshot
git cherry-pick FETCH_HEAD
python experiments/leech24_cov_001/evidence/verify_evidence.py
git push origin research/leech24-evidence-through-q7
```
If the local branch already exists, switch to it instead of creating it. Do not overwrite existing evidence or unrelated changes. Alternatively extract the ZIP at repo root, verify, stage the evidence directory (check any ignore rules), commit and push. No force push. Bundle import and checksum verifier tested on a disposable local repository.

## Pinned payloads

```
6174260a9d7dc4c7952ae66239005cf16c7a9f6b17934a800a17d21f4d4029d0  COV-001 P19 kernel audit bundle.zip
6070a60e63d549b926153446bcdb6bc44ce5ff52bed213db7125e0541663a9b1  P20_separator_geometry_evidence.zip
6ad25b51050dd70bb7914bf180c4ba52f876120d939282f0b870e2e317387ec2  P21_A_octad_obstruction_evidence.zip
00445b1c25168d7e80c5cd43f70f15bacf71538a0accb2bafd6fbc397c2011d4  P21_B_mixed_family_evidence.zip
943eccb7632f9f461c2e5b6363f5c730092bdcc874ba1efcde9956b36d47ff86  P21_C_constructive_selector_evidence.zip
4151ac0db11cc1fc58d678dbaa3de9e94132ab1d71150255c9aa27bb7282fb5a  P21_D_full_geometry_evidence.zip
343473f92290c8eb2b18dd3c5e05957ab93711a319a28787adc595776c0988ae  P21_F_Golay_duality_evidence.zip
166823ba9280fa78b764754083c663a23167096a51d2c025907257e22cf74452  P22_A_geometry_only_evidence.zip
c1b4ffc8352fffe5ae7416739010b2c88c55a1b6e65737d6b7e72b87154d063b  P22_B1_octad_local_negative_evidence.zip
fc2c6c10fff32c0a5f04da56c30fe8a571d6f018406e01526f1c659ce9a64503  P22_B2_C_local_cubic_evidence.zip
31885155b09cdf6791f59c20029b4b99ad7457e30a854776e9b13949a73e6131  P22_B2q_mode2_curvature_evidence.zip
37381419be856f38931ba42e185de14ef59caac804b9453d1fca5152ac19643f  P22_Q1_perturbation_local_exclusion_evidence.zip
2faf204bee424f21f02910f719c77f868a32756c0ff6e298ae0e2e70ef31a0f9  P22_Q2_sign_quarter_exclusion_evidence.zip
a9eeaae33a049c9a85b4e592faae295bf9d52724223ccc34b33f8fc795678dab  P22_Q3_projected_moment_evidence.zip
e1b0074efecd95d107fb2e88713770a22eda60bbe8adc5b98667c89b7c9409ba  P22_Q4_affine_cube_evidence.zip
63d25fed8aec8246b151cc8a93b758ac88d17002dfa3d71167ac251ba47834b8  P22_Q5_octad_moment_evidence.zip
1eaa22457073637f8b553a4f31ee3619c035394572d10ad7c459c0fee518b0f7  P22_Q6_moment_necessity_evidence.zip
0ee25c72374c1316e95cd5ec7efd9e60a4d9cbb85a513099e3847d85868b24ac  P22_Q7_cubic_rank_reduction_evidence.zip
4f9dc94a4896c146a3eedfb6c3c164409c3b55717ce354b170bf023c591f9754  kernel_basis.npz
```

## Acceptance

Do not merge this import PR until the actual 19 payloads, manifest and verifier are in the branch and the verifier passes. Integrity is not an independent mathematical audit. P22 remains open. Future research archives should be committed alongside their findings when possible, with immutable original hashes. Maintainer retains certification.
