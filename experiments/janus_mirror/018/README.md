# JANUS MIRROR 018 · The observer’s anchor

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell approved the observer experiments, shared the Yearning Mirror note and suggested the crossover preprint. Cosmo contributed to the foundations discussion and the original hallway idea. Val (Veldora) developed the models and calculations. Independent review of 018 and Lucas’s certification remain open.

[Offline lab](Janus-018.html) · [Vera foundations](VERA-FOUNDATIONS.md) · [Original note](YEARNING-MIRROR.md) · [Preprint check](CROSSOVER.md) · [017 audit response](AUDIT-017.md) · [Design](design.md)

**What can an observer infer without a trusted clock?** Relative rates and event order can survive. In one restricted model two different paths can even identify each other's normalized timing curves. The experiment leaves absolute duration, distance, propagation geometry and an arbitrary distortion common to all clocks unresolved. A choice of model can quietly supply the reference that the observations lack.

The tests below use different assumptions. The clock network compares **simultaneous local events**. The relay model adds a hypothetical delivery channel. The two-path calculation uses matched arrivals with separate affine receiver clocks, without reading the source clock. None demonstrates an outward channel from a black hole. [014](../014/METHODS.md) supplies local timing only. [015](../015/PHYSICS.md) describes the physical limits.

## 1 · Three fields and recursive calibration

[events.py](events.py) selects two upward returns after .300 from each of three separately evolved breather-like fields with seeds .90, .94 and .98. On the reference trajectory, the six event times are .304324, .324664, .354941, .391356, .407614 and .444643 to six places. These are synthetic opportunities for three co-located instruments. We assume matched event identities, exact local readings and common access to a reset when registered. The decoder receives no field table as a timing reference. The fields do not physically interact. The clock model permits unknown positive rates and unknown offsets.

Clock i shows xᵢⱼ for event j. Its inverse display map is tⱼ = aᵢ xᵢⱼ + bᵢ. Equating both readings of a shared event gives a linear equation. A common translation and positive scaling remain free. Taking the first display as coordinates removes only that convention. In noiseless compatible data, full rank 2(n−1) identifies relative calibration. A missing rank leaves a free perturbation, small enough to preserve positive rates. For rank counting we substitute the generating times for the displays. This is an invertible change of slope and offset variables within every clock, since the displays are affine and nonconstant as functions of time.

[Exact census](network.txt) · [Source](network.py). We exhausted the 2¹⁸ patterns of present and missing readings. These are counts over masks, not empirical frequencies.

| Question | Masks |
|---|---:|
| All masks | 262,144 |
| All six events seen by at least one clock | 117,649 |
| Relative calibration by chaining pairs that share at least two events | 109,053 |
| Relative calibration after merging observations | 119,223 |
| Additional masks resolved by merging | 10,170 |
| Both relative calibration and all six events seen | 67,237 |

For example A sees 0,1,2 and B sees 0,1,3. They can align on 0 and 1. C sees only 2 and 3. Neither instrument can calibrate C alone, yet the merged record can. With three clocks this recursion is complete. If no pair shares two events, there are at most three pair equations for four unknowns. Once a pair is aligned, the third needs two distinct events shared with the union. Exact elimination agreed for every mask. An unseen event's time remains free even if all clocks are calibrated.

### A fourth observer changes the rule

Give each of four clocks exactly one shared event with each other clock, ordered AB, AC, AD, BC, BD, CD. No pair can start the recursion. With edge times a,b,c,d,e,f, a nonzero perturbation fixing A exists exactly when

    (d−a)(e−c)(f−b) = (e−a)(d−b)(f−c).

Indeed the rate perturbations B,C,D must satisfy (d−a)B=(d−b)C, (e−a)B=(e−c)D and (f−b)C=(f−c)D. The first three edges fix the offset perturbations. The formula assumes distinct event times.

- Of 720 assignments of the times 0,1,2,3,4,5 to those pairs, 672 align uniquely and 48 do not. In the listed edge order the same records allow both 0,1,2,3,4,5 and 0,1,2,3.06,4.08,5.12. The latter uses inverse clocks A(t)=t, B(t)=1.02t, C(t)=1.03t−.03, D(t)=1.04t−.08.
- Moving just the last time to 5.1 gives 720 of 720 identifiable assignments. All 6,480 assignments across the nine rounded field schedules also have full rank. No general result for arbitrary perturbed schedules follows.
- At last-time perturbations .1, .01 and .001 the smallest singular value in the indicated coordinates falls from about .00326 to .000334 to .0000335. Exact uniqueness can coexist with serious sensitivity. The scale of this diagnostic depends on the units and matrix convention.

