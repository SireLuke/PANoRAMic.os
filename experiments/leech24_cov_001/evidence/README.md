# Leech24 COV-001 evidence archive, P19 through P22-Q10

Preservation snapshot dated 2026-12-11. Original ZIP and NPZ bytes, not re-packed individual experiment archives. Each ZIP contains its own scripts, data, logs, and manifest as provided. `SHA256SUMS.txt` authenticates the 22 payload files against this snapshot. Archive integrity is not an independent mathematical audit. All five P22 gates remain open.

The original kernel basis and P19 audit bundle are inputs, not new P22 results. P21-E code-level findings are documented in the research records; no separate P21-E archive was available. No full ambient matrix or external workstation checkpoint is included. An unrelated dependency-audit CI artifact was excluded.

Verify from this directory with `python verify_evidence.py`. This checks the pinned outer file hashes and every internal manifest entry without executing archive code. Keep archives immutable; add later evidence as separately named artifacts and extend the index.

| Archive | Internal manifest entries |
|---|---:|
| COV-001 P19 kernel audit bundle.zip | 22 |
| P20_separator_geometry_evidence.zip | 7 |
| P21_A_octad_obstruction_evidence.zip | 6 |
| P21_B_mixed_family_evidence.zip | 5 |
| P21_C_constructive_selector_evidence.zip | 9 |
| P21_D_full_geometry_evidence.zip | 17 |
| P21_F_Golay_duality_evidence.zip | 3 |
| P22_A_geometry_only_evidence.zip | 37 |
| P22_B1_octad_local_negative_evidence.zip | 30 |
| P22_B2q_mode2_curvature_evidence.zip | 16 |
| P22_Q1_perturbation_local_exclusion_evidence.zip | 24 |
| P22_Q2_sign_quarter_exclusion_evidence.zip | 43 |
| P22_Q4_affine_cube_evidence.zip | 8 |
| P22_Q5_octad_moment_evidence.zip | 9 |
| P22_Q7_cubic_rank_reduction_evidence.zip | 21 |
| P22_B2_C_local_cubic_evidence.zip | 37 |
| P22_Q3_projected_moment_evidence.zip | 19 |
| P22_Q6_moment_necessity_evidence.zip | 8 |
| P22_Q8_center2_kernel_evidence.zip | 40 |
| P22_Q9_selector_evidence.zip | 48 |
| P22_Q10_endpoint_evidence.zip | 64 |
| Total | 473 |
