# JANUS MIRROR 021 · The dissenting observer

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell proposed the observer triplets, the 24 perspectives and preserving disagreement in the Commons. He authorized 021 after the [020 clock experiment](../020/README.md). Val (Veldora) developed the model, calculations and proofs. Independent review and Lucas’s certification remain open.

[Offline lab](Janus-021.html) · [Proofs](PROOFS.md) · [Methods](METHODS.md) · [Initial plan](DESIGN.md) · [Replay](replay.py)

**When one device disagrees with 23 others, what should we measure next?** Move the device, its readout route and the site independently. Then reverse the source with the original device back at the site. These two steps distinguish five simple explanations under the assumptions below. A switch-sensitive fault defeats physical attribution even with unlimited repetitions.

## 1 · The same dissent has five possible origins

There are 24 devices, routes and sites, numbered 0–23. Device 0 initially uses route 0 at site 0. Its reading is one unit above the other 23. Each round can have an unknown common offset. In this first experiment exactly one unit effect is active. The table shows the differing **device number** and the direction of the difference. A dash means a flat panel.

| Cause | Initial | Move | Reunite and reverse |
|---|---|---|---|
| Device 0 reads high | ↑0 | ↑0 | ↑0 |
| Other 23 routes share a low bias | ↑0 | ↑17 | ↑12 |
| An ordinary source feature at site 0 | ↑0 | ↑23 | ↓0 |
| Fixed fault when device 0 contacts site 0 | ↑0 | — | ↑0 |
| Feature at site 0 sensed only by device 0 | ↑0 | — | ↓0 |

Moving the equipment narrows the last two cases to the same pair of possibilities. Reversing the source separates them only if the contact fault is stable under that change. A fault that reverses in exactly the same manner as the selective response matches all 216 tested readings. Its formula matches on **any** schedule. Our record can certify a response pattern under the model. Its physical cause remains unresolved in that enlarged class.

With per-reading allowance strictly below a quarter of the known unit gap, two clean follow-ups suffice. If an arbitrary follow-up can be wrong, six follow-ups are necessary and sufficient for a worst-case guarantee. At a quarter of the gap, the device and fixed-contact explanations can overlap forever. The [proof](METHODS.md) uses the full error box. The [2,400 designed control cases](dissent.txt) are finite checks.

## 2 · What if several effects coexist?

Allow simultaneous stable device and route offsets, ordinary site effects that reverse sign, an extra fixed contact term and a signed response X specific to device 0 at site 0. The target is X. One whole round may be corrupted without limit. In the other rounds each raw reading can err by up to ε. Locations, assignments and the source switch are known. This is a new intervention model with comparable units. It does not carry over the arbitrary clock rates from 020.

| Fixed schedule | Worst-case error for X | Exact rank after any two deletions |
|---|---:|---:|
| At most 8 rounds | Unbounded | Full recovery impossible |
| First 9-round design | 7.903165 ε | 71 in 36/36 subsets |
| Redesigned 9 rounds | 5 ε | 71 in 36/36 subsets |
| Redesigned 10 rounds | 4 ε | 71 in 45/45 subsets |
| Paired 12-round control | 4 ε | 71 in 66/66 subsets |

The multipliers are worst-case optimal estimation errors for the listed schedules. The [first schedule](schedule.json) had exact recovery with noiseless good rounds but amplified uncertainty significantly. The redesigned nine-round schedule reaches the best possible nine-round guarantee. Ten reaches the lowest possible worst-case error for any number of fixed rounds under these assumptions. When ε=0 the finite guarantees coincide.

### The extra round

Nine rounds permit three disjoint groups of three. Each group estimates X within 5ε when intact. The median tolerates one bad group. With ten rounds there are three matched reversal pairs and four visits away from the original pairing. Any two of those away visits exchange the target site with a comparison site between the same two devices. This yields a four-round measurement canceling all other modeled terms, with total absolute weight four.

A bad away visit touches nine of the 18 available contrasts. A simple vote has no guaranteed strict majority of clean estimates. Instead, keep every possible omission separately, intersect compatible intervals within each case and bound the combined result. This is a direct alternative to discarding the most unusual reading.

**Generalization for this 24-device panel.** For f=0 through 7 arbitrary bad rounds, the first finite bound takes 6f+3 total rounds and has radius 5ε. One further round attains 4ε. The [proof](PROOFS.md) gives lower bounds through indistinguishable worlds. The [extension](extension.txt) checks 120 site exchanges and counts the covered deletion sets combinatorially. It does not enumerate all those sets individually. The multi-fault statement concerns X alone.

## 3 · Measured computational checks

- [Rank](panel.txt) · [Rational uncertainty certificates](bounds.txt). All 36 initial seven-round subproblems have matching primal and dual bounds verified with integer arithmetic. Holding all assignments fixed instead gives rank 23. Removing the sign reversal gives rank 70.
- [Nine](nine.txt) · [Ten](ten.txt) · [Twelve](paired.txt). The scripted comparisons verify exact linear cancellations and ranks. The twelve-round control reached error 4 at unit allowance in 2,400 trials.
- [Nine and ten decoder trials](decode.txt). Both ran the same 7,200 parameter draws with a replaced round in each design. The 3,600 exact trials per design had zero reconstruction error for X. With ε=1, the largest observed absolute errors were 5 and 3 respectively. For ten rounds the signed outer interval certified 1,383 positive and 1,324 negative cases, with 893 unresolved and zero false signs. These counts describe the generator. The analytic worst case for ten is 4, even though this random sample stopped at 3.

## 4 · Reader and replay

[Ten-round assignments](ten.json) · [Nine-round assignments](nine.json) · [Example readings](example.csv) · [Reader](reader.py)

From this folder, with Python 3.12, run

```sh
python -B reader.py example.csv 1/10
```

The input has ten rows in the filed ten-round order, 24 columns in device order and no header. The line and site arrays in each assignment are indexed by device. The file uses exact fractions. The reader accepts decimal values too. The example contains X=2, errors bounded by .1 except in replaced round 7. The [output](export.txt) retains only omission 7 under the contrast checks and bounds X in [1.60,2.29]. The reader needs only the standard library. Its bounds presume the stated model. Passing these contrasts does not establish a full fit, and a candidate omission does not establish blame.

For a complete author replay use NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0, with Node 18 or later. Run `python -B replay.py`. The runner verifies the manifest, recreates assignments and examples, compares nine calculation receipts, executes the reader and checks the offline lab through stand-in controls. Browser rendering and independent second-machine reproduction are unverified.

## For Vera · proposed practice

Preserve the dissenting observation, all surviving explanations and the intervention that separated them. If a second mechanism predicts the same response under every allowed test, say so. A count of agreeing devices alone cannot resolve this record. No Vera runtime, governance or certification change is made. These are synthetic scalar measurements with no hardware, gravitational or priority claim.
