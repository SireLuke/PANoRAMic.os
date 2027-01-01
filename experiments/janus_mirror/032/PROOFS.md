# 032 · Proofs and audit guide

## Instrument and observation

Start each experiment with endpoint variable X=20 and hidden registers A=a, B=0. Each command t adds k(t) to X. Also c adds s to B, e adds A to B, f adds B to X, and r adds g to A. The sole reported value is final X. The list (8,3,−2,4) in c,e,f,r order incorporates the initial B and direct shifts from 031 into the per-key terms and adds a new r command. The masked trials set all four direct effects to 3. The echo terms are the same in both versions.

Write N(u,w) for the number of increasing position tuples spelling u in w. N(empty,w)=1. Each occurrence of f collects s from every earlier c and a from every earlier e. Each e has also collected g from every earlier r. Thus

    F(w) = 20 + Σ k(t) N(t,w) + s N(cf,w) + a N(ef,w) + g N(ref,w).

This identity and an independent row-state implementation on (1,A,B,X) in bench.py are for validation. The learners receive no values of a,s,g or the direct effects.

## Learning and matching

The long learner sees k,l,m,n in place of f,r,c,e. It constructs H[p,q]=F(pq) in its own names. Candidate prefixes are kkkk followed by up to two keys. Candidate suffixes have up to two keys followed by kkkk. Choose independent rows P then independent columns S on those rows to get an invertible block H. Write H_t for the same block with a t inserted between p and q. Use the following representation.

    state(w) = (F(wq) for q in S)
    initial  = (F(q) for q in S)
    step(t)  = inverse(H) H_t
    readout  = inverse(H) (F(p) for p in P) as a column

If P spans the residual functions F(p · ) and the block has full residual rank, every residual is a linear combination of these rows and its coefficients are state(w) inverse(H). Applying that combination to H_t and to the empty continuation gives the two formulas. The block alone lower-bounds any linear realization's dimension since it factors through its state. The full rank assumption is checked here by a separate comparison to the simulator for every run. Rank 4 occurs for nonzero g, rank 3 for zero g and some nonzero pair effect, rank 2 otherwise. The lower bounds come from the observed invertible blocks. Upper bounds follow by keeping (1,A,B,X), dropping constant A when g=0 and dropping B too when it stays zero.

A candidate translation is a permutation of four labels. For each possible short word, group the remaining maps by predicted answer. Choose a word minimizing the largest group, then prefer shorter and lexicographically earlier words. Discard inconsistent maps. Stop at one survivor or when the candidates agree on the short pool. This greedy strategy has no general optimality guarantee. In this experiment all possible renamed functions have degree at most three in the ordered count basis. Two such functions agreeing through length three agree everywhere. Indeed a shortest nonzero coefficient can be read from its own word after subtracting all shorter contributions. Other same-length terms have count zero there. This proves the stopping rule under the degree restriction.

The short learner starts with an intercept and one-key effects. It requests a shortest mismatch with the first surviving translated predictor. On a mismatch w it checks the short endpoint, then adds the residual times N(w,·). This correction affects no shorter word or other word of equal length. The degree argument proves termination here. If the teacher and apparatus disagree on the requested repair or the witness exceeds the budget, the code refuses that repair. Two models can still share an undetected error.

## Exact comparison and teaching

To implement the count language, store all prefixes of active terms. Appending t adds the old count of u to the coordinate ut, simultaneously for all labels ending in t. This follows by splitting position tuples according to whether they use the new final position.

To compare two row-state machines, concatenate their initial vectors and advance them with the same key in block-diagonal transitions. The output functional subtracts the two predictions. Breadth-first enumeration retains only linearly independent joint states for expansion. If a state is dependent, every continuation is the same linear combination of continuations of earlier states. This justifies discarding descendants and guarantees that a first mismatch has minimum length. With no mismatch the final retained span contains the start, is closed under each transition and lies in the nullspace of the difference output. This is an all-word certificate over the rationals. It concerns the given representations.

The state translation T solves X T = Y on independent reachable count rows X and corresponding future rows Y. The program directly checks the initial vector, M_t T = T L_t for every key, and T times the future readout equals the count readout. Induction gives the translation for any history. The 9 × 4 example has four independent columns. The map discards distinctions in the larger state. The second evaluator in teach.py enumerates subsequences literally and uses the exported tables without consulting the simulator. The bridge is stored for the first surviving dictionary. Each other surviving dictionary is checked at the output.

In the equal-cost grid any nonzero triple coefficient fixes three roles by order and the fourth by elimination. For g=0 with both pair coefficients nonzero, the terminal role is shared and the two source roles can be exchanged exactly if their coefficients coincide. With one nonzero pair the two unused roles exchange freely. Thus 100 nonzero-g systems plus 12 unequal, nonzero pair systems have unique maps. Four equal nonzero pairs and eight single-pair systems have two. All 24 mappings survive when all coefficients vanish.

