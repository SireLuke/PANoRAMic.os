# JANUS MIRROR 016 · The quantum hallway

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell and Cosmo proposed the infalling witness, triplet, passage and delay ratio. Val (Veldora) developed these checks. Independent review of 016 and Lucas's certification remain open.

[Offline lab](Janus-016.html) · [Response to the 015 audit](AUDIT-015.md) · [Previous experiment](../015/README.md) · [Replay](replay.py)

**How long must we wait before silence means loss?** Without a constraint on delay there is no finite deadline. Even a perfect record of every arrival through today leaves tomorrow's releases unspecified. A second result concerns the clocks themselves. Four simulated clocks appeared to resolve every widely separated time pair on a grid. A continuous search between samples found an explicit ambiguity at the same measurement precision.

These are separate tests. The field calculations use 014's fixed spacetime. The channel calculations assume a sender, storage and a receiver with a common time axis. No equation couples the two. No tunneling probability, bounce, horizon oscillation, Hawking message or physical survival time was inferred. The no-link control has zero arrivals, equal exterior records for any new interior choice, and 50% accuracy on a uniform bit. See [015's causal scope and references](../015/PHYSICS.md).

## 1 · A report can outlive its sender if a memory exists

Let T be a release time, with infinity for permanent loss. Through deadline H the receiver sees T if T ≤ H and a silence symbol otherwise. For a known distribution through H, let s be its silent mass. Then the exact compatible interval for permanent loss is **[0,s]**. For any r in that interval, place r at infinity and s−r at H+1. Keep every earlier outcome unchanged. Conversely every permanently lost report is silent. This is a population identification interval. A sample fraction has sampling error in addition.

