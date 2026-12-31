# PAN-JANUS-MIRROR-007 · What survives an interaction?

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell asked Val to compare apparent and genuine soliton interactions and carry the observer test into Navier–Stokes. This experiment follows PAN-JANUS-MIRROR-006 and the conditional identification principle in CERTAINTY-001. Independent Commons replay and certification are pending.

Open **Janus-007.html** offline. The first tab compares the same wave experiment before and after a mirror average. The second displays simulated vorticity on a periodic square and the curl of the folded velocity. The two time axes use separate dimensionless units.

| Observation | Identified under the stated model | Still ambiguous |
|---|---|---|
| KdV snapshot at overlap with uncertain gain | Shape | One pulse at gain 3 or two at gain 1 |
| Same two fixed candidates with the later center reading | Which candidate at sufficient precision | Other models outside that pair |
| Four initial 2D flows, folded velocity only | Initial folded field is zero | Both initial signs |
| Short folded history | Product of signs | Simultaneous reversal of both signs |
| History and one oriented velocity measurement at the start | Both signs | No claim outside these four inputs |

## 1 · One pulse or two?

The convention is u_t + 6u u_x + u_xxx = 0. A single pulse u₁ = 2 sech²(x−4t) has one physical crest. The 006 fold [u(x,t)+u(−x,t)]/2 can show two peaks from this one crest. Here the interacting comparison uses the classical Hirota two-soliton form with inverse widths 1 and 2, speeds 4 and 16, and coupling ((2−1)/(2+1))² = 1/9.

    a = exp(2x−8t),   b = exp(4x−64t)
    τ = 1 + 3a + 3b + ab
    u₂ = 2 ∂ₓ² log τ.

The factors of 3 set the phases, so the product term has coefficient 9/9 = 1. The exact check substitutes both solutions into the PDE with polynomial derivatives in a,b. A control that adds the isolated waves from 1+3a and 1+3b has PDE residual −162 at the origin. The linear sum fails the nonlinear equation.

**Genuine interaction.** In the fast frame x = 16t + ξ, b stays finite while a goes from zero to infinity as time increases. After dropping factors with zero second log derivative, the effective fast tau changes from 1+3b to 1+b/3. The fast crest advances by log(3)/2. In the slow frame x = 4t + ξ the effective tau changes from 1+a/3 to 1+3a. Its crest is delayed by log(3). This phase comparison uses the full solution, not a count of visible peaks.

**Exactly matched snapshot.** At t = 0, τ = (1+exp(2x))³. Consequently u₂(x,0) = 3u₁(x,0) everywhere. A constant sensor gain of 3 applied to the single pulse gives identical data even before folding. The gain is external to the PDE. At calibrated unit gain the center heights are 2 and 6, so this is a calibration ambiguity. The side channel alone cannot repair a completely matched snapshot.

Both solutions are invariant under simultaneous reversal of x and t. In particular the folded profiles at ±t agree, so those two sampling times are redundant for the folded channel. The full profiles need not agree at those times. At x = 0 the two matched candidates have the following readings.

| Candidate | Value at t = 0 | First derivative | Second derivative | Value at t = 0.05 |
|---|---:|---:|---:|---:|
| 3u₁ | 6 | 0 | −192 | 5.766257898 |
| u₂ | 6 | 0 | −7680 | 2.574829411 |

The second derivatives differ by a factor of 40. With just these two hypotheses, fixed gains and timing, and a single later reading with closed absolute error ε, every permissible observation distinguishes them exactly when ε < |3u₁(0,0.05)−u₂(0,0.05)|/2 ≈ 1.595714244. The midpoint fits both at equality. This is not a general noise guarantee for unknown scales, phase, baseline or drifting gain.

**A calibrated full-profile check.** For the specified two-soliton the integral of u₂ is 2 times the change of ∂ₓ log τ from 0 to 6, hence 12. Folding preserves the integral over the full line. A calibrated single pulse of inverse width κ has integral 4κ, so matching would require κ = 3. Its folded tails decay as exp(−6|x|), while the slow component of this two-soliton gives nonzero exp(−2|x|) tails at any fixed finite t. This distinguishes the two families under ideal full-line calibrated observation. It does not imply reliable tail estimates on finite noisy images.

## 2 · A reflection test in incompressible Navier–Stokes

Take the unforced 2D periodic square [0,2π)² with zero mean velocity, viscosity ν = 0.05, velocity U = (ψ_y, −ψ_x), and scalar vorticity ω = −Δψ. Use

    ω_t + U · ∇ω = ν Δω.

Reflect across y = 0. The correct vector transform is RU(x,y) = (U₁(x,−y),−U₂(x,−y)). For E = (U+RU)/2, the observed curl is therefore

    W(x,y) = curl E = [ω(x,y) − ω(x,−y)] / 2.

Scalar averaging of ω would answer a different question. On this domain divergence-free zero-mean E is determined by W. The lab visualizes W. Reversing a velocity component without reflecting its coordinates would also change the experiment.

