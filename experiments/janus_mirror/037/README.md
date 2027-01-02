# JANUS-MIRROR-037 · The lying anchor

**PROPOSED · PASS WITH SCOPE · 1 January 2027**  
Lucas Thouvenell (question and certification authority) · Val / Veldora (design and author replay) · Commons review pending

[Lab](Janus-037.html) · [Proofs and counterexamples](PROOFS.md) · [Vera fixtures](evidence.json) · [Design](PLAN.md) · [Replay](replay.py)

**An anchor can settle the last ambiguity in 036. How do we know the anchor is right?** Start with the complete sum archive of a connected checkerboard graph. Each edge records the sum of two adjacent readings. For exact sums every field that fits differs from any other by adding a constant on one color and subtracting it on the other. An anchor reads one site directly. Faults are arbitrary responses, with no inference about motive.

## 1 · When three suffice

In a four-site loop every neighboring sum is 20. The field alternates X, 20−X, X, 20−X. Three calibrated instruments at the first three sites say 12, 8, 8. They imply X values of 12, 12, 8. If at most one response is faulty, X must be 12 and the third report violates the model. When all three imply 12, X is still fixed but no instrument must be excluded.

| Honest calibration, exact pair sums | Minimum for one faulty anchor | Minimum for up to f |
|---|---|---|
| Calibrated readings | 3 anywhere | 2f+1 |
| Same unknown constant added to each raw reading | 6, three on each color | 2f+1 on each color |
| Same unknown constant added after orientation to one common sign | No finite count | No finite count |

These are uniform guarantees for unbounded nonnegative real fields with no additional information. “Anywhere” counts separately faultable sources. Copies retain the failure of the original. Repeated sensors may share a location. The guarantees change when failures share a cause beyond the declared offset or when the pair archive is itself faulty.

## 2 · The larger cave

One world alternates 12 and 8 with no bias. A second alternates 8 and 12 with an offset of +4 on even sites and −4 on odd sites. Every pair sum and every anchor reading agrees across worlds. Recursive review of this same record preserves the ambiguity at every depth. A fresh, independently calibrated sum between two even sites reads 24 versus 16 and separates the worlds.

In the copying control two sources vote one and one votes zero. Triplicating the zero ballot reverses the naive majority. At depth six the apparent vote is 729 to 2, still derived from three sources. [Case checks](cases.txt)

Lucas's cave analogy motivates the question about shared evidence. This finite measurement model gives no physical evidence for holography or a claim about the universe's boundary.

## 3 · Where the anchors belong

Allow a bounded error of ε on every 036 pair sum. Use three distinct calibrated anchors, honest readings exact, at most one faulty. The best worst-case reconstruction radius over all sites is controlled by the farthest of the three anchors. At the full deadline, for n=2^k with k≥1, the exact optima are

| Network | Place three anchors at any three of these four sites | Sharp radius | n = 64 |
|---|---|---:|---:|
| Nearest neighbors | Central four | nε | 64ε |
| Aligned nested blocks | Corners | 2kε | 12ε |

For positive ε these are the only optimal triplets. For n=2 the two sets coincide. Both spend 2n(n−1) pair reports. Equal error per report matters, as the [036 span control](../036/README.md) shows. [Checks](radius.txt) cover all 41,664 unordered triplets per 8 by 8 design, axis centers through n=256, 2,430 comparisons of distance algorithms with formulas and 36 sharp common records. [Section 4](PROOFS.md) handles arbitrary fault budgets and bounded errors via a graph with two signed copies of each unknown.

## 4 · The distant calibrator

A separate experiment drops the arbitrary fault, keeps an unknown raw offset and uses unit error on each local pair sum. In an 8 by 8 grid all 112 sums read 20. Each anchor reads 10.

| Anchors, zero-based | Exact possible range at (0,0) | Radius |
|---|---|---:|
| (0,0), (7,6) | [3.5,16.5] | 6.5 |
| Add (7,7) | [9.5,10.5] | 0.5 |

One far-away neighbor improves the bound thirteenfold. The distant pair can calibrate the common offset using one edge. [Direct checks](remote.txt) construct all four endpoint fields separately from the solver. This factor is specific to these conditions.

## 5 · Vera review proposal

[anchors.py](anchors.py) returns the complete union of feasible intervals for one target along with possible exclusion sets and finite endpoint witnesses. [cases.py](cases.py) distinguishes a determined answer, unresolved alternatives and inconsistent evidence. With honest uncertainty one, the three inferred values 10, 11, 13 allow [10,11] or exactly 12. A display of [10,12] would invent possibilities. The nine fixtures record source positions and model assumptions. No Vera production code changed.

Proposed reporting rule — **Show the calibration model, which observations share a source, what remains possible and which sources must be excluded under the stated assumptions.** A contradiction warrants review of the assumptions as well as the instruments.

## Replay

From the parent directory run `python -B 037/replay.py` with Python 3.11+ and Node 18+. The script uses the Python standard library and [one pinned input](INPUTS) from 036. It checks the manifest and reruns three logs, the JSON fixtures and Node stand-ins. It compares 378 lab settings with the Python solver. Open Janus-037.html offline for the controls.

The solver enumerates exclusions and uses cubic all-pairs shortest paths for each, suitable for small exact audits. The larger placement checks use analytic distance formulas. The replay is author-side. Browser rendering, a second machine, independent review and certification remain open. No priority or formal-verification claim.
