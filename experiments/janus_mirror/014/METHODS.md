# Janus 014 · Model and checks

## Fixed spacetime and initial data

Set 2M = c = G = 1, μ = 100 and x = cos θ. Let a be Kerr angular momentum per unit mass, so a = 0.3 for spin a/M = 0.6. We use a unit-lapse Doran chart. With Σ = r²+a²x² and Δ = r²−r+a², define

    β = √(r(r²+a²))/Σ
    h = Δ/Σ + β².

For an axisymmetric field q with potential μ²(1−cos q), write u = ∂r q and p = ∂t q − βu. In these coordinates the inverse metric components relevant for axisymmetry are gᵗᵗ = −1, gᵗʳ = β, gʳʳ = Δ/Σ, gˣˣ = (1−x²)/Σ. The volume factor in x coordinates is Σ. The scalar equation in divergence form yields

    q_t = p + βu
    u_t = ∂r(p + βu)
    p_t = [∂r(Σ(hu + βp)) + ∂x((1−x²)∂x q)] / Σ − μ² sin q.

Zero spin gives the Schwarzschild equations in 013. The linear control replaces sin q with q. The flat spherical control sets β = 0, h = 1, Σ = r². The planar benchmark uses Σ = 1, h = 1, β = 0 without angular derivatives.

For k = μ√(1−ω²) and center b, the exact flat 1+1 profile is

    q(t,r) = 4 atan[(k/(ωμ)) sin(ωμt) / cosh(k(r−b))].

Every run starts at q = u = 0 with p = 4k sech(k(r−b)), or a signed sum of these velocities. The scalar has no gravitational backreaction. For curved runs a probe follows the slice normal at fixed x, dr/dt = −β, with t equal to elapsed proper time on that trajectory. Zero spin gives r(t) = (b^(3/2) − 3t/2)^(2/3). Its radius reaches one at t = 2(b^(3/2)−1)/3. For rotation we integrate the trajectory numerically. We interpolate the field radially with four neighbors and estimate crossing times by linear interpolation between successive samples. One complete cycle requires a return to zero with positive slope. These cycles are measured along the probe and need not equal cycles in a different frame.

## Discretization and limits

[field.cpp](field.cpp) advances the three first-order variables by fourth-order Runge–Kutta with Δt = Δr/4. Radial fluxes use centered fourth-order differences with sixth-difference dissipation, coefficient 1.6/(64Δr). Three inner black-hole cells use forward one-sided second-order derivatives in the inward outflow region. The outer three cells stay at their initial tail values. The flat controls fix both ends. The domain is [0.35,1.85]. It excludes the singularity and, in Kerr, the inner horizon. The packet is initially far from the domain edges relative to its width. There is no boundary model for late evolution. Centered differences across the horizon can couple nearby cells numerically. The physical causal statement uses the metric, not the solver stencil.

Angular calculations use the positive m nodes of a 2m-point Gauss–Legendre grid. [run.py](run.py) applies the angular operator by transforming to even Legendre degrees 0 to 2m−2 with eigenvalues −l(l+1), and interpolates to the equator, pole and diagnostic grid. The potential is evaluated at nodes. No angular de-aliasing is applied. Finite differences of the sampled field are compared on common radial spacing 0.002 and time spacing 0.002. The spin runs compare 21 evenly spaced x values. All figures are sampled differences, without continuum error enclosures.

