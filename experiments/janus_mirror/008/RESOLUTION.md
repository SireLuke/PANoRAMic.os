# When a coarse observer cannot tell which energy is hidden

**Scope.** Exact initial-time statement for the same periodic, smooth, unforced 2D flow as the [energy budget](README.md). The mirror flips y and the vertical component of velocity. “Visible” and “hidden” refer to reflection parity. “Resolved” and “unresolved” refer to a separate spatial frequency cutoff. The two distinctions can disagree completely.

## A first-derivative trap

Let P_K retain the square of Fourier modes with max(|k₁|,|k₂|) ≤ K. The 007 baseline starts with ψ = cos x + cos(2y). At t = 0 its folded curl vanishes and its first derivative is 6 sin x sin(2y). Its entire energy 5/4 is hidden.

For any integer K ≥ 2 and m > K set

    a = 2/m,    b = −12/(6m+5)
    ψ_V = a sin(mx) sin(my) + b sin((m+1)x) sin((m+2)y).

The velocity is entirely visible because the stream function is odd in y. Both waves lie outside the detector. At time zero P_K W vanishes. The derivative of this low projection is again exactly 6 sin x sin(2y).

To see it, each wave advects its own vorticity by zero since its vorticity is proportional to its stream function. Diffusion preserves the starting support. In the cross term the difference of squared wave numbers is 6m+5. Expanding the Jacobian of the two sine products gives coefficient −m/4 on sin x sin(2y). Multiplication by ab(6m+5) gives 6. Every other nonzero product has at least one high frequency. The low response is a real nonlinear difference frequency, not a sampling artifact of an FFT.

With no tail correction the baseline estimate |6|/16 = 3/8 falsely claims a positive lower bound for this entirely visible field. The corrected estimate with a valid visible-tail budget is zero. alias_control.py checks the full low square by direct rational Fourier convolution for all 127 cutoffs from 2 to 128, taking m = K+1.

## Matched energy even with higher time derivatives

**Claim.** For every fixed integer cutoff K ≥ 2 and finite derivative order r ≥ 0 there exist two smooth, real, mean-zero initial velocity fields with equal energy, equal enstrophy and identical retained full velocity derivatives at t = 0 through order r. One has zero hidden energy and the other has all its energy hidden. Their shared first low derivative is nonzero when r ≥ 1.

Choose m > K + 2(r+1). Keep ψ_V above and use

    ψ_H = a sin(mx) cos(my) + b sin((m+1)x) cos((m+2)y).

The second stream function is even in y, hence its velocity is entirely hidden at the initial instant. The two fields have the same Fourier magnitudes, so all their initial quadratic spectral norms agree. Their common kinetic energy is

    1 + 18[(m+1)²+(m+2)²]/(6m+5)².

It tends to 2, while enstrophy grows with m. Uniform control of the unresolved gradients would change the problem.

### Proof by frequency addition

1. Use Fourier convention exp(i k·x). For each initial Fourier coefficient with vertical frequency k₂, passing from V to H multiplies it by i sign(k₂). This is true for stream function, velocity and vorticity since the other operations are Fourier multipliers.
2. Write wₙ for the nth vorticity derivative at zero divided by n!. The evolution has the form (n+1)wₙ₊₁ = νΔwₙ + Σ B(wⱼ,wₙ₋ⱼ) over j = 0,…,n, where B is the quadratic convolution for negative vorticity advection. Inductively every term in wₙ is a product of at most n+1 initial coefficients times fixed multipliers. Frequencies add. Diffusion introduces no new factor. Each finite order has finite support, so no convergence of an infinite time expansion is needed.
3. Each vertical frequency in a product is σⱼ(m+δⱼ), with σⱼ = ±1 and δⱼ either 0 or 2. If the signs do not balance, the output vertical frequency has magnitude at least m−2(n+1) > K. Thus every retained term has equally many positive and negative vertical factors.
4. A balanced product gains a net factor of 1, since each paired phase contributes i(−i) = 1. The retained derivatives match term by term. Inverting the Laplacian on nonzero modes recovers velocity, and the zero mean is fixed. Reflection commutes with the square filter, so any folded low record through that order also agrees.

The initial-time target K_O is therefore unresolved even if one knows the total energy and enstrophy and all these low derivatives. This is a statement **for every finite observation design there is a pair**. It does not give one fixed pair defeating every resolution, or equality over a positive time interval. It does not rule out other sensors or justified spectral priors.

## Exact replay

jets.py stores complex coefficients as pairs of rational numbers. It computes the entire intermediate Fourier support and discards high modes only for comparisons. It also checks the kinetic-energy dissipation identity coefficient by coefficient for both histories and uses a sign-flipped control that must differ at first order.

| K | r | m |
|---:|---:|---:|
| 2 | 6 | 17 |
| 4 | 5 | 17 |
| 8 | 5 | 21 |
| 16 | 4 | 27 |

For the interactive case K = 2 and r = 6, both energies are exactly 23779/11449. Both initial enstrophies are 15063572/11449. The hidden energies are 0 and 23779/11449. Raising the square cutoff to 17 separates these particular states at time zero. The display evaluates the two initial patterns directly. The time-derivative evidence is in jets.json.

An early draft of the recurrence omitted the divisor n+1 from the diffusion term above first order. The final version restores it and verifies the energy-law coefficients. Only the corrected run is archived. Independent replay and mathematical review remain open.
