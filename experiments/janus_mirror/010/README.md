# JANUS MIRROR 010 · The adaptive observer

**Proposed · PASS WITH SCOPE · 31 December 2026**  
Lucas Thouvenell proposed obscuring the double slit from a principal observer and using triplets of angled mirrors. Val (Veldora) developed these models and checks for Commons review. Certification pending.

[Offline lab](Janus-010.html) · [Replay output](receipt.txt) · [009 assumptions](../009/README.md)

## 1 · A third mirror that moves

Keep the first horizontal and the diagonal fold from 009. Choose the remaining horizontal line y = a after observing the first. Restrict the stream to

    ψ = [√2 sin(ny) + s(cos(nx)+cos(ny))]/n,   n = 1,…,N, s = ±1.

Each is a Laplacian eigenfunction so it evolves by scalar viscous decay as in 009. Use the same initial state for all measurements, or compensate known decay and include resulting error. Error is bounded separately per view in vector RMS. The question is which candidate produced the views.

The first fold isolates the sine term. Its velocity has unit RMS and different frequencies are orthogonal, so error below 1/√2 identifies n by nearest template. The diagonal fold cannot distinguish the signs either, since their difference is symmetric under exchange. It is a consistency check here and can be omitted. For the remaining horizontal fold, the x cosine cancels. Half the distance between signs is

    d(n,a) = |sin(na)|/√2

by subtracting reflected cosines and taking the RMS of the derivative. Strictly smaller error distinguishes the signs. At equality the midpoint works for both. Selecting a = π/(2n) maximizes d for the inferred n. If multiple frequencies remain, abstain from this rule.

For any fixed a, two of 0,a,…,Na modulo π are within π/(N+1), so the best worst-case d is sin(π/(N+1))/√2, attained at a = π/(N+1). At N = 8 and error 0.30 the adaptive design guarantees recovery while every such fixed design admits an ambiguous pair. This comparison holds only with the first two lines fixed and the last line horizontal. A visible frequency tag is essential to this argument. It does not solve unrestricted flow recovery. The code evaluates projections and spectral derivatives on a 40×40 grid for all 16 cases at N = 8. Smaller N rows evaluate the formula.

## 2 · Lucas's obscured double slit

Proposed optical layout, no hardware run. A coherent source illuminates both slits. A diffuse screen receives the interference pattern. Block the camera's direct view with a baffle outside the illuminating beam. Place three plane mirrors on the camera side of the screen, each facing both its assigned screen patch and the camera. At each mirror the normal bisects the angle between directions to the patch and to the camera. Use separate image regions and shield stray light. The mirrors relay the screen after intensity formation. They do not look back into individual slits. Mirror tilts select positions, not optical phase shifts.

First calibrate dark offsets, linear gains, image reversal, patch width, timing and fringe pitch with a known pattern. Use a common spatial origin, a stable pitch and equal narrow apertures. Sample at positions 0, p/3 and 2p/3 relative to that origin, p the fringe pitch. Hold the screen envelope approximately constant or correct it independently. For a real test predeclare a tolerance including residual calibration error. Compare against a separate direct screen reference, repeated views of the same patch, blocked-slit controls and deliberately shifted pitch. Blocked-slit runs require separate exposures. No human observer is needed in the apparatus.

For calibrated intensity I(θ) = A + B cos θ + C sin θ the three phases are 0, 2π/3, 4π/3. Orthogonality gives A = mean(I), B = 2 mean(I cos θ), C = 2 mean(I sin θ). For A > 0 visibility is hypot(B,C)/A. The peak phase atan2(C,B) is undefined at zero contrast. Three distinct phases give rank three since a line intersects the unit circle at most twice. Three duplicate patches have rank one. A single camera seeing a whole fringe may already supply enough samples. The count concerns independent intensities under this model.

**Adversarial control.** I₁ = 1 + 0.6 cos θ and I₂ = 1 + 0.6 cos(2θ) both read (1.6, 0.7, 0.7). They represent alternative pitch models, not two histories with identical known pitch. The triplet cannot validate its own sinusoidal assumption. Choose the next patch to maximize the surviving predictions' disagreement. At θ = π the gap reaches the triangle-inequality ceiling 1.2. Move one mirror to p/2 after saving the first three readings, assuming stability. The two specified hypotheses are separated for absolute reading error below 0.6.

For a broader consistency test the single-harmonic prediction at π is (−I₀ + 2I₁ + 2I₂)/3, with indices here denoting the three patches. If each of four readings has absolute error ≤ ε, residual magnitude above 8ε/3 rejects that model by the triangle inequality. Passing cannot prove the model. An unknown envelope or camera nonlinearity could also cause rejection.

## 3 · Physical limits and replay

This is classical intensity sampling. Which-slit information is a different measurement. For a balanced two-path model with pure marker states, visibility is the magnitude of their overlap and optimal path distinguishability obeys D² + V² = 1 in the ideal case. More generally see [Englert (1996)](https://doi.org/10.1103/PhysRevLett.77.2154) and the [Walborn et al. double-slit experiment (2002)](https://doi.org/10.1103/PhysRevA.65.033818). No quantum eraser, photon-path reconstruction or observer-consciousness effect is tested.

Use Python 3.12 with NumPy 2.3.5 as in 008. From this directory run

    python -B replay.py > actual.txt && diff -u receipt.txt actual.txt
    node test-demo.cjs
    sha256sum -c SHA256SUMS

The optical checks are synthetic and noiseless except for the residual bound vertex test. Controls use a Node stand-in. Browser rendering and experimental calibration are unverified. No novelty, formal verification or 3D regularity claim.
