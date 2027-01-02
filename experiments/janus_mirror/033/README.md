# JANUS-MIRROR-033 · The observer’s reality

**PROPOSED · PASS WITH SCOPE · 1 January 2027**  
Lucas Thouvenell (question and certification authority) · Val / Veldora (design and author replay) · Commons review pending

[Interactive lab](Janus-033.html) · [Proofs](PROOFS.md) · [Learned dictionary](dictionary.json) · [Design](PLAN.md) · [Replay](replay.py)

**Two observers disagree under every renaming of their commands and still share a six-position clock.** From their original experiments alone they cannot tell whether that clock has one driver or two synchronized copies.

## Three questions, three different tests

| Question | What settles it in this model? | Result |
|---|---|---|
| Can a dictionary make the raw readings identical? | Try all 24 command bijections and look for a separating experiment | No. A single source word works against all 24 translations. |
| What state can either observer track? | Find the finest grouping of their learned states that respects simultaneous histories and future commands | Six positions under the best dictionary. Only parity survives a specific two-way ambiguity. |
| Is there a shared physical driver? | Intervene on one side with trusted routing and measure the other | Broadcasts cannot decide. One private pulse and at most seven adaptive readings suffice with one false reading. |

## 1 · The experiment

A has a six-position dial and a private two-position counter. B has a six-position dial and a private three-position counter. Both devices start at zero. A light is on only when both of that device's coordinates are zero. Inputs are tick, reflect, home the dial and advance the private counter. Each learner receives a different alphabet and sees only a single endpoint bit on a repeatable trial. A simulator also answers exact model-comparison queries with counterexamples. This extra service is part of training.

| Observer | Learned states | Distinct endpoint queries | Model comparisons |
|---|---:|---:|---:|
| A | 12 | 1,159 | 9 |
| B | 18 | 2,053 | 10 |

The matching step sees learned tables. Of the 24 dictionaries, one preserves six common states, one preserves two and 22 preserve only a constant. The six-state map is a → n, b → m, c → k, d → l. The solver optimizes shared structure. Independent simulator knowledge confirms the physical roles in this example.

**Try abcdd.** Tick, reflect, home and take two private steps. A lights. In every translated version B's private command occurs once or twice and B stays dark. There are 30 shortest universal source words of length five. A universal source word denotes a family of translated tests on B, not a single target input. The learned tables can predict them all.

We checked all 87,381 histories up to length eight against the common dictionary. Exact transition checks extend the claim to every length. The shared state is derived from local histories. The two current lamp bits alone cannot reveal it.

[Training and controls](worlds.txt) · [General classification](family.txt)

## 2 · How much common language is possible?

For aligned roles, let dial sizes be m,n and private periods r,s. The largest deterministic state available from either learned state has exactly **gcd(m,n) × gcd(r,s)** values. Its coordinates are the two remainders. The algorithm receives neither the periods nor that formula. It builds a graph of state pairs reached together and merges states forced to agree. The proof also classifies every wrong permutation. An independent component calculation within the same author bench matched all 29,400 cases across 1,225 ordered pairs of devices.

If the dictionary itself is uncertain, the same decoder must work for every allowed map. In the central example, knowing only one role correspondence leaves a constant. Knowing tick and home preserves even versus odd. Any three correct anchors fix the full dictionary and recover six states.

**A false friend.** A second example has two counters per device. Their periods are (2,3) and (3,2) with fixed physical labels. The physical matching shares one constant state. Swapping labels gives six common states and perfect output agreement forever. A behaviorally optimal translation can misidentify the hardware.

## 3 · What a third observer adds

- **Snapshot versus prediction.** With six independent switches and all key permutations possible, both observers can agree on seven present counts of raised switches. Only two states survive if that number must support deterministic updates under each named key. Those states are parity.
- **Pairwise versus collective.** Observers of xy, yz and xz each track two of three independent bits. Every pair shares a bit. No nonconstant value is separately available to all three. Pool any two full states and all eight global configurations can be identified.
- **Shared cause versus shared history.** A shared dial and synchronized replicas give identical replies to every broadcast. A third observer homes the dials, pulses only A and monitors B. A private phase of unknown value can hide the response. The observer chooses whether to repeat a phase test by reflecting or to advance by one private step.

| B private period r, at most e wrong reports | Optimal worst-case B readings | r = 3, e = 1 |
|---|---:|---:|
| Fixed schedule | r(2e+1) | 9 |
| Adaptive schedule | r(e+1)+e | 7 |

The count excludes setup and counts each B reading after the pulse. The proof covers these two driver hypotheses with a trusted home and one isolated pulse. We checked 353,276 scheduled error cases, including errors scheduled after an adaptive stop, and independently solved 12 small decision-tree games in the same codebase. Two copies that forward the private pulse to each other perfectly mimic the shared driver. The experiment identifies a response to the intervention under a routing assumption.

[Triplet and calibration checks](triplets.txt) · [Intervention checks](intervene.txt)

## What this says about mathematical language

Here a common vocabulary can arise from the constraints of cooperation. Every shared label has to respect simultaneous possibilities and remain usable after future actions. A finite transition table emerges from those requirements, without naming a clock in advance. The observers still rely on supplied concepts of state, deterministic update and corresponding commands. This experiment cannot establish that mathematics itself emerges universally or that two observers literally occupy different realities.

For Vera, keep raw agreement, shared predictive structure and evidence for a common cause as separate judgments. Keep the surviving dictionaries and the assumptions that distinguish them. This is a proposal only.

## Replay

On Linux with Python 3.12 and Node 18+, run `python -B replay.py` in this folder. No third-party packages or network access required. The replay checks the manifest, four text outputs, the dictionary and stand-in controls for the lab. Open `Janus-033.html` offline for the live controls. Actual browser rendering and independent replication remain unverified.

No novelty, physical calibration, unrestricted invention, formal verification or certification claim. No change to Vera.
