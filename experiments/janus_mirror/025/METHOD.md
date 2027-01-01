# How the finite enclosure works

[Report](README.md) · [Integer intervals](intervals.py) · [Enclosure code](enclose.py) · [Receipt](enclose.txt)

This is an author-written computer-assisted argument. It depends on the analytic formulas below, the stated error estimates and correct execution of the code. Review of the argument and implementation remains open. The independent numerical library comparison is an optional diagnostic. It supplies no bound used here.

## 1 · Completeness criterion

Use the [completed function ξ](https://dlmf.nist.gov/25.4#E4) and [Hardy Z](https://dlmf.nist.gov/25.10#E1). Put

    θ(t) = Im log Γ(1/4+it/2) − (t/2) log π,
    Z(t) = exp(iθ(t)) ζ(1/2+it).

Use the continuous log Γ branch real on the positive axis. Reflection and conjugation give real Z(t). At heights a,b>0 with a<b, consider the rectangle with real coordinates −1,2 and imaginary coordinates a,b. The count includes multiplicity. The right vertical edge has Re ζ>0 since the sum of n^−2 over n≥2 is less than one. At each horizontal endpoint height t we enclose ζ(σ+it) on 1/2≤σ≤2 in boxes avoiding the nonpositive real axis. These checks also exclude boundary zeros by reflection.

Start on the bottom at 1/2+ia, walk right, up and left to 1/2+ib. The principal argument of ζ works continuously on this path. For the factors s and s−1 the sum of their continuous arguments at either endpoint is π. The gamma and π factors contribute the difference of θ. The reflected half contributes the same change by conjugation and reversed traversal. The [argument principle](https://dlmf.nist.gov/1.10) therefore gives the number of zeros as J(b)−J(a), where

    J(t) = 1 + θ(t)/π + Arg ζ(1/2+it)/π.

The constant cancels. Each J is an integer because Z(t) is nonzero real. The sign of the imaginary part of ζ restricts the final term to either [0,1] or [−1,0]. Each computed sum enclosure contains exactly one integer. No numerical unwrapping of an argument or assumption of RH enters the count.

Each adjacent pair of strictly opposite Hardy signs gives a distinct open bracket. If the bracket count equals J(b)−J(a), every bracket contains exactly one simple zero, and no other zeros occur anywhere in this rectangle. Such equality was checked window by window. A strict shortfall alone does not identify the missed zeros. The gap might include multiple crossings, an even-order zero or zeros away from the line. The stopping rule needs the independent count as side information.

## 2 · Enclosing ζ

[DLMF 25.2.9](https://dlmf.nist.gov/25.2#E9) with 22 Bernoulli corrections gives a prefix over 1≤k<N and a tail of the form

    N^(−s) [ 1/2 + N/(s−1) + Σ_{j=1}^{22} B_{2j} (s)_{2j−1} / ((2j)! N^{2j−1}) ] + R.

Here (s) denotes the rising factorial. The [periodic Bernoulli Fourier series](https://dlmf.nist.gov/24.8#E2) bounds |B̃₄₅|/45! by 4/(2π)^45, using ζ(45)<2. The remaining integral of x^(−σ−45) from N to infinity is N^(−σ−44)/(σ+44). For σ in [1/2,2] the code requires t+46≤3N, bounding every |s+j| through j=44 by 3N. With 2π>6 this gives

    |R| ≤ 4N / (44 · 2^45).

We widen each component by this amount. Bernoulli numbers are exact rational values from the triangular binomial recurrence.

On the critical line all heights are a dyadic progression. For each k, begin at k^(−1/2−it₀) and multiply by exp(−i Δt log k) to advance. This includes the term k=N used in the tail. Complex centers have absolute initial and multiplier errors less than δ=2^−110 by checked rectangle widths. Products truncate each component downward at scale S=2^160, giving complex error below 2/S. If E is the absolute error so far, then

    E_next ≤ (1+δ) E + δ + 2/S.

The exact evolving factor has magnitude at most one. For at most 4,096 advances, (1+δ)^4096<2, so E < 2·(4097δ+8192/S) < 2^−90. Integer summation is exact. A prefix uses N times this allowance.

### Horizontal segments

Set u=σ−1/2 in [0,3/2]. Expand exp(−u log k) about zero through degree 84. Since 1.5 log N<13, the real Taylor remainder is bounded by 13^85/85! per term. Prefix coefficients are accumulated as fixed-point centers. For order j they are approximations to

    k^(−1/2−it) (−log k)^j / j!.

Both the starting factor and the approximate negative logarithm are within δ. Both true and approximate logarithms have magnitude below 9. Before product truncation the initial and logarithm errors together contribute at most 2 exp(9) δ to any coefficient, by the mean value bound on a monomial divided by j!. Each earlier truncation contributes at most (2/S) exp(9), since the successive integer divisors dominate factorial growth. Thus 2 exp(9) δ + 84·(2/S) exp(9) < 2^−92. The prefix uses N such allowances. For the last term N^(−s), use direct interval coefficients and the same Taylor remainder for the exponential.

The optional polynomial translation in the implementation is algebraically exact before outward rounding. Repeated descending additions of 3/4 times the next coefficient express the polynomial in u−3/4. Horner evaluation then uses the whole interval of possible u. A box passes if its real lower bound is positive or its imaginary interval excludes zero. Otherwise bisect. A depth cap causes an assertion failure if unresolved. No midpoint-only inference is used.

## 3 · Gamma phase

Apply [DLMF 5.11.1 and its error bound](https://dlmf.nist.gov/5.11#ii) at z=x+iy with x=1/4, y=t/2, through j=7. The main imaginary part after subtracting y log π is

    (x−1/2) arg z + y[log(x²+y²)−2 log π]/2 − y.

Use arg z=π/2−atan(x/y). Add the imaginary parts of B_{2j}/(2j(2j−1) z^{2j−1}). The complex remainder is at most the first omitted magnitude times sec(arg z/2)^16. Since z is in the first quadrant, use the upper bound 256 |B₁₆| / (16·15·y^15). Multiply the resulting unit-phase enclosure by the ζ enclosure. The computed imaginary interval must include zero and the real interval must strictly exclude zero.

## 4 · Arithmetic details

Real intervals have integer endpoints in units of 2^−160. Multiplication checks all four endpoint products with directed rounding. Reciprocal uses reversed endpoints away from zero. Squaring checks for a zero crossing. Integer square roots provide adjacent endpoints. Complex operations use pairs of real intervals. Floor and ceiling divisions are exact for integers. No floating-point call supplies a sign or count.

The odd series for atan or atanh retains powers through 111. For |x|≤(S+4)/(3S), its remaining magnitude is below 2|x|^113<1/S. Machin's formula gives π. For log, factor out a power of two and use twice atanh((m−1)/(m+1)) on 1≤m<2 at each endpoint. For sin and cos choose an integer multiple of π/2, verify the remaining interval lies in [−1,1], and use Taylor polynomials through degrees 43 and 42. The larger truncation bound 1/43! is below 1/S. All such bounds are added outward.

The stored signs cover 769 positions per window. Four shared endpoints in the contiguous group reduce 6,152 entries to 6,148 distinct heights. The numerical comparison, scheduling heuristics and archival calculations have no role in the analytic bounds.
