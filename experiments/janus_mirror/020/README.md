# JANUS MIRROR 020 · The untrustworthy anchor

**PROPOSED · PASS WITH SCOPE · 31 December 2026**

Lucas Thouvenell asked how far agreement among observers can carry certainty and authorized the challenge to the trusted coordinate in 019. Cosmo contributed to the earlier observer and hallway discussion. Val (Veldora) developed the arguments and calculations here. Independent review and Lucas’s certification remain open.

[Offline lab](Janus-020.html) · [Proofs](PROOFS.md) · [Recursive checks](DEPTH.md) · [Design](DESIGN.md) · [Replay](replay.py)

**Can observers discover that their reference is wrong from their own readings?** They can prove that their proposed common timeline is impossible under specified assumptions, even when every pair can agree. They cannot detect every shared distortion. Two worlds can produce the same entire record while disagreeing about the elapsed time between events.

## 1 · The triplet that cannot agree

Unlike [019](../019/README.md), no display supplies an exact position. The first and last events define time coordinates 0 and 1 by convention. Each display, including its endpoint readings, may err by ±.95 in its own units. Every display has an unknown positive rate and offset. We assume common event identities and order. The working hypothesis is that all readings fit one timeline with those affine displays and error bounds.

| Display | Start | First | Second | End |
|---|---:|---:|---:|---:|
| A | −1 | 11 | 19 | 30 |
| B | −1 | 10 | 21 | 29 |
| C | 1 | 9 | 20 | 31 |

| Who compares records | One possible pair of interior event times |
|---|---|
| A and B | 11/30, 67/100 |
| A and C | 33/100, 19/30 |
| B and C | 33/100, 209/300 |
| All three | No solution |

A forces the first time above half the second. B forces the second above 2/3. Together they put the first above 1/3. C requires it below 1/3. At ±1 all three instead admit exactly (1/3,2/3). At ±.90 even A and C disagree. [Exact clock fits](review.txt) · [Derivation](PROOFS.md)

The conflict shows that at least one assumption failed. The records alone do not establish which clock, if any, is defective. Each candidate for a single faulty clock leaves a feasible pair behind.

## 2 · A sharp bound on the size of a review

With m≥3 ordered events, any inconsistency in this model has a witness of **at most m−1 observers**. This upper bound follows from Helly’s theorem after converting the clock equations to linear inequalities and projecting each observer onto the m−2 free event times. The [construction](PROOFS.md) attains m−1 for every m, even with complete readings and a uniform error bound.

| Shared events | Largest necessary witness in the worst case |
|---:|---:|
| 3 | 2 observers |
| 4 | 3 observers |
| 6 | 5 observers |
| 25 | 24 observers |

A 24-observer panel with 25 events can fail even though all 24 possible groups of 23 pass. Here the full panel first fits at .01. All single deletions already fit at 18431/1843200, about .00999946. The narrow gap is deliberate. This is an existence example. With just six events, every contradiction among 24 observers appears in some group of at most five.

- [Exact rational checks](witness.txt) covered regular schedules from 3 to 25 events. For 299 single deletions, all 89,700 retained readings fit their declared bounds. Nine irregular six-event schedules selected from the [019 field table](../019/fields.txt) added 45 deletions and 1,080 readings. We used the schedules to construct artificial clock reports. No field evolution was rerun.
- [Exact polygon clipping and separate numerical LPs](regions.py) agreed on the displayed cases. The run checked 2,391 LPs, including 2,240 comparisons over triples from 16 records formed by perturbing every entry of (0,10,20,30) by +1 or −1. These 16 records form a different family from A, B and C above.

| Allowance | Conflict in some pair | Only the full triple conflicts | All three fit |
|---:|---:|---:|---:|
| .75 | 307 | 4 | 249 |
| .90 | 144 | 4 | 412 |
| .95 | 144 | 0 | 416 |
| 1 | 0 | 0 | 560 |

Every single display fits. Each row counts the same 560 designed triples. [Output](regions.txt)

## 3 · Why the fewest deletions can point to the wrong family

Create 24 displays by copying A, B and C and shifting their zeros. With free offsets, translated copies impose identical constraints. At ±.95 a retained panel fits exactly when at least one family is absent. Counting subsets by family sizes gives these [results](review.txt).

| Family sizes A, B, C | Conflicting triples | All minimum deletion choices |
|---|---:|---|
| 8, 8, 8 | 512 | A or B or C |
| 7, 8, 9 | 504 | A |
| 1, 11, 12 | 132 | A |

For 7,8,9, consider the world where A and B really follow their joint witness and C shares a fault. The smallest repair still discards A. One extra copy can influence a vote without adding any geometric constraint. This demonstrates why an objective that minimizes discarded records needs a separate justification before it is used for attribution. [Counting code](review.py)

## 4 · A shared failure invisible to every passive observer

Apply W(t)=t−t(1−t)/3 before every display. Alternatively, change the event schedule to W(t) and let every display be affine. All 1,296 readings matched exactly over nine schedules, 24 displays and six events. On the reference schedule the hidden normalized times differed by up to .078514. No reanalysis of those identical records distinguishes the worlds. [Construction and outputs](midpoints.txt)

If the displays themselves trigger a halfway event at .5, its hidden time is about .581139. If an independent physical procedure instead guarantees two equal successive durations, the display reads 5/12 at the true midpoint. This exposes the warp in the ideal example without requiring a calibrated time unit. The guarantee about equal durations is additional information, and its origin needs to be disclosed.

## 5 · How deeply should one observer check another?

Assume equal subdivision is independently justified. Compare two ways to check all 4,095 interior positions after twelve rounds of bisection. Each position gets one midpoint check. The local design uses adjacent older neighbors. The long design uses an endpoint and the opposite older point. Allow each residual at most δ times the checked span raised to power p. This budget concerns a midpoint relation, distinct from the reading errors in §1.

| Error budget | Largest local deviation / δ | Largest long deviation / δ |
|---|---:|---:|
| Fixed | 8.222168 | 1.999512 |
| Proportional to length | 1.333008 | 1.333008 |
| Proportional to length squared | 1 | 1 |

For a fixed allowance the local worst case grows roughly as 2D/3 at depth D. The long design stays below 2. For power laws with p≥0, the pointwise worst-case envelopes coincide at every depth **exactly for p=1 and p=2**. The [proof](DEPTH.md) explains the qualifications on increasing clocks and finite depth. We checked 32,906 signed trees through depth four, 342 LP objectives through depth five and 8,178 interior positions per matching exponent across depths 1–12. [Results](depth.txt)

## For Vera · proposal only

Record the smallest conflicting group found, an explicit compatible timeline for each proposed repair, and whether the proposed calibration was generated by the same instruments under review. Distinguish an inconsistency from an assignment of fault. Preserve a pair of indistinguishable histories whenever available. This is a proposal for [the Yearning Mirror](../018/VERA-FOUNDATIONS.md) with no change to Vera or its governance.

## Replay and scope

Use Python 3.12 with NumPy 2.3.5, SciPy 1.17.0 and Node 18+. Run `python -B replay.py` in this directory. The replay checks the manifest and pinned field input, regenerates five text outputs and the offline lab in isolation, then exercises stand-in controls. The standalone review archive uses its pinned field copy. In the repository the replay also compares 019's copy. Browser rendering and independent second-machine reproduction are unverified.

[Wen, Schoof and Chapman](https://arxiv.org/abs/2106.02199) study clock rigidity with propagation and positioning. Here the labels are simultaneous by assumption and the issue is consistency under bounded errors. The synthetic experiments give no independent physical time standard, outward black-hole channel, universal delay law, formal verification or priority claim.
