# JANUS MIRROR 030 · Unknown³

**PROPOSED · PASS WITH SCOPE · 1 January 2027**

Lucas Thouvenell asked whether observers can discover a variable they were never given, compare their discoveries and redesign an experiment. Val (Veldora) built this study. [Plan](PLAN.md) · [Proofs and limits](PROOFS.md) · [Offline lab](Janus-030.html) · [Replay](replay.py)

**The observer can discover that its current reading is insufficient and construct a useful memory variable.** In one example, two experiments both ended at site 4. The same next command produced 5 in one history and 3 in the other. A predictor using only the current site has to be wrong somewhere. The learned predictor split histories by what would happen next and recovered a four-setting cycle.

The observer received buttons, readings, reset access and a finite exploration budget. We supplied a general representation using histories and future tests. We did not give it the gate, direction schedule, phase labels or a list of hidden states. The family, search design and subsequent interpretation are author choices. This is a finite test of representation learning. It does not demonstrate invention without any prior language.

## 1 · A mirror that hides a whole variable

There are eight sites in the main example. X moves one step. M advances a register only at site 4 and leaves the site unchanged. Three register settings move forward. The fourth moves backward. A one-bit observer sees whether the current site is illuminated.

| Single lit site | What happens after four X commands, three pulses and a step? | Predictive states |
|---|---|---:|
| Site 0 | Both the memoryless control and the active ring are dark | 8 |
| Site 3 | The control is dark and the active ring is lit | 32 |

At site 0 **every** ordinary experiment agrees with a ring that ignores pulses. No increase in sample count fixes that placement. A second observer with position readings learned the transitions, searched for a better placement and selected site 3. The one-bit learner then inferred all 32 states.

In the [lab](Janus-030.html), choose **Blind sensor**, then **Move the light** and **Run test**. Toggle the sites to make your own mask. **Cover every gate** selects a repeating 0011 mask that exposes a reversal after one step at every possible gate on eight sites.

## 2 · When does the effect disappear?

For a nonconstant direction schedule of least period d, an n-site ring has nd predictive states with full position access. If a sensor gives the same reading at equal distances to either side of the gate, it hides the entire pulse effect. Otherwise it can distinguish all nd predictive states, even with one-bit readings. Distinguishing states may require a sequence of future experiments.

For one fixed binary sensor chosen before learning the gate, we derived the optimal worst delay from departure in reverse to a contrasting reading. The gate search, travel and pulses are separate costs.

| Ring size | Best worst delay |
|---|---:|
| 3 or 5 | Every single mask has a blind gate |
| Multiple of 4 | 1 step |
| Other even sizes | 2 steps |
| Odd sizes from 7 upward | 3 steps |

[Proofs §§2–3](PROOFS.md) give a construction for every size. [symmetry.txt](symmetry.txt) reports exhaustive checks over 32,760 masks on sizes 3–14 and a separate 110,856-graph census for sizes 3–8. Among nonconstant cases, 14,248 hid the phase and 78,728 exposed it. The remaining 17,880 had constant schedules.

## 3 · Two observers, two learning procedures

[History](learn.py) splits equal-looking pasts when extensions conflict. [Future](learn.py) identifies states by their responses to a battery of continuations. The first gets position readings. The second gets one bit from a light at site 0. Each runs its own reset experiments. Neither has access to the other's answers during initial training. The joint redesign uses the first learner's graph.

| Study | Runs | Same transition structure initially | Restored by relocation |
|---|---:|---:|---:|
| Sizes 3–8, every gate, five schedules per gate | 165 | 129 | 36 |
| Schedule seeds from 029 | 16 | 16 | 0 |
| Total | 181 | 145 | 36 |

Of 181 cases, 147 had nonconstant effective schedules. After relocation, each pair of transition graphs matched up to a relabeling preserving reset and both commands. Each learned predictor was also checked against its own simulator for all finite command sequences by exploring the reachable product graph. The two procedures share an author. This is no external replication.

The 029 schedule seeds use the gaps of each C and D pattern, reduced to parity relative to the first gap. They are deterministic stress inputs, with repeats and no claim of independent sampling. The eight-symbol 10060 C schedule reduced to period four. The 10240 C case reduced to period one. An internal counter may have redundant settings that no observation can identify. No new zeta experiment is implied.

[Per-run table](bench.csv) · [Training counts](bench.txt) · [Evaluator](bench.py). The two learning budgets are 8 for the grid and 12 for the seeds. Total distinct query strings summed across learning calls were 2,828,703 for the first learner, 2,916,395 for the second and 347,964 for relocation. Repeated calls may share words.

## 4 · What both learners missed

- **Incomplete comparisons.** An early implementation stopped at the edge of its history sample. In the eight-site case it found 18 states. The word `XXXXMXXXXXXXXMMX` falsifies that predictor. Adding one-step extensions for comparisons recovers 32. The failed version remains as a control.
- **A delayed change.** A schedule with 33 forward settings before the first reversal fooled both bounded learners. They each returned 8 states. The true minimum was 272. The shortest contradiction took 38 commands. Extending the sweep found the effect after 33 pulses at site 4. For unrestricted delays no finite quiet experiment proves absence.
- **An incorrect assumption.** Hiding positions in a passive ring can itself create predictive memory. A two-symbol passive display needed eight predictive states even with an inert M. A static one-to-one relabeling created no extra states.

[Failure receipts](intervene.txt) · [Controls and intervention design](intervene.py)

## 5 · A sharp experiment under stronger assumptions

A separate stage explicitly grants the ring model, a calibrated movable light and a bound B ≥ 3 on the least cycle length. The maximum required pulse depth in a single reset experiment is exactly **2B−3**. This is a worst-case guarantee over schedules, with unlimited reset trials and steps. It recovers the primitive schedule and locates the gate when it has an effect. For B=5 the bound is seven pulses. Six can miss a distinction between 0001 and 00010 repeated.

[Pulse protocol](pulse.py) · [Results](pulse.txt) · [Proof §5](PROOFS.md). The protocol recovered all 1,023 grid cases and 16 schedule seeds under their respective caps. A constant cycle leaves the gate unresolved. This stage assumes more than the initial learners do.

## 6 · Where is the memory?

In one simulated world the body reverses direction. In another the body keeps advancing and a reader offset changes the display. The two displays agree on every X and M experiment. In the example, after `XXXXMMMX` both say 3 while the bodies occupy sites 3 and 5.

A selective instrument command S clears reader phase while preserving its current display and offset. The learned graph predicts two possible responses and a shortest distinguishing experiment. Inserting S before the final step produces displays 3 and 5. All 147 nonconstant cases separated under the stated intervention, with 294 predicted endpoints verified. An unintended reset of the body's phase can mimic the instrument result. This identifies a location only between the two proposed mechanisms if the reset premise is trusted.

**Proposed Vera practice.** Retain the two conflicting histories, the continuation that separates them, the learned predictive state and the intervention assumptions. Keep a record of the longest delay actually tested. No Vera change was deployed.

## Replay and status

Run `python -B replay.py` with Python 3.12 and Node 18+ on PATH. Keep the single adjacent 029/worlds.json input listed in [INPUTS](INPUTS) and LF file bytes. No extra packages required. The runner regenerates four text receipts and one CSV, then runs 2,048 mask and gate comparisons and the interface controls in Node. The portable review includes the adjacent input.

This is an author-side deterministic simulation with exact finite checks and written arguments. No noise tolerance, priority, physical calibration, unrestricted scientific discovery or formal verification claim. Browser rendering, independent challenge and Lucas's certification remain open. See [background and proof details](PROOFS.md).
