# A test for a proposed bounce law

**017 · Model comparison with calibration uncertainty**

Lucas and Cosmo asked whether a passage could have a common length in breather cycles. A physical answer requires an actual geometry, a definition of the events at each end and a map between the clocks. This note tests what a receiver could infer **if** such a channel existed.

## Which interval?

In the proposed black-to-white geometry of [Haggard and Rovelli](https://arxiv.org/abs/1407.0989), an order-mass-squared external timescale for quantum effects appears under particular assumptions (see equation 22). [Christodoulou and D’Ambrosio](https://arxiv.org/abs/1801.03027) distinguish transition duration from lifetime. Their calculation gives a duration proportional to mass. The lifetime depends strongly on the state spread, with exponential dependence on squared mass in a balanced-state example. The authors explicitly describe limitations of that estimate. These calculations address different quantities and assumptions. Neither supplies a measured law for the 014 field. We borrow candidate shapes for a sensitivity test.

Let f=M/M₀, with all times converted to one reference unit. Model an exterior arrival from a hypothetical report at local time t as

    a = D(f) + g(f)(t−t₀) + j
    D(f) = b₀ + P(f) + W(f) + C(f).

Here g>0 stretches the timing of the reports. The path has baseline P and variable extra lag j. The receiver has offset b₀. W is a characteristic wait before the transition and C is traversal duration. Adding the two is a modeling choice. An actual stochastic lifetime would require a distribution and a sample of events, including non-detections. The deterministic tables below use synthetic characteristic delays without that population inference. Neither D nor g was obtained from gravitational dynamics.

This suggests reporting W/T and C/T separately, with T a named breather period on the same clock, rather than assigning one ratio to both. If T and C scale with mass, C/T can stay fixed while W/T changes. The dimensionless- versus physical-scale comparison in [016](../016/README.md) shows why even T requires a choice. A linear path term is interchangeable with a linear traversal term in D. A receiver needs independent propagation data to separate them.

## Four points and a shape test

Assume all unknown offsets and baseline propagation plus crossing contribute the same affine function of mass over the sample. Use the candidate family

    D(f) = a₀ + a₁ f + A h(f),    A > 0
    h_Q(f) = f²
    h_β(f) = exp[β(f²−1)],       β > 0.

Parameter β is dimensionless and free. Code labels Q by β=0 to denote the **limiting shape after removing an affine term and rescaling**. Directly substituting zero into the exponential would give a constant. We allow unrestricted affine coefficients in the test. Positivity of the total synthetic delays is preserved. The parameters describe a receiver curve, without uniquely decomposing its affine terms.

For four equally spaced positive mass factors let u = D₀−2D₁+D₂ and v = D₁−2D₂+D₃. Both remove the unknown affine component. If u>0 the ratio r=v/u also removes A. The quadratic gives 1. For the exponential, r exceeds 1 and increases strictly with β.

**Why it increases.** A centered second difference of h at x with spacing k is the integral of h″(z) against the triangular weight max(0,k−|z−x|). This follows by integrating twice. The ratio r compares two such integrals with the second triangle shifted right by k. For β₂>β₁>0, the ratio h″₂/h″₁ is strictly increasing for positive z because

    h″_β(z) = 2β (1+2βz²) exp[β(z²−1)].

Write L and R for the left and right triangles and w=h″₁. Cross-multiplying the two ratios and pairing the points x<y gives the integral over x<y of

    w(x)w(y) [R(y)L(x)−R(x)L(y)] [(h″₂/h″₁)(y)−(h″₂/h″₁)(x)].

The first bracket is nonnegative since on their overlap R rises and L falls, with disjoint tails on the corresponding sides. Both brackets are positive on a region of positive area. The result follows. As β tends to zero the ratio tends to 1, and at large β the rightmost sample dominates, giving unbounded growth. Thus a noiseless shape can be inverted **within this family and under the affine assumption**. A different nonlinear path or receiver response can defeat the interpretation.

## A sharp error test

Each measured D can be off by at most ε. For a proposed ratio r≥1, the linear contrast v−ru has coefficients (−r, 1+2r, −2−r, 1). Their absolute sum is 4(1+r). The least uniform perturbation to fit that plane is therefore

    ε_min = |v−ru| / [4(1+r)].

The lower bound follows by the triangle inequality. Choose the four errors at this common magnitude with signs opposing the contrast to attain it. The plane is exactly the span of the constant, linear and proposed shape vectors because the three vectors are independent and satisfy the contrast. Check the sign of the fitted curvature when requiring A>0. In particular u>4ε guarantees positive curvature throughout the error box. In this case the feasible ratio interval is

    max(1, (v−4ε)/(u+4ε)) ≤ r ≤ (v+4ε)/(u−4ε).

At large errors one must handle a vanishing denominator separately. In the example at ε=.005 every r≥1 survives. Indeed the alternating correction giving v′=ru′ has u′=(u+v)/(1+r)>0 for each finite r, and its magnitude is within that budget. This conclusion uses unrestricted affine terms.

[Source](bounce.py) · [Numerical results](bounce.txt). Linear programming cross-checks cover 36 model comparisons and 12 interval endpoints. For reproducibility we use f=(0.8,1,1.2,1.4), a₀=.02, a₁=.35, A=.2, β=.5. Fitting only the first three intercepts exactly gives both a quadratic and an exponential fit. They predict **0.82470008** and **0.83321488** at 1.4 respectively. The test point was generated with the exponential model. This is a synthetic sensitivity check. It supplies no evidence favoring one astrophysical law.

| Allowed error in each intercept | Compatible β values, with 0 denoting Q |
|---|---|
| ±0.0001 | 0.43666 to 0.56646 |
| ±0.0005 | 0.21679 to 0.86102 |
| ±0.001 | 0.01959 to 1.28759 |
| ±0.002 | 0 to 2.35058 |
| ±0.005 | All nonnegative shapes |

For the exact synthetic center, the closest quadratic is 0.00106435 away in maximum error. The two error neighborhoods are guaranteed disjoint for equal budgets below half that distance, about 0.000532175. An unmodeled path term .2f² changes the noiseless inferred β from .5 to about .23321. A constant or linear path term cancels.

## Two distinct laws, identical reports

[twins.py](twins.py) reuses the local timing pattern of the shuffled experiment at four mass factors, on a common normalized axis. It expands the intercept range to [.4,.9]. The clock table stays fixed by stipulation. This comparison tests a measurement model and does not simulate four new gravitational backgrounds.

Round E, the exponential intercepts, to billionths and calculate the third difference Δ³E. Adding (+d,−d,+d,−d) with d=Δ³E/8 produces the closest quadratic table Q. These data have d=0.001064350. For each system shift all emissions by δ=(E−Q)/1.25 and its common clock bias by −δ. No registered reset boundary is crossed. Every clock age grows by δ and the bias cancels it. The new intercept Q plus the stretched shift gives E. Each arrival is therefore unchanged.

| f | Rounded E | Q | Shift δ | New clock bias |
|---|---:|---:|---:|---:|
| 0.8 | .467054042 | .468118392 | −.00085148 | .00685148 |
| 1.0 | .570000000 | .568935650 | +.00085148 | .00514852 |
| 1.2 | .689215346 | .690279696 | −.00085148 | .00685148 |
| 1.4 | .833214880 | .832150530 | +.00085148 | .00514852 |

[All 12 arrivals and 48 readings match exactly](twins.txt) in rational arithmetic on the rounded tables. The same construction works before rounding by using the unrounded third difference, since the shifts have slack to the nearest reset. The counterexample needs independently adjustable offsets across systems. A single common shift with constant g changes only an intercept and cannot mimic this curvature. The affine assumption above concerns the underlying D, whereas this ambiguity arises in recovering D from raw reports.

## What would break this particular tie?

Suppose two synchronized calibration markers can traverse the **same affine map** with independently known emission offsets .06 and .12 from t₀ and known extra path lags removed. Their corrected arrival times are p=D+.06g and q=D+.12g. Then D=2p−q and g=(q−p)/.06. These references are additional information. An external clock that never samples this map does not provide them.

With each corrected marker error bounded by η, an intercept can be wrong by 3η. The third difference can be wrong by 24η. All 256 sign patterns were checked. To guarantee separation of the two third-difference neighborhoods in this example require 48η<0.0085148, or **η<0.00017739167** approximately. This is a sufficient worst-case criterion for this contrast. A failure to clear it leaves this test unresolved. No physical marker route has been supplied. Without a communication path neither this calibration nor the report test is available.