The same argument works for any finite transcript if the two models have the same law on that transcript, including side observations. Processing, copying or relaying identical data cannot distinguish them. For any fixed finite deadline we can choose indistinguishable alternatives. One fixed finite delay will eventually become visible if observation continues. This parallels the sufficient follow-up problem in [right-censored survival data](https://academic.oup.com/jrsssb/article/81/5/861/7048380).

The sender finishes by tick 2. Both candidate models release 1/4 of reports then. Storage releases the remaining 3/4 at tick 8, while the loss model never releases them. There are no false detections or missing time tags.

| Last observed tick | Storage delivered | Loss model delivered | Best model decision, one trial and equal priors |
|---|---:|---:|---:|
| 0–1 | 0% | 0% | 50% |
| 2–7 | 25% | 25% | 50% |
| 8 onward | 100% | 25% | 87.5% |

After tick 8 the early quarter still ties. A late report or continued silence identifies the model for the other three quarters. The general equal-prior score is half of one plus total variation, by choosing the larger likelihood separately on each outcome. Here 87.5% is an average over all records. A known upper delay bound, reliable detection and a known attempted report could make silence decisive. If we know only that delivery by H has probability at least 0.2 per independent trial, 14 silent trials have probability at most 0.8¹⁴ ≈ 4.40% under that hypothesis. This is a test of that lower bound. With one common blackout shared by all trials the probability can remain 80% even at 72 trials.

[Exact checks and tables](hallway.txt) · [Source](hallway.py)

## 2 · What the observer needs changes the schedule

Two opportunities have equal marginal probability p. Write A for probability of at least one delivery and B for both. Counting arrivals gives **A+B=2p**, regardless of dependence. At fixed p every improvement in one costs exactly the same amount in the other. This is inclusion–exclusion. The choice depends on the payload.

A rectangular gate opens w slots out of 24 with a uniformly unknown start. Two distinct uses have phase gap d, with d=0 denoting a whole period apart. Overlap gives B = [max(0,w−d)+max(0,w+d−24)]/24. Independent phase resets give B=p². We enumerated all 600 width and gap combinations. For w=12 the results are

| Schedule | At least one | Both | Correct bit, 015 fresh masks | Flagged negativity at full phase memory |
|---|---:|---:|---:|---:|
| Same phase | 50% | 50% | 70% | 0.25 |
| Independent phase resets | 75% | 25% | 80% | 0.125 |
| Half a cycle apart | 100% | 0% | 90% | 0 |

The 015 triplet has one sender and two receivers. Each paired report corrects the uniform mask with 10% residual error. With at most two readings, random tie-breaking leaves 90% conditional bit accuracy on any delivery. A single processor with both streams ties it. Scheduling assumes storage can make both slots available and no extra decay from separation unless explicitly specified.

For three attempts and w=6, three synchronized attempts cover 25%, independent phases cover 37/64, and phases 0,8,16 cover 75%. We checked all 300 placements with first phase fixed for each of four widths. At w=6, 24 synchronized attempts still cover 25%, whereas one at each phase covers 100%. These are opportunities, not 24 copies of one receiver record.

## 3 · Which information survives across two times?

A quantum memory can change the answer even if each isolated use fully dephases. Encode one logical qubit into two physical uses as α|01⟩ + β|10⟩. Each wire sees a fair random I or Z. With probability c they share the same draw, otherwise draw independently. This channel is a convex mixture of unitary channels. Each marginal completely removes off-diagonal terms. Jointly, Z⊗Z multiplies both basis vectors by −1, leaving the logical state intact. Independent signs erase logical coherence. The logical off-diagonal therefore scales by c when both arrive. This is a standard [decoherence-free subspace](https://iopscience.iop.org/article/10.1088/1361-6633/ad6805) applied to successive uses. [Related correlated-channel work](https://arxiv.org/abs/quant-ph/0107052).

Prepare half of a Bell pair in the code. After both arrive, the decoded overlap with the original Bell state is (1+c)/2. The partial transpose has a negative eigenvalue −c/2 for c>0. Losing a wire removes the coherence. Our decoder discards incomplete pairs and marks them with a separate loss flag. For phase noise independent of delivery, the negativity (sum of absolute negative eigenvalues) including failures is **Bc/2** by the block structure. This quantifies entanglement of a test state, not a success probability or capacity. Separate receivers need joint quantum access for this decoder. There is no cloning.

In the delayed-release example, both wires enter storage by tick 2. If logical coherence is multiplied by 0.8 per additional stored tick, negativity rises from 0.125 at tick 7 to (0.25+0.75×0.8⁶)/2 = 0.223304 at tick 8. Perfect memory reaches 0.5 with the same delivery history. These scores refer to the state at handoff with ideal subsequent retention. Observing arrival times alone cannot tell these memories apart.

[2,525 flagged test states](quantum.txt) · [Matrix checks](quantum.py)

## 4 · Four clocks can agree and still leave two times possible

**Ideal clocks.** Suppose each reports an integer delay modulo its period with a calibrated origin. Exact repeats occur at the least common multiple. With circular reading error ±1, a shift d is ambiguous precisely when its distance to a multiple of each period is at most 2. Errors range independently over their permitted intervals. We ignore shifts ≤2. Of 91 choices (12,a,b) with 12 ≤ a ≤ b ≤ 24, the longest exact repeat, (12,19,23), is 5,244 ticks but its first ambiguous shift is 94. The best noisy choice under our tie rule, (12,19,21), repeats after 1,596 and first becomes ambiguous at 169. This finite design comparison uses calibrated periodic clocks. Actual 014 oscillations drift.

**Simulated clocks.** We ran four uncoupled scalar initializations with ω = 0.90, 0.94, 0.96 and 0.98 on the same 014 Schwarzschild trajectory. Each stopwatch reports only time since the latest upward zero. This requires a timer and a calibrated zero history. No cycle counter or absolute timestamp is supplied. These are separate calculations, with no assumption of statistical independence. We ask which local emission times would fit a hypothetical delivered record. A propagation delay would additionally require a receiver clock and a conversion law.

For two times t and u write D for the largest absolute difference of any clock reading. Their allowed reading boxes intersect exactly when **D ≤ 2ε** for error ±ε per reading. Coordinatewise midpoints witness the intersection. We restrict to [0.30,0.48] and separations at least 0.04 in 014 time units. Among 91 times at spacing 0.002 there are 2,556 such pairs.

| Clocks | Ambiguous pairs at ±0.005 | Ambiguous pairs at ±0.010 |
|---|---:|---:|
| 0.94 | 525 | 1,022 |
| 0.90 and 0.98 | 0 | 179 |
| 0.90, 0.94 and 0.98 | 0 | 80 |
| All four | 0 | 71 |

**The sampled zero does not survive continuous time.** On the 2,000 radial grid, t ≈ 0.302161897 and u ≈ 0.377366393 produce D ≈ 0.009384500 for all four clocks combined. The two-clock pair (0.90,0.98) gives the same worst-case threshold. At ±0.005 the two times can yield the same reported vector. At ±0.004 they cannot. More clocks reduced the number of ambiguous pairs at larger errors without improving this worst case.

To check between samples, partition the time interval at every estimated upward zero. In each cell the clock age is time minus a fixed last-zero value. For two ordered cells the vector difference has entries δ−sᵢ, where δ=u−t and sᵢ is the shift of clock i's last zero between cells. The maximum absolute deviation is minimized at the midpoint of the smallest and largest shift, clipped to the feasible separation interval. We use the closure for an infimum, then check a realizing pair directly in the original age functions. Same-cell pairs give D≥0.04. The resulting critical ε values are 0.004692657, 0.004692280 and 0.004692250 on the three radial grids. This continuous search is exact in form for the specified piecewise age model, with floating-point inputs from interpolated crossings. It is not a bound on the continuum field. The lab uses rounded times.

[Clock pairs and counterexample](traces.txt) · [Piecewise search](traces.py)

## 5 · Does the passage have a universal length in cycles?

Define R = τ_bounce / T_breather only when both durations are specified on a common clock. No bounce duration is predicted here. Instead let f be the background mass relative to a reference mass, and **assume** a delay 0.2 f^α in reference time units. Compare it to f times the first complete interior period P in each run's units of 2GM/c³. With fixed dimensionless parameters the ratio 0.2 f^(α−1)/P is constant for α=1 by construction.

For a different experiment we hold the scalar's physical inverse time scale fixed so the dimensionless μ becomes 100 f. We compile temporary copies of the 014 solver changing just this constant. The seed is 0.94. This changes the profile width in gravitational units. For delay proportional to mass (α=1), the resulting R values are

| f | Fixed dimensionless μ, spin 0 | Fixed physical scale, spin 0 | Spin 0.6 equator, fixed physical scale | Spin 0.6 pole, fixed physical scale |
|---|---:|---:|---:|---:|
| 0.8 | 2.575 | 2.113 | 1.939 | 1.932 |
| 1.0 | 2.575 | 2.575 | 2.433 | 2.431 |
| 1.2 | 2.575 | 3.258 | 2.940 | 2.952 |

Even for the reference Schwarzschild run the second period gives 2.230 instead of 2.575. The clocks sample different segments after their respective crossings. Angular resolution can affect small equator-pole differences. We cannot attribute these changes to spin alone. Across 18 consecutive resolution comparisons the largest shift in the listed return times was about 0.00021541. This includes angular refinement. All grids retain the same 0.002 output cadence. We have no validated uncertainty on the underlying field, no independent delay law and no evidence here for a universal physical ratio.

[Scaling, α=0,1,2 and spin data](clocks.txt) · [Scaling code](clocks.py) · [Inherited boundary limitations](../014/METHODS.md)

## Replay and scope

Use Python 3.12 with [014's requirements](../014/requirements.txt), g++ with C++17 and Node 18 or newer. In this directory run `python -B replay.py`. It verifies the 014, 015 and 016 SHA256SUMS files against their listed content, executes 015 including its field rerun, then compares five 016 outputs to the stored text and checks the lab controls with Node stand-ins. Last digits may change with platform. Browser rendering remains unverified. The 014 full-domain excision test is not repeated and earlier limitations carry forward. No independent second-machine replay, formal verification, novelty claim, astrophysical observation or certification.

A useful next test is to fit a clock design on one set of trajectories and test it on held-out trajectories with uncertain origins and a missing zero. The most important control would allow all clocks to share one calibration error. A common offset could survive unanimous agreement.
