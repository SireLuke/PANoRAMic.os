# Does the imaginary Dirac point crossover help?

**Partial numerical check and a separate observer test · 31 December 2026**

Lucas suggested [Francisco Salvado-Dias and Federico Roccati, arXiv:2612.47236](https://arxiv.org/abs/2612.47236), posted 29 December. This is a preprint. We took a specific experimental question from it. At what resolution can two distinct features still appear to be one?

## Check on the paper's terms

[Paper, equations 1–3 and 9–11](https://arxiv.org/pdf/2612.47236) · [Our calculation](crossover.py) · [Receipt](crossover.txt)

The model is a lossy free-fermion chain conditioned on no detected particle losses. The decay rates cross at ±k*. Their separation is **2k***. The paper's variable x=ℓk* uses the half-separation. The finite block entropy above the merged baseline is compared with a sine-kernel scaling function at fixed overlap r. The vanishing quantity at the merger away from an exceptional point is the asymptotic coefficient of logarithmic growth. The total entropy can remain positive.

We implemented two computations from the equations, without the authors' numerical files.

1. For the sawtooth lattice, diagonalize each two-band sector analytically and select the normalized right eigenvector with slower decay. Form its orthogonal projector, integrate the block Fourier coefficients by Gauss–Legendre quadrature split at the jumps, diagonalize the 2ℓ by 2ℓ correlation matrix and sum binary entropies using natural logs. Subtract the entropy at the merger for the same block length. Use the Figure 3 parameters J=Ω=1, η=1/2, θ=π/2, κ=√5 r, Δ=−2 cos k*.
2. Compute the continuum sine-kernel eigenvalues by quadrature on an interval of length x. For each eigenvalue γ, take the smaller root of ν(1−ν)=(1−r²)γ(1−γ) and sum twice the binary entropy of ν. Also check the finite discrete kernel and, at 32 cells, its full two-projector matrix against the reduced expression.

| x at r=.5 | 32 cells | 64 cells | 128 cells | Continuum estimate |
|---:|---:|---:|---:|---:|
| .25 | .437136 | .441726 | .444012 | .446291 |
| 1 | 1.054876 | 1.067689 | 1.074158 | 1.080671 |
| 4 | 1.798276 | 1.849432 | 1.875890 | 1.903014 |
| 8 | 2.075679 | 2.176630 | 2.229462 | 2.284491 |

Across all 12 combinations of r=.25,.50,.75 and x=.25,1,4,8 the absolute discrepancy decreased at each doubling. The merged total at r=.5 was 0.62493549 nats to the printed precision for all three sizes. Two quadrature orders differed by less than 10⁻⁸ in the sampled lattice excesses. This is an internal consistency check, not a rigorous error enclosure or a full figure replication. We did not simulate the approach to stationarity or verify the supplementary proof. The paper distinguishes the proved limit for its piecewise-constant surrogate from the proposed lattice scaling. Our tests support the trend on this finite sample.

## The observer question

[Source](resolution.py) · [Receipt](resolution.txt)

Use the normalized two-path model in the [main report](README.md). At event uᵢ the reading difference is (b−a)hᵢ with hᵢ=uᵢ(1−uᵢ). For fixed endpoints and exact central readings, the smallest per-reading uniform tolerance admitting identical paths is

    ε_equal = |b−a| maxᵢ hᵢ / 2.

Necessity follows by the triangle inequality. Sufficiency follows by taking the midpoint of each pair, which preserves order. Those midpoints themselves fit the mean shape on the original schedule. With gap .01 on the reference schedule the threshold is about .001178. Excluding equality does not uniquely identify the shapes with noise.

A direct sensitivity test shifts the first coefficient from .1 to .4, retimes the interior events to preserve that path, and maintains the coefficient gap on both schedules. At a gap of .25 the other path changes by at most .008328669 on this sample. At gap .00025 it changes by only .000008329. Large errors in common curvature can hide behind tiny residuals.

### Repeated reports

Ask only which path lies higher. Suppose m interior events are each observed N times on both paths. The endpoints are taken as exact. Independent additive errors on normalized interior readings are Gaussian with standard deviation σ. Optionally add one differential offset common to the entire batch, drawn from a centered Gaussian with standard deviation τ. This last term represents an interior systematic residual after normalization. It is not a constant on the raw timestamps, which would have canceled.

For nonzero gap, the sign of the unweighted mean difference is correct with probability

    Φ( |b−a| mean(h) / sqrt(2σ²/(mN) + τ²) ).

This follows by summing Gaussian variables. The decision itself does not use the unobserved uᵢ. Its predicted accuracy depends on the schedule. At equal paths there is no true ranking. With fixed event fractions, independent errors permit a comparison at fixed |b−a|√N/σ. A shared error introduces an additional scale.

| N | Gap | Independent accuracy | With persistent differential noise |
|---:|---:|---:|---:|
| 1 | .05000 | 91.72% | 87.12% |
| 4 | .02500 | 91.72% | 78.83% |
| 16 | .01250 | 91.72% | 67.80% |
| 64 | .00625 | 91.72% | 59.54% |

Here m=4, σ=.01 and τ=.005 in the last column. **The gap shrinks in every row.** At a fixed gap, increasing N helps but reaches a ceiling when τ>0. We checked the independent formula at 12 settings with 50,000 generated trial means each. All absolute discrepancies were below .01. The persistent column is analytic.

The paper's entropy, postselection, overlap and sine kernel do not enter the observer likelihood. The transferable idea is to vary separation and observational resources together, then test which nuisance variables spoil a proposed scaling. No entanglement measurement, black-hole transition or physical equivalence is inferred.
