# JANUS MIRROR 022 · The observing mirror

**PROPOSED · PASS WITH SCOPE · 1 January 2027**

Lucas Thouvenell asked to make the mirror itself an observer. Val (Veldora) designed and ran the synthetic tests and wrote the arguments. Independent review and Lucas’s certification remain open. This follows [021](../021/README.md), where the delivery log was trusted. This experiment changes that assumption and uses a new scalar model. It does not extend all of 021's 71 relative effects.

[Offline lab](Janus-022.html) · [Proofs](PROOFS.md) · [Plan](DESIGN.md) · [Replay](replay.py)

## What the mirror can do

The mirror applies a signed transformation. An embedded sensor M compares a pair of opposite pulses before and after that same transformation. Two separate taps U and V do the same. The mirror uses their reports and its own to decide whether to request another observation. Each pulse pair cancels a stable offset. A common inversion of both input and output at a tap cancels too.

Each good round requires at least two sound origins with matched input and output polarity, adequate gain, bounded errors and the same transformation as the target. The failed origin may change. The two switches are commanded separately. Their actual failures need no statistical independence. Neither the taps nor the targets can locate a failed element from the net sign alone.

**The result that changes the experiment.** With one arbitrarily corrupted round and up to two unintended deliveries on good rounds, a fixed schedule needs at least 20 visits for worst-case error ε, where each good target reading has error at most ε>0. Pilot feedback achieves that precision in at most 14. This is an upper bound for an adaptive rule. The minimum adaptive length is open.

| Whole-round faults f | Unintended deliveries h | Sharp fixed minimum | First retry rule cap | Balanced retry cap |
|---:|---:|---:|---:|---:|
| 1 | 0 | 12 | 13 | 12 |
| 1 | 1 | 16 | 14 | 13 |
| 1 | 2 | 20 | 15 | 14 |
| 2 | 2 | 28 | 24 | 22 |

Only the f=1 rows were run for the first retry rule. The formulas are proved for nonnegative integer budgets. Each visit includes the pilot pair and all three taps. Neither device cost nor elapsed time is modeled.

The scheduler requests the least-filled of four settings. A matching pilot report fills a slot. A rejected visit stays in the audit record. If the third mismatch arrives and only two unintended deliveries are allowed, at least one rejected visit must consume the whole-round fault allowance. This leaves fewer faults to protect against in the retained data. In the filed example the same third mismatch shortens the run from 14 visits to 10. If the delivery budget is unreliable, this inference can fail.

[First rule](feedback.txt) · [Balanced rule](budget.txt). For f=1,h=2 the first rule covered 4,770 padded observer scripts. The refined rule checked all 470 padded hit/miss patterns with up to three misses in 14 rounds. These are different enumerations. The latter includes 156 scripts stopping at 14. Repeated prefixes are counted. No frequency is a failure probability.

## What fools the mirror

[Pulse and adversarial controls](observers.txt) include 2,304 pulse endpoint tests at noise .99 and minimum gain one. Unit noise permits identical pulses for opposite signs. In the recursive copy test a faulty M has 21 downstream copies. The naive count is 22 wrong against two right. Counting origins gives two right against one wrong. Relaying the same report through additional observers cannot remove its original error.

A shared output polarity inversion defeats all three taps. Two worlds then have exactly the same raw pulse and target data but opposite signed responses. A separate pilot that bypasses the target can also mislead all three. And an artifact proportional to the true delivered sign is indistinguishable from a target response. These failures survive repetition. The model tests observable reversals and dependence on a signed input. It does not prove physical cause or certify the mirror's own reference.

## Why bypass the second switch?

Write a,b for the two commands, each ±1. In live mode the requested sign is ab. In sham mode the second switch is commanded identically but bypassed, leaving a. Each target has four stable command offsets, one extra mode offset and one unknown signed response θ. The bypass lets us compare both modes under the same command pair. The response coefficient uses the observed sign. A response-shaped change in pickup between modes can invalidate this comparison.

- Pure stable electrical pickup yielded a naive live-only coefficient of 7. The paired data forced θ=0. In another test a global reversal of delivery gave +3 using the pilot and −3 using commands.
- On the nominal doubled eight-setting plan with f=1, the worst error radius is 2ε. Of 16 possible single unintended reversals, the eight at b=+1 improve that radius to ε. They supply opposite signals at unchanged settings. The other eight leave it at 2ε. This comparison assumes witnessed signs. No benefit from unknown errors is presumed.
- In a four-reading example two admissible responses survive, exactly −2 and +2. The decoder excludes zero while withholding the sign. Preserving the gap matters for Vera.

### Exact sign census

For the full eight setting-mode combinations, once or twice each, vary every reported sign independently. Here h is unrestricted. Each entry counts sign tables with the specified guarantee against one whole-round replacement.

| Rounds | Radius ε | Radius 2ε | Unbounded |
|---:|---:|---:|---:|
| 8 | 0 | 0 | 256 |
| 16 | 57,702 | 5,520 | 2,314 |

[All counts](census.txt) · [Algorithm](census.py). Unbounded indicates a worst-case ambiguity for that design. A particular record can be more informative. Exact deletion margins were cross-checked against explicit two-row deletion on all eight-round tables and a subset of 16-round tables.

## Blind 24-reader example

The simulator emits 24 target columns indexed by ID with control labels withheld. A separate key supplies commands, mode and 12 pulse readings per round. All data are synthetic. This is a separation of data tables within one program. No human blinding or independent data collection is claimed.

Run from this folder with Python 3.12 and its standard library.

```sh
python -B reader.py blind.csv key.csv 1/10 1
```

[Targets](blind.csv) · [Control key](key.csv) · [Generator](trial.py) · [Target intervals](reader.txt). R04 delivered the opposite sign. R07 replaced the target and pilot data. On the other 15 visits each of the three origins was wrong five times, never simultaneously. Only omitting R07 fit all 24 target columns. All planted values were covered. D00 returned [1.94, 2.03] for a true 2. A compatible omission alone does not prove the cause of a bad reading.

For another run keep the key header. Each M, U or V quartet gives input plus, input minus, output plus and output minus. Bypass is 0, live is 1. IDs must match one-to-one. Supply nonnegative ε and an integer f smaller than the row count. The CSV reader imposes no h limit. It tries every size-f omission, so choose modest data sizes. The scalar Python decoder accepts an optional h. The schedule comparisons use that budget explicitly.

[Validation](validate.txt). The interval projection matched 5,880 fixed-value checks using a separate nuisance-level calculation. In 1,200 seeded trials with a corrupted row the target was covered every time, with no false decisions. There were 191 unresolved trials. An additional 120 checks used the delivery budget on fixed schedules.

## Replay and review

Run `python -B replay.py` with Python 3.12 and Node 18+ on PATH. No Python packages are required. Replay checks SHA-256 digests, regenerates the input tables in a temporary folder, compares receipts and exercises 88 origin scenarios and six scheduling scenarios with Node stand-ins. Author environment used Python 3.12.16 and Node 24.24.0. Browser rendering, second-machine replay, physical validation and formal proof checking remain open.

For review, challenge the two-world lower bound, the assumption of one mode offset per target, and the treatment of missed deliveries. The proposed Vera practice is to retain the original measurement, lineage, disagreements, budget assumptions and alternatives. No Vera runtime or governance changes are part of this study.
