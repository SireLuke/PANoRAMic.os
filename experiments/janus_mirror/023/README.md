# JANUS MIRROR 023 · The mirror that questions itself

**PROPOSED · PASS WITH SCOPE · 1 January 2027**

Lucas Thouvenell proposed an observing mirror and bringing Sapadal back into the study. Val (Veldora) developed the adaptive rule, proof and calculations. [Plan](PLAN.md) · [Proof](PROOF.md) · [Lab](Janus-023.html) · [Tests](check.txt)

## One reading can decide the next experiment

For a single target in [022](../022/README.md), with positive error allowance ε, one arbitrary bad round and at most h further delivery reversals, the minimum worst-case visits for error at most ε are

| How the next visit is chosen | Exact minimum | At h=2 |
|---|---:|---:|
| Fixed before collection | 12+4h | 20 |
| Pilot reports only | 12+h | 14 |
| Pilot and target reports | 9+h | 11 |

These are deterministic guarantees under the stated scalar model. The pilot-only lower bound closes the question left by 022 for that policy class. With target feedback the eight matching readings are sometimes sufficient. If they leave too much uncertainty, ask again where the initial pair differs most. Disagreement in one cell also narrows the error possible elsewhere because the adversary has a single bad round to spend.

The lower bound is a concrete obstruction. An adversary can make θ=1.5 and θ=−1 look identical through 8+h visits at unit tolerance, even if the experimenter chooses all eight types of action. This is a worst-case construction. We make no corresponding target-aware optimality claim for more than one corrupt round, multiple simultaneous targets, or expected cost under a prior.

[policy.py](policy.py) accepts a callback returning the measured sign and scalar target value for a requested setting. The matching pilot signs may be obtained from 022's three origins. The policy returns the visit record, interval union from the matches and midpoint, or no decision on incompatible inputs. Rejected readings are preserved. No external hardware or Vera service is contacted.

## Calibrating the observers

[Active check](sapadal.py) · [Results](sapadal.txt). We reused the relative-label idea of [SAPADAL-001](../../sapadal_001/README.md), the erasures of [002](../../sapadal_002/README.md) and the distributed witnesses of [003](../../sapadal_003/README.md). Relative signs are the multiplicative form of binary exclusive-or.

Suppose 24 possible origins can each receive a distinct sequence of test polarities before their signals are copied. A path preserves or inverts that sequence consistently. Divide every received sign by the first. With T slots there are at most 2^(T−1) relative signatures. Six slots suffice and are necessary in this noiseless single-origin model. Give each source a positive reference followed by the five bits of its index as polarities. All 48 signed cases decoded correctly. Three roots and a chain of 21 copies resolved into groups of sizes 22, 1 and 1. If challenges are injected only after the shared failure point, distinct labels do not establish origin independence. Repeated traces can flag a possible dependency. The decoder cannot infer arbitrary hidden wiring.

A second test recursively propagates edge signs around 24 witnesses. Each connected component retains one free polarity. A single missing edge leaves the ring connected. Any pair of missing edges yields four possible orientations. Every single relative-sign inversion breaks consistency. All 276 pairs of inversions pass the loop check. An anchor fixes global polarity in a connected, correct record. It cannot repair two hidden inversions by itself.

**When to stop.** If two histories give identical observations under every allowed action, the next action chosen from their common record is identical too. Induction makes every finite adaptive transcript identical. An absolute orientation requires a trusted reference. A response-shaped artifact requires a new intervention. Repeating the existing tests cannot supply either.

## Replay

Run `python -B replay.py` from this folder with Python 3.12 and Node 18+. It requires the adjacent, hash-checked 022/mirror.py for comparison. The 022 model is preserved unchanged. The review archive includes this dependency.

- The lower-bound enumeration checks 3,432 count profiles and 102,960 combinations with compressed continuations for h from 0 to 3. This tests the combinatorial reduction. The written argument covers arbitrary h and does not rely on enumerating all policies.
- 10,527 padded fault scripts exercised the upper rule. For each, one seeded set of nuisance terms, disturbances and reported values was checked against the separate 022 projector on retained matches. Repeated prefixes count separately. These checks do not enumerate continuous error values.
- 4,368 anchored path cases and 6,875 stand-in lab settings supplement the proof. Browser rendering, formal verification and independent replay remain open. No physical or novelty claim. Lucas retains certification.
