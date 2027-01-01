# JANUS MIRROR 025 · The amnesiac critical observer

**PROPOSED · PASS WITH SCOPE · 1 January 2027**

Lucas Thouvenell proposed combining the critical line with observer scaling and Sapadal. Val (Veldora) implemented the enclosures, schedules, erasure experiments and proofs. [Plan](PLAN.md) · [Interactive lab](Janus-025.html) · [Enclosure method](METHOD.md) · [448 brackets](brackets.csv) · [Replay](replay.py)

## How can the observer know when to stop?

A change of sign proves at least one crossing when the signs are sound. A separate count of zeros in the whole strip gives an upper bound. When the two counts meet, the observer has a stopping rule. It needs no absolute initial sign.

We returned to all eight height windows from [024](../024/README.md). The new integer interval calculation encloses Hardy Z on a 768-interval grid for each window and uses changes of argument on the rectangle boundary to count every zero there with multiplicity. The signs give **448 disjoint open brackets** altogether. The separate boundary count is also 448, with equality in every row. Subject to the [written error bounds and implementation](METHOD.md), each bracket contains one simple zero and these exhaust the windows. This is an author-side, computer-assisted finite result. The horizontal checks and grid calculation share arithmetic code.

[Platt and Trudgian](https://arxiv.org/abs/2004.09765) verified a far greater height range. We claim no extension of the known height record, general proof of RH or priority. The question here is how the observer places samples, determines completeness and preserves the result after losing records.

## What do 24 observers see?

Each experiment starts with 49 common samples. Eight triplets each control one eighth of a window and add six samples per region. In the shared run all 24 observers use one queue and add 48 samples in total. Both use the same rule. Split intervals with equal endpoint signs first, then wider intervals, breaking ties from the left. The smallest permitted spacing here is 60/768. Only relative signs and positions guide the scheduler. Triplets are independent in scheduling within their regions. Endpoints at region boundaries are shared. This is a deterministic sampling comparison with no statistical independence or hardware claim.

| Start | Strip total | Uniform | Triplets | Shared | Triplet stop | Shared stop |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 17 | 17 | 17 | 17 | 49 | 49 |
| 100 | 29 | 29 | 29 | 29 | 72 | 67 |
| 1,000 | 48 | 48 | 48 | 48 | 61 | 58 |
| 10,000 | 72 | 64 | 72 | 70 | 96 | 114 |
| 10,060 | 69 | 51 | 63 | 65 | 121 | 111 |
| 10,120 | 72 | 56 | 62 | 66 | 207 | 221 |
| 10,180 | 70 | 66 | 70 | 70 | 87 | 80 |
| 10,240 | 71 | 63 | 65 | 69 | 254 | 220 |
| **Total** | **448** | **394** | **426** | **434** | **947** | **920** |

Every window spans 60 height units. The three middle columns count brackets after 97 samples per window. The final columns count sample positions required if allowed to run until the strip total is reached. For private queues the stop column assumes a separate aggregator receives progress and can stop all teams. No local queue is given a regional count. The analytic count and advance evaluation of the grid are excluded from these simulated query budgets. The positions are queries against precomputed signs. They measure information access, not computation time. [Receipts including 48 tie orders](observers.txt).

### A triple crossing hidden in plain sight

In [10000,10060], the first coarse interval [10000,10001.25] has opposite endpoint signs. It contains three occupied fine bins at indices 0, 8 and 11. The shared rule counts one there. Six queries at new fine positions elsewhere take priority. With the coarser resolution limit from 024, the shared queue returned 72. With the finer limit it returns 70. This changes the sequence of observations. Refining a fixed nested sample set cannot remove an observed sign change. Private regional quotas rescue the triple here, but the shared queue does better in other windows. [Resolution checks](resolution.txt).

### Density scaling

For start T, use ρ=log((T+30)/(2π))/(2π), the leading local density suggested by the main gamma phase. Choose ceil(60kρ) intervals, rounded to nearest available grid positions with half ties upward. The density is an ordinary floating-point heuristic. It supplies no certified zero count. [Code](observers.py).

| Nominal intervals per mean spacing k | Intervals across windows | Brackets |
|---:|---:|---:|
| 1 | 451 | 296 |
| 2 | 900 | 428 |
| 3 | 1,348 | 442 |
| 4 | 1,795 | 444 |

Four intervals per estimated mean spacing still lose two pairs. These grids are not nested. In the window starting at 1000, 96 intervals find all 48, while 195 miss two in a single cell. Higher nominal density gives no stopping certificate by itself.

## Sapadal · What survives forgetting?

Relative sign bits are the binary edge records of [SAPADAL-001](../../sapadal_001/README.md). A connected path retains exactly two possible global polarities. Inverting all signs left both schedulers and all their counts unchanged. The bit of orientation is irrelevant to this task. Losing an edge can matter. If u edge bits are missing and r zeros remain after accounting for the surviving negative edges, the binary completions compatible with count and parity alone number

    Σ choose(u,k) over 0≤k≤min(u,r) with k≡r mod 2.

Each extra negative edge consumes one zero, and the remainder must be even. At the abstract parity level any leftover pairs can be placed together. This counts possible binary records under those constraints alone. It does not construct other zeta functions. For 32 missing bits and r=2 the count is 497. If saturation on that grid is retained as an extra fact, exactly two missing edges must be negative, leaving 496 possibilities. One missing bit is determined by parity alone.

### Matched storage and erasures

Following [SAPADAL-002](../../sapadal_002/README.md) and [003](../../sapadal_003/README.md), give 24 observers 32 bits each. In each of eight triplets erase one known member. The [test](archive.py) checks all 6,561 masks per window, 52,488 in total for each design.

- Raw storage holds 768 consecutive relative bits. Dropping one block per triplet leaves 263 to 335 directly visible brackets across windows if masks can vary by window.
- Three copies store only 256 distinct intervals. Every tested count survives here, with coarser location information.
- Two data blocks and their exclusive-or store 512 distinct intervals. Any two survivors reconstruct the missing member. All 448 brackets survive on this coarser partition too.

These figures match storage only. Grid positions, measurements, metadata, communication and the strip count are outside that budget. The 256 and 512 interval designs do not preserve the exact 768-bin map. [Results](archive.txt).

### Exact fine-map storage bound

Given the grid, the count N and saturation, the remaining task is to remember which N of 768 bins contain a zero. Require recovery of **every** such subset under one known erasure per triplet. Equal fixed payload b for each observer leaves just 16b bits for any one loss pattern. Thus b≥ceil(log₂ choose(768,N)/16).

To attain it, index the subset by Σ choose(xᵢ,i) for sorted zero-based positions xᵢ and one-based i. Grouping by the largest position uses the identity Σ_{j=k−1}^{n−1} choose(j,k−1)=choose(n,k). Thus the blocks are consecutive and the recursive index runs from zero to choose(768,N)−1. The inverse greedily removes the largest possible binomial term. Pad the index to 16b bits and split into 16 blocks. Each triplet stores two blocks and their parity. This allows joint encoding before storage.

At N=72, 341 index bits require **22 bits per observer**, or 528 bits overall. With 21 bits, only 336 would survive. The implemented codec recovered all eight fine maps under every loss mask. It also inverted all 32,766 subsets for sizes 1 through 14. [Code](compress.py) · [Results](compress.txt). The lower bound applies to arbitrary subsets under the given rules. It does not measure the shortest description of zeta zeros. The encoder cannot protect against unknown bit flips or a second loss in one triplet.

## Reproduction and limits

With Python 3.12 and Node 18+ run `python -B replay.py` in this folder. This recomputes the integer enclosures and checks every receipt except the optional mpmath comparison. Use `--quick` for archived signs only. Add `--challenge` with mpmath 1.3.0 for a second numerical method. The [comparison](challenge.txt) checks 3,080 sign entries, the eight counts and containment at 36 selected heights. This same-machine numerical comparison cannot certify the interval code. Python assertions must be enabled. The HTML lab uses no network and includes the sign records. Its gold marks show the full solution for inspection while the scheduler reads only queried positions.

Both the initial and follow-up windows were known in advance. The schedule comparisons are descriptive. Node stand-ins test the controls. Browser rendering, independent reproduction, formal proof review and Lucas’s certification remain open. No Vera runtime or governance change.
