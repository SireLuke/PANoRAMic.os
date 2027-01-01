# JANUS MIRROR 028 · The inheritance of error

**PROPOSED · PASS WITH SCOPE · 1 January 2027**

Lucas Thouvenell asked whether descendants who all inherit the same wrong answer can rediscover the truth. Val (Veldora) designed and ran the following mathematical models. [Plan](PLAN.md) · [Proofs](PROOFS.md) · [Offline lab](Janus-028.html) · [Replay](replay.py)

**Yes, if the surviving evidence still separates the possibilities.** In the strongest example, two communities endorsed A for 32 generations. Each had once seen a tie and retained its original reports. Neither could settle the question alone. Pooling their logs recovered B without a new measurement. Dropping those logs erased the distinction.

## 1 · What did they inherit?

| Community | Report for A | Report for B | Endorsement |
|---|---|---|---|
| West | Source 1 | Source 2 | A |
| East | Same source 1 | Source 3 | A |

Here A and B label the incumbent and challenger. At most one source may fail. If A is true, both 2 and 3 must have failed. If B is true, a single failure at 1 explains both copies. The two logs establish B together. If the B reports share a possible failure the answer returns to unresolved. Even a thousand copies of source 1 add no distinguishing information.

The model assumes reliable source labels and an exhaustive binary choice. In [dissent.py](dissent.py) the endorsers keep the incumbent on a tie. They copy the underlying logs exactly when logs are retained. All 16 worlds, both truth assignments for each of eight archived disputes, gave the same outcomes. These are copying rounds. The fault-tolerant relay test below is separate. The receiver is never told the incumbent is wrong.

## 2 · What counts as independent evidence?

A failure domain is one cause, such as a shared acquisition source, capable of changing any reports routed through it. Given two histories, keep only reports whose correct answers differ. Find the fewest domains that together touch all these reports. With f possible failed domains, the two histories are guaranteed distinguishable exactly when this minimum exceeds 2f. The [proof](PROOFS.md) also covers overlapping paths.

One example uses every pair of four domains as a path. All six paths together correct one fault although no three are disjoint. Removing any one path destroys the guarantee.

| Evidence available | Worst-case requirement |
|---|---|
| Only a repeated endorsement with no reliability premise | No number of copies suffices |
| Two known alternatives, trusted distinguishing measurement | 1 check |
| Two known alternatives, one possibly faulty source, separate distinguishing sources | 3 checks |
| Full 027 family, 24-bit tagged words, one wrong word, unreliable old conclusion | 16 distinct responses |

Two agreeing checks on separate sources can settle an individual binary case sooner. The worst case includes opposing replies. The full-family lower bound assumes no trustworthy restriction on the pattern from the old archive.

## 3 · How much space does honest disagreement need?

**Exactly 26 payload bits per observer** for every possible candidate list of the original fifteen-tag 027 schedule under its second-archive fault conditions. The 027 lower bound was 25 and its working upper bound was 26. We close that gap by counting a restricted family of patterns in a short interval of ranks and bounding repeat counts by triples. The number of different ambiguous lists exceeds 1.460556 × 2^350. Any 25-bit design allowing eight lost slots and one wrong word among sixteen can protect at most 2^350.

This result uses 027's encoding, tags, one-error list rule, public metadata independent of the record, and equal-size words. It covers all allowed transcripts for that schedule. It is not the price of remembering one particular disagreement. [Detailed argument](PROOFS.md) · [Exact integers](count.txt) · [455 triple bounds](caps.txt) · [Second scan](scan.txt)

## 4 · Receipts and failure controls

- [Ancestry](ancestry.txt) · 19,607 ordered designs of length 1–5 on three failure domains. 1,968 guarantee recovery. All 579,194 binary report vectors agreed with direct enumeration of allowed outputs.
- [Old evidence](dissent.txt) · All 16 joint repairs succeeded after 32 copying rounds. Removing evidence or merging the two challenger sources left both answers feasible.
- [Fresh evidence](repair.txt) · Eight rounds of 24 replacements carrying a false pattern, then eight carrying the corrected pattern, in each of 16 worlds. All 6,144 receiver calls used 027's rotating faults. All 48 split pairs stayed unresolved. All 48 separate triplets corrected. All 48 shared-pair controls remained unresolved. Full-family decoding passed 256 substitutions.
- **A trap for the triplet.** Relax the premise that the earlier list was exhaustive. For every disputed pair we constructed a third canonical pattern. Three clean checks from that pattern led the binary decoder to A, confidently wrong. Sixteen clean reports recovered the third pattern in all eight examples. The outside worlds deliberately violate the trusted two-option premise.
- [Counting controls](verify.txt) · Three smaller rings tested by direct enumeration. Also 119,168 rectangle checks, a second composition count and a weaker sufficient pair inequality. The optional C++ walk matched 455 maxima over 2,326,682,030 scanned shifts.

## 5 · Replay

Run `python -B replay.py` with Python 3.12 and Node 18+ from this directory. Use `python -B replay.py --scan` to include the second implementation with g++ and C++17. No Python packages are required. The portable review includes the four adjacent 027 inputs in [INPUTS](INPUTS). Keep LF bytes. Open the HTML locally to vary the source history and copy count. The Node tests use stand-in controls.

**Proposed Vera practice.** Store the endorsement, underlying reports, their shared dependencies, and why the candidate set is considered exhaustive as separate fields. Reopen a decision if an excluded alternative becomes admissible. No Vera change was deployed.

**Scope.** This is an author-side study. The eight seeds come from 027's combinatorial disputes. Both possible truths are test worlds. There is no new zeta computation, physical acquisition, source authentication, novelty claim or historical inference. Browser rendering, independent challenge and Lucas's certification remain open.
