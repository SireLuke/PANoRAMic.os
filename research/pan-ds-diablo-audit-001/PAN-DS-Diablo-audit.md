# Diablo adversarial audit: PAN-DS-REF-REPLAY-001 / PAN-DS-KINETIC-BRIDGE-001

Audited: PR #354, commit `63add203324976248036a65ba1a17fd1dcbcbc79` (draft). Upstream: gbdl/ds-frontier `17e778f1a80e3e3f0ec495c77283360f00e2feb4`.
Authority: Lucas / Janitor. Nothing was pushed, commented, merged or certified.

## 1. Receipts

| Receipt | Result |
| --- | --- |
| SHA-256 manifests in PR | 75/75 entries OK (64 + 8 + 3) |
| Diablo rerun of submitted benchmark.py + judge.py (Linux, Py 3.13, NumPy 2.5.3, SciPy 1.18.1; theirs Windows, Py 3.14, NumPy 2.5.4) | all 10 gate verdicts identical; q agrees to 4e-14 (out/06.txt) |
| Diablo evaluator (direct image sum, cut 3400, no Ewald) on the eight published case definitions | all 8 replayed; q agrees with stored to <= 1e-11 (out/x_*.json) |
| Diablo evaluator vs upstream check_minimum.py | value 1e-13, gradient 1e-12 relative (out/02.txt) |
| Omitted-force probes, mine vs theirs | dU/dd_w at eps=-/+0.001: +13.55571/-13.11567 vs +13.55572/-13.11568 (out/10.txt) |

## 2. State

| Question | Verdict |
| --- | --- |
| Replay: numbers | **PASS** |
| Replay: independence and evidence provenance | **PARTIAL** |
| Kinetic derivation | **PARTIAL** |
| Fixed-shear restriction as a solution of the 10-field model (reference potential + Einstein-Hilbert metric kinetics) | **FAIL** |
| Physical consistency of the compactification | **BLOCKED** |

Dispositions unchanged: PAN-DS-001 PARTIAL; matched physical integration BLOCKED; merge/publication NOT AUTHORIZED.

## 3. Independence and exposure

- Predictions frozen 2026-12-26T17:04:48Z (00_blind_predictions.md, freeze.sha256), from issue text only. The issues already stated -15/-18, K and the five failures, so those are re-derivations.
- Then read the pinned upstream. pot.py is my own summation but a transcription of upstream formulas: not clean-room.
- Own cases preregistered 17:12:02Z. Code and results hashed 17:32:30Z (freeze2.sha256) before opening #354.
- Before opening #354 I received a relayed status note naming Gobiru predictions as present; it carried no conclusions.
- Codex, Gobiru, Val and I all rest on the same upstream potential. Agreement says nothing about whether that potential is right.
- Timestamps are my own workspace clock, not an external witness.

## 4. Replay findings

**4.1 The raw energy FAIL is real as recorded, but its outcome is noise-dominated.** Defect / loss, gate 1%:

| Case | Recorded | Their code, my rerun | My evaluator |
| --- | --- | --- | --- |
| slow_amplitude | 0.52% | 0.54% | 0.14% |
| slow_half | **1.48%** | **1.42%** | 0.88% |
| slow_velocity | 0.20% | 0.22% | 0.11% |
| mixed_coarse | **1.24%** | **1.54%** | 0.63% |
| mixed_medium | **1.16%** | **1.44%** | 0.82% |
| mixed_tight | **1.40%** | **1.37%** | 0.78% |
| mixed_algebraic | **1.54%** | **1.35%** | 0.72% |
| stationary | not scored | **100%** | **274%** |

Losses are 1e-9 (stationary ~1e-12); the energy noise is 5e-12 to 1e-11. judge.py scores any loss above 1e-12, so the stationary case flips in or out on rounding. Keep the original five-case FAIL. Do not read it as physics, and do not treat the compensated PASS as replacing it: it integrates the gradient, a different observable. A future gate needs a noise-aware floor, set before the run.

**4.2 Coarse velocity stress FAIL reproduces**, at 0.82% over on my rerun against 1.33% recorded.

