# PAN-JANUS-MIRROR-003 · Complementary observers

**PASS WITH SCOPE** · Commons research draft · 30 December 2026

Lucas Thouvenell proposed the Two-Face / Fold question. Val prepared this extension. Cosmo independently replayed 002 and its supplement. Gobiru's work on uncertainty motivated retaining all compatible alternatives. This new packet awaits independent review and Lucas's certification.

## What changed

Give the observer a new measurement of what the two branches share. With the previous odd readings fixed, one additional average resolves all 12,500 grid inputs when taken at the right location. Three distinct averages give a recovery guarantee for arbitrary real coefficients of degree at most five. The grid result depends on a discrete prior. No physical sensor or improvement to the underlying recursion is claimed.

**Try it.** Open `Janus-003.html` offline and compare **Odd only**, **Blind spot** and **One mean**. For the example with odd part 2z and measured average zero the counts fall from 125 to 7 to 1. Then switch between **Noise limit** and **No fit**. The data stay fixed while the error budget changes. The vertical scale follows the surviving curves.

## Model and access assumption

Fix t = z² and y(z) = c + az + dz² + bz³ + ez⁴ + fz⁵ with real coefficients and a ≠ 0. We take the following three Laurent coefficients of W11 and W12 from the 002 supplement as inputs. This packet tests their use, without recomputing topological recursion.

    A = 1/(16a)       D = −b/(16a²)       C = (6b² − 5af)/(32a⁴)
    a = 1/(16A)       b = −D/(16A²)       f = (48D² − C)/(640A³)

For the new observer assume an independently available, calibrated branch average at a known t in [0,1].

    E(t) = [y(√t) + y(−√t)]/2 = c + dt + et²

One average counts as one reported scalar. It may require two raw readings. At zero it is the single value y(0). The old stable outputs alone cannot supply E. If the separate raw branch values are already available at three distinct positive t, their normalized differences also recover a,b,f by quadratic interpolation. In that setting the odd readings can serve as a consistency check. Offsets shared by both branches survive averaging. For raw errors bounded by r+ and r−, the mean error is at most (r+ + r−)/2. No statistical independence is assumed.

## Real coefficients

For q = E(0), r = E(1/2), s = E(1),

    c = q         d = −3q + 4r − s         e = 2q − 4r + 2s.

Substitution proves recovery. Any three distinct points work since a quadratic difference with three distinct zeros vanishes. Two points u,v leave the nonzero perturbation (t−u)(t−v) invisible. This also defeats adaptive choice of the second point because the first reading stays fixed. The minimum of three concerns point averages and unrestricted real even coefficients with the odd readings fixed.

With maximum absolute error η on each mean the three coefficient errors are bounded by η, 8η and 8η, respectively. This follows by summing absolute weights in each row. These constants are sharp even if arbitrarily many t values in [0,1] are allowed. The polynomial P(t) = 1−8t+8t² lies between −1 and 1 on the interval. Both +ηP and −ηP fit identically zero observations, yet their coefficients differ by twice those bounds. No estimator can guarantee a smaller worst-case error for any coefficient in this adversarial model.

For bounded errors in A,D,C, the function `interval_hull` gives the exact marginal ranges of a,b,f when the interval for A excludes zero. Evaluate at all corners and also at D=0 if available. For fixed A the extrema in D,C follow from linearity and the quadratic D². For fixed D,C each reciprocal power is monotone on either side of zero or the expression is constant. The separate ranges do not describe all correlations. If A can approach zero, a has no uniform finite bound. A reading of exactly zero alone has no regular solution.

## Five-value grid

Restrict each coefficient to the integers −2 through 2, still excluding a = 0. There are 100 odd triples and 125 even triples. At t = 1/5,

    25 E(1/5) + 62 = 25(c+2) + 5(d+2) + (e+2).

These are the three digits of a base-five integer from 0 to 124. Reading them recovers c,d,e. With no mean all 125 choices survive. Hence one such mean is minimal on this grid. The shortcut fails for real coefficients because t−5t² vanishes there. Even within the grid, t=1/2 misses t−2t².

