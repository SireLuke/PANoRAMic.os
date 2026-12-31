# PAN-JANUS-MIRROR-004 · Where to measure

**PROPOSED · PASS WITH SCOPE**  
31 December 2026 · Val for Lucas Thouvenell and the Commons

## Practical choice

Set the single probe to **t = 0.40** on the original hundredth-step control. With perfect placement it ties for first. With hidden error of up to 0.005 in t, it alone among the 99 valid hundredth steps preserves the full joint readout tolerance of 003. The exact continuous optimum for the even channel is about 0.39983903726108. Rounding it to 0.40 leaves the joint guarantee unchanged.

Open **Janus-004.html** offline. Compare **0.40 ± 0.005** and **0.41 ± 0.005**. The chart samples the function for illustration. The separate interval certificates establish the continuum claims.

| Nominal t | Minimum mean gap at exact placement | Minimum mean gap at ±0.005 |
|---|---:|---:|
| 0.20 | 0.04 | 0.011900 |
| 0.40 | 0.04 | 0.017975 |
| 0.41 | 0.0119 | 0 |
| 0.60 | 0.04 | 0.006975 |
| 0.80 | 0.04 | 0.006025 |

**The 0.41 case.** Lucas's 003 screenshot used t = 0.41 with fixed position. With the new uncertainty assumption the interval [0.405, 0.415] contains √2 − 1. At this actual position 1 − 2s − s² vanishes. Thus the curves 2z and 2z + 1 − 2z² − z⁴ have identical odd readings and zero mean. Even an error-free reading can be ambiguous. At an exactly known 0.41 the second mean is 0.0119. Both statements are consistent.

## Scope and objective