**4.3 Provenance gaps**
- PRE-RUN-SHA256SUMS covers only Gobiru's preregistration, VAL-GATES.md and INPUTS.json. It does not cover judge.py, reference.py, benchmark.py or the INPUTS-JACOBIAN.json used for the final run.
- After the two timeouts, solver tolerances were loosened (atol up to 200x) and a slow Radau setting added. The change is disclosed in the input files; the final settings were not pre-frozen.
- judge.py applies numeric thresholds in linear_and_initial_data (error < 1% of seed; halving ratio 2.5 to 5.5) that I did not find in VAL-GATES.md.
- One commit holds everything (11:06:47 CST), so "predicted before run" cannot be verified from git.
- 13 relative links are broken (out/08.txt), including PAN-DS-001/arxiv/main.tex, which is cited for the kinetic convention and predicted masses.
- "Independent" RK45 and BDF runs share the evaluator, gradient and SciPy. They test integration only.
- Predicted masses and H* were quoted from earlier work, so matching them is a consistency check, not a blind prediction.
- I found no +/-0.001 rescaling probe (requested in #352) in the package. Mine are above.

**4.4 Reach of the trajectories.** The slow window tau=0.12 is about 1.1 radians of the slowest mode. It shows integration accuracy, not relaxation or "slow convergence" to the vacuum.

## 5. Omitted shear

With L -> e^eps L at fixed shears, the tree shear terms scale e^-15eps and winding e^-18eps (Einstein factor e^-7eps times L^-8 and L^-11). At the stationary point they cancel, so

dV/dd_w(eps) = V_d^tree(0) (e^-15eps - e^-18eps), about 3 eps V_d^tree(0).

Attempts to break it:
- **d_x, d_y have no winding term.** Their tree force is zero at the fit and stays zero along this path (~1e-19 in mine). The -15/-18 competition is a w-shear statement only. #353's wording should say so.
- Original vs rescaled shear: no difference on this path (U/X, V/Y, F/W are invariant).
- A fixed physical (not integer-label) winding cutoff would break homogeneity. The pinned sums use fixed image sets.
- The probe is not a trajectory. It says nothing by itself about moving cases; section 7 does.

## 6. Kinetic derivation

Source: Einstein-Hilbert term on a fibre-independent left-invariant internal metric G = N^T diag(e^2q) N, reduced to 4D Einstein frame. This is my derivation; the pinned upstream repository supplies no homogeneous kinetic matrix.

K/M4^2 (quadratic form):  sum dq^2 + 1/2 (sum dq)^2 + 1/2 sum_k e^{2 Delta_k} dalpha_k^2,  d_k = alpha_k e^{Delta_k}
Delta = (q_U - q_X, q_V - q_Y, q_F - q_W).

- K_qs = 0 identically in original coordinates; K_qq = I + 1/2 11^T.
- Gamma^a_ij = 0 (checked symbolically). Nonzero: Gamma^a_ia = d_i Delta_a, and Gamma^i_aa.
- K^{alpha alpha} = 2 e^{-2 Delta} > 0.
- So **in this sector** a nonzero original-shear covector does give nonzero normal acceleration: a^a = -K^aa d_a V. The caution "do not infer acceleration from the covector" remains right for the full theory.
- Trace identity checked numerically on random data to 4e-11 (05_metric_toy.py).

**Not derived, and able to change the above:** kinetic energy of the minimised exact-flux mode lambda*(fields) (if lambda* depends on lengths or shears it adds velocity terms, possibly mixed); warp, lapse and shift constraints; gauge reduction; the other 18 off-diagonal metric components (assumed projected out); moving profiles. I did not read the manuscript (arXiv fetch was rate limited twice).

## 7. Physical consistency: counterexample on the reference potential

The restricted system has a positive Hessian at the vacuum, but its moving solutions do not solve the shear equations.
- d^2V/dalpha dq is nonzero at the vacuum (row norms in my units x 1.2e-3, y 6.9e-2, w 4.57; out/03.txt), so a moving length sources shear at first order.
- Case slow_amplitude: required normal acceleration is 16 to 20 times the retained tangential acceleration (out/08.txt).
- **The effect on the path is nonetheless small**, because the shear modes are stiff: m/H = 3792, 3836, 3881, against 9.55 retained. Ten-field integration from the same data moves d_w by 5.4e-9 and the lengths by 7e-9, against an 8e-6 signal.
- Restricted m/H (9.5545 first) vs ten-field (9.5467 first): under 0.1% difference.

So: **not an exact truncation; numerically a close approximation in the tested window, within this metric-only model.** The size of the error is a model statement until section 6's missing terms are supplied.

Toy (not physics, 05_metric_toy.py): the same force structure with shear curvature +400 gives a stable restricted path that the full system leaves slightly; with curvature -1 the restricted path looks fine while the full system runs away.

## 8. Required before any upgrade
1. Kinetic term of lambda*(fields) from the source action.
2. Warp/constraint reduction, or a stated bound on it.
3. A frozen noise floor for the energy gate, then a fresh run.
4. Repair package links; add the rescaling probes; hash judge and solver code in the pre-run manifest, committed before the run.
5. Say "w-shear" for the -15/-18 cancellation.

## 9. Negative results and deviations on my side
- My own eight longer cases (amp 1e-3, 2/H0) were abandoned as too slow; only stationary C1 finished. No claim rests on C2-C8.
- The slow-case replay stalled twice at tight tolerance (kept: attempt logs). Final slow runs use DOP853 with step cap 4e-4 in tau, not their Radau.
- Prediction scorecard: rescaling held (sharpened to w only); K_qs=0 and Gamma=0 held in the metric sector; counterexample held; energy-failure cause mostly held (round-off noise against a tiny loss).

## 10. Story
The reference numbers are solid: a different winding sum lands on the same trajectories. The bridge is not: holding the shears fixed is an assumption, not a solution. It costs little in this window because the shears are stiff, and the terms that would settle it for the real theory are still missing.

## Reproduce
Order: 02_checks, 03_linear, 05_metric_toy, 07_exact_replay (needs out/zstar.npy), 06, 08, 10, 11_ledger. Paths assume /home/claude/audit, /home/claude/gbdl/ds-frontier and /home/claude/rerun (copy of the PR folder with upstream cloned into PAN-DS-001/upstream).
