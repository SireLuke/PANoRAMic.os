# Unknown² · Proofs and certificates

## 1 · Three questions with different answers

Fix a finite family U, healthy responses rᵢ(x) and a transcript t on distinct tags. One whole response may have changed arbitrarily. The feasible set F(t) consists of x in U with at most one disagreement. Let S be the proposed list.

1. Could the true history be missing from S? Exactly when F(t) contains a member outside S.
2. Must it be missing? Exactly when F(t) is nonempty and disjoint from S.
3. Can we name it? Exactly when F(t) has one member.

An empty F(t) signals a failed premise. When F(t) meets both sides, a decision from this transcript alone fails in at least one compatible world. Conditioning on the same private random choices proves the same obstruction to guaranteed randomized success. One can refute the assertion that S exhausts all explanations without establishing that the true history lies outside S.

## 2 · The family and the first three reports

Use the [027 rank convention](../027/PROOFS.md). Histories are relative patterns of up to 72 marks in 768 circular bins, up to rotation and reversal. The admissible ranks form a subset of [0,H), with

$$H=1+\sum_{k=1}^{72}{767-\lfloor767/k\rfloor\choose k-1}.$$

A report with public tag p is x mod p, encoded in 24 bits. The 16 fixed primes are the same in all eight cases. Every fourteen have product greater than H. Thus distinct ranks agree on at most thirteen tags, since their difference would otherwise be divisible by a larger integer than its magnitude. Two feasible histories on sixteen reports agree on at least fourteen. With fifteen reports, omit each possible error in turn. Each fourteen-tag remainder system permits at most one rank. Reject possibilities outside the envelope or outside the canonical set. The [audit](audit.py) checks the product and decodes the fifteen-tag cases with a separate sum-of-basis implementation.

Take A and B from the two candidate columns of [027](../027/disputes.json). They agree on tags 1–13, and differ on 14–16. The earlier dispute provides a *proposal*, with no guarantee that either proposal is true. It is excluded from the observation budget. The fresh opening comprises tags 14–16 in that order, from the [028 outside cases](../028/repair.txt). The opening agrees with A twice and with B zero times.

The observer combines the three reports into one remainder r modulo the product P of the three primes. It tries r, r+P, … in increasing order, retaining canonical ranks. It uses the first two for this experiment. For all eight openings the first equals 028's outside rank C. The second, D, is also outside. A consumes one error and B is excluded. C and D each consume none. No outside answer was passed into the search. Each C has 7 or 8 marks, each D has 12. Rank ordering favors low counts and breaks ties by an indexing convention. This is a choice of preference, without a claim of prior probability.

For every remaining tag C and D disagree with each other and with A and B. [trials.py](trials.py) checks the inequalities. Forecasting C therefore gives all 104 withheld answers in the eight C worlds, and zero in the eight D worlds. This sharp contrast is by construction. The 028 generator itself started from small ranks. With the opening fixed there is also an A world where slot 16 was corrupted, with all subsequent answers equal to A. All three worlds have the same raw opening.

## 3 · How many more reports?

Here a query reveals a previously unopened tag from these sixteen. The first three are fixed. All remaining selections may be adaptive. All bounds count the opening. Distinguish the actual clean C or D continuations from worst cases over all admissible continuations.

**Actual C or D, no alteration.** Report four gives the second mismatch with A. Three could not establish exclusion, so four are necessary and sufficient on these paths. For protection against one adversarial change to a C or D stream use the opening positions and any two other tags. The healthy five differ from A in three places and B in five. One changed report cannot reduce those distances below two. Four in this order lack that guarantee because a changed fourth response can match A. This five-report statement concerns only C and D, not arbitrary outside ranks.

**Membership upper bound given the opening.** If A is true, the remaining thirteen responses are forced because A already spends its one error on slot 16. Any further mismatch immediately rules out A and B under the family promise. For the sole branch on which A survives, forecast its replies and try omitting each remaining slot in turn. In each window there exists an omission whose fifteen-report list is exactly {A}. Thus 15 total reports suffice to decide membership. [The table](trials.txt) has 77 such omissions out of 104. Slots 8 and 12 each work in every example. This test uses actual answers only for the opening. The rest of the calculation is a conditional prediction under A.

**Membership lower bound.** Follow the A branch to fourteen replies. For each of the 78 possible pairs of unopened tags i,j among 1–13, take the thirteen available tags other than 16. Let M be their product. [witnesses.csv](witnesses.csv) supplies v such that

$$Y=(X\bmod M)+vM$$

is a valid rank outside {A,B,C,D}, with X=A here. Y agrees on the thirteen tags and can spend its error at 16, just as A can. The identical prefix therefore admits both membership answers. Shorter strategies can be padded. This works for every final pair of unopened tags, including pairs chosen adaptively. Thus 15 is optimal for membership for each fixed opening.

