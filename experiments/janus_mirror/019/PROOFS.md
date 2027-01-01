# What the readings determine

The proofs below use exact arithmetic. The synthetic calculations check examples. All positions x are distinct, exact and increasing in (0,1). The receiver reports an interior difference z. The offset and drift affect these differences after endpoint normalization. They are unconstrained real numbers. There is no assumption that the difference at an endpoint was measured with this instrument.

## Three labels determine a sign

Write q(u)=u(1−u), fₐ(u)=u−a q(u), x=fₐ(u), and hₐ(x)=q(fₐ⁻¹(x)). For |a|,|b|<1 put g=b−a. The ideal observation is

    z = c + d x + g hₐ(x).

The first path supplies x. The second would give y=fᵦ(u) in a clean experiment. The ideal difference x−y is g q(u). The instrument adds c+d x. The normalized emission fraction u is unknown. Since fₐ′=1−a+2au>0, each position determines u once a is known.

Define the bulge Cᵢⱼₖ(z) above the chord for i<j<k and the corresponding divided difference B by

    w = (xⱼ−xᵢ)/(xₖ−xᵢ)
    C = zⱼ − (1−w)zᵢ − w zₖ
    B = C / [(xⱼ−xᵢ)(xₖ−xⱼ)].

Both remove c+d x. The secant slope of fₐ on uᵢ,uⱼ is Dᵢⱼ=1−a+a(uᵢ+uⱼ)>0. The secant slope of hₐ in x is (1−uᵢ−uⱼ)/Dᵢⱼ. Subtract the jk slope from the ij slope. The numerator after putting them over a common denominator is uₖ−uᵢ. Dividing by xₖ−xᵢ gives

    Bᵢⱼₖ(z) = g / (Dᵢⱼ Dⱼₖ Dᵢₖ).

Thus the sign is determined by any three exact readings. Two always admit an affine fit. With three points, any nearby a can use g=B(z)/B(hₐ) and fit the remaining affine terms. Continuity preserves the strict parameter bounds near a valid interior solution. The [two numerical fits](paths019.txt) give an example.

## Four labels determine the shapes when the gap is nonzero

For four ordered positions the adjacent triples give the observable ratio

    R = B₁₂₃(z) / B₂₃₄(z) = D₃₄ D₂₄ / (D₁₂ D₁₃).

Let sᵢ = sqrt((1−a)²+4axᵢ) = fₐ′(uᵢ). Thus Dᵢⱼ=(sᵢ+sⱼ)/2. At fixed x, the logarithmic derivative of s with respect to a is (a−1+2x)/s². Its derivative with respect to x equals 2(1−a²)/s⁴>0. The log derivative of a sum of two positive s terms is a weighted mean of their log derivatives. Regroup the ratio into two factors sharing a middle term in each.

    R = [(s₃+s₄)/(s₁+s₃)] [(s₂+s₄)/(s₁+s₂)].

Each factor in this regrouping has the form (sⱼ+s₄)/(s₁+sⱼ). Its numerator's log derivative lies strictly above that of sⱼ, and its denominator's strictly below. This proves strict increase of R.

A compatible nonzero record therefore fixes a uniquely. Recover uᵢ=2xᵢ/(1−a+sᵢ), then g from any triple, b=a+g and c,d from two residuals. Check all observations and |a|,|b|<1 when assessing compatibility. The inversion routine assumes generated compatible input. An arbitrary ratio outside the range is not a solution. If g=0, the data are affine and every common shape is possible. Four readings establish identifiability under this model. Tiny g makes a ratio of two small numbers unstable.

## Sharp uniform error on the differences

Let ε bound the error of each reported z, independently in the sense that any vector in the box is permitted. With x fixed, the least vertical error permitting equal paths is

    r(z) = min over lines L of maxᵢ |zᵢ−L(xᵢ)| = max over triples |Cᵢⱼₖ(z)| / 2.

Necessity follows from the sum of absolute chord weights, 2. For sufficiency take a minimizing line, which exists because two distinct positions bound slope and intercept for any finite residual budget. If its maximum error is positive, its extreme residuals must alternate in sign at least twice in order of x. Otherwise a constant, or a line with a zero between the two sign groups, has the sign of every extreme residual. Adding a small multiple of that line reduces the maximum, a contradiction for a finite record. An alternating triple attains 2r. This argument also covers nonconcave observations. For the clean concave profile the line through the outer readings shifted up by half the maximum bulge is optimal. Reverse the shift for negative gap.

- For a given record, ε≥r permits equality. A chord above 2ε forces positive g in every compatible world, and one below −2ε forces negative g. Contradictory signs signal incompatibility. A sign certificate alone does not check membership in the quadratic family.
- For a clean split record z and the entire equal-path family, the boxes around two possible truths first touch at ε=r/2. The midpoint between z and a nearest line witnesses this. The triangle inequality forbids any earlier contact.
- If a is calibrated, subtract g hₐ and apply the same theorem. Intersect [(C(z)−2ε)/C(hₐ), (C(z)+2ε)/C(hₐ)] over triples and enforce −1<a+g<1. This gives the exact gap interval, possibly empty. The displayed lab examples stay inside the parameter bounds. No horizontal error is covered.

## Optimal four weights for a concave signal

For any four ordered sites put ρ=(x₄−x₂)/(x₃−x₁) and

    w = (−ρ, 1, ρ, −1) / max(1,ρ).

These weights have zero sum and zero first moment. Under those two constraints and |wᵢ|≤1, they maximize w·h for **every strictly concave profile** h on the four sites.

If ρ≤1, subtract the line through sites 1 and 3 from h. Only the residuals at 2 and 4 remain, positive and negative respectively by strict concavity, including extrapolation. The stated vector uses +1 and −1 at those positions, attaining the absolute upper bound. If ρ≥1, use the line through sites 2 and 4. The residuals at 1 and 3 are negative and positive, and the vector again saturates their bounds. In either case the two moment constraints fix the other two weights. Negation gives the opposite sign. This optimizes linear response under the per-site cap. A variance constraint or a different noise model can select different weights.

One limitation is exact. For a=0 the signal h₀(x)=x(1−x) is quadratic. If the receiver may add an arbitrary quadratic trend, g=.2 with affine error and g=0 with an additional .2x(1−x) are indistinguishable on every site, even with infinitely many noiseless repeats.
