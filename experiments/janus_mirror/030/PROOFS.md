# 030 · What an observer can learn

All claims below assume deterministic, noiseless, repeatable experiments. A word starts from reset unless a different starting state is specified. All arithmetic on sites is modulo n, with n ≥ 3.

## 1 · The hidden mechanism

The evaluator uses a ring position q, initially 0, and a register h, initially 0. A cyclic binary string w of length r starts with 0. Its least period is d. A zero means forward and a one means reverse. There is one gate g.

- X moves q by the current direction, leaving h alone.
- M advances h by one modulo r only when q=g. It never changes q directly.
- A query returns only the final value f(q). The two main views are the full position and a single bit indicating membership in a set of sites.

A physical register of length r with a repeated schedule behaves exactly like one of length d. All nd position and reduced-phase pairs are reachable. Use g steps, then the desired number of pulses, then at most n−1 steps in the chosen direction. The register size r need not be identifiable.

Two histories define the same **predictive state** when every possible common continuation produces the same reading. Such histories stay equivalent under each next action by prefixing that action to the continuation. This defines a deterministic state machine. Conversely any exact deterministic predictor must separate histories that some continuation distinguishes. Thus the number of predictive states is a minimum state count, with no preferred physical name or coordinate attached.

For full position, two equal positions with different reduced phases are distinguishable. If their directions differ, one X suffices. Otherwise move to the gate, pulse until the shifted schedules differ, then take X. Distinct shifts of a primitive word cannot agree forever. The minimum is therefore nd. Equivalently this follows from the general sensor result below.

## 2 · Reflection criterion

Let t be the least spatial period of f. Define the first asymmetric radius

$$\delta(f,g)=\min\{j\ge1:f(g-j)\ne f(g+j)\},$$

with infinity for the empty set. A finite minimum is at most floor((n−1)/2). For a nonconstant direction schedule let h₁ be the first index containing 1, counted from zero.

**Claim.** If d=1 or δ is infinite, the entire ordinary input-output behavior from reset is identical to the passive ring that ignores M. It has t predictive states. Otherwise the observer distinguishes all nd reduced states. A shortest word separating the active and passive rings has length g+h₁+δ for g in {0,…,n−1}.

**Invisible case.** For any starting state let s denote its current direction in {−1,+1}. With a symmetric sensor, the future output after any continuation containing k steps equals f(q+sk). A pulse away from the gate has no effect. At the gate either direction gives the same answer for every remaining step count by symmetry. Induction on word length gives the formula even with multiple reversals. From reset this is exactly the passive answer. The passive cycle has t distinct rotations of its future trace. The constant schedule also gives this behavior.

**Visible case.** Take two reduced states. If some X-only continuation separates them we are done. Otherwise take X repeatedly until the first state is at the gate. If only one is there, pulse until its direction changes. The other receives no effective pulse. The changed path now differs at radius δ from its former trajectory, which agreed with the other by assumption. If both are at the gate, their directions must currently be equal, since opposite directions would already be distinguished by δ steps. Their phases must differ unless they were identical originally, because X is invertible on the reduced state space. Some common pulse count now gives opposite directions and δ steps separate them. The procedure uses at most n−1 preliminary steps, d−1 pulses and n−1 final steps.

**Shortest experiment.** The word X to the power g, followed by h₁ pulses and δ steps, works. Before reversing, the first arrival at the gate costs at least g steps, followed by at least h₁ effective pulses to obtain a reverse direction. At the first reverse step both systems depart the gate from the same displayed position. Before δ steps the two outputs agree. A second direction change after departure requires returning to the gate, which takes n steps. Pulses before departure merely change which direction is selected. This proves minimality among ordinary words from reset. It assumes knowledge of the target system for the optimum. A search can require many trials.

A single illuminated site b is blind exactly when 2(b−g)=0 modulo n. Two calibrated placements at adjacent sites cannot both be blind for n ≥ 3. Copying a symmetric readout arbitrarily many times retains its symmetry.

