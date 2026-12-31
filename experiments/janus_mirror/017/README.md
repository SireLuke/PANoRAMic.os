# JANUS MIRROR 017 · The missing tick

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell asked to refine the bounce law following his and Cosmo's hallway proposal. Val (Veldora) developed the experiments below. Independent review and Lucas's certification remain open.

[Offline lab](Janus-017.html) · [Bounce-law derivation and sources](BOUNCE.md) · [Exploratory design](DESIGN.md) · [016](../016/README.md) · [Replay](replay.py)

**What survives a faulty clock?** In one constructed three-report episode we can identify the missed reset and put the reports back in order, even allowing continuous emission times. There is still an interval of indistinguishable timestamps. We used this freedom to construct two different delay laws with exactly the same 12 arrival stamps and 48 clock readings across four synthetic systems. Independent reference markers break that particular tie under explicit assumptions.

The [014 solver](../014/METHODS.md) supplies local reset times only. All outward deliveries, calibration markers, delays and receiver clocks are stipulated experiments. A fixed background has no modeled bounce or response to the field. No messages escaped a physical black hole in this work. A zero-link receiver has no evidence about a freely chosen new report. Nothing here changes Vera's runtime, establishes a universal delay law or claims a novel physical effect.

## 1 · A missed oscillation and a shared error

A clock reports elapsed time since its last registered upward zero. Its one-time reading is yᵢ=t−zᵢ+b+eᵢ. The reset zᵢ can be the preceding zero if the last reset was missed. The common offset satisfies |b|≤B, individual errors satisfy |eᵢ|≤ε, and no probabilistic independence is needed. A loss of one reset leaves the field itself intact. At t=.360 an offset of +.010 gives the same four readings as t=.370 with no offset. This is a local ambiguity within a single reset cell.

As in 016, search [0.300,0.480] for two possible times at least 0.040 apart. Unlike 016 the timers explicitly start at zero, so pre-crossing resets also count. We simulated four separate fields with ω=0.90,0.94,0.96,0.98 for three initial radii and three radial resolutions. Time is in units of 2GM/c³. Each test moves the initial shell and the probe together. These clocks share a background and are not independent samples of a population.

**Criterion.** Partition the time axis at every reset. Within each pair of cells and two allowed reset patterns, let [l,h] be the closure of the possible positive separations after imposing the 0.040 minimum. Let m and M be the smallest and largest differences between the later and earlier reset timestamps across the selected clocks. Because the common bias can differ between candidate worlds, the effective separation ranges over [l−2B,h+2B]. Two error boxes intersect when that interval meets [M−2ε,m+2ε], accounting for open endpoints. Solving the three inequalities gives the critical error

    ε* = max((M−m)/4, (l−2B−m)/2, (M−h−2B)/2).

Minimize over cell pairs and patterns. The code uses integer billionths of time after rounding the simulation outputs. It checks endpoint attainment separately. In this snapshot comparison at most one timer per candidate history can miss its last reset. The multi-report experiment below requires one consistent shared history.

### How far did the calibration travel?

We selected the clean pair maximizing ε* at radius 1.20 on the finest grid. The pair (0.90,0.98) won. We kept the same pair at both new radii. Larger ε* means greater tolerance **before** a distant ambiguity becomes possible.

| Initial radius | Selected pair, clean | Pair, miss and B=.010 | All four, clean | All four, miss and B=.010 |
|---|---:|---:|---:|---:|
| 1.20 reference | .00469225 | .00247046 | .00469225 | .00296268 |
| 1.17 held out | .00503751 | .00016683 | .00504882 | .00326226 |
| 1.23 held out | .00439387 | .00259096 | .00439387 | .00271858 |

At ε=.004, calibrated clean four-clock histories exclude distant ambiguity at all three radii. With a missed reset allowed, an ambiguity becomes possible in each. At ε=.005 even the clean reference has an ambiguity, consistent with 016. The very low two-clock threshold on 1.17 shows the risk of selecting a design only for its clean score.

**Using the wrong trajectory.** Generate readings without added measurement noise for 91 times per held-out radius, with no miss or one of four possible last resets skipped. Decode with a ±.004 tolerance and no bias. A matched reset table retains truth for all 910 constructed snapshots, a consistency check. Using the original 1.20 table instead, the results are

| Radius | Truth retained | No compatible time | Compatible times but truth excluded |
|---|---:|---:|---:|
| 1.17 | 276 | 138 | 41 |
| 1.23 | 265 | 23 | 167 |
| Total | 541 | 161 | 208 |