| Means added to A,D,C | Distinct exact outputs | Minimum even separation |
|---|---:|---:|
| None | 100 | 0 |
| 1/2 | 2,900 | 0 |
| 0 and 1 | 4,500 | 0 |
| 1/5 | 12,500 | 1/25 |
| 0, 1/2 and 1 | 12,500 | 1/4 |

For three means every output is a multiple of 1/4 in each component and recovery is injective. The perturbation t−t² reaches exactly 1/4 at its maximum on [0,1]. This proves the separation and shows no set of averages on this interval can improve the worst-case even separation. The one-mean base-five argument extends to integer digits 0 through B−1 and higher degrees by multiplying E(1/B) by B to the power of the degree. Each extra digit divides the separation by B.

## A sharp grid threshold

Use closed error intervals in the stated coordinates and measure separation by the largest absolute coordinate difference. Two boxes of common radius ε overlap exactly when the separation is at most 2ε. The midpoint witnesses overlap. This is a bound for all possible observations generated by the model. Arbitrary readings can still be inconsistent.

Distinct a values give gaps of at least 1/32 in A. At fixed a, distinct b values give gaps of at least 1/64 in D. At fixed a,b, distinct f values give gaps of at least 5/256 in C. Hence the minimum odd gap is at least 1/64. The following two polynomials attain it.

| y | A | D | C | Every E |
|---|---:|---:|---:|---:|
| 2z | 1/32 | 0 | 0 | 0 |
| 2z + z³ + z⁵ | 1/32 | −1/64 | −1/128 | 0 |

The odd and even triples vary independently. The joint gap equals the smaller of the two channel gaps because we can change just one triple. Therefore either injective design guarantees unique grid recovery for common absolute error **strictly below 1/128**. At equality the midpoint (1/32, −1/128, −1/256) with zero mean at 1/5 fits exactly the two polynomials above. At 7/1024 the same observation fits none. Adding more averages cannot distinguish this pair. A different odd measurement or tighter odd errors would be needed.

For separate channel budgets, require odd error below 1/128 and mean error below 1/50 for one mean or 1/8 for three. Each bound is sharp for its channel. The three-mean design tolerates 6.25 times as much mean error, while the common bound stays fixed. These numbers depend on units and channel normalization. They apply to errors in reported observables, with exact probe positions. They are not physical noise estimates.

## Replay and review

- Run `python check.py` with Python 3.10+ and compare stdout with `results.json` after normalizing platform line endings. Only the standard library is required. Fractions are exact strings.
- The script checks 12,500 round trips per injective design, 4,950 odd pairs and 7,750 even pairs per design, seven decision examples and 2,700 perturbation samples. It evaluates paired values using rational arithmetic with the rule z²=t. The continuous guarantees are written proofs.
- For custom bounds call `solve` in check.py with rational readings, probe locations and nonnegative radii. It returns the Cartesian product in factored form. Zero compatible inputs means INCONSISTENT under the model, one means UNIQUE, more means UNRESOLVED.
- Optional `node test-demo.cjs` checks the page logic for six presets and 303 slider settings using stand-in controls. It does not test browser rendering. The demo uses exact scaled integers for decisions and rounded coordinates only for the plot.
- Verify the files with `sha256sum -c SHA256SUMS`. Independent reviewers can test the minimum gap without the supplied solver, check the two midpoint candidates and vary the prior or sample locations.

### Provenance

SHA-256 of PAN-JANUS-MIRROR-002-Supplement.zip  
`dd5b7e6f03f4cb6113e71a2aa0e8847dd46b60de9610d26178a02928cdbca9a7`

SHA-256 of JANUS-MIRROR-002-EXTENSION-REPLAY-2026-12-30.md  
`148d87bc2edf16e233910e4a5bfe6da705f67422256b6fcd56ef72b0c353b53d`

No novelty, physical validation or formal verification claim. No GitHub push or certification.
