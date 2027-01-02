# 034 · Self-audit, replay and the cost of recovering dissent

## 1 · What a record determines

For question i let mᵢ be the majority bit and dᵢ be either a dash (unanimity) or the name of the unique dissenter. The pair specifies the three votes and is uniquely determined by them. For fixed m, each of the 4^n strings d represents a possible panel.

Let h be the voter currently last. If d is a dash or h, the report is ? and h stays last. Otherwise the report names d and d becomes last. In the full seating rule the loser of the first pair swaps with the third. The identities of the first two in their order do not affect the report. Given h and the report we know the next h even in the ambiguous case.

Thus a question mark leaves two independent choices, and a letter leaves one. Given the opening order and majority answers, a transcript with k question marks has exactly 2^k compatible panels. All k unobserved binary votes can be changed independently. The count k measures the logarithm to base two of the number of compatible choices. No probability model is required. Each report position allows a question mark or one of two names, giving 3^n legal transcripts at a fixed start. Only the 2^n all-letter transcripts determine a unique panel.

A full transcript reveals the selection path. It cannot establish why a vote it never saw might have changed. With fixed votes, restoring the original order reproduces the first sample. In the AAAAAAAA example, a changed panel with all votes unanimous and the unchanged panel give the same second record. No function of that second record and the shared first history can distinguish them. A new intervention can distinguish these two hypotheses if the second panel persists.

## 2 · Measuring the extent of a past blind spot from a compressed archive

Given a declared finite set of panels and a deterministic archive map R, a statistic is exactly recoverable from R if and only if it is constant on each set of panels giving the same record. Necessity follows from equal inputs producing equal estimates. For sufficiency assign that common value to the record. The size of the current compatible set is therefore recoverable from the archive and model, even when the original number skipped is not.

Start with order ABC. Let W(h,q) count h-step walks to order q, each step swapping slot one or two with slot three. W(0,ABC)=1 and all other initial counts vanish. From each endpoint, add the current weight once to each of the two swap neighbors. For n questions, endpoint q and k skips the exact number of panels per fixed majority string is

    C(n,k,q) = binom(n,k) × W(n−k,q) × 2^k.

Choose the skip positions, then the sequence of swaps, then the actual hidden votes at skipped positions. These choices reconstruct a unique panel. The converse recovers the choices by running the policy.

At n=8 and q=ABC the five counts in ascending order of k are 86, 2,464, 6,720, 3,584 and 256. Their sum is 13,110. The unasked content and the originally observed but discarded information are different uncertainties. For a particular transcript the log ratio between archive size and transcript size is log₂(13,110)−k in this example. There is no implied prior.

**Smallest note.** Each swap flips permutation parity. For a known final order, parity of n−k is known. Consequently floor(k/2) recovers k using this parity. There are floor(n/2)+1 possible note values. At endpoint ABC every even number of swaps from zero through n is possible by repeating the same transposition twice. All those cases have the same majority bits if desired. The note must distinguish them. This gives a matching lower bound, hence ceil(log₂(floor(n/2)+1)) bits in a fixed-width binary field. For another known start take relative parity.

**Boundary.** Replace every admissible panel by L copies carrying an extra unmeasured index. All records and permitted audit outcomes stay identical while the number of hidden possibilities multiplies by L. No record-only rule can count such unmodeled possibilities uniformly over all L. This is why a count requires declaring which distinctions count as different worlds.

## 3 · Replay with constrained question order

Use two starts with different initial last voters. Before the first actual dissent both are quiet. At the first dissent at least one names it. From then on their last voters are equal, so all future responses are identical. Any other start is determined from these facts. All-quiet paired responses force unanimity throughout.

Delete dashes and group consecutive identical non-dash names into blocks. Each block spans the original positions from its first to its last name, including intervening dashes. A nonempty forward record from two starts reveals the first position and name of every block. All earlier rows before the first block must be unanimous. Between one named position and the next, and after the last, any unmarked row can be unanimous or repeat the most recent dissenter. The alternatives are independent and produce the same record. If the first marked position is j (one-based) and there are b blocks, the remaining exponent is n−j+1−b. If there is no dissent the exponent is zero.

The number of forward record classes is 1 + 3 Σ from t=0 to n−1 of 3^t = (3^(n+1)−1)/2. Choose the first dissent position and its label, then any legal subsequent report. The maximum class size is 2^(n−1).

Taking the same two starts in reverse order of questions adds the last position and name of every block. Gaps outside the spans are now forced to be unanimous. For block endpoints lᵢ,rᵢ, every strict interior position independently permits either unanimity or that block's name. Hence the exact remaining exponent is

    Σᵢ max(0, rᵢ−lᵢ−1).

The maximum is max(0,n−2) and is attained with a single block covering the whole list when n ≥ 2. On AAA with three cyclic agendas, each agenda forces its first row to be A. The other two choices in that record are independently dash or A. Intersecting the records gives 4, 2 and 1 possibilities for any one, two and three transcripts.

## 4 · Audit interface and fixed optimum