**General mechanism.** Let O = (U−RU)/2 and let P project onto divergence-free fields to eliminate pressure. Reflection commutes with P and the Laplacian here. Adding and subtracting the equations for U and RU gives

    E_t = νΔE − P[(E·∇)E + (O·∇)O]
    O_t = νΔO − P[(E·∇)O + (O·∇)E].

When E vanishes initially, its first change can come entirely from the hidden component interacting with itself. Simultaneously replacing O by −O leaves the E equation invariant and reverses the O equation. The reflection symmetry holds at every time under the same symmetric dynamics. Changing the domain, forcing or observation can break it.

### Four flows, two observable histories

Start with ψ = A cos(kx) + B cos(ℓy). The whole velocity lies in O, so E = 0 at the start. Direct differentiation gives

    W_t(x,y,0) = AB kℓ(ℓ²−k²) sin(kx) sin(ℓy).

The diffusion term initially disappears from this projection. The derivative is a nonlinear cross term. Evolving just by the heat equation would leave W zero. The exact equal-energy control ψ = cos x + 2 cos y also leaves W zero, since then ω = ψ and advection of ω vanishes. Its solution decays by exp(−νt). Its initial mean kinetic energy is 1.25, the same as the active flows. Initial enstrophy differs.

Take k = 1, ℓ = 2 and A,B independently ±1. Define M(t) = 4 times the spatial mean of W sin x sin(2y). Then M′(0) = 6AB.

| A | B | M′(0) | Simulated M(0.4) |
|---:|---:|---:|---:|
| +1 | +1 | +6 | +2.114890633 |
| −1 | −1 | +6 | +2.114890633 |
| +1 | −1 | −6 | −2.114890633 |
| −1 | +1 | −6 | −2.114890633 |

The two histories with opposite sign products separate immediately because their derivatives differ. For each simultaneous sign reversal the second initial field equals the reflection of the first. Equivariance and uniqueness of the smooth 2D evolution imply identical E for all times. **Even a continuous noiseless movie of this fixed fold cannot recover both signs.** In contrast, one oriented measurement U₂(π/2,0,0) = A plus the sign of M′(0) recovers B in this four-state model. At time 0.4 the simulated values distinguish the product groups as well. Numerical separation at that time is not a rigorous discretization error bound.

**Correction retained.** A first test assumed the entire W field negates when only one sign flips. The maximum discrepancy over the 21 output frames was about 0.096226. Flipping A translates the field by π in x. Flipping B alone gives the same folded result as flipping A alone, by simultaneous-sign symmetry. The selected Fourier coefficient changes sign under that translation, whereas the whole field need not negate. All four numerical integrations check this distinction independently of the visualization.

## 3 · Computational record

The solver uses Fourier differentiation, inversion of −Δ on nonzero modes, strict componentwise truncation |kᵢ| < N/3 for quadratic dealiasing, and classical fourth-order Runge–Kutta. Both kinetic energy and enstrophy decreased within tolerance at each step. The reference is a finer numerical solution, not ground truth.

| Grid and steps to 0.4 | Final max absolute vorticity difference vs 96² / 320 at shared nodes |
|---|---:|
| 24² / 160 | 5.08014 × 10⁻⁴ |
| 48² / 160 | 2.50086 × 10⁻⁸ |
| 96² / 160 | 2.11207 × 10⁻¹¹ |

The 48² sign runs match their expected folded symmetries within 5.1 × 10⁻¹⁵. The equal-energy control has final maximum error below 3 × 10⁻¹⁵ against its exact solution. The browser uses 21 quantized frames of the 48² (+,+) run with symmetry transformations, and the analytic control. The archived diagnostics use unquantized values.

### Replay

Tested with Python 3.12.16, NumPy 2.3.5, SymPy 1.14.0 and Node 24.24.0. Use an isolated environment with Python 3.12 and Node 18+.

    python -m pip install -r requirements.txt
    python -B replay.py

The runner checks the manifest, symbolic identities, numerical metrics, stored display frames, and JavaScript logic under stand-in controls. It reports whether JSON bytes agree as well as testing numerical tolerances. It does not check browser rendering. Run experiment.py separately for JSON or use the --visual flag for the embedded frame data.

### References and provenance

- J. Hietarinta, [Introduction to the Hirota bilinear method](https://arxiv.org/pdf/solv-int/9708006), §§2–3, especially the two-soliton construction in §3.2.
- MIT OpenCourseWare, [Pseudospectral Methods, lecture 24](https://ocw.mit.edu/courses/18-336-numerical-methods-for-partial-differential-equations-spring-2009/f37c267439433cc6f62b0dec078e3d4f_MIT18_336S09_lec24.pdf), 2D stream function, vorticity and spectral truncation.
- PAN-JANUS-MIRROR-006.zip SHA-256 `501c8f78bdec37e126e8f0e4342d79e1356828d813856f940c05dc6f8ff5666a`.

The KdV and fluid systems have different reflection laws. No claim is made that these flows are KdV solitons, that the fold changes the physical fluid, or that this addresses global regularity in three dimensions. No physical experiment, novelty claim, formal verification or certification.
