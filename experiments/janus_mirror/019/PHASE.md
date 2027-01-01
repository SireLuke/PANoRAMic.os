# Four phase uses and an affine disturbance

[Full matrices](probes.py) · [Results](probes.txt) · [Adjustable couplings](weights.py) · [Results](weights.txt)

The design anticipated a three-point chord. For the phase run we used four distinct sites so each gets one use. On the regular grid the selected contrast (−1,1,1,−1) is the sum of the two adjacent three-point second differences with the concave sign.

## Equal priors, equal use counts

Four qubits occupy sites t=(0,1,2,3). Each undergoes one diagonal gate diag(1,exp(iφⱼ)). The phase is

    φⱼ = α + β tⱼ ± θ hⱼ,       h=(0,1/2,1/2,0).

The sign is equally likely either way. The magnitude θ is known. The common phase α and gradient β are independent, uniform over [0,2π), drawn once for the four sites and hidden. Each site also multiplies off-diagonal elements locally by η in [0,1], independently. We allow the best joint measurement, one parallel round and no external ancillas. The profile is a scaled quadratic after subtracting its endpoint chord. θ is a phase in radians, with no conversion from the timing gap.

Averaging eliminates matrix entries between bit strings of different excitation count or different occupied-site sum. This follows by integrating the integer phase harmonics. The only off-diagonal pair left is 0110 and 1001. Both have two excitations and sum 3. Their phase difference is ±θ. If their input coherence is c, the output coherence is c η⁴ exp(±iθ). The difference matrix has eigenvalues ±2|c|η⁴|sin θ| in that block and zero elsewhere. The equal-prior Holevo–Helstrom rule gives

    success = 1/2 + ||ρ₊−ρ₋||₁/4 = 1/2 + |c| η⁴ |sin θ|.

Positivity bounds |c| by 1/2, attained by their equal superposition. Each factor of a product input has coherence at most 1/2, so |c|≤1/16 because the strings differ at all four sites. The product of four plus states attains it. Convex mixing cannot improve the separable bound. This compares two input classes for this particular phase channel. The factor eight concerns the excess above chance when nonzero.

| θ | η | Entangled | Best separable | Sequential |
|---|---:|---:|---:|---:|
| π/6 | 1 | .750000 | .531250 | .750000 |
| π/2 | 1 | 1 | .562500 | 1 |
| π/2 | .9 | .828050 | .54100625 | .828050 |
| π | 1 | .5 | .5 | .5 |

A single plus-state sensor can accumulate the signed phases (−,+,+,−) by conjugating the outer gates with bit flips. With the same α,β across four uses, ideal intervening controls, coherent memory and η per use, it exactly matches the entangled result. It trades simultaneous access for sequential access. At θ=π the relative phases coincide modulo 2π. A strong signal can therefore be invisible.

The numerical check integrates by nine equally spaced angles in each dimension. Every nonzero integer Fourier order involved has magnitude below nine. The code compares full 16×16 matrices with the formula at 24 settings and checks 512 random pure product inputs. The analytic inequality establishes the optimum.

## Geometry and calibration

Move the last site from 3 to 4 while holding the four signal values fixed. There are no equal-count, equal-moment pairs left. Full uniform phase and gradient averaging erases all coherences and both signs give the same output. This is a control with a different geometry. A small noninteger displacement under a fixed finite gradient distribution does not in general cause a discontinuous loss.

None of the 171 rational field configurations checked has a distinct pair of strings with both moments equal. This is a statement about exact cancellation for arbitrary drift. It does not assume a uniform full washout on noninteger sites.

For independently adjustable couplings, use the [four weights](PROOFS.md#optimal-four-weights-for-a-concave-signal) on the irregular x sites. Give each sensor coupling |wᵢ| to the **entire** local phase. The complementary strings select opposite signs. The encoded difference is now ±θ w·h for any α,β. Here hᵢ=q(uᵢ) is the unscaled field profile, different from the table. The optimal weights use only x. They optimize response before phase wrapping. With known response and no local dephasing the two encoded states give success (1+|sin(θ w·h)|)/2.

At the reference a=.25, the weights are approximately (−.85936844,1,.85936844,−1). Unit θ gives response .132254818 radians and success .565934801. Rounding both fractional strengths to .86 leaves a gradient coefficient of .000282551. Unbounded drift can then overwhelm the signal. Changing the coupling capability changes the experiment, so the separable benchmark above is not transferred here.

## Sources and scope

The measurement rule is given in [Watrous, The Theory of Quantum Information, chapter 3, theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf). For prior work on suppressing nuisance fields see [Sekatski, Wölk and Dür, 2020](https://arxiv.org/abs/1905.06765) and [Hamann, Sekatski and Dür, 2022](https://arxiv.org/abs/2106.13828). The timing and phase examples share affine cancellation. No hardware experiment, gravitational communication channel, resource advantage over all classical sensors or novelty is claimed.
