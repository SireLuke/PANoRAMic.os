# PAN-JANUS-MIRROR-011 · Triplets and 24 points of view

**PROPOSED · PASS WITH SCOPE · 31 December 2026**  
Lucas Thouvenell proposed the geometry. Val (Veldora) prepared the pilot and replay. Independent review and Lucas's certification remain open.

The two original scripts retain their private-pilot headers for provenance. Both sample a static scalar field on a sphere at ideal points. Directions alone specify no camera, optical transfer function, independent noise model, interior image or quantum measurement.

## Two experiments

1. [Eight triplets](Janus-011-triplets.py) sample 24 directions. The degree-four polynomial restriction has 25 coefficients and the sample matrix has exact rank 22. Retain these data and remeasure any one triplet after the specified 1.949° tilt. Its three new readings remove all three ambiguities. A different turn around z leaves one ambiguity even after all 24 are measured again. Exact algebra checks rank. In the monomial basis, numerical condition numbers after repair range from about 3,860 to 14,870.
2. [24 local triplets](Janus-011-24POV.py) take three observations per station. At degree seven, 72 repeated center readings have rank 24. Spreading the rays by 15° from the center with identical local rolls gives 62. Alternating the rolls by 60° gives 64 of 64. This calibrated design retains rank after every single or double station loss. The worst two-loss condition number is about 381 versus 3.31 intact. At degree four, differencing within stations cancels unknown additive station offsets and retains all 24 nonconstant coefficients. It loses the mean. These are numerical tests, with different coordinates from experiment 1. Do not compare their condition numbers directly.

## Replay

Use Python 3.12 in an isolated environment with assertions enabled. From this directory run

    python -m pip install -r requirements.txt
    export OPENBLAS_NUM_THREADS=1
    python -B Janus-011-triplets.py
    python -B Janus-011-24POV.py
    sha256sum -c SHA256SUMS

Compare to [pilot.txt](pilot.txt). Floating-point residuals can vary by platform. No novelty or physical validation claim.

## Second look · What happens when every station has its own zero?

Open [Janus-011.html](Janus-011.html) locally. Select **One each** at degree six, increase to seven, and choose **Revisit 8**. At degree eight try **Revisit all** with each roll. Tap a station to change its visit count. Display rotation leaves the data fixed. The lab evaluates real spherical harmonics in JavaScript and estimates row rank by two passes of Gram-Schmidt with a 1e−8 threshold. For marginal cases use the Python singular values. A change in rank describes the dimension of the measured subspace. It need not identify individual named coefficients.

### Measurement and assumptions

A station visit returns three ideal point samples of a static field, plus a single additive offset common to those three readings. The offset may change on each visit. A second visit turns all three rays about the local center by the indicated additional angle while retaining the original readings. The 15° radius and alternating initial 0°/60° orientation come from the second pilot. Site IDs run from 0 to 23 in the script's order.

Multiply each triplet by the two orthonormal rows (1,−1,0)/√2 and (1,1,−2)/√6. Both sum to zero. This removes exactly the common direction in each triplet. Adding a constant to the field and subtracting it from every offset leaves all readings unchanged. The absolute mean therefore needs a reference. With maximum harmonic degree L we test L(L+2) nonconstant coefficients, in the unit-RMS convention. These counts follow from the angular model. No lattice connection is assumed.

| Degree | Target | 24 visits | 24 more at +30° | 24 more at +60° |
|---|---:|---:|---:|---:|
| 4 | 24 | 24 | 24 | 24 |
| 5 | 35 | 35 | 35 | 35 |
| 6 | 48 | 48 | 48 | 48 |
| 7 | 63 | 48 | 63 | 63 |
| 8 | 80 | 48 | 80 | 78 |

Each last column is a separate two-pass design. +60° gave better degree-seven conditioning, yet missed two directions at degree eight. Numerical ranks use an absolute singular-value threshold of 1e−9 in the stress tests. These comparisons do not establish optimality.

