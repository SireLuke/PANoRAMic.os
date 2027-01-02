# JANUS 033 · Proofs and audit guide

## 1 · What is observed

A ring device has state (x,y) modulo (m,r), with m ≥ 2 and r ≥ 1. From initial (0,0), the four keys act as

    a  T(x,y) = (x+1,y)      b  M(x,y) = (−x,y)
    c  H(x,y) = (0,y)        d  P(x,y) = (x,y+1).

Only (0,0) lights. The observer may restart and submit any finite word. All states are reachable by T and P. Any two different states are distinguishable by the word of forward moves that takes the first to (0,0). It cannot take the other there because the moves are bijections. In particular 12 and 18 are genuine minimal predictive sizes in the main example.

The learner in observe.py stores representative prefixes with distinct vectors of responses to suffix tests. Begin with the empty test. Give every representative's one-key successor the representative of its response vector, creating a new one as needed. The table is closed before comparison. The exact comparison teacher explores pairs of true and predicted states reachable under common commands. Breadth first search finds a shortest disagreeing word, or certifies equality on all words by exhaustion. When there is a disagreement, add its suffixes. If no new representative were needed, the old transitions would still agree with the new test vectors. Following the counterexample while removing its leading commands would then force its true response to coincide with the table prediction, a contradiction. Thus failed comparisons increase the representative count, bounded by the true state count. The endpoint query tally excludes the teacher's internal computations. A finite list of binary answers without that teacher or another completeness assumption would not certify an unrestricted black box.

In the 6 × 2 and 6 × 3 example there is no output-preserving permutation. worlds.py also exhausts words by length and checks all 24 renamings. In abcdd every symbol appears once or twice, so the target cannot finish with private phase zero under any dictionary. The source homes the dial and advances its private phase twice. Enumeration through length four certifies the minimum. Distinct shorter separating words can be used for individual dictionaries.

## 2 · Defining a shared language

Fix the local predictive machines. A shared label must be a function of each observer's current local predictive state alone. Arbitrary extra history (for example a separate clock counting command length) is excluded. For a known dictionary, connect state i of A to state j of B if a common command history reaches that pair. A shared label must agree across each edge, and hence throughout each connected component. Conversely naming components always works. Every other shared labeling factors through this one.

For a fixed dictionary, any command takes an edge to an edge, so it takes a component into a component. The table on components therefore updates deterministically. A component identifier is an abstract label. Its numerical order need not coincide with dial order.

For several allowed dictionaries, take the union of their edges. For several devices, use the supplied joint possibilities projected onto each communicating pair. This gives the finest snapshot agreement. For a shared transition table also identify all successors of a class under each common key, for all legitimate local renderings of that key. Repeat until stable. Each merge is compulsory in any deterministic solution. Finiteness ensures termination. At a fixed point the induced transitions are well defined, proving sufficiency and maximality. common.py checks each transition against every projection. The code assumes reachable local states and coverage of all devices. This is a common deterministic factor of local states, with no probability distribution or entropy estimate.

## 3 · Classification for all 24 maps between ring devices

Use roles T,M,H,P in that order. The symbol in each row below is the corresponding action at the second device. Let g=gcd(m,n) and h=gcd(r,s).

| Dictionary | Number of states in the finest common factor |
|---|---:|
| All four roles aligned | gh |
| T and H matched, M and P exchanged | gcd(g,2) |
| Other nonidentity maps matching P | h |
| All remaining maps | 1 |

**Aligned case.** A simultaneous pair is reachable exactly when its two dial residues agree modulo g and its private residues agree modulo h. Necessity follows by induction on actions. For sufficiency, solve the two pairs of congruences separately and use that many T and P steps. Each common residue pair gives a complete bipartite component, so there are exactly gh components.

**Why the remaining cases exhaust the possibilities.** In any factor a permutation on a finite local state set induces a permutation, since the induced map is surjective. H induces an idempotent. If H is matched with anything else, its induced map must be both, hence the identity. Since doing T or M before H has the same result as H alone, both T and M on that side are also identity. The same argument applies at the other device. Only P matched with P can still act.

Suppose H matches H and T is mismatched. If T is matched with M then it fixes every homed class, by the mirror rule on the opposite device. If it is matched with P, it commutes with H, so also fixes homed classes because doing T before H has no effect on the result of H. Every local state is obtained by applying T repeatedly to a homed state. Thus dial information disappears. On the opposite side the same argument applies to the mismatched T. Again only a matched private phase can survive. Whenever it does, its period divides both r and s and reduction modulo h attains h labels.

Finally, if H and T match but M and P exchange, each induced P fixes the initial class because the opposite M fixes its origin. As every state is reached by P steps followed by T steps, commuting P with T makes P identity everywhere. Then M is also identity. Reflection conjugates T to its inverse, forcing the induced T to have order dividing two. Parity realizes two states precisely when both periods are even. Otherwise there is one. This proves the table.

family.py checks the formula by a separate component implementation with all m,n in 2 through 8, r,s in 1 through 5 and 24 dictionaries. It also runs explicit transition closure on 1,944 small cases. For the main pair only the identity and the exchange of M and P retain a nonconstant state. Thus any guaranteed nonconstant result under uncertain naming needs all its candidates to lie in that two-element set. Fixing tick and home achieves this and keeps parity. Three trusted matches force the fourth.