## 3 · Designing one binary sensor before the gate is known

Minimize the worst δ over all gate positions for one fixed binary mask. This measures steps **after a reversal**, excluding travel, pulses and search cost. Let Eᵢ be the exclusive-or of neighboring bits f(i), f(i+1). An edge word integrates to a circular sensor exactly when it has an even number of ones. Agreement of f at radii 1 through k is equivalent to equal opposing edges E(g−j)=E(g+j−1) for j=1,…,k. This follows by taking successive differences in both directions.

| Ring size | Optimal worst radius |
|---|---:|
| 3 or 5 | No finite value |
| Multiple of 4 | 1 |
| Even, congruent to 2 modulo 4 | 2 |
| Odd, at least 7 | 3 |

**Lower bounds.** Radius one everywhere requires alternating edges and even parity, hence n divisible by four. Radius at most two everywhere excludes a constant edge word. Every equal adjacent edge pair must have unequal outer neighbors. In a nonconstant binary circle that forces each run to have length 1 or 3. A length-2 run has two equal outer neighbors, and a run of length ≥4 has a middle pair with equal outer neighbors. The number of runs is even, so the ring has even length. On 3 or 5 sites complement the sensor if needed to leave at most two lit sites. An empty or singleton set is symmetric about some site. For two lit sites a,b, solve 2g=a+b modulo the odd n. This gives a blind gate.

**Constructions.** List circular run lengths in the edge word, beginning with zeros. Use (1,1,1,1) on four sites, (3,1,1,1) on six, (2,3,1,1) on seven and (2,3,3,1) on nine. Append groups of four singleton runs to reach any larger size with the same remainder modulo four. Each has even parity of one-edges. In the even cases the run rules give the claimed bounds. In the odd cases the unique length-2 run has a length-3 run on one side and a singleton on the other. Its central pair agrees through radius two, but the next outward edges differ. Every other center separates earlier. [symmetry.py](symmetry.py) implements these words, exhausts all masks through 14 sites and checks the designs through 257.

## 4 · Learning without the state diagram

The two procedures in [learn.py](learn.py) receive an endpoint function, the commands X,M and an exploration budget L. They get no gate, schedule, state identifiers, reference labels or equivalence oracle. They do use a designed representation of finite predictive states. They are different algorithms written by the same author.

**History learner.** Sample histories with alternating blocks of one command, the other command and the first command again, with each block length from 0 to L−1. Include both starting commands. Initially group by current output. If equal-looking histories have successors distinguished by a known suffix e after action a, add the test ae. Recompute until stable. Successors one action beyond the sample are measured for comparisons. If the sample reaches every state, the stable relation is an output-preserving right congruence. Indeed a successor beyond the sample has an equivalent representative within it, and stability makes its class independent of the original representative. Conversely every split has a distinguishing continuation. Thus the resulting predictor is minimal. In this ring family L ≥ max(n,d) ensures coverage by section 1. An arbitrary unknown machine may violate coverage.

**Future learner.** Name a state by its vector of responses to X^i M^j X^k for 0 ≤ i,j,k < L. Explore transitions breadth first, discovering new vectors. The separation argument in section 2 shows that this family of tests distinguishes all inequivalent states for L ≥ max(n,d). The learner takes binary readings in the main comparison. A color-preserving graph comparison to the simulator is used only after learning. Across the two sensors, compare transition graphs by a reset- and command-preserving bijection, allowing different output alphabets.

**Extracting a variable.** The learned M transitions that change state form a cycle at the gate whenever all reduced states are visible and d>1. The evaluator's coordinate extractor starts at the first such node reached by steps from reset. It numbers the cycle by pulses and carries each number around its X orbit. It checks coverage and transition consistency. The phase label thus has a learned range. Looking for this cycle is a supplied interpretation rule. Other coordinate names or internal implementations can describe exactly the same behavior.