### Why a perfect fit can be misleading

With 24 visits the degree-six contrast matrix A is square and numerically invertible. Write B for the additional degree-seven columns. Every Bv can be interpolated as Au with u = A⁻¹Bv. Thus the degree-six fit cannot test whether degree seven is present. For a single unit-RMS degree-seven, order-zero harmonic the false coefficient norm was 6.173. The first residual was below 2e−14. On new +60° data the residual norm was 21.15. The discrepancy of the complete second pass has rank 15 on the additional 15 columns.

Seven extra visits supply at most 14 more differences, leaving at most 62 for 63 unknowns. Eight suffice numerically. A greedy search with single-station swaps selected **3, 6, 8, 9, 11, 12, 16, 21**. Selection used geometry alone. This minimum concerns full recovery with these changing offsets and a fixed degree-seven model. Detecting a particular wrong prediction may take fewer visits. If the field changes between visits this argument can fail.

| Extra visits at +60° | Condition number | Worst error gain |
|---|---:|---:|
| 8 | 76.77 | 5.86 |
| 12 | 41.86 | 3.12 |
| 16 | 31.58 | 2.33 |
| 24 | 25.45 | 1.85 |

Gain is 1/σ_min from Euclidean stacked contrast error to coefficient error in least squares. The experiment adds a perturbation of norm 0.001 along the weakest left singular vector and checks equality. It uses fixed total error norm, not fixed noise per reading.

### Calibration counterexample

A constant 100 field with ray gains 1 + 0.01g, where g is one degree-one harmonic normalized to unit peak on the sample set, is exactly indistinguishable from a calibrated field 100 + g. The recovered false shape had RMS 0.6033 with a residual below 5e−14. Known gain correction removed it in this test. A separate reference or assumptions about differential gains are needed. More directions alone do not resolve an arbitrary gain pattern. No statistical independence is inferred.

### Exactly half the stations

For degree four with one visit per surviving station, each supplies two contrasts for 24 unknowns. Eleven cannot suffice. [survey.py](survey.py) scanned all 2,704,156 twelve-station sets. At threshold 1e−9, 2,704,104 had rank 24 and 52 had rank 22. The same 52 had smallest singular value below 1e−8. The smallest above that cutoff was about 8.82e−8. Thus even an algebraically solvable case can be extremely unstable.

Every 13-station set contains a passing twelve. Otherwise all thirteen ways of deleting one station would be among the 52 exceptions. No such set exists in the enumerated list. Adding rows cannot decrease the least singular value for a fixed column count. This covers all larger sets under the same assumptions. It is a numerical census, not a machine-checked exact rank proof.

[repair.py](repair.py) rechecks the archived exceptions with different coordinates, using 70-digit arithmetic, monomials after eliminating z², raw differences, row pivoting and a 1e−48 absolute cutoff. All 52 again have rank 22. They each split 6/6/0 by dominant x/y/z coordinate of the station center. This is a necessary signature here, not sufficient. There are 784 sets with that split. Local east and north use a preferred z axis, so arbitrary coordinate permutations need not preserve this design.

**One extra visit repairs every archived exception in this model.** Each of the 12 surviving stations was tried separately at +30° and +60°, retaining the first set of contrasts. All 52 × 12 × 2 = 1,248 trials passed the rank threshold. One visit supplies the two missing constraints. The worst least singular values were about 3.79e−5 and 7.51e−6, respectively. Choose the visit by conditioning when possible. Choosing the best available station in each set raised those floors to 0.01164 and 0.00973.

### Replay the companion tests

Use Node 18+ and the isolated Python environment above. Run `python -B replay.py` for the manifest, pilots, stress tests, archived exceptions and JavaScript stand-in checks. Add `--full` to enumerate the entire census again (about two minutes here). The full check compares the archived exception list and counts. Tied examples and last digits may differ across machines. Browser rendering remains unverified.

[Stress results](stress.txt) · [Census including all exceptions](census.txt) · [Repair results](repair.txt)