**Identity on the three lab paths.** Use X=C or D in the same fourteen-report construction. A clean fourteen-report prefix admits the true rank and a distinct Y with one error. This proves that no choice of fourteen suffices along the clean paths. Fifteen clean reports force any competitor to agree on at least fourteen, which is impossible. For A the membership bound and its singleton upper construction give the same fifteen-report stopping time with the chosen order.

**Identity worst case.** After fourteen clean C replies the receiver chooses i or j next. Return Y's value on whichever it chooses. X and Y now each disagree with exactly one received word. X disagrees at the fifteenth response and Y at slot 16 of the original tag numbering. Either possible world can answer the final query honestly. Consequently even adaptive readers need sixteen in the worst case. The D construction also works. [bounds.py](bounds.py) checks both orders and both final resolutions, producing 2,496 ambiguous fifteen-report branches. These are transcript constructions. For a deterministic policy one may simulate its choices and fix the resulting pair of compatible worlds in advance.

The independent algorithm reads 1,872 multipliers, checks the exact three differing positions for each witness and rechecks all 104 omission sizes. It uses its own unranking and tries both directions from every possible occupied start. These checks are author-side and do not constitute external review.

## 4 · How little can a mirror report?

This is a separate nonadaptive interface. Start afresh with any true rank and all 16 slots. Each local encoder sees its own word, the fixed pair and public slot information. Its output is a symbol. One symbol may be wrong. The parent must decide whether the truth is in {A,B} for all permitted events. Local output alphabet cardinalities are the cost. No joint coding, adaptive requests or evidence-dependent side information enters this bound.

**Sufficiency.** At the first thirteen slots send whether the word matches the common prediction. At the last three send A, B, or neither. These symbols preserve the exact agreement indicators with either candidate. An outside rank differs in at least three slots from each named candidate. One fault leaves at least two differences from each. A true named candidate still fits with at most one discrepancy.

**Necessity for these eight pairs.** A healthy output vector for an inside rank and one for an outside rank must have distance at least three. Otherwise one substitution per world can yield an identical received vector. For any inside/outside pair at raw distance exactly three, the local encoder must keep their outputs different at every differing position. It cannot gain distance elsewhere.

[alarms.csv](alarms.csv) provides explicit witnesses. For each common slot there is a distance-three pair requiring two distinct symbols. For each of the last three positions there are three pairwise inequalities. A single outside pattern agrees at slots 1–13 and differs from A and B at all remaining slots. It requires both named values to differ from a third value. A further outside pattern at distance three from one candidate takes the *other* named value at this slot. That forces the two named values apart. [audit.py](audit.py) independently checks all 176 inequalities and the resulting triangles. The exact local minima are 13 binary and 3 ternary alphabets, simultaneously attainable. They occupy 19 bits if each slot uses its own fixed integral width. No global bit optimum for an arbitrary interactive membership protocol follows.

## 5 · The mirror observing its own verdicts

For C and D all thirteen common slots say neither. The remaining three say A, A, neither. Their healthy symbol vectors are identical. Every deterministic composition of observers fed only that vector and fixed side information gives identical results at every depth by induction. With common randomness the output distributions are identical. With a raw answer still in the archive, the receiver has a different input. In this experiment C and D already disagree at the fourth acquired word.

The loss can be quantified over the full event family. Let N be its size and let L be the total number of labeled subsets with up to 72 marks. Orbits have at most 1,536 members, hence N ≥ ceil(L/1536). For a fixed named rank and prime p, at most ceil(H/p) ranks in the envelope share its residue. A union bound leaves at least

$$\left\lceil L/1536\right\rceil -2\sum_{p}\left\lceil H/p\right\rceil > 0.970\cdot 2^{330}$$

patterns saying neither at every slot. The bound applies within each pair separately. It is a count, without any sampling assumption.

For an upper bound, count pairs of a labeled subset and a symmetry fixing it. Each orbit contributes 1,536 such pairs by orbit size times stabilizer size. Identity fixes L. Every nonidentity symmetry has at most two fixed bins, with all other cycles of length at least two. A fixed subset consists of whole cycles. Select the singleton bins in at most four ways and at most 36 other cycles among at most 384. Therefore

$$N\le\frac{L+1535\cdot4\sum_{k=0}^{36}{384\choose k}}{1536}<2^{330}.$$

[bounds.py](bounds.py) checks these inequalities with integers. Consequently a **single clean fixed-width supplemental message** from a sender knowing the event needs exactly 330 bits in the worst case even with free access to those healthy verdicts. The upper bound is an abstract enumeration of all classes, with no practical encoder claimed. For 16 equal extra words with one substitution and the same free healthy labels, 14 words must distinguish all events in the all-neither class by mixing the remaining two. Thus 23 bits each fail and 24 suffice by sending the original residues. Neither cost is a claim about expected length or the much smaller two-option task.
