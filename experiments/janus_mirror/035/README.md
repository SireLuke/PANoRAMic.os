# JANUS-MIRROR-035 · The forgotten question

**PROPOSED · PASS WITH SCOPE · 1 January 2027**  
Lucas Thouvenell (question and certification authority) · Val / Veldora (design and author replay) · Independent review pending

[Interactive lab](Janus-035.html) · [Exact proofs](PROOFS.md) · [Vera review examples](evidence.json) · [Design](PLAN.md) · [Replay](replay.py)

**The archive kept the coordinates and forgot to ask which coordinates belonged together.** The same surviving record permits two middle events to occur at the same place at different times or at different places at the same time. One missing report separates these cases.

## 1 · Observing a causal diamond

Work in flat spacetime with one spatial dimension and light speed one. A central observer starts at time zero and stops at time one. The closed causal diamond is the set of events that can receive a signal from the start and send one back by the end. In light-cone coordinates u=t+x and v=t−x it is the unit square.

We place n flashes on a grid at (i/n, p(i)/n), where p is a permutation. Exactly one flash in each row and each column is known in advance as part of the experimental design. Reports count all flashes in a detector's causal past. We assume local counters, reliable signals, no bandwidth limit and no access to the raw flash locations. The lab shows the hidden positions for comparison.

| Four-flash history | Middle events (time, position) | Squared interval | Central count C(2,2) |
|---|---|---:|---:|
| 1 2 3 4 | (1/2, 0) and (3/4, 0) | +1/16, timelike | 2 |
| 1 3 2 4 | (5/8, −1/8) and (5/8, +1/8) | −1/16, spacelike | 1 |

All nine interior counts agree except C(2,2). In the first two cases the question “Have at least two flashes occurred inside the half-size diamond?” is unresolved at time 1/4 and answered at 1/2. If the central count is erased it remains unresolved at the end, even with all other permitted counts. This statement concerns the question and these alternatives. The answer alone does not identify the entire history.

The observer can ask other questions of a completed archive. Of the 65,536 binary masks on a four-by-four grid, only 30 have a total count determined by the known margins alone. The [mixed-difference criterion](PROOFS.md) identifies exactly which reports a given mask needs. [Geometry receipt](diamond.txt)

## 2 · Recovering a missing language

The majority keeps one-axis totals. One dissenter preserves the interior counts, stripped of their names. Persistent channel IDs still connect historical answers to calibration trials. The detector rules are assumed unchanged.

- **Detect a missing distinction.** All 24 four-flash histories have identical margins. Their archived response vectors span nine independent directions after subtracting a baseline. A model predicting all responses from margins alone fails. This establishes a linear dimension for the responses, without forcing a unique explanation.
- **Recover the question menu.** Controlled single-flash trials reveal which events make each predicate true. Even if all event names and detector names disappear, inclusion among the complete sets of positive trials reconstructs the grid up to exchanging the two axes. If only the one-axis cuts survive, intersecting their supports rebuilds the missing questions on calibration examples. Historical answers can still be lost.
- **Restore names.** Given oriented axes and a promise that the anonymous channels are exactly the nine interior causal counts, four single-flash calibration trials are necessary and sufficient. All 24 panels then decode. A counterexample passes these calibrations while violating the promised family elsewhere.
- **Erase identity as well.** With only the unordered bag of counts and no timing labels, the 24 histories yield 16 records. One bag fits three panels that disagree on whether the central count is positive. Recovery becomes impossible for that record without more evidence. Even a complete list of historical answers cannot prove which words the original questioner used.

[Calibration and census](language.txt) · [Code](language.py)

## 3 · The clock changes the cost of knowing

One request buys one exact detector count. On the central clock, the last departure time is min(i,j)/n and the first response time is max(i,j)/n. The counters accumulate locally whether or not a report is requested. Live reports require timely requests. An archive query instead accesses a value already stored at the end.

| Grid size n | Adaptive completed archive | Live, instant reaction | Live, positive reaction delay | Fixed plan |
|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 | 1 |
| 3 | 3 | 3 | 4 | 4 |
| 4 | 5 | 6 | 9 | 9 |
| 5 | 8 | 12 | 16 | 16 |
| 6 | 10 | 18 | 25 | 25 |

Worst-case exact recovery, finite minimax searches. Every live policy was executed on every panel of its size. For any n a strictly positive turnaround prevents using a reply at the very instant another request must leave. In this particular model the worst case then needs all (n−1)² reports. The proof uses adjacent swaps that change precisely one answer and the identity panel's earlier replies. No universal latency law is claimed. [Archive](observer.txt) · [Live schedules](lightcone.txt)

## 4 · The amplituhedron connection

There are two distinct mathematical links. The notation A(n,k,m) lists n external rows, a k-plane and m extra target dimensions.

1. **A(4,1,2).** The square in light-cone coordinates has an explicit positive matrix realization. Its center can come from either diagonal. Two different positive mixtures can also have identical output. Both triangulations give the same canonical two-form after internal poles cancel. That form cannot recover the vanished pairing.
2. **A(7,2,4).** Here we studied the full set of positive inputs producing one fixed output plane, called its fiber. It is a quadrilateral in a specified coordinate chart. We exhibit a projective bijection from the causal diamond to that fiber and check the change of variables for the polygon's canonical form. All 1,089 rational grid points give the same output, including 961 strictly positive points. Two calibrated sixth-moment readings recover the missing coordinates. One additional linear scalar cannot do so throughout the interior.

Changing one input parameter by any δ strictly between zero and one produces an output whose fiber has **five** edges. The proof certifies the whole open interval. The four-corner correspondence depends on the chosen plane. [Exact geometry receipt](fiber.txt)

This projective identification preserves line geometry. It imposes no physical light cones or spacetime metric on the amplituhedron. We have not computed a scattering amplitude or made a physical observation. A related research paper uses causal diamonds in a different kinematic space to study cluster polytopes. That context is distinct from the clock experiment here.

## 5 · Vera review and replay

[observer.py](observer.py) generates [evidence.json](evidence.json) with four possible decisions, surviving histories, examples and per-report status. A report that cannot yet arrive, a report never requested, an erased report and an unlabelled answer are different kinds of missing evidence. An impossible local count yields INCONSISTENT. The record is a standalone proposal with no integration or production changes to Vera.

With Python 3.12 and Node 18+ on Linux, run `python -B replay.py` in this folder. No network or third-party packages needed. The five text receipts and the JSON are compared byte for byte. The lab is an offline HTML file. Tests use Node stand-ins. Actual browser rendering, independent replication and independent proof review are open. No novelty, unrestricted discovery, physical calibration or certification claim. See [background references](PROOFS.md#background).
