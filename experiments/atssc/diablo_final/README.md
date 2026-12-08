# ATSSC final-audit receipts (Diablo seat)

**Status: AUDIT RECEIPTS ONLY. NOT CERTIFIED. Lucas retains certification and merge authority.**
Date: 2026-12-07. Audited main: `103df1f` (visualizer files unchanged through `173d187`). Authored by Claude Sonnet 5.5 (Diablo seat); independent of Val's verifiers. Original audit receipts (#266, #271, #272) are untouched.

| File | What it shows | Run |
|---|---|---|
| `audit_final_d4_blocks.py` / `.out.txt` | Own D4 model: |Aut(D4)|=1152; 16 blocks; action on blocks has image 576, kernel exactly {I,-I}, all fibers size 2; Latin square isotopic to V4 (96) not C4 (0); triality fixes 1 block, five 3-cycles, 64 transversals; translation group T elementary abelian and regular, stabilizer S3xS3; **preimage of T has order 32, center {I,-I}, non-abelian, element orders {1:1,2:19,4:12} (extraspecial 2^(1+4)+)**; **central extension Aut(D4) over the 576 image is NON-split** (two proofs: extraspecial preimage; every index-2 subgroup of W(F4) contains -I). | `python3 -I -B audit_final_d4_blocks.py` (stdlib, ~3 s); ends `ALL CHECKS PASSED` |
| `audit_weyl_odd.py` / `.out.txt` | Sanity check of the ATSSC-007 criterion: every nonidentity involution of W(A3), W(D4), W(A4) reverses a root (9, 43, 25 involutions, 0 exceptions). Evidence only; the theorem rests on Carter 1972 Lemma 5. | `python3 -I -B audit_weyl_odd.py` |
| `audit_e8_involutions.py` / `.out.txt` | E8 corroboration for ATSSC-007 (2026-12-08): 6,000 random words in W(E8) (seeded). 972 odd-order elements, 0 reverse a root; 5,028 even-order elements, 0 derived involutions fail to reverse a root; all eight -1-eigenspace dimensions (1..8) seen. **Sampling evidence only, not a proof**; the theorem rests on imported Carter 1972 Lemma 5. Supports the Diablo ruling DISCHARGED on the CTRL-005 E8 bridge (pending Lucas's certification). Does not bear on any E8 analogue of the D4 block structure. | `python3 -I -B audit_e8_involutions.py` (numpy, ~1 min) |
| `audit_visualizer.py` / `.out.txt` | Headless Chromium (software rendering, emulated touch) run of `experiments/atssc/visualizer/index.html`: 28/28 automated checks, including JS-vs-Python data agreement with `ctrl004/verify.py`. **Not the maintainer's visual or touch QA.** | `python3 audit_visualizer.py <repo_checkout> <out_dir>` (needs Playwright + Chromium) |

Known weaknesses of the visualizer receipt: the page's "persistence" readout only showed 0/64 or 64/64 in the exercised cases, and "Exact source checks: PASS" is a constant string guarded by load-time assertions. The 28 checks are regression fixtures, not a certificate of visual correctness. Screenshots were inspected by the author and are not committed.

Script hashes: `SHA256SUMS.txt`. `research/THEOREM_REGISTRY.md` and the ATSSC README are not touched (Val owns reconciliation). No Signed-off-by added; left to Lucas.
