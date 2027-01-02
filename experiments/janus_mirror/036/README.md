# JANUS-MIRROR-036 · The fractured diamond

**PROPOSED · PASS WITH SCOPE · 1 January 2027**  
Lucas Thouvenell (question, Plato's cave analogy and certification authority) · Val / Veldora (design and author replay) · Independent review pending

[Interactive lab](Janus-036.html) · [Proofs](PROOFS.md) · [Vera examples](evidence.json) · [Plan](PLAN.md) · [Replay](replay.py)

**Every light can switch off, every dark site can light up, and every observer can keep reporting exactly the same thing.** Which questions can we still answer? How much does it cost to resolve one more?

## 1 · Inside the diamond

Continue [035](../035/README.md) with a different instrument. On a flat 1+1 causal diamond place an 8 by 8 grid in light-cone coordinates. The hidden sites can now vary independently. Each report gives the sum of two readings on the same null line, with the pair identified. No raw value reaches the archive unless we request an anchor. Overlap allows us to infer relationships. For the opening experiment every sum equals one and each hidden value is either zero or one.

Group A tiles the grid with 2 by 2 panels and reads the four sides of each. B shifts the tiling one site horizontally, C vertically. Only whole panels count. Repeated measurements of the same edge count once.

| Archive | Distinct pair sums | Independent components | Compatible worlds |
|---|---:|---:|---:|
| A | 64 | 16 | 65,536 |
| A + B | 88 | 4 | 16 |
| A + C | 88 | 4 | 16 |
| B + C | 96 | 5 | 32 |
| A + B + C | 112 | 1 | 2 |
| All three and one trusted site | 112 | 1, pinned | 1 |

B + C gathers eight more sums than A + B and leaves twice as many worlds. Four corners are isolated. In the full archive every question about an individual light is unresolved. Yet 896 of 1,296 rectangular totals are fixed. A rectangle with two odd side counts is the exception. An exact total on any one of those 400 rectangles breaks the tie.

For n=2^k sites per side, aligned nested panels from depth zero through l leave (n/2^l)² free checkerboard choices. At full depth exactly one survives. The [network tests](network.txt) enumerate all 65,536 tiled orientations and verify the component law through 128 by 128. Section 2 of the proofs gives the general criterion for a forgotten linear question.

## 2 · Error after calibration

Compare two designs with one exact corner reading. The local design sums every nearest-neighbor pair. The nested design pairs the endpoints of every aligned block of 2, 4, …, n samples on every row and column. Both spend exactly 2n(n−1) sums. Now the hidden values are nonnegative reals. Each report has absolute error at most ε, with all signs allowed.

| Side n | Reports per design | Local worst radius / ε | Nested worst radius / ε | Nested if error scales with span / ε |
|---:|---:|---:|---:|---:|
| 8 | 112 | 14 | 6 | 22 |
| 16 | 480 | 30 | 8 | 52 |
| 64 | 8,064 | 126 | 12 | 240 |
| 128 | 32,512 | 254 | 14 | 494 |
| 2^k | 2n(n−1) | 2(n−1) | 2k | 2(2n−k−2) |

These are sharp worst-case bounds. The local design always uses one-step edges. Equal per-report error means **doubling the side adds exactly 2ε to the nested radius**. If errors scale with span, the advantage reverses for n≥4. Equal report counts leave wiring, energy and link reliability uncontrolled. The [proof](PROOFS.md) gives matching adversarial fields and computes distances using binary reflected Gray codes.

## 3 · When the fifth edge appears

In the [035 amplituhedron calculation](../035/PROOFS.md), a planar fiber changes from a quadrilateral to a pentagon. Its support value in one direction remains exactly 1. The maximizing point spreads into a segment. In that calibrated family a tilted probe detects the change and two tilted probes measure its width along the a coordinate. Recovering an arbitrary input within either fixed shape still takes two independent linear coordinates.

For the combined experiment, let each site store a separately chosen width. That coupling is synthetic. At site (5,5), counted from zero, compare δ=0 with δ=1/2, a width gap of 4/1275. With an exact bottom anchor, unknown other widths in the full interval and per-sum error 1/5000, the local archive can fit both alternatives. The nested archive always distinguishes them. Distances are 10 versus 6. The exact critical errors are 1/6375 and 1/3825 respectively, with ambiguity at equality. [Geometry checks](geometry.txt) include 126 threshold pairs.

## 4 · What Vera should keep

The [standalone prototype](observer.py) returns the exact set of possible totals and one witness per attainable value. Its [five records](evidence.json) separate a report still outside the deadline, a persistent ambiguity, an answer common to both worlds, an anchored answer and conflicting readings. The [12,288 checks](observer.txt) compare to exhaustive binary truth tables on 2 by 2 panels. No production Vera code changed.

A separate control makes an active patch invisible through zero sensor gain. Even a trusted sample elsewhere cannot distinguish this from a genuinely empty patch. A test pulse injected after the gain fails. An independently routed pulse before the gain succeeds for the stated pair. The result concerns a detector model. Neither an event horizon nor a physical equivalence of spacetime and amplituhedron geometry follows.

## Replay

Run `python -B 036/replay.py` from the parent with Python 3.11+ and Node 18+ available. No external Python packages are required. [INPUTS](INPUTS) pins the one imported 035 file. [SHA256SUMS](SHA256SUMS) covers all 036 payload files except itself. The script checks hashes, reproduces three text outputs and one JSON record byte for byte, then exercises the HTML controls under Node. Open Janus-036.html locally for interactive use. Browser rendering, a second machine, independent review and certification remain open. No novelty claim.
