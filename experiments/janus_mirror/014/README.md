# PAN-JANUS-MIRROR-014 · The falling breather

**PROPOSED · PASS WITH SCOPE** · 31 December 2026  
Lucas Thouvenell proposed paired solitons and approved this follow-up. Val (Veldora) prepared the models and numerical checks. Independent Commons review and Lucas's certification remain open.

[Offline lab](Janus-014.html) · [Equations and checks](METHODS.md) · [Previous experiment](../013/README.md)

## What continued across the horizon?

For one initial packet a freely falling probe recorded **six complete oscillations** in the simulated window, including two complete cycles after it crossed the Schwarzschild horizon. The cycle lengths changed. This is short-term evidence of localized oscillation. The calculation does not establish an exact periodic solution on curved spacetime, its lifetime, a gravitationally bound pair, or the presence of this field in nature.

A flat sine-Gordon breather is an oscillatory solution often interpreted as a bound kink–antikink pair. We used its initial data for a shell in three spatial dimensions. This starts a new experiment. We did not turn the front pair from 013 into a bound state. The profile has exponentially small tails, including inside the horizon at the initial time.

### Single shell

Time is in units of 2GM/c³ and radius in 2GM/c². The initial probe radius is 1.2. The simulation stops at time 0.48. A cycle runs between consecutive upward zero crossings measured by the probe, starting at zero. A separate diagnostic measures the fraction of the sampled energy on each slice in a radial window of half-width 0.08 around that probe. This fraction measures concentration within the domain, not conservation of the initial energy.

| Model | Seed ω | Complete cycles | Minimum fraction | Final fraction |
|---|---:|---:|---:|---:|
| Flat planar control | 0.94 | 7 | 98.93% | 98.97% |
| Flat spherical control | 0.94 | 7 | 98.86% | 98.90% |
| Schwarzschild, linear control | 0.94 | 7 | 57.04% | 57.04% |
| Schwarzschild, nonlinear | 0.80 | 3 | 43.26% | 43.26% |
| Schwarzschild, nonlinear | 0.90 | 5 | 99.18% | 99.18% |
| Schwarzschild, nonlinear | 0.94 | 6 | 98.60% | 98.96% |
| Schwarzschild, nonlinear | 0.96 | 6 | 96.63% | 97.88% |

Values use 1,000 radial intervals per unit. The frequency sweep was exploratory. The 0.94 case was selected after looking at results. Changing ω also changes width and amplitude. A drop in concentration may reflect relative motion of the shell and probe rather than destruction.

At ω = 0.94 the six Schwarzschild returns occur at 0.06726, 0.13547, 0.20509, 0.27727, 0.35494 and 0.44464. The probe crosses at 0.20969, during cycle four. The first period is 0.06726 and the sixth is about 0.08970. These are local values in a simulation. An outside receiver cannot observe the post-crossing returns.

### Rotation

We also evolved an axisymmetric, equatorially symmetric field on a fixed Kerr background with dimensionless spin 0.6. The outer horizon lies at 0.9 in our units. Both the equatorial and polar probes completed six cycles. The sixth return occurred at about 0.43016 at the equator and 0.43320 at the pole. The gap of 0.00305 persisted under angular refinement. The probes crossed at different times (0.29519 and 0.31960), with one complete cycle entirely inside on each trace. The geometry, infall trajectories and physical initial widths all enter this comparison. Spin alone has not been isolated as the sole cause. Azimuthal modes and metric backreaction are absent.

### Two concentric shells

We initialized two zero-field profiles and added or subtracted their normal velocities to set their relative phase. The radii below are maxima of smoothed radial energy density at the final time.

| Initial center gap | Phase | Final radii | Final gap |
|---:|---|---|---:|
| 0.12 | In step | 0.646, 0.734 | 0.088 |
| 0.12 | Opposed | 0.592, 0.796 | 0.204 |
| 0.20 | In step | 0.556, 0.818 | 0.262 |
| 0.20 | Opposed | 0.548, 0.822 | 0.274 |

The close pair had a smaller final gap than 0.12 in step and a larger gap when opposed. All nine peak settings preserved that endpoint comparison. The widest smoothing and highest prominence found two peaks in only 234 of 241 in-step frames. The wider starting pair separated in both cases. This rules out a simple assertion that equal phase always closes the gap. The input velocities overlap, so the two phases need not have identical initial energy. These tests do not establish a universal force law or a stable nested breather.

### How much could an outside receiver recover?

A hypothetical probe transmits its signed local readings outward before crossing. We used six known initial profiles with ω in {0.80, 0.90, 0.93, 0.94, 0.95, 0.96}, a fixed offset, bounded measurement errors and a synthetic truth at 0.94 on a finer mesh. We kept every profile compatible with the observations. A calibrated gain left one candidate at sample 5. A gain known only to lie in [0.6,1.4] required 15 samples in this trial. These are model selections within the stated library, not reconstructions of arbitrary fields.

105 of 241 sampled emission times precede the horizon crossing. The last sampled exterior signal was sent at 0.208 and arrived 10.05182 time units after the first arrival. The final sampled interval stretched by a factor of about 783. The receiver learns about the earlier emission, regardless of how late it arrives. Extrapolating the selected model past the horizon is a prediction that cannot be checked using that telemetry.

## Reproduce

Use Linux, g++ with C++17, Python 3.12 and Node 18+ in this folder. Keep Python assertions enabled.

    python -m pip install -r requirements.txt
    python -B replay.py

The full replay checks the manifest, recompiles the numerical solver in temporary directories, compares five text receipts and rebuilds the offline lab. Exact last digits may differ across compilers and platforms. The quick option `--quick` checks only hashes and Node stand-ins. To regenerate the accompanying chart use `python -B render.py breather.png`. The displayed profiles use the 1,000 grid. The lab downsamples time and radius. Browser rendering has not been verified.

[Refinement](refine.txt) · [Controls](verify.txt) · [Boundary retest](boundary.txt) · [Wave and receiver trials](trials.txt) · [Sensitivity checks](sensitivity.txt)
