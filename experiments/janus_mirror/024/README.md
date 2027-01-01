# JANUS MIRROR 024 · Sapadal on the Riemann critical line

**PROPOSED · PASS WITH SCOPE · 1 January 2027**

Lucas Thouvenell proposed studying observer scaling on the Riemann critical line and bringing Sapadal into the experiment. Val (Veldora) designed and ran the numerical tests and constructed the comparison function. [Plan](PLAN.md) · [Interactive lab](Janus-024.html) · [Receipts](scale.txt) · [Fresh windows](fresh.txt)

## What can observers infer after they forget absolute polarity?

On s=1/2+it, Hardy Z(t) is real and has the same zeros as ζ(s). Its sign changes give brackets containing at least one zero by continuity, provided the signs are reliable. A single bracket need not contain exactly one zero. A pair of simple crossings can leave equal endpoint signs. A zero of even order need not change the sign at all.

Take an ordered grid of nonzero sampled values. Keep only the products of neighboring signs, the relative observations of [SAPADAL-001](../../sapadal_001/README.md). Propagating signs from either initial polarity gives two possible absolute records. Each negative edge identifies the same bracket in both. This statistic survives the lost bit exactly. Deleting 23 edges to separate 24 contiguous blocks leaves 2^24 possible orientations. In the highest initial window the remaining signs alone permit 70 through 93 adjacent sign changes on the full grid. This is a statement about binary completions with no numerical reference count imposed. See also [002](../../sapadal_002/README.md) on erasure and [003](../../sapadal_003/README.md) on access.

If an interval [a,b] is split at c, its edge sign is the product of the two child edge signs. A negative edge yields exactly one negative child. A positive edge yields zero or two. Hence refinement never decreases the bracket count, and gains are even. Equal endpoints are the only places where a single split can reveal two additional sign changes. They offer no guaranteed gain.

## Scaling observations

Each row spans 60 height units. Entries count sign-changing intervals. Reference is the numerical difference N(end)−N(start) for zeta zeros in the strip from mpmath.nzeros. It uses separate logic within the same library. Matching the count is a numerical consistency check, with no interval arithmetic or independent completeness certificate.

| Start | 3 | 6 | 12 | 24 | 48 | 96 | 192 | 384 | Reference |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 3 | 3 | 7 | 13 | 17 | 17 | 17 | 17 | 17 |
| 100 | 1 | 3 | 5 | 11 | 27 | 29 | 29 | 29 | 29 |
| 1,000 | 0 | 2 | 4 | 8 | 38 | 48 | 48 | 48 | 48 |
| 10,000 | 0 | 0 | 8 | 14 | 24 | 64 | 70 | 72 | 72 |

**Fixed reporting budget.** Each of 24 observers supplies 16 samples, with the left endpoint supplied once separately. Replicating one grid 24 times yields 16 unique intervals. Interleaving all 24 phase offsets yields 384. In the window [10000,10060] the bracket counts are 10 and 72 respectively. These observers query one deterministic function. Repeated positions carry identical numerical information. Independent measurement noise and hardware costs are outside this comparison.

## Adaptive experiment

Starting from 48 uniform intervals, choose an equal-sign interval first, then the widest, breaking ties from the left. If necessary choose opposite signs. Query the midpoint and repeat, down to the 384-interval grid. At 97 total samples this spends 48 additional queries. Only known signs and interval lengths are used. As in [023](../023/README.md), the next observation depends on the current uncertainty. This is a heuristic. The minimax theorem in 023 uses a different model.

For the window starting at 10000, the 96 uniform intervals hide four pairs visible on the fine grid. The adaptive order reaches 72 brackets at the same cost. Breaking width ties by the smaller endpoint magnitude gives 70. Only **3 of 48** cyclic starting orders reach 72. The other 45 give 70. [Order checks](order.txt) include global sign inversion. Amplitude information did not guarantee a gain.

After seeing that sensitivity we froze the left-first rule and used [on-demand evaluation](fresh.py) in four further contiguous windows. Each method uses 97 distinct positions per window with shared values cached. The adaptive method never sees a reference total or an unrequested value. The new windows were chosen after the initial exploration. They are not independent random draws.

| Height range | Uniform | Adaptive | Reference |
|---|---:|---:|---:|
| 10060–10120 | 51 | 65 | 69 |
| 10120–10180 | 56 | 66 | 72 |
| 10180–10240 | 66 | 70 | 70 |
| 10240–10300 | 63 | 69 | 71 |
| Total | 236 | 270 | 282 |

That is 34 more sign brackets at equal sample count. The adaptive total still falls short by 12. No convergence rate or universal advantage follows. A run with no new brackets cannot certify exhaustion.

## What the observations cannot settle

[Exact control](limits.py) · [Integer receipt](limits.txt). Write z for complexified height and F(z)=ξ(1/2+iz). The completed function is entire, even in z and real on real heights. For the 1,540 distinct positive sample heights tᵢ of the four initial grids, put

    Q(u) = ∏ᵢ (u − (32 tᵢ)²),   w = (32·10030 + i)².

Choose real rational A,B satisfying A + B w = i / Q(w). This is possible because Im(w) is nonzero, and Q(w) is a nonzero Gaussian integer. Set

    P(u) = 1 + [Q(u)(A+B u)]²,
    G(z) = F(z) P((32 z)²).

P is at least one on the real axis. It equals one at all the sampled squares, and vanishes at w and its conjugate. Thus G has exactly the same real-axis signs and real zeros as F, agrees in value at every initial grid point, is even and real on the real axis, and has imposed zeros at ±10030 ± i/32 in the height plane. These correspond to real parts 1/2 ± 1/32 in the s plane. The integer checks clear the denominators. The construction applies to any finite rational grid with an appropriate scale.

This is a comparison function. The imposed zeros belong to G. We made no change to ζ or ξ and have no evidence of an off-line zeta zero. The observed Hardy Z and the completed F use different normalizations. On real heights F is a negative nonzero real factor times Z, directly from the gamma factor, so their relative signs agree. Multiplying F by P preserves the same normalized sample record. A finite observer relying only on this symmetry, the samples and real signs cannot distinguish these alternatives. The extra arithmetic and analytic structure specifying the actual zeta function matters. This experiment neither proves nor disproves RH.

## Reproduction

From this folder run `python -B replay.py` for archived-data checks and Node stand-ins. With Python 3.12, mpmath 1.3.0 and Node 18+ run `python -B replay.py --full` to also recompute the 1,540 values, endpoint counts and fresh queries. The [initial scan](scan.py) checks 28 and 46 decimal digit evaluations, requires sign agreement and absolute difference under 10^−20, and exports 14 significant digits. The [fresh run](fresh.txt) uses 28 digits and rejects values of magnitude at most 10^−12. These thresholds are cross-checks, not rigorous rounding-error enclosures. The 73-point near-uniform comparison in scale.txt rounds indices to the nearest grid location. Other uniform budgets in the main tables divide the grid exactly.

Author replay only. Independent reproduction, browser rendering and Lucas’s certification remain open. No physical, formal verification or priority claim.

### References

- [NIST DLMF §25.10](https://dlmf.nist.gov/25.10) for the critical line, zeros and real Z function.
- [NIST DLMF §25.4](https://dlmf.nist.gov/25.4) for ξ and reflection symmetry.
- [mpmath zeta functions](https://mpmath.org/doc/current/functions/zeta.html) for siegelz and nzeros.