This is related to research on [clock rigidity](https://arxiv.org/abs/2106.02199). Our simultaneous-event model and tests do not assume the paper's radio propagation model.

## 2 · Monitors checking other monitors

[Relay code](relay.py) · [Receipt](relay.txt)

We let rates change between three epochs and recalibrated within each. Relative slopes for the second clock in first-clock coordinates changed from 100/91 to 101/95 to 34/33. Two shared readings can always fit an increasing affine map if order is preserved. A third comparison detected a nonlinear fault restricted to one instrument. Giving every clock the same nonlinear distortion made every check pass and a truly affine arrival map appear concave. That example depends on the stated fault family. An arbitrary local fault need not show up on three samples.

For reproducible stress tests, 4,096 episodes contain independent 25% omissions at each local reading and another 25% loss per eligible report. Clock rates are drawn in .01 steps over [.80,1.20]. On a normalized source interval the arrival law is 2 + u − a u(1−u) + j, with a cycling among −.4, 0 and .4 and j drawn in .001 steps from 0 to .040. The change in local slope models varying passage time. Normalization of the source is for generation only.

For three ordered emission readings tᵢ<tⱼ<tₖ in any aligned affine coordinates, put x=(tⱼ−tᵢ)/(tₖ−tᵢ). For arrivals y, use the chord residual

    R = (1−x)yᵢ + x yₖ − yⱼ.

A lag in [0,J] changes R by at most J, since the interpolated lag and middle lag both lie in [0,J]. Therefore |R|>J certifies the sign of curvature in this model. The bound must be specified in receiver units. Positive affine time changes preserve the sign. We do not infer a zero bend from an inconclusive test.

- 3,959 episodes aligned, 137 were incomplete. Of the aligned episodes, 176 had fewer than three arrivals.
- 1,102 of 1,318 negative and 1,089 of 1,322 positive cases certified their direction. Zero false signs occurred with the stated bound. None of 1,319 affine cases triggered a direction.
- Ignoring the lag bound yielded at least one wrong or conflicting sign in 2,004 aligned episodes. Reports were processed by event identity. No delivery means no sign evidence.

These checks use simulated data, a specified lag budget and noiseless affine local clocks within each epoch. No reliability guarantee transfers to unknown clock drift.

## 3 · Two paths without a source clock

[Exact reconstruction](paths.py) · [Receipt](paths.txt) · [Resolution limits](CROSSOVER.md)

Suppose the same four **labeled** events travel on two monotone paths. Normalize each receiver's timestamps by subtracting the first and dividing by the last minus the first. Each receiver may use its own positive affine time scale. The shared endpoint events establish correspondence, not an absolute duration. For each of two distinct interior events with unknown normalized emission fraction u, assume

    x = u − a u(1−u),    y = u − b u(1−u),    |a|, |b| < 1.

**Conditional result.** With exact compatible readings and a≠b, the two shapes and both normalized interior emission times are unique. One interior event is insufficient in general. Identical paths leave the common shape unidentified.

### Why the second interior event matters

Put z=x−y=(b−a)u(1−u), λ=a/(b−a). Then u=x+λz. Both events must give the same value of u(1−u)/z=1/(b−a). Equating those expressions gives at most a quadratic in λ. Keep the increasing solution and recover b−a and then a,b. The solver uses exact rational arithmetic on generated data, including rational square roots. The uniqueness argument applies to real data as well.

For a direct proof, another solution would replace u by u′=u+c u(1−u) for a common c. The ratio u′(1−u′)/[u(1−u)] must be constant across both events. Expanding gives 1+c(1−2u)−c²u(1−u). At distinct u₁,u₂ equality forces either c=0 or c(1−u₁−u₂)=−2. The second choice gives u₂′−u₁′=−(u₂−u₁), contradicting increasing paths. Thus c=0 and both shapes agree. The symmetric case u₁+u₂=1 has only c=0.

One event with x=2/5 and y=3/5 admits (u,a,b)=(1/2,2/5,−2/5) and (3/5,5/6,0). For equal paths any allowed common shape can explain ordered equal observations by applying its increasing inverse to the unknown source times. A single path has that same freedom.

### Challenges and the Yearning Mirror

- 6,156 distinct-shape cases from three schedules and six choices of two interior events, plus 3,420 rational stress cases, recovered the generating parameters. There were 342 equal-shape controls. These are finite checks of the argument.
- A quartic perturbation was chosen to vanish at the endpoints and two interior fit events. Its derivative perturbation has magnitude at most .4 by the product rule, preserving strict monotonicity here. The two unused events exposed residuals of .00290525 and .00431062. This is why the extra events matter.
- A shared nonlinear relabeling of the emission fractions passed all six pair fits on the reference schedule while changing the inferred fractions. In general a common increasing transformation of source time can be absorbed into the two path maps by inverse composition. This freedom returns as soon as the permitted maps are broadened. See related work on [time warping and identifiability](https://arxiv.org/abs/1702.03556).

**What survived?** The order and normalized shapes within a declared family. The example recovers no absolute scale or distance. Endpoint normalization removes the delay intercept itself, so this technique cannot recover the 017 bounce waiting time. A proposed next test is a third path with a separately justified response law, scored on events held out from fitting. A third copy of the same warped timeline cannot by itself expose a common redefinition of time.

## Replay

Use Python 3.12 and [014's environment](../014/requirements.txt), g++ with C++17 and Node 18+. Run `python -B replay.py` from this directory. It checks the manifests for 014, 017 and 018, rebuilds the field table using the 017 driver, and compares six further outputs in temporary folders. Node stand-ins check the offline controls and the displayed physics table. The separate 017 author replay is documented in the audit response. Rounding and platform differences can affect last digits. Browser rendering and independent second-machine reproduction are open. This is a research proposal with no runtime change, certification, physical validation or priority claim.