- The planar maximum field error against the analytic breather fell from 4.96e−5 to 3.31e−6 to 2.13e−7 at 500, 1,000 and 2,000 intervals per unit radius. An early development run incorrectly applied the inward excision stencil at the planar left edge, causing boundary instability. The released planar and spherical flat controls hold that boundary fixed. The full-domain planar check guards against this error.
- Schwarzschild successive radial maximum field changes were 0.00249 and 0.000155. At fixed m = 8 the Kerr change from 1,000 to 2,000 was 0.000132. At 1,000 intervals per unit the changes for m = 4→8, 8→12 and 12→16 were 0.401, 0.0182 and 0.00109. The coarse polar grid is inadequate for high precision.
- Moving the inner Schwarzschild edge from 0.35 to 0.30 at 1,000 intervals changed q,p,u over the common grid by at most 2.05e−7, 3.50e−5 and 1.35e−5 respectively. A preliminary 1e−6 gate over all three quantities failed near excision. The reported interior check explicitly restricts to r ≥ 0.5, with maximum change below 1.2e−12 there. The full differences remain in [verify.txt](verify.txt). The zero-spin angular reduction agrees within 1e−6. The probe derivative check compares a fourth-order time difference with p along the trajectory.
- Concentration uses the fraction of sampled density r²[(p²+u²)/(2μ²)+1−cos q] inside a moving interval, with fractional cell overlaps at its ends. Replace the potential term by q²/2 for the linear control. Omit r² for the planar case. No Kerr energy fraction is inferred from this spherical formula. The 90% diagnostic and half-width of 0.08 are exploratory choices.
- Pair tests smooth that spherical density with a Gaussian of standard deviation 0.012. Base peak detection requires prominence 10% of the frame maximum and a minimum center separation of 0.07. The sensitivity run uses widths 0.006, 0.012 and 0.018, prominences 5%, 10% and 20%, and minimum separation 0.04. The maximum field departure from adding two individual simulations is a nonlinearity diagnostic, not an interaction-energy measurement.

## Receiver

An ideal test beacon emits a signed sample every 0.002 units of proper time. No detector noise from propagation, missing transmissions, redshift-dependent detection floor or coupling of this invented beacon to matter is modeled. In Schwarzschild, outgoing radial rays satisfy dr/dt = 1−1/√r. Outside, an antiderivative of dt/dr is F(r) = r+2√r+2 log(√r−1). Arrival times relative to the initial signal at the same fixed receiver are t + F(1.2) − F(r(t)) in coordinate time. A stationary receiver converts intervals to proper time by multiplying by √(1−1/r_receiver). A positive travel delay diverges as the emitter approaches the horizon. Nothing from inside is included.

For sample i the synthetic reading is yᵢ = qᵢ + 0.7 + 0.02 sin(1.17i) with i starting at zero, from the 2,000 mesh. Test candidates are generated on the 1,000 mesh. Each candidate series h has predicted readings αhᵢ + b, with a common arbitrary b and absolute per-reading tolerance 0.03. For each pair i,j require |(yᵢ−yⱼ)−α(hᵢ−hⱼ)| ≤ 0.06. This condition is necessary and sufficient because the implied intervals for b must intersect. Intersect all gain intervals with [0.6,1.4] or use α = 1. The adjacent minimax half gap in trials.txt is the peak-to-peak difference divided by four, for two candidates each allowed a free offset and the same error tolerance. Classification counts are specific to these trials.

## Context

- [Doran, A new form of the Kerr solution](https://arxiv.org/abs/gr-qc/9910099) and [coordinate comparison](https://doi.org/10.1007/s10714-022-03025-z).
- [Flat sine-Gordon breather example](https://arxiv.org/abs/hep-ph/9409452) and [Dimensional deformation of sine-Gordon breathers into oscillons](https://doi.org/10.1103/PhysRevD.108.096017). The latter concerns dimensional deformation and motivates caution about treating a higher-dimensional configuration as an exact breather.
- [Previous PAN study](../013/README.md). Parameter choices, phase comparisons and hypothetical receiver tests here are our model decisions. No priority, physical validation or formal verification claim.

### Full-grid boundary retest

[boundary.py](boundary.py) repeats the inner-edge displacement at four resolutions without excluding the boundary layer. It uses the original absolute 1e−6 criterion on all three unscaled quantities over the common output grid. The largest change was in p. At 500, 1,000, 2,000 and 4,000 radial intervals per unit it was 2.73e−4, 3.49e−5, 4.49e−6 and 5.71e−7 respectively. Only the 4,000 run passed the full criterion. For r ≥ 0.5 all four passed. This is an excision sensitivity test on the Schwarzschild 0.94 seed. It does not give a continuum error bound on the other runs.