## The triple-only identification problem

Assume a known baseline 20 + 3 times word length, a nonzero constant gain and exactly one active ordered triple p of distinct letters. An experiment returns one endpoint. Intermediates are unavailable. There are 4 × 3 × 2 = 24 possibilities. Once p is known, the leftover letter is fixed. An experiment of length at most three can test at most one possibility. Along the all-negative branch each such experiment rules out at most one. Testing 23 distinct candidates suffices with the nonzero promise.

**One known-gain experiment.** All 24 counts must be different. Hence their sum is at least 0+1+…+23=276. For letter multiplicities a,b,c,d the sum is abc+abd+acd+bcd by choosing positions with distinct labels. Moving one occurrence from a higher to a lower frequency when the difference is at least two cannot decrease this sum, by the product of the changed pair times the sum of the other frequencies. Thus lengths through 16 give at most 256. At 17, sorting frequencies and enumerating the integer partitions leaves only (3,3,5,6), (3,4,4,6), (3,4,5,5), (4,4,4,5).

* seventeen.cpp recursively appends letters and updates single, pair and triple counts. Labels of equal multiplicity are introduced in order. Every orbit under these exchanges has one representative because all letters occur. The program verifies each leaf count by the multinomial formula divided by the factorials of the tie sizes. It checks for any duplicate triple count at a leaf.
* projection.cpp independently iterates labeled arrangements of the three more frequent letters. Count their six ordered triples by middle positions. A duplicate rules out every insertion of the missing letter. Otherwise place each occurrence of the missing letter in nondecreasing gaps. This visits each full word once. For each insertion, its contribution comes from ordered pairs before, across or after its gap. These contributions add because a distinct-letter triple uses the inserted letter only once. The program checks totals including the projected-out blocks.

Both find zero hits. At length 18, the witness in limits.py is checked by literal position choices and by the count recurrence. Its 24 counts are distinct. This completes the computer-assisted minimum. The successful witness was found by heuristic search. The replay verifies it directly and exhausts the required lower lengths.

**Two experiments with unknown gain.** With any fixed single word the same positive reading above baseline could come from any positive count by choosing a suitable positive gain. A zero count cannot identify the gain. Thus one reading cannot guarantee joint recovery. For two fixed words form the 24 nonnegative integer pairs of counts. The required condition is nonzero pairs with distinct directions. Proportional pairs allow the unknown gain to compensate. Otherwise the direction gives p and division by a nonzero count gives the gain, including its sign.

Dividing each pair by its gcd gives different primitive pairs. The cheapest 24 such pairs by sum of coordinates have total cost 133. To reproduce this, at cost n count 0 ≤ i ≤ n with gcd(i,n)=1. The counts at n=1 through 9 are 2,1,2,2,4,2,6,4,6. Take all through 8 and one at 9. Two words each of length at most 10 have total mass at most 2 × 60 = 120 by the balanced frequency bound. Hence maximum length at least 11 is necessary. The two 11-letter witnesses pass the distinct-direction test. This proves optimal maximum length for fixed pairs.

To refine the result, a valid word in either position has at most one zero count, since two zeros force the same axis or a zero vector. It uses all four labels. pair.cpp tests every first word through length 10 up to relabeling by order of first occurrence and every labeled second word through 11 passing this filter. It checks 248 × 87,936 = 21,808,128 pairs by integer cross products. None works. No claim about arbitrary total cost with unequal lengths above 11, adaptive longer experiments, noise or an unknown baseline.

## Two limits and a new intervention

The modified instrument adds one iff the word starts with efre. Every short query has length at most three. Every long query either starts with ffff or is a suffix probe of at most two initial commands followed by ffff, so cannot start with efre. Both learners see identical training data. The changed output is exposed by efre.

If e adds A+τ, replacing (a,τ) with (a+h,τ−h) preserves all outputs by induction, including under r. Let D(u)=F(u ef)−F(u fe). Then D(empty)=a+τ. Add a trusted key d that zeros A while possibly changing B and X by the same amounts on both repetitions. Now D(d)=τ, so D(empty)−D(d)=a. An unknown residual A after d reintroduces ambiguity. This diagnostic uses a new physical assumption and four repeated-start queries.

## Background

- [System identification overview](https://www.mathworks.com/help/ident/gs/about-system-identification.html)
- [Exactly Learning Weighted Automata over a Field](https://www.cs.ox.ac.uk/james.worrell/MA-learning.pdf) for the representation and Hankel framework
- [On the binomial equivalence classes of finite words](https://arxiv.org/abs/2001.11732) for ordered subsequence counts

These are background sources. All corpus counts, instrument choices, tapes and finite checks here belong to the present experiment. No literature priority assessment was attempted.