**Checking unbounded continuations.** Compare two finite predictors starting from their resets. Explore all reachable pairs under matching commands. Unequal outputs give a counterexample. If the reachable set closes without disagreement, induction on word length proves identical behavior for all finite words. Breadth-first order gives a shortest counterexample. This uses simulator access for evaluation and is stronger than agreement on selected test words.

## 5 · Maximum pulse depth with a known period cap

This stage explicitly assumes the ring family, calibrated movable single-site sensor, a reset and an upper bound B ≥ 3 on the least schedule period. The cost is the maximum number of M commands in one experiment, with unrestricted steps and separate resets. The target is the primitive schedule starting at phase zero and, when nonconstant, the gate. A constant schedule has no identifiable gate.

**Exact bound: 2B−3 pulses.** Read n from the first positive return to the initial site using only steps. Try a beacon at b=0 and, if needed, b=1. For each candidate site u where the two directions have different distances to b, take u steps, pulse j times and take (b−u) modulo n further steps. The final bit is lit for a forward turn and dark for a reverse turn. Only a pulse at the gate can produce a dark result. One of the two placements exposes any gate. Vary j from 0 to 2B−3. The resulting string at a visible gate has length 2B−2.

For two candidate periods p<q≤B, that length is at least p+q−1. If the prefixes agree, compare positions j and j+q for j from 0 to p−2. The shorter period's first p symbols are invariant under adding q modulo p except possibly at the last position. Translation is a permutation. Equality on every edge but one on a cycle implies equality on the omitted edge as well. Hence the shorter sequence also has period q and the two infinite sequences agree. Equal candidate periods are immediate. This is a direct periodic-word argument related to the Fine–Wilf theorem.

For sharpness take U consisting of B−2 zeros then one, and V equal to U followed by zero. Repeat each. Their primitive periods are B−1 and B, with first difference at zero-based index 2B−3. Fix the same gate. In any experiment with fewer pulses the unwrapped count of effective pulses never reaches that index. By induction every command has the same effect on position in both worlds, including when selected adaptively. Fresh resets cannot help without a deeper experiment. [pulse.py](pulse.py) checks both sides. An unbounded schedule can postpone a reversal past any finite collection of tests by adding a sufficiently long leading sequence of zeros.

## 6 · Can we locate the memory?

Let one model store the phase in the body and report its position directly. In a rival model the body always moves forward, and the reader stores an offset b and the phase. On an X step the reader subtracts two from b in a reverse phase. It gates pulses by the displayed position q+b. From equal displays and phases, both ordinary commands preserve equality of displays and phases. This proves indistinguishability for every ordinary experiment, including any adaptive choice based on the display.

Supply a new command S that clears only a reader phase, preserving its current display and offset. Under the body model it does nothing. The designer forms two predicted extensions from the learned position graph. S either loops or returns to the phase-zero representative at the same displayed position, found on the passive X cycle. A shortest separating experiment follows by the paired search in section 4.

For a nonconstant schedule its shortest length is g+h₁+2. At least g steps must reach the gate. At least h₁ effective pulses are needed before either direction can reverse. Some S and a subsequent step are necessary. Applying S after the first reverse setting and before departure attains the bound. This distinguishes only the two stipulated extensions. A reset that unintentionally clears body memory as well reproduces the reader result. A third mechanism may have the same responses. No cause is established without a justified intervention model.

## Background

The predictive-state construction and use of distinguishing experiments have established antecedents. See [Moore, Gedanken-Experiments on Sequential Machines, 1956](https://www.cs.cmu.edu/~cdm/resources/Moore1956-gedanken-experiments.pdf), [Angluin, Learning Regular Sets from Queries and Counterexamples, 1987](https://doi.org/10.1016/0890-5401(87)90052-6), and [Vaandrager, Model Learning](https://www.labri.fr/perso/anca/Games/Bib/vaandrager-model-learning.pdf). For periodicity see [Fine and Wilf, Uniqueness Theorems for Periodic Functions, 1965](https://doi.org/10.2307/2034009). Our training procedure does not assume Angluin's equivalence teacher. The ring calculations are presented with their own arguments, without a priority claim.