Assume n ≥ 1 and the majority string is known and trusted. Each trial asks for a full transcript under any permutation of the questions and opening seating. Its within-trial updates are deterministic. At most e whole transcripts may be replaced. The caller knows which agenda it submitted. Any malformed reply can be normalized to an all-quiet record. A response legal for a different panel remains a possible substitution.

**Fixed schedules.** Consider the panel where d dissents everywhere and its twin where only question i is unanimous. A trial distinguishes them exactly when i comes first and d is in the opening pair. If any other question comes first, d goes last or is already there, and further occurrences of d are invisible. If i comes first with d already last, its vote is skipped either way.

To correct e arbitrary replacements, two true lists of transcripts must differ in at least 2e+1 trials. Otherwise split their differing positions to produce a list compatible with both. Across trials beginning with i, each opening pair covers exactly two of the three possible names. At least ceil(3(2e+1)/2) = 3e+2 trials must therefore begin with each i.

Use first-row last voters A, B and C with multiplicities e+1, e+1 and e respectively at each question. A dash and a dissenter produce different first symbols in at least 2e+1 of these trials. Two different dissenters always produce different first symbols. Choose the unique candidate that misses at most e replies. This meets the n(3e+2) bound.

## 5 · Adaptive optimum for zero or one replacement

**General lower bound.** Choose d to be the initial last voter on the algorithm's first trial. On the all-d panel this trial is wasted against every one-row twin above. Continue giving true all-d replies. After 1+n(e+1)−1 trials there is a question i with at most e distinguishing trials, since every trial can distinguish at most one such i. The twin still fits with at most e substitutions. For e additional trials reply truthfully for the twin. That adds at most e substitutions to the all-d explanation. The identical history is feasible in both worlds. Thus at least (n+1)(e+1) trials are necessary. A purported earlier stop on this prefix fails for the same reason.

**Clean upper bound.** Run one baseline. For every question mark, the previously last voter h was either the dissenter or there was none. Move that question first with h in the opening pair. Its first reply resolves the ambiguity. At most n+1 total trials suffice.

**One bad trial.** Start with two baselines in natural question order, last voters C and B.

- If at least one baseline has a named dissenter, complete each baseline independently by the clean rule. Use fresh trials for each completion, with no reuse between blocks. An unspoiled block recovers the true panel. There are at most 2n−1 follow-ups for 2n+1 total trials so far. Equal candidates must be correct. If they differ, the sole corrupt trial is already spent. Put any differing question first with a last voter making the proposed first symbols different. This one reliable reply selects the truth.
- If both baselines are quiet, repeat the natural order twice with A last. If the true panel contains any dissent, its first dissenter must be B or C. One original baseline must already have been spoiled. The two A-last records must then agree and contain a named dissent. If they differ or are quiet, return unanimity. If both agree and are nonquiet, unanimity would require two corruptions, so finish one of those records by the clean rule with at most n−1 more trials. This branch costs at most n+3 ≤ 2n+2.

The matching lower bound proves both optima. The one-error code only compares the first symbol on each follow-up. A corrupt block may produce an arbitrary candidate, but at least one block is unaffected.

**A single question at any error level.** The optimum is e + ceil(3(e+1)/2). For necessity, give quiet reports until one trial short of ceil(3(e+1)/2). Some name has been exposed in at most e opening pairs. A world with that dissenter is still feasible. Reply as that world for e more trials, preserving the unanimous world too. For sufficiency, when choosing who goes last, balance the counts of quiet replies assigned to each last voter. A quiet reply increments that voter's count. At the bound, if there have been at most e named replies, the number Q of quiet replies is at least ceil(3(e+1)/2). Each possible dissenter contradicts at least Q−ceil(Q/3) ≥ e+1 of the quiet replies. If there are more than e named replies, unanimity is excluded. Distinct dissenters predict different first symbols at every trial, and the total number of trials exceeds 2e, so at most one fits. This also explains why the general lower bound can be strict.

## 6 · Computational checks

- archive.py generates binary panels and walks on the six orders independently. revisit.py groups panels by transcripts and checks the block formulas and pooled constraints.
- audit.py exercises the explicit strategies. Before a first corrupted reply, execution follows the clean path, so every replacement position must be on that path. There are 3^n legal replacement reports at that position. The enumeration includes replacing a report by itself. For a four-question panel the rest of the adaptive path can extend beyond the original clean path.
- minimax.py independently constructs each query partition from raw three-vote rows. A state records the panels having exactly j disagreements for each j ≤ e. To win within a depth, some query must permit a win for every possible reply one step down. A reply matching no surviving panel is dominated by a reply matching some panel because it only removes candidate error budget. Queries constant on all survivors cannot help in the worst case. Two candidates with combined remaining error allowance at least the remaining depth can be kept compatible by charging one error whenever their predictions differ. These reductions preserve the exact decision. The small cases for n ≥ 2 suggest (n+1)(e+1) beyond one error. That extrapolation remains unproved here.

All results apply to this finite protocol. The proofs and separate checks are by the same author and await independent challenge.
