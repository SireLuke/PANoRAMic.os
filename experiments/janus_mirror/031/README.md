# JANUS-MIRROR-031 · The untrustworthy mirror

**PROPOSED · PASS WITH SCOPE · 1 January 2027**  
Lucas Thouvenell (question and certification authority) · Val / Veldora (design and author replay) · Commons review pending

Can the observer measure how much it changes the thing it reads? Can it make up a useful mathematical expression for an effect it was never told to look for?

[Interactive lab](Janus-031.html) · [Proofs and assumptions](PROOFS.md) · [Generated dictionary](SYMBOLS.md) · [Design notes](PLAN.md)

## The five numbers

One reader sees **20, 28, 39, 54, 71**. Every time it reads, it disturbs another channel. Two combinations of the same five numbers expose two different things.

| Quantity | Weights in reading order | Answer |
|---|---|---:|
| Starting offset of A | 1, −1, −3, 5, −2 | 3 |
| Change in B per reading of C | 0, 0, 1, −2, 1 | 2 |

The key is order. Transfer A into B, then B into C. Reverse the operations and the contribution from A arrives too late. A learner found an expression for this difference. We then asked how to measure it without starting over. The last section describes the assumption that can fool the entire experiment.

## 1 · An unknown reset can hide the source

We reused [030's 181 schedules](../030/bench.csv). A reversal can happen in the body or in the display. The reset may clear either, both or neither. In the 147 active cases an observer can tell whether the reset clears the active phase. Each possible answer still leaves two body models and two display models. In the 34 inactive cases all eight models agree. [Exact finite-state search](reset.txt) over 5,068 pairs gives 2,716 indistinguishable under every command sequence and 2,352 distinguishable.

## 2 · Three readers on one continuous path

A separate additive model has three read-before-action probes A, B, C. Each probe kicks a common level and may also shift one unknown reader's offset. The affected reader and the increments are fixed for each probe. A dot is a wait with only the ordinary unknown drift. All measurements are serial. We never assume an absolute zero.

| Fixed command schedule | Ticks | Reports | Guarantee |
|---|---:|---:|---|
| `CACBCC.BBAABAC` | 14 | 13 | Exact readings |
| `BABACCABB.CBCACAACB` | 19 | 18 | One arbitrary reporting error |

Both lengths are optimal for these fixed-schedule tasks. Every one of the 153 two-report deletions leaves full rank in the longer schedule. [Scan tests](scan.txt) cover 27 clean and 486 damaged records. Two such long scans bracketing a reset recover its additional common kick in nine trials, even as it rewrites one offset. A wrong displayed value can be corrected here. A wrong action changes the subsequent trajectory and lies outside this guarantee.

**Precision costs.** Allow one arbitrary report and bound the others by ±ε. The sharp worst-case per-kick error radii for the long schedule are 74ε/3, 93ε/4 and 104ε/3 respectively. These are theoretical scalar limits. The supplied decoder handles exact data with the allowed substitutions. [Rational certificates](sensitivity.txt) show why a short exact design can be fragile.

**Failure.** Moving just displays A and B by four is observationally identical to moving the body by four and cancelling that motion on C. If two private shifts are allowed, a unanimous verdict about the common kick can be wrong.

## 3 · Giving a name to an order effect

This is a different apparatus. Training requires repeatable starts and three endpoint readings. We supplied nine command names, concatenation, rational linear combinations, short contexts, and a rule for keeping independent effects. The learner receives no state equations. It constructs its dictionary and its reduction table. This is an experiment in inventing notation and usable rules within a grammar. Unrestricted mathematical invention remains open.

| Apparatus | Training words | Longest | Basis | Product rules | Unseen sequences correct |
|---|---:|---:|---:|---:|---:|
| No transfers | 5,923 | 4 | 8 | 72 | 512/512 |
| Two transfers | 8,110 | 5 | 11 | 99 | 512/512 |

[Training receipt](language.txt) · [Learner](invent.py) · [Hidden apparatus and independent algebraic check within the same codebase](language.py)

Write Δu for the signed experiment “do u minus do nothing”, with products read left to right. The transfer apparatus required a new basis element **G10 = Δe Δf**. Its reverse product vanishes. Given any prefix h, the third component of F(h ef) − F(h fe) reads the offset of A after h. It returns 3 initially, 10 after a and 0 after d. The symbol's independence concerns its effects across contexts. Its name depends on enumeration order.

For these two simulators we verified every reduction as an affine map, extending the claim to arbitrary word length. A second instrument that changes its answer on the sixth idle passes every training query. A learning transcript alone cannot certify the extension.

## 4 · Turning the expression into a measurement

We allowed one continuous trajectory with four keys. Key c reads C before changing it. Key e adds A's offset to B, f adds B's offset to C and i idles. Each key may add an arbitrary fixed amount to the common level. The starting offsets and C's own per-read increment are unknown. Four shortest seven-action tests recover A in this model, passing 26,244 grid checks. Then we added a leak σ from every c into B.

| Test | What it now reads | A = 3, σ = 2 |
|---|---|---:|
| cefcefc | A + σ | 5 |
| cfcecfc | A + 2σ | 7 |
| cfecefc | A + σ/2 | 4 |
| cfecfec | A + σ | 5 |

The author supplied this extra mechanism to the second search. Two shortest joint tests use nine actions. **c f c e c f c f c** gives the five readings above in one run and passes 19,683 parameter settings. These are designed grids. The nine-action result assumes exact outputs, separately from the 19-tick error-correction result.

If e itself adds A + τ for an unknown τ, every allowed sequence sees only that sum. The lab's third preset makes the tests agree on 5 when the true value is 3. A second measurement path that bypasses e could test the assumption.

[First search](design.txt) · [Expanded search](challenge.txt)

## Replay

From this directory run `python -B replay.py` with Python 3.12 and Node 18+ on Linux. Only the standard libraries and the pinned sibling `030/bench.csv` are required. The replay checks manifests, six text receipts, the generated dictionary and Node stand-ins for the lab. Open `Janus-031.html` locally to explore the three presets. Browser rendering and independent machine replay remain unverified.

No physical calibration, general self-certification, formal proof assistant verification, novelty or adaptive optimality claim. Certification stays with Lucas.
