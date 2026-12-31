# PAN-JANUS-MIRROR-008 · Energy across a reflection fold

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell requested the energy, bounds and resolution extension of 007. Val prepared the calculations and the finite-resolution counterexample for Commons review. Certification remains with Lucas.

Open [Janus-008.html](Janus-008.html) offline. At time zero compare A and B. Use **Resolution trap** with K = 2 and then K = 17. The first panel uses numerical trajectories. The second draws the exact initial patterns evaluated on a display grid. The independent variable is a dimensionless time, and energy means spatial mean kinetic energy per unit mass.

| Question | Result | Kind of evidence |
|---|---|---|
| Can equal visible fields and equal energies conceal opposite transfer rates? | Yes, +0.6 and −0.6 at the initial instant | Exact initial data and numerical evolution |
| Can a visible record bound hidden energy? | Two lower bounds, including one useful when the visible field vanishes at an instant | Identities and inequalities below |
| Can the visible movie alone always give a finite upper bound? | No. A shear with arbitrary amplitude remains invisible | Exact solution |
| Can coarse data mistake unresolved visible motion for hidden energy? | Yes, even with any prescribed finite number of initial derivatives | [Construction and proof](RESOLUTION.md) |

## 1 · Energy budget

Use the unforced, zero-mean, smooth 2D incompressible Navier–Stokes system on the periodic square [0,2π)² from [007](https://github.com/SireLuke/PANoRAMic.os/blob/f5bf61cb994f4d01ef490d151238a420774d4ced/experiments/janus_mirror/007/README.md). Viscosity ν = 0.05 in the experiments. For the stream function ψ let U = (ψ_y,−ψ_x), ω = −Δψ. Use ⟨·⟩ for spatial average. The orthogonal involution R sends U(x,y) to (U₁(x,−y),−U₂(x,−y)). Set E = (U+RU)/2 and O = (U−RU)/2. The curl of E is W = [ω(x,y)−ω(x,−y)]/2. Reflection parity differs from scalar averaging.

Define K_V = ⟨|V|²⟩/2, D_V = ν⟨|∇V|²⟩ and S(V) = [∇V + (∇V)ᵀ]/2. Orthogonality gives K_U = K_E + K_O. Dot the projected equations in 007 with E and O and average. Pressure drops out by incompressibility. Periodicity kills the integrated advection of |E|² and |O|². Integration by parts in the remaining mixed term gives

    T = −⟨ E · (O·∇)O ⟩ = ⟨ Oᵀ S(E) O ⟩
    K_E′ =  T − D_E
    K_O′ = −T − D_O
    K_U′ = −D_E − D_O.

Positive T transfers energy into E. The total never grows, although either component can grow. T measures exchange between symmetry components, not a flux across spatial scales.

### Opposite transfers

Take ψ = A cos x + B cos(2y) + c sin x sin(2y). Only the term with coefficient c contributes to E. The exact initial values are

    K_E = 5c²/8             K_O = A²/4+B²
    D_E = 25νc²/4           D_O = ν(A²+16B²)/2
    T = 3cAB/2.

| Run | (A,B,c) | K_E | K_O | T | K_E′ | K_O′ | K_U′ |
|---|---|---:|---:|---:|---:|---:|---:|
| A, outward | (1,1,0.4) | .10 | 1.25 | +.60 | +.55 | −1.025 | −.475 |
| B, inward | (−1,1,0.4) | .10 | 1.25 | −.60 | −.65 | +.175 | −.475 |
| Mirror of A | (−1,−1,0.4) | .10 | 1.25 | +.60 | +.55 | −1.025 | −.475 |
| 007 baseline | (1,1,0) | 0 | 1.25 | 0 | 0 | −.425 | −.425 |

A and B share the complete initial visible velocity, even the same total energy loss rate. The sign of transfer remains unresolved from that snapshot. The simulation brackets a later transfer reversal for A between t = .74 and .76 and for B between .32 and .34. These brackets come from stored samples, not certified crossing times. Simultaneous sign reversal of A and B preserves the visible history and the energy exchange by reflection.

## 2 · Lower bounds available from a visible history

**Power.** If L ≥ sup ||S(E)|| in spatial operator norm and L > 0, the budget yields

    K_O ≥ |K_E′ + D_E|/(2L).

The code takes L = ½ Σ |Ŵ(k)| for the normalized Fourier coefficients of W. Each divergence-free plane wave contributes a strain matrix of operator norm |Ŵ(k)|/2 in its wavevector basis. The triangle inequality gives the bound. For vanishing strain this diagnostic returns the trivial zero.

**A test velocity.** Let h = sin x sin(2y), X = (h_y,−h_x) and M = 4⟨Wh⟩ = 4⟨E·X⟩. Since ΔX = −5X, testing the visible equation against X gives

    Q = (M′ + 5ν M)/4 − ⟨Eᵀ S(X) E⟩ = ⟨Oᵀ S(X) O⟩
    K_O ≥ |Q|/4.

Indeed the traceless strain has first diagonal entry 2 cos x cos(2y) and off-diagonal entry −3 sin x sin(2y)/2. Its squared norm is at most 4, by cos²x cos²(2y) + sin²x sin²(2y) ≤ 1. For the baseline at t = 0, E = 0 and T = 0, but M′ = 6 so the second bound gives K_O ≥ 3/8. True K_O is 5/4. If the narrower two-mode family is independently known, |AB| = |M′|/6 and K_O ≥ |AB| by the arithmetic–geometric mean inequality. That stronger value 1 requires the prior.

**What a movie buys.** Integrate Q over [0,b]. Replace the integral of M′ by M(b)−M(0). The time average of K_O is at least |∫Q|/(4b). This avoids pointwise differentiation. Over [0,.8] the baseline yields about .29644 against a simulated mean of .97295. Numerical quadrature here has no rigorous error enclosure. Uncertainty in a measured Q can be handled by subtracting an independent absolute error bound before taking the positive part and dividing by four. Without a defensible bound on that error, the plug-in estimate is not certified.

**No universal upper bound.** For ψ = a exp(−νt) cos x the nonlinear advection vanishes and E is identically zero. Yet K_O = a² exp(−2νt)/4. Any finite proposed upper bound based only on the zero movie can be exceeded by changing a. If an initial energy cap C is known, K_O(t) ≤ C−K_E(t) by decay. The lab control uses a = 4.

## 3 · What survives changing resolution?

Changing the numerical grid tests solver convergence. Filtering a fixed solution tests what a detector retains. The two tests answer different questions.

**Numerical refinement.** The solver uses Fourier differentiation, strict componentwise cutoff |kᵢ| < N/3, zero mean, classical RK4 and 41 diagnostic times through t = .8. A finer 96² / 320-step integration serves as the reference. The code compares shared nodes and measures T both through strain and the two component energy derivatives. The maximum sampled balance residual on the five 48² runs was below 1.1 × 10⁻¹⁵. This tests algebraic consistency. The separate integrated energy budgets used Simpson quadrature and closed within 4.0 × 10⁻⁸.

| Case | 24² / 160 max curl difference | 48² / 160 max curl difference | 48² / 160 absolute T difference |
|---|---:|---:|---:|
| Baseline | .00525 | 1.37 × 10⁻⁶ | 1.16 × 10⁻¹¹ |
| A | .01603 | 1.19 × 10⁻⁵ | 1.31 × 10⁻¹⁰ |
| B | .01249 | 3.66 × 10⁻⁵ | 1.49 × 10⁻¹¹ |

These are final-time comparisons, not error bounds relative to the continuum. See results.json for matched-step comparisons and all trajectories.

**Detector cutoff.** Let E = L + H split visible velocity into a retained square |k|∞ ≤ K and its high-frequency tail. For K ≥ 2 the mixed test mode survives. Use Q_L with L in place of E in the quadratic term. Suppose K_H ≤ δ independently. Only the retained strip K−2 < |k|∞ ≤ K couples to H through S(X), whose frequencies are (±1,±2). If that strip has energy J, Cauchy–Schwarz gives

    |Q_L − Q| ≤ 8√(Jδ) + 4δ
    K_O ≥ max(0, |Q_L| − 8√(Jδ) − 4δ)/4.

The factors follow from expanding two cross terms and one tail square with ||S(X)|| ≤ 2. For K = 1 the required mode is missing and the diagnostic is unavailable. If an upper bound Z on the visible enstrophy ⟨W²⟩/2 is available, δ = Z/(K+1)² suffices. Otherwise the tail budget needs its own justification.

At t = .8 in the 48² baseline, simulated K_O ≈ .668294. Using the actual simulated tail as a test budget yields lower bounds .128264 at K = 2, .160888 at K = 4 and .160971 at K = 8. The full-field test gives .160971. A coarse observer does not automatically know this tail. [The counterexample](RESOLUTION.md) shows why dropping it is unsafe.

## Replay and provenance

Install requirements.txt in an isolated Python 3.12 environment with Node 18+ on PATH. Run `python -B replay.py` from the extracted packet. It hashes the archive contents, recomputes both rational controls and the simulation, compares stored diagnostics and the lab data, and runs the stand-in JavaScript checks. Exact JSON must match byte for byte. Numerical comparisons allow small floating-point variations. The display rounds values. Stand-in controls do not verify browser rendering.

- [MIT OpenCourseWare lecture 24](https://ocw.mit.edu/courses/18-336-numerical-methods-for-partial-differential-equations-spring-2009/f37c267439433cc6f62b0dec078e3d4f_MIT18_336S09_lec24.pdf) provides background on the vorticity formulation and pseudospectral method.
- Predecessor archive PAN-JANUS-MIRROR-007.zip SHA-256 is `c52337a2886a22fded3d23e8dea61db6f978b12082fd5f153d430bca2032ddd5`. The parent repository contains 007. This packet is executable on its own.

All flow results concern the 2D periodic model. The separate 3D global regularity question is outside scope. No physical calibration, novelty or formal-verification claim.
