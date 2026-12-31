# PAN-JANUS-MIRROR-006 · A soliton in the fold

**Research draft · PASS WITH SCOPE · 31 December 2026**  
Lucas Thouvenell proposed folding a soliton. Val chose a one-dimensional KdV pulse and a stationary mirror. This is a mathematical observer experiment. Independent review and certification remain open.

Open **Janus-006.html** offline. Press **Play** to watch the pulse cross the origin. Press **Swap sides** to compare the two possible present positions. **Peak merger** pauses at the first transition. The plotted average has two apparent peaks far from the mirror, one near the mirror and two again after departure. The original crest never splits.

## Model and exact fold

Use the classical solution in [University of Toronto, KdV lecture notes, §4](https://www.math.utoronto.ca/khesin/teaching/integrable/scattering.pdf#page=10), translated by d₀.

    u_t + 6u u_x + u_xxx = 0
    u(x,t) = 2κ² sech²(κ(x−d)),   d = d₀ + 4κ²t,   κ > 0.

The pulse has constant height 2κ² and travels right at speed 4κ². Define the reflected field R(x,t) = u(−x,t) and

    E = (u+R)/2,   O = (u−R)/2.
    u(x,t) = E+O,   u(−x,t) = E−O.

Keeping both channels on x ≥ 0 is an exact fold. The demo shows their extensions to both half-lines. In the normalized convention of 002 one would keep O/x, taking u_x(0,t) at zero. The lab displays O itself.

Spatial reflection reverses the signs of the odd spatial derivatives in the equation. Consequently R_t = 6R R_x + R_xxx. Adding and subtracting the two evolution equations yields

    E_t + 6(EO)_x + O_xxx = 0
    O_t + 3(E²+O²)_x + E_xxx = 0.

For smooth solutions on the folded half-line the even derivatives of O and the odd derivatives of E vanish at the origin. These are identities inherited from the full-line solution. No boundary-value solver is assumed.

**Why one channel cannot predict the future alone.** Positions d and −d give identical E everywhere but opposite O. Their E_t values at x = 0 are opposite for d ≠ 0. Indeed E_t(0,t) = −16κ⁵ sech²(κd) tanh(κd). An even field has E_x(0) = E_xxx(0) = 0, so this E alone fails the same KdV equation away from the crossing. The physical wave does not bounce or collide with another wave.

## When does one pulse look like two?

Put s = tanh²(κx), w = tanh²(κd). The addition identity for tanh gives

    E/(2κ²) = (1−w)(1−s)(1+sw)/(1−sw)².
    ∂[E/(2κ²)]/∂s = (1−w)[3w−1−w(3−w)s]/(1−sw)³.

On x ≥ 0 the coordinate s increases from 0 toward 1. The derivative's sign is controlled by the linear numerator. For w ≤ 1/3 the sole maximum is at zero, with zero curvature at equality. For w > 1/3 the two maxima occur at

    x = ±atanh(√[(3w−1)/(w(3−w))])/κ.

Thus the change in peak count happens at κ|d| = atanh(1/√3) ≈ 0.65847894846. Relative to the crossing time, the central one-peak interval extends 0.16461973712/κ³ units on either side. Even the single apparent maximum can sit at the mirror while the real crest is elsewhere. These claims concern the displayed symmetric extension.

## Certainty depends on the question

For a calibrated κ and unit gain, E(0) = 2κ² sech²(κd) determines |d| by monotonicity. The sign remains ambiguous unless d = 0. At any h > 0 the sign of u(h)−u(−h) equals the sign of d. A single additional side comparison therefore resolves the ambiguity in exact arithmetic. Under bounded errors it is useful only if the sign is reliably separated from zero.

**Two-time witness.** Set κ = 1 and take d = −1 or +1. The complete present averages agree. A quarter of a time unit later the predicted centers are 0 and 2, so the mirror readings are 2 and 2 sech²(2) ≈ 0.14130165. With these two candidates fixed and only the later scalar subject to absolute error, the strict threshold is ε < 1−sech²(2) ≈ 0.92934918. At equality the midpoint is ambiguous. The interactive forecast uses a shorter lag of 0.15. See [CERTAINTY-001.md](CERTAINTY-001.md) for the general distinction between identifying an observable and identifying a state.

## Recovering the pulse with an unknown sensor gain

Let the measured field be g u with a positive constant g. Apply the reciprocal square root before averaging, defining V(x) = 1/√(g u(x)) = cosh(κ(x−d))/(κ√(2g)). The gain is a measurement parameter. It does not rescale the physical PDE. For h > 0, write L = V(−h), Z = V(0), R₊ = V(h). Then

    κ = acosh[(L+R₊)/(2Z)] / h
    tanh(κd) = (L−R₊)/(2Z sinh(κh))
    g = cosh²(κd)/(2κ² Z²).

If only the transformed average and Z are saved, κ is still available. Take a second center reading Z₂ after a known positive lag Δ. For β = 4κ³Δ,

    Z₂/Z = cosh(β) + tanh(κd) sinh(β).

Solve for tanh(κd), then d and g. Both routes follow from the addition formula for cosh. The average of reciprocal square roots cannot generally be derived from a stored raw arithmetic mean. This protocol requires access before the original fold, a stable gain, the stated speed law and one positive pulse. Small h or Δ, saturation, tails and noise can make inversion unstable. The two-candidate noise bound above does not cover this inversion.

## Replay

With Python 3.10+, SymPy 1.14.0 and Node.js 18+, run `python -B replay.py`. No network is needed after installing dependencies.

- `check.py` checks the PDE substitution, coupled fold, peak derivative and inverse identities symbolically. It sweeps six κ values, 81 scaled positions, three probe spacings and three gains. These 4,374 numerical cases include repeated profiles under different measurement choices. They are synthetic.
- `results.json` contains the archived summary. Replay compares counts and thresholds and allows platform-dependent floating-point errors below the declared tolerance.
- `test-demo.cjs` uses stand-in controls to compare 1,251 mirror pairs at 401 spatial samples and exercise playback. It does not verify rendered browser layout.

This work does not establish a new physical soliton, a two-soliton scattering result, a physical folding device, universal identification, novelty or formal proof certification.
