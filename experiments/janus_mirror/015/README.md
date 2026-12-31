# JANUS MIRROR 015 · Two ticks and a hypothetical report

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell and Cosmo proposed an infalling witness, two outside receivers, a possible tunneling report and a delayed or intermittent gate. Lucas proposed the zero-to-infinity passage and a search for dimensionless timing ratios. Val (Veldora) developed the following falsifiable toy models. This is a research note, not a Vera runtime change. Review and certification remain open.

[Offline lab](Janus-015.html) · [Physics and sources](PHYSICS.md) · [Channel checks](channels.txt) · [Clock checks](clock.txt)

## What could distinguish survival, spreading and loss of information?

We reran [014](../014/README.md) with its existing solver and parameters. All three radial grids gave three upward zero crossings inside, hence two complete intervals. This is a finite observation window. It does not estimate a damping time or the probe's lifetime.

- **Persistence with lost access.** At 1,000 intervals per unit, the selected nonlinear shell retained 98.96% of sampled slice energy in the specified moving window at the end. The exterior cannot receive classical reports emitted inside. Access and local dynamics are different tests.
- **Spreading control.** The linear control retained 57.04% under the same diagnostic. Concentration can fall through spreading or relative motion. This measure alone cannot establish destruction of coherence.
- **Ambiguous reconstruction.** Reversing the normal velocity changes q to −q by odd symmetry of the field equation. Squaring the signal produced indistinguishable histories although the signed probe traces differed by as much as 5.565 radians. This is a loss of sign even with ideal local access.

These properties can coexist. We inherit 014's fixed geometry, discretization and inner-boundary qualifications. In particular only its 4,000 grid passed the original full-domain excision threshold. The new clock runs at 500, 1,000 and 2,000 are comparisons of local readings, not new passes of that boundary test.

## The null model comes first

Keep the observer inside. Let it freely choose a new bit X after crossing, independent of the exterior history. Ask whether the joint exterior distribution changes under that choice. If the two conditional states are equal, guessing with equal priors succeeds with probability 1/2. This remains true after any exterior processing. Pre-existing correlations can help predict earlier conditions without conveying the new choice.

For an interior trace-preserving operation with operators Kᵢ and any joint state, tracing out the interior after the operation leaves the same exterior state. This follows by cyclicity on the traced factor and Σ Kᵢ†Kᵢ = I. The script checks 101 examples with a shared Bell state. This argument assumes a subsystem split and no outward coupling. It is not a derivation of quantum gravity.

## A structured-noise test

We **add** a classical link. This is an assumption. A gets a flagged erasure or X XOR S, where S is a uniform mask independent of X. B gets S with binary error probability e. Both are aligned by use. A and B individually have no information about X. The disturbance is a deliberately structured mask, not a thermal field. Two exterior positions stand for two different observables. No radial distance law was assumed.

With two fresh independent masks, independent delivery probabilities p₁,p₂, and one repeated classical bit, let H = 1−(1−p₁)(1−p₂). Equal-prior optimal success is

    A, B or a duplicate of A alone                 1/2
    Joint receiver                                1/2 + (1/2 − e) H
    Unmasked receiver with identical losses       1/2 + H/2

For 0 ≤ e ≤ 1/2 one delivery gives accuracy 1−e. Two independent equal-quality estimates with a random tie break have the same accuracy. No delivery gives 1/2. The gain over A is positive for any H > 0 and e < 1/2. There is no positive onset threshold for that advantage. With equal p and e = 0.1, 80% accuracy requires p ≥ 0.5. Perfect delivery still caps this two-use scheme at 90%.

At p = 0.5 the joint result is 80%, versus 50% for A and 87.5% unmasked. One processor given both streams ties the pair. There is no advantage from counting observers. If a mask were accessible in B only through a second signal from inside, that extra communication resource would need to be charged. Here B measures a by-assumption local nuisance. A second exterior receiver sensing independent noise gives no benefit.

[channels.py](channels.py) sums joint likelihoods exactly using rational arithmetic across 132 combinations of p, use count and binary mask transition. A frozen or predictable alternating mask allows reuse of B's readings. At p = 0.5, e = 0.1 and two uses this raises success to 91.3% versus 80% for fresh masks. A receiver must know the transition model. A false nuisance model can reverse the answer.

