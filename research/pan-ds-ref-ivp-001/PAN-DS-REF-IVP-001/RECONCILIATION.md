# PAN-DS-REF-IVP-001 · Bounded reference dynamics

## Receipts

| Record | Evidence |
| --- | --- |
| Acceptance and independent derivation | [Val's gates](VAL-GATES.md) and [Gobiru's preregistration](GOBIRU-PREREGISTRATION.md) were written independently and [hashed before the first solver run](PRE-RUN-SHA256SUMS). [Val's run review](VAL-REVIEW.md) verifies the frozen gates and selected pinned-evaluator checkpoints. [Val's slow-case addendum](VAL-SLOW-ADDENDUM.md) closes the convergence item left open in that review. [Gobiru's independent comparison](GOBIRU-REVIEW.md) reconstructs the analytic predictions from the stored trajectories. |
| Completed run | [Inputs, pinned source and code digests](runs/003/run-inputs.json) · [Static and gradient diagnostics](runs/003/static-and-gradient.json) · [Trajectory summary](runs/003/summary.json) · [Raw gate verdicts](runs/003/gate-results.json) · [Reconciled gates](RECONCILED-GATES.json) · [Package checksums](SHA256SUMS) |
| Preserved attempts | [Run 001 log](receipts/benchmark_001.log) · [Run 002 log](receipts/benchmark_002.log) · [Completed run 003 resource receipt](receipts/benchmark_003.json). The attempt directories retain their available trajectories, inputs and source snapshots. |
| Prior authority and provenance | [PAN-DS-001 certification](../PAN-DS-001/reconciliation/CERTIFICATION.md) · [Feasibility audit](../PAN-DS-DYNAMICS-001/FEASIBILITY.md) · [Pinned upstream](https://github.com/gbdl/ds-frontier/tree/17e778f1a80e3e3f0ec495c77283360f00e2feb4) |

## State

**PROPOSED reference benchmark.** The seven-length reference calculation completed all eight trajectory cases in run 003. Its scope is a scalar-only, spatially flat FLRW model at fixed original shears, fixed wall amplitude and fixed flux, with the leading seven-length kinetic block. The raw small-loss energy accuracy qualification and the coarse-step stress result are retained. The omitted-force audit is partial because the source does not supply the full constrained acceleration. 

PAN-DS-001 retains its certified **PARTIAL** disposition. Matched compactification integration remains **BLOCKED**. The trajectories describe the specified reference truncation. Merge and publication remain unauthorized.

## Equations, units and implementation

Let \(q_i=\log(L_i/L_{i,\mathrm{ref}})\) for the seven lengths in the pinned evaluator's \(\ell_{11}\) convention, \(G=K/M_4^2=I_7+\mathbf1\mathbf1^T/2\), \(\tau=H_*(t-t_0)\), \(p=q'\), \(h=H/H_*\), and \(N=\log(a/a_0)\). Here \(H_*^2=V_*/(3M_4^2)\) at the refined restricted stationary point. In these units \(U=V_{\mathrm{ref}}/(M_4^2H_*^2)\), \(T=p^TGp/2\), and \(E=T+U\). Primes denote \(d/d\tau\).

$$
q'=p,\quad p'=-3hp-G^{-1}\nabla U,\quad
N'=h,\quad h'=-T,\quad 3h^2-E=0,\quad E'=-6hT .
$$

The evolved-\(h\) runs initialize with the positive Friedmann root and evolve without projection. The independent run uses RK45 and the algebraic expanding root for the RHS, while accumulating a Raychaudhuri shadow variable. It shares the pinned evaluator, coordinate map, and normalization with the other methods. Separate sampled quadrature checks the energy and Raychaudhuri identities.

The adapter compiles only the named static functions from the byte-verified pinned code. The first published resummation uses split 1.7 and exponent cutoff 65, with 29,424 direct and 3,467 dual images and fixed support. The run refines the unrounded archived point on the fixed-original-shear slice. In evaluator coordinates the three rescaled shears vary with \(U_{\rm length}/X\), \(V_{\rm length}/Y\) and \(F/W\). The gradient uses the full chain rule, and the Hessian includes the second derivative of this coordinate map contracted with the evaluator gradient. The finite-difference check differentiates the restricted scalar potential independently in all seven coordinate directions. The results apply to this evaluated winding sum and finite domain.

The input seed is 12262026 and the declared log-displacement guard is \(10^{-3}\). The slow probes cover \(0\le\tau\le0.12\); the mixed probes cover \(0\le\tau\le0.012\) with 17.48 common-mesh samples per fastest linear period. Each trajectory carries its actual input state, 257 sampled states, accepted-step times, tolerances and cumulative diagnostics. The slow runs use Radau with a near-vacuum Jacobian for Newton iterations; the polynomial is not substituted for the pinned RHS. The mixed runs use DOP853 for the tolerance ladder and RK45 for the independent algebraic comparison.

## Results and negative evidence

| Test | Result |
| --- | --- |
| Stationary de Sitter | \(V_*/M_4^4=7.0187996\times10^{-35}\), \(H_*/M_4=4.8369411\times10^{-18}\). Actual-gradient run has maximum \(\|\delta q\|_\infty=7.00\times10^{-15}\), \(\|p\|_\infty=7.17\times10^{-13}\), and \(|N-\tau|\le6.94\times10^{-18}\). |
| Kinetic positivity and derivative check | Metric eigenvalues \(1\) sixfold and \(4.5\). Rest-point force dual norm \(1.34\times10^{-10}\). All seven generalized masses are positive and underdamped. Maximum relative frequency change between the two stencils is \(5.78\times10^{-10}\), with a \(2.45\times10^{-6}\) maximum relative difference from the quoted prior ratios. |
| Expanding constraint | Maximum normalized Friedmann residual in the independently evolved-\(h\) trajectories is \(5.90\times10^{-12}\), against the \(10^{-7}\) gate. All cases stay on the expanding branch. |
| Linear response and initial data | The slow displacement agrees with the damped linear prediction to \(2.78\times10^{-10}\) in field sup norm. Halving the seed reduces the absolute nonlinear field correction by a factor 4.0006 and the expansion response by 4.0034. A separate zero-displacement, nonzero-velocity seed also passes the linear check. |
| Refinement and independent stepping | Nominal and refined mixed runs pass per-component comparison against RK45 with algebraic \(h\). The largest velocity error is 0.406 and 0.389 times their allowed values, respectively. The deliberately coarse stress case exceeds its velocity allowance by 1.33%; it is retained. |
| Independent stationary and slow comparisons | The saved DOP853 and Radau stationary trajectories agree to an \(8.39\times10^{-11}\) velocity difference. Full-amplitude, half-amplitude and velocity seeds each pass the same-initial-data comparison between nominal/refined Radau and independently formulated BDF with the algebraic Friedmann root. Their largest gate fractions are 1.42%, 6.15% and 15.98%. [Amplitude and half-amplitude](runs/003/slow-refinement.json) · [Velocity-only retry](runs/003/slow-refinement-velocity.json) |
| Absolute energy and Hubble balances | The largest direct energy recomputation defect is \(1.77\times10^{-11}\) in scaled energy and the largest upward excursion from a running minimum is \(2.00\times10^{-11}\). The largest independently recomputed Hubble identity defect is \(2.62\times10^{-12}\). These pass the absolute balance and monotonicity allowances. |
| Raw small-loss precision | Direct vacuum-sized energy subtraction misses Val's separate 1% fractional-loss condition for the slow half-amplitude case and four mixed cases. Raw relative defects are 1.16–1.54%. The original gate verdict is retained. A [configuration-space quadrature](runs/003/compensated-energy.json) reconstructs the potential difference along the straight path from the stationary point, using the pinned gradient and two- and four-node estimates. On the same five trajectories its largest balance defect is 0.072% of the loss. |
| Omitted fields | The original-shear force components are resolved in moving reference cases. At the slow-amplitude midpoint the scaled \(\gamma\) force is 0.23642, with a \(1.72\times10^{-6}\) stencil uncertainty indicator in that coordinate. At the mixed-tight midpoint it is −0.05379. The wall force vanishes at \(b=0\) by evenness, and the leading-flat angles have zero potential derivative in this evaluator. The full inverse kinetic metric and connection are needed to turn these force covectors into normal accelerations. |

Gobiru's separate synthetic cross-field counterexample yields \(\chi''(0)=-0.0005\) for \(x_0=0.001\). The measured \(\chi/\tau^2\) values \(-0.000247515\), \(-0.000248754\), and \(-0.000249376\) converge toward the predicted \(-0.00025\) under time refinement. This is a two-scalar counterexample to inferring a consistent truncation from a good restricted fixed point. It supplies no kinetic block for the pinned compactification.

Run 001 reached its 220-second wall limit after saving its stationary trajectory. Run 002 used finite-difference Jacobians in the implicit slow solver and reached its 300-second limit after saving the four slow trajectories and the coarse mixed case. Run 003 kept the evaluator, intervals, initial case definitions and preregistered gates, supplying the near-vacuum Jacobian only to aid implicit convergence. It finished in 102.63 seconds with peak job commit 829.4 MB. Its watchdog allowed 290 seconds, 2 GiB of job memory and a 512 MiB workspace-drive free-space drop. No dependencies were installed.

The first post-run slow-refinement bundle reached its separate 120-second cap after the two amplitude cases. The velocity-only retry finished in 39.05 seconds with tighter tolerances and a smaller step cap than the nominal run. Both work logs and their distinct configurations are retained. [First refinement receipt](receipts/slow_refinement_003.json) · [Velocity retry receipt](receipts/slow_velocity_retry.json)
