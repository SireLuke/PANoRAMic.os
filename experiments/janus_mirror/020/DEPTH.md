# The cost of checking a clock with another clock

[Shared warp and signed trees](midpoints.py) · [Results](midpoints.txt) · [Two checking schedules](depth.py) · [Results](depth.txt)

## Two worlds and one record

Let W(t)=t−t(1−t)/3. It is strictly increasing on [0,1] and fixes both endpoints. In the first world the true events occur at uᵢ. Every display has the same nonlinear distortion followed by its own offset and rate. In the second world the events occur at vᵢ=W(uᵢ) and all displays are affine. Every reading is aⱼ+bⱼW(uᵢ) in both worlds. Any further processing of those records, including recursive copies, inherits that ambiguity. The construction works for any common increasing endpoint-preserving relabeling, even with noiseless instruments.

Suppose instead an independent procedure guarantees that three events have equal successive durations. The normalized central reading is W(1/2)=5/12. Its difference from the endpoint average is −1/12. If all three readings may move, the smallest uniform change allowing an affine fit is 1/24 in unit-gain display units. For raw gain b multiply by b. This is the three-point chord calculation in [the proofs](PROOFS.md). If the same warped display triggers the central event when it shows half, the actual fraction is √(5/2)−1≈.581139. The test then passes by construction. The independent physical relation supplies the leverage. No absolute time unit is required.

## How recursion accumulates error

Assume independently justified dyadic event positions x=i/2ᴰ. Subtract the line through the endpoint display readings. Write the remaining deviation as e(x), with e(0)=e(1)=0. This part concerns error relative to that line, so endpoint calibration errors are outside the result. Each check uses a midpoint x of a specific pair l,r and assumes

    |e(x) − (e(l)+e(r))/2| ≤ δ (r−l)ᵖ,     p≥0.

This is a bound on a midpoint residual. It is distinct from a per-reading error in the passive clock problem. Each of the 2ᴰ−1 interior points is checked once, in increasing refinement depth.

- **Local.** Each newly added midpoint uses its two nearest older neighbors.
- **Long.** A point x≤1/2 uses 0 and 2x. A point x>1/2 uses 2x−1 and 1. The other nontrivial parent was introduced earlier.

The counts are equal. The long intervals may cost more to realize. Since the recursion coefficients are nonnegative, the upper envelope at every point is attained simultaneously by taking all residuals at their positive bounds. Negation gives the lower envelope. For a fixed finite grid, a sufficiently small δ preserves increasing readings. Both schedules were checked for increasing extremizers through D=12 at δ=1/8192 for p=0,1,2. For larger errors the formulas still bound deviations, but the extremal record need not preserve order.

### Fixed allowance, p=0

For the long design, one parent is always an endpoint. The peak in units of δ obeys Mᴰ=1+Mᴰ⁻¹/2 with M⁰=0. Any point first introduced at level D attains 2(1−2⁻ᴰ).

For the local design write H(x)=2 dist(x, integers), the unit tent repeated with period 1. The envelope in units of δ is the sum of H(2ʲx) over j=0,…,D−1. Piecewise-linear interpolation of each older level supplies the parent average, and the new tent adds one at each new midpoint. At a grid point put uⱼ=H(2ʲx). Then uᴰ=0 and uⱼ₊₁=2 min(uⱼ,1−uⱼ), giving uⱼ+uⱼ₊₁/2≤1.

Weight these inequalities by w₀=1 and wⱼ=1−wⱼ₋₁/2. The sum bounds the tent total by the sum of the weights. Equality holds by taking uᴰ=0, recursively setting uⱼ=1−uⱼ₊₁/2 and choosing x=u₀/2. This is a grid point and obeys the tent recursion. Summing the geometric series gives the sharp factor

    2D/3 + (2/9) [1−(−1/2)ᴰ].

At depth 12 the local factor is 16839/2048, versus 4095/2048 for the long design. These are worst-case values under a fixed absolute check allowance. They do not predict average drift.

### Which power laws make the schedules agree everywhere?

**Exactly p=1 and p=2** for equality of the two envelopes at every point at every depth, with δ>0.

1. For p=1 the local sum becomes Σ 2⁻ʲ H(2ʲx). The long construction starts with span H(x) and halves the contribution of its other parent at 2x modulo one. Unrolling gives the identical sum.
2. For p=2 the profile 4x(1−x) has chord residual (r−l)² at every midpoint and vanishes at the endpoints. It solves both positive recursions exactly.
3. Necessity already follows at x=3/8. The local value is 3/4 + (1/2)·(1/2)ᵖ + (1/4)ᵖ. The long value is (3/4)ᵖ + (1/2)·(1/2)ᵖ + 1/4. Equality requires (3/4)ᵖ−(1/4)ᵖ=1/2. The derivative of the left side changes sign once, from positive to negative, since the ratio of its positive to negative contributions is log(4)/[log(4/3)·3ᵖ]. There are at most two roots. The two just exhibited exhaust them.

Equality here concerns pointwise worst-case errors. It does not equate the sets of accepted records. The p=1 sum is a scaled finite Takagi sum. For related use of tent functions in approximate midpoint inequalities see [Takagi functions and approximate midconvexity](https://www.sciencedirect.com/science/article/pii/S0022247X09002595). The schedules here impose only their selected finite checks. The derivations above are self-contained.