## Could a breather distinguish quantum channels?

Its classical time series cannot. Add a separate prepared-qubit test. Both candidate channels have an orthogonal erasure flag with probability 1−p. On delivery the first sends the qubit intact and the second measures Z and prepares the measured eigenstate. Both transmit Z labels equally well. The full erasure channel is generally mixed even though its successful branch is coherent. Never copy an unknown quantum state. Prepare a fresh known plus state for each test.

Measure X on each delivery. A minus rules out the intact model in this ideal experiment. With no minus choose intact, breaking all-erased ties arbitrarily. For equal priors, independent uses and known probabilities, the success of this test is

    1 − (1/2) ∏ᵢ (1 − pᵢ/2).

At p = 1/2 two probes yield 71.875%. Even perfect delivery yields only 87.5% here. These odds discriminate two specified hypotheses. They are not proof against every measure-and-prepare model. The Z channel can carry a classical report while destroying entanglement.

**A different threshold.** Suppose losses are unflagged and replaced by I/2. The channel is D(ρ)=pρ+(1−p)I/2. Its normalized Bell output has minimum partial-transpose eigenvalue (1−3p)/4. For p > 1/3 a negative value rules out a separable output. At p = 1/3 random equal-probability X,Y,Z measurements followed by eigenstate preparation implement D. For smaller p mix that procedure with replacement. Thus this toy channel is entanglement breaking exactly for p ≤ 1/3. This threshold says nothing about a black hole transmission rate. The script checks 101 points. This is a maximally mixed qubit surrogate, not a Hawking spectrum.

## Timing, phase and the passage

The 2,000-grid interior intervals were 0.077671 and 0.089702 in 2GM/c³ units. Take P to be the first. Times of the two completions since crossing are 0.145251 and 0.234954. A gate that opens permanently after a delay of 0, 2P, 3P or 4P leaves 2, 1, 1 or 0 eligible attempts. No buffering or delayed release is assumed. A memory could outlive the original probe and would require a separate storage model.

A different synthetic gate uses p(t)=0.5+0.45 exp(−t/τ) cos(2πt/P+φ). [clock.py](clock.py) averages over 360 equally spaced phases. Noise is independent conditional on phase. Only for this illustration do the gate and probe share a clock. τ/P ranges from 0.25 to infinity. The last case holds amplitude fixed as a persistent-drive proxy, without modeling a physical driver.

- With one attempt and no phase information either completion averages 50% delivery. A scheduler that knows φ before choosing and can command the sender achieves 63.40% in the undamped case. This is an oracle benchmark, not a phase estimator. An exterior receiver learning the phase afterwards cannot schedule the earlier transmission.
- In the undamped case a hypothetical pre-crossing cue that points to the better slot with 75% accuracy gives 56.70% delivery for one scheduled attempt. This accuracy is assumed, not learned. If instead the cue consumes slot one as a pilot, only slot two can carry a report (50% average). Sending payloads twice gives 69.30% for any arrival. No phase information is sent backwards.
- With both attempts, shared undamped phase gives 69.30% chance of any delivery, versus 75% if phase resets independently. The first clock interval makes the two opportunities nearly repeat. Phase jitter can help coverage.
- Deterministic schedules (0,1) and (1/2,1/2) have identical mean p but give 90% and 80% joint decoding accuracy. An average alone cannot specify the two-use experiment.
- A delay of 0.2 gives ratios 2.575 and 2.230 depending on which period is used. A periodic gate alone aliases delays separated by whole periods. An unwrapped clock or distinct transient is needed. Comparing different masses at fixed dimensionless parameters merely rescales time. A cross-hole invariant requires an independently defined delay and clock conversion.

## Replay

Use [014's environment](../014/requirements.txt), Python 3.12, g++ with C++17 and Node 18+. Run `python -B replay.py` in this directory. It checks both manifests, reruns the local field probes and compares saved output. Last digits may depend on the compiler. The lab uses closed-form odds and rounded timestamps. Node stand-ins check controls. Browser rendering unverified.