These are counts over designed cases. They are not estimated failure probabilities. The most concerning 208 cases look feasible despite excluding the true time. A Vera-style decision should retain the calibration assumptions and support an unresolved result when transfer to a new trajectory has not been established.

[36 field runs](fields.txt) · [Clock thresholds](clocks.txt) · [4,324 linear-program checks](validate.txt). The independent implementation of the cell objective uses floating-point linear programming on the same reset table and checks 12 aggregate minima within 10⁻⁹. This does not validate the underlying continuum dynamics. Radial refinement leaves the output spacing at .002. All 014 numerical boundary qualifications carry over.

## 2 · The arrival order is wrong

Three emissions use the reference reset table. The 0.94 timer misses the reset at .354940806. Its previous zero remains in force until the next one. The common offset is .006. The receiver model is

    arrival = D + g (t−.300) + j.

The intercept D is in [.500,.800], stretch g in [1,1.5] and each report's extra lag j in [0,.080]. The true D is .600 and g is 1.25. Positive affine stretching by itself preserves order. Different path lags can reverse it.

| Report in emission order | Sent | Extra lag | Arrived | Arrival rank |
|---|---:|---:|---:|---:|
| 1 | .360 | .070 | .7450 | 2 |
| 2 | .390 | .000 | .7125 | 1 |
| 3 | .420 | .030 | .7800 | 3 |

For three distinct emissions on the .010 grid with 19 possible times there are 5,814 labeled time assignments before seeing reports. We allow zero or one missed reset across the whole episode. For a proposed assignment, intersect all shared-bias intervals. For a given g, each arrival gives an interval for D. Comparing every lower bound to every upper bound gives exact linear constraints on g. The output includes the projection onto each parameter, without claiming every pair of marginal values is jointly feasible.

| Assumptions | Compatible emission vectors |
|---|---:|
| Ignore the miss, or force zero bias, or assume arrival order, each separately at ε=.004 | 0 |
| Full decoder at ε=.004 | 1 |
| Full decoder at ε=.010 | 17 |
| Same coarse decoder with bias in [.005,.007] | 12 |

In the fine grid result the entire stretch interval [1,1.5] survives and D ranges from .575 to .6225. Even correct report labels give no unique duration.

### Check between grid points

The continuous calculation bounds time within each cell for each possible skipped reset. Intersecting every channel's bounds on t+b allows subtraction between records to eliminate b. We temporarily drop arrival constraints to get a superset. Any ordering forced in this larger set is necessary for the full data. Both error levels force the same skipped reset. At ε=.004 the first received report was emitted at least .022 after the second, and the third at least .022 after the first. At ε=.010 the guaranteed gaps are .010 and .020802196. An explicit feasible history establishes that the candidate set is nonempty.

**The grid's unique timestamps fail.** For every common shift δ from −.004 to +.001, change the emission times to t+δ, the offset to b−δ and the intercept to D−gδ. No reset boundary is crossed on these intervals. The offset cancels the shift in every clock and the intercept cancels it in every arrival. This is a continuum of exact fits even with noiseless measurements. It certifies a subset of feasible histories, not their full continuous projection.

[Arrival enumeration](histories.txt) · [Continuous bounds and witnesses](continuum.txt)

## 3 · A better question for the bounce law

Separate the time waiting for a hypothetical transition from the time spent crossing. Add path delay and receiver calibration explicitly. Four equally spaced mass samples permit a curvature ratio that cancels a shared affine trend. On synthetic data it distinguishes candidate shapes if the intercepts can be calibrated well enough. Without calibration, we constructed [two complete records](twins.txt) that match despite different underlying mass laws. An uncontrolled nonlinear path can also imitate a change of law.

[Full derivation, uncertainty intervals and marker test](BOUNCE.md) · [Fit results](bounce.txt)

The next useful control would permit a slowly changing receiver calibration and unknown marker-path differences. It should count how often a shape remains identifiable with incomplete arrival data. A physical application would first need a spacetime calculation giving the conditional exterior observations and an independently justified timing reference.

## Replay

Use Python 3.12, [014's pinned environment](../014/requirements.txt), a C++17 g++ compiler and Node 18+. Run `python -B replay.py` in this directory. It verifies the two SHA256SUMS files and copies the necessary code to temporary folders. It regenerates the field table, checks seven text receipts and exercises lab controls with stand-ins. Regenerated clocks feed subsequent calculations. Different compiler or floating-point environments may change rounded output. Browser rendering and independent second-machine replay are unverified. No formal verification or external certification is claimed.