**A reason to keep physical calibration separate.** In the two-counter example of triplets.py, commands a and b increment distinct coordinates. The aligned periods are (2,3) and (3,2). Each matching coordinate has coprime periods, giving a connected graph by independent congruences. Swapping commands makes the devices isomorphic via coordinate exchange. The isomorphism preserves every predicted light while confusing which physical control is which.

## 4 · Static, dynamic and collective agreement

Consider n ≥ 2 independent switches toggled by named keys. The lamp lights exactly at the all-zero state. Every switch permutation preserves this output. All permutations are legitimate in the absence of labels. Orbits are the n+1 Hamming weights, hence these are exactly the snapshot classes. For each interior weight k a single named key can lead to weight k−1 or k+1 from different states of that weight. A deterministic shared update must identify those successors. Iterating leaves at most parity. Each action toggles parity, so precisely two classes remain.

Now take three independent bits x,y,z. A sees (x,y), B sees (y,z), C sees (x,z). The three pair intersections yield y, x and z respectively. If a label is recoverable from all three, the first two observers force it to depend only on y. C sees no y and the full cube is possible, so the label is constant. Any two pooled views contain all three bits. Here “sees” refers to the local state tracked from action histories. The zero lamp on each local pair is sufficient to train a minimal four-state machine. The triplet test uses the tables directly.

## 5 · Interventions and optimal observation counts

In the shared hypothesis A and B use a common dial. In the copies hypothesis they have initially synchronized dials and receive identical broadcast commands. With no local intervention the synchronized diagonal stays invariant on every broadcast. The lamps also use private counters, identical across corresponding hypotheses. Hence no broadcast history, even adaptively chosen, can distinguish them.

**Protocol.** Broadcast home. Send exactly one private tick to A. B's dial is now 1 if shared, 0 if isolated. Its private phase is unknown among r possibilities and is fixed at the start of the trial. Read B immediately and thereafter after one broadcast action per reading. The admissible follow-ups are tick, reflection or private-phase advance. No further home or local pulse. Each reported bit may be wrong on at most e occasions in total. Actions themselves are reliable. We seek the driver hypothesis only. The setup is outside the reading cost.

A reflection preserves whether a dial is zero and leaves the phase unchanged. Advancing the private phase visits the next test position. With just these two commands the shared truth is always dark and isolated copies light at exactly one of the r phase slots. More generally, tick and reflection are bijective on the dial. The two possible dial values remain distinct. At each step at most one of the 2r possible worlds (hypothesis, starting phase) can truly light. This holds along an adaptive transcript because its actions are fixed by that transcript.

**Fixed schedule.** For any given starting phase, the two hypotheses must have Hamming distance at least 2e+1. At distance ≤ 2e the differing positions can be split to put a transcript within e errors of both. A reading distinguishes at most one such phase pair. Summing over phases requires r(2e+1) readings. Cycling through all phases 2e+1 times attains the bound. More than e lit replies means copies, and otherwise the result is shared.

**Adaptive schedule.** Remain at a phase slot until e+1 dark replies eliminate it, using reflection for repetitions. Move to a new slot after elimination. Stop for copies upon e+1 lit replies anywhere, or for shared when all slots are eliminated. Before stopping there are at most r(e+1)−1 dark and e lit reports. Thus r(e+1)+e readings suffice.

For necessity, follow all dark replies for r(e+1)−1 steps. Some starting phase has at most e tests distinguishing its two hypotheses, because at most one such pair is touched per step. Said differently, the two members of that pair have at most e total disagreements with the dark history between them, since at most one member can light. At least e errors of combined budget remain across the pair. The adversary can keep both consistent for e more replies. If the two truthful replies agree, give that answer. Otherwise spend one remaining error on a member that has one available. After r(e+1)+e−1 readings both hypotheses therefore remain possible. This establishes optimality also for e=0.

intervene.py separately solves a stronger finite decision game that permits testing any one of the 2r worlds for membership on each reading. An uninformative all-dark query can be skipped. The minimax recursion keeps the mismatch costs of every hidden world, terminates when one side is excluded and checks both possible answers. It agrees for r=1 through 4 and e=0 through 2. The larger protocol grid enumerates scheduled errors out to each worst-case bound, including unused positions after early stopping. The counts are checks, not frequencies.

**Routing counterexample.** In a third model, separate dials receive every private pulse through cross-talk. Even the private pulse preserves the synchronized diagonal. Every transcript equals that of the shared driver. Routing trust, or an independent test of it, is indispensable for the causal reading. No finite experiment here establishes the ontology of arbitrary devices.

## Background

The learning interface follows the membership and equivalence query approach in [Angluin, Learning Regular Sets from Queries and Counterexamples](https://people.eecs.berkeley.edu/~dawnsong/teaching/s10/papers/angluin87.pdf). The snapshot construction uses the connected-component characterization of a [common deterministic part](https://www.nerini.org/infotheorylib/docs/InfoTheoryLib/Network/CommonInformation.html). These references provide background. The specific apparatus, classification, error game and computations above are presented with their own arguments. No priority assessment was undertaken.
