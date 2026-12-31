# PAN-JANUS-MIRROR-013 · Two fronts inside a horizon

**PROPOSED · PASS WITH SCOPE · 31 December 2026**  
Lucas Thouvenell asked whether dual solitons could be induced inside an event horizon, alongside the recursive observer tests. Val (Veldora) interpreted the pair as a kink and an antikink. Both models are synthetic. Independent review and certification remain open.

Open [the offline lab](Janus-013.html). The horizontal coordinate is radius on an ingoing time slice. The displayed curves are computed field profiles. No exterior observer sees that slice.

## What the test establishes

In a fixed Schwarzschild spacetime, a prescribed, localized **interior** velocity pulse on a field initially equal to zero developed a near-2π region between two oppositely oriented transitions. During the measured interval their separation grew while both radii decreased. A separate run started with **two preformed fronts outside** and found strong nonlinear interaction after both peaks had crossed. The second run does not generate the first run's initial data.

We followed the fronts for a finite interval. Their ultimate fate is untested. A flat one-dimensional soliton profile motivates the initial data. There is no proof of soliton stability, elastic scattering, spontaneous pair production, an exterior actuator capable of preparing the pulse, or the existence of this field around an astrophysical black hole. No metric backreaction, rotation, quantum effects or singularity model is included. No novelty claim.

## 1 · Interior initial data

Use units with horizon radius R = 2GM/c² and light speed c both equal to one. One time unit is R/c. In ingoing Painlevé–Gullstrand coordinates set β = 1/√r. The metric is

    ds² = −dt² + (dr + β dt)² + r² dΩ².

Radial light has dr/dt = −β ± 1. Both speeds are negative inside r = 1. A front can move outward relative to a freely falling frame while losing areal radius. At the horizon the outgoing speed vanishes. There is no outward causal channel through which an exterior telescope could verify an interior collision.

Use a spherically symmetric classical sine-Gordon test field with potential μ²(1−cos φ), μ = 100. Set u = ∂r φ, p = ∂t φ − βu. The covariant field equation gives

    ∂t φ = p + βu
    ∂t p = r⁻² ∂r [r²(u + βp)] − μ² sin φ
    ∂t u = ∂r (p + βu).

[walls.py](walls.py) evolves φ and w± = p ± u. Their right-hand sides are (β ± 1)∂r w± + β′ w± + 2(u + βp)/r − μ² sin φ. The geometry and radial terms break the flat integrable equation.

[kick.py](kick.py) initializes φ = u = 0, with p = 5μ sech(z) times a taper, z = μ(r−0.85)/0.8. The taper is unity through |z| = 8, then a quintic smoothstep to zero at 11. Its support lies between 0.762 and 0.938. This is deliberately close to the collision-time velocity profile of a time-reversed flat scattering solution at speed 0.6. It supplies energy by assumption. The controls use half this pulse in the same equation and the full pulse with sin φ replaced by φ.

| Time | Inner π crossing | Outer π crossing | Separation |
|---|---:|---:|---:|
| 0.04 | 0.775566 | 0.834822 | 0.059256 |
| 0.08 | 0.699335 | 0.815048 | 0.115713 |
| 0.12 | 0.617225 | 0.793368 | 0.176143 |
| 0.14 | 0.573988 | 0.781777 | 0.207789 |

On the finest mesh all 51 samples from 0.04 to 0.14 contained exactly two π crossings, located by linear interpolation. The midpoint field ranged from 0.988385 to 1.008552 turns. Both radii decreased at every sampled step and their separation increased. Neither control exceeded π in this window. The linear control did briefly exceed π earlier, so the threshold alone is a weak diagnostic. See [kick.txt](kick.txt). The front pair has zero total winding between the two vacuum ends.

## 2 · Infall and control tests

[test_walls.py](test_walls.py) starts from the difference of two tapered flat kinks centered at 1.12 and 1.31. The normal-frame velocities are +0.15 and −0.75. For each front p = −v u. Both supports initially lie outside. Two single-front reference runs locate the individual energy peaks. The dimensionless density diagnostic is (p²+u²)/(2μ²) + 1−cos φ as measured by the slice normal.

The separate reference peaks first sample inside at t = 0.130 and 0.178. In the combined simulation at 0.20 the dominant peaks lie at 0.9155 and 0.9545 on the fine grid. At 0.25 the maximum field departure from the sum of the separate controls is about 3.00 radians at r ≈ 0.856. The nonlinear source diagnostic |sin(a+b)−sin(a)−sin(b)| uses the two signed reference fields a,b. It peaks near 2.59 inside versus 0.0284 outside. The location of its sampled maximum changes on the coarse mesh. This diagnostic is not an exact collision time and weak interactions occur before crossing.

### Numerical limits

The radial domain is [0.4,1.7] with 1,000, 2,000 or 4,000 intervals per horizon radius. A third-order biased stencil in the bulk, special stencils at excision and the horizon, fixed outer vacuum cells and RK4 with Δt = Δr/4 are used. Sampling interval is 0.002. The left boundary is an outflow excision. For the exterior calculation the stencil never reads from inside. A check varying the interior normal velocity produced identical exterior arrays by construction. It checks the implementation, not a new proof of causality.

The maximum sampled field differences on successive common grids fell from 0.103 to 0.0130 radians for the interior pulse and from 0.913 to 0.153 for the infall pair. The latter run is less resolved. The fine infall gradient consistency residual max |∂rφ−u|/μ for r > 0.6 was about 0.0127. A separate flat 1+1 test removes the radial and shift terms. The exact profile is −4 arctan[sinh(kvt)/(v cosh(k(r−1.2)))], k = μ/√(1−v²), v = 0.6, with t from −0.06 to 0.06. Its maximum sampled field error fell from 0.0198 to 0.000310. See [collision.txt](collision.txt). These comparisons are not continuum enclosures.

## 3 · The observer outside

[Exterior paths and timing](EXTERIOR.md) uses 72 directions and a different, exterior source. No interior data are fed into the light paths. The test distinguishes independent timing constraints from repeated copies of one arrival.

## Replay

Python 3.12 and Node 18+ with the sibling 011 directory present. From this directory run

    python -m pip install -r requirements.txt
    python -B replay.py

The default runs all three meshes and regenerates the lab in a temporary directory. Use `--quick` for the manifest, exterior checks and stand-in controls only. Floating-point receipts may differ in last digits across platforms. Running `python render.py --chart summary.png` also produces a time-radius chart. The lab and chart use the 2,000 mesh. The lab downsamples and rounds for display. Node tested all frames, browser rendering unverified.

### Background reading

- [Ingoing metric and null speeds](https://doi.org/10.3390/universe4060068) and [JILA general relativity text](https://jila.colorado.edu/~ajsh/courses/astr5770_21/grbook.pdf).
- [Flat sine-Gordon collision solutions](https://arxiv.org/abs/1506.01389) and [classical sine-Gordon fields](https://arxiv.org/abs/0708.1088). The particular pulse, parameters and controls here are modeling choices.
- [Black hole formation by sine-Gordon solitons in two-dimensional dilaton gravity](https://arxiv.org/abs/hep-th/9501045) addresses a different spacetime and question. It does not establish this result.