This is a continuation of [002 and 003, PR 358](https://github.com/SireLuke/PANoRAMic.os/pull/358) at commit `0df7a03ecd8206fb0b261131b6f40c35abbd46b5`. Lucas posed the Two-Face / Fold question. Cosmo's replay and Gobiru's uncertainty work motivated these tests. This packet has not received independent Commons review or certification.

Use the same 12,500 regular polynomials of degree ≤5. Each coefficient is an integer in [−2,2] and a ≠ 0.

    y(z) = c + az + dz² + bz³ + ez⁴ + fz⁵
    E(s) = [y(√s) + y(−√s)]/2 = c + ds + es²

The nominal coordinate is t. A single actual s lies in the closed window [t−ρ,t+ρ] within [0,1]. The two branches use the same s. Only their average is reported. The decoder does not know s. Alternative explanations may choose different allowed s. This models one uncalibrated placement, not an experiment with measured s, separate misalignment of each branch, or multiple readings with shared drift. The radius 0.005 is a stress test chosen as half a slider step. It was not inferred from the screenshot. Error in z is a different model.

For each of the 125 triples p = (c,d,e), the possible averages form a closed interval Iₚ, since E is continuous. Its endpoints are extrema at the window ends or the quadratic vertex if present. Define

    G(t,ρ) = minimum distance between Iₚ and Iq over distinct p,q.

Touching or overlapping intervals have distance zero. Maximize G to protect the even measurement. Separately, the three odd coordinates from 002 are

    A = 1/(16a),  D = −b/(16a²),  C = (6b²−5af)/(32a⁴).

Their minimum maximum-coordinate distance over the 100 odd triples is 1/64. The code recalculates the gap. Since any even triple can pair with any odd triple, the full separation is min(G,1/64). For a positive separation every grid input is recoverable if the common absolute readout error is **strictly less than half** that separation. At equality the midpoint of a closest pair is feasible for both. At zero separation some pair is already ambiguous. This concerns worst-case recovery, not the count for any particular observation.

## 1 · Exactly placed probe

The global maximum of G(t,0) is **1/25**, attained only at t = 1/5, 2/5, 3/5 and 4/5.

For k = 1,2,3,4, a difference at k/5 multiplied by 25 is 25Δc + 5kΔd + k²Δe. If zero, reduction modulo 5 forces Δe = 0 since |Δe| ≤ 4 and 5 does not divide k. Divide by 5 and repeat for Δd, then Δc. Distinct values are therefore separated by at least 1/25.

For the upper bound, each row [i,j,p] of the nominal cover in covers.json gives a nonzero coefficient difference in [−4,4]³. Every such difference can be realized by two allowed triples. Throughout [i/N,j/N] its absolute polynomial value is at most 1/25. The 21 rows tile [0,1]. Check the two endpoints and any interior vertex to bound each polynomial. Equality for these witnesses is possible only at the four points above. The verifier checks the compressed rows directly. This is an interval proof, not an extrapolation between samples.

These four positions optimize the even gap. The full joint gap is capped by the odd channel. On the 101 exact hundredth ticks, 96 have positive gap and 25 achieve that joint cap.

## 2 · Hidden placement error

| Question | Best center or limiting center | Placement radius | Even gap |
|---|---:|---:|---:|
| Largest even gap for ρ = 0.005 | 0.39983903726108 | 0.005 | 0.01843049864213 |
| Largest radius retaining full joint margin | 0.39981539576277 | 0.00565140433039 | 1/64 |
| First radius at which every center admits a collision | 0.39967222940258 | 0.00928402620037 | 0 |

Decimals are approximations. The final row gives the limiting center from below. At the collision radius *every* admissible center has zero gap. The joint readout condition below 1/128 survives at the second row's exact radius. A strictly positive universal readout margin requires a placement radius strictly below the third row's exact value.

### Global upper bounds away from the center

For any block of nominal centers [a,b] with b−a ≤ 2ρ, all windows contain [b−ρ,a+ρ]. Evaluate a chosen pair of polynomials on this common subinterval. Their interval distance bounds G from above over the whole block, because expanding an interval cannot increase its distance to another expanded interval.

The two outer covers in covers.json tile the admissible center domains outside [0.395,0.405]. Each row records [i,j,p,q] with a = i/N and b = j/N. The verifier checks both polynomials, full coverage and the common-subinterval bound using rational arithmetic.

- At ρ = 0.005 the 138 blocks give G ≤ 0.015, below both the fixed-radius optimum and 1/64.
- At ρ = 0.00928 the 117 blocks give G = 0.

These bounds continue to hold at larger radii on their shrinking admissible domains.

### Central upper bounds and attainment

Write l = t−ρ and h = t+ρ. In the relevant central windows the following pairs give bounds

    P(l,h) = 1 − 2h − 2h² + l²       from −s² and 1 − 2s − 2s²
    Q(l)   = −1 + l + 4l²             from −2s² and −1 + s + 2s².

For each pair the first polynomial is lower at nominal t throughout [0.395,0.405]. Their interval distance is max(0,P) or max(0,Q) by endpoint monotonicity. Thus G ≤ max(0,min(P,Q)). At fixed radius P strictly decreases with t and Q strictly increases. Both strictly decrease as ρ increases at fixed t in this range.

For ρ = 1/200 the positive crossing P = Q occurs at

    t* = (6√13566 − 299)/1000
    G* = (63698 − 537√13566)/62500.

For either target gap g in {1/64, 0}, solve P = Q = g with

    l = (√(17 + 16g) − 1)/8
    h = (√(3 + 2l² − 2g) − 1)/2
    t = (l+h)/2,   ρ = (h−l)/2.

The upper bounds place the peak at the crossing when g is positive. At g = 0 they force a collision throughout the center. To check attainment, placement.py bounds the roots by rational bisection. The derivative of every nonconstant allowed quadratic has fixed nonzero sign on [0.39,0.41], which contains all three candidate windows. So polynomial extrema use known endpoints. In the ordering at t = 2/5, the 7,750 ordered-by-value pairs have the following signed endpoint gaps at each candidate.

- 8 simplify identically to P.
- 16 simplify identically to Q.
- 7,726 strictly exceed the target, certified by rational lower bounds.

For g = 0, shrinking the window at the limiting center strictly opens all 24 contacts. The remaining pairs were already separated. For g = 1/64, widening the window forces a strict loss centrally, and the outer cover already gives a strict loss. These observations establish the two radius thresholds. The code does not claim a complete formula for the optimal center at every intermediate radius.

## Reproduction

Run `python -B replay.py` in the extracted folder with Python 3.10+ and Node.js 18+. No packages or network access are needed. The runner checks the manifest, regenerates three JSON records in memory, compares bytes, checks the certificates and exercises the offline lab logic.

- `python placement.py` regenerates results.json. Add `--covers` for covers.json. Exact fractions decide comparisons. Decimal fields are for display.
- `python verify.py` checks the saved certificates without importing the generator. It recomputes the compressed bounds and the 124 neighbor gaps at each candidate. This second implementation is by the same author, not external peer review or formal proof verification.
- `node test-demo.cjs` checks five presets and 300 settings against slider.json using stand-in controls. The 300 include the 299 admissible hundredth ticks across three radii and the rounded continuous optimum. Integer-scaled values determine distances in the lab. Its display rounds the placement to millionths. The tests do not verify browser rendering.
- The proof depends on the five-value coefficient grid, one additional branch average and closed deterministic error bounds. For continuous even coefficients one scalar still cannot determine three independent unknowns. There is no physical calibration, novelty or all-genus claim.
