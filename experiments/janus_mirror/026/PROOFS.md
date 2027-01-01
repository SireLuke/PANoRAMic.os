# What can be known locally and recovered jointly?

[Overview](README.md) · [Query policy](panel.py) · [Archive](witness.py) · [Tests](recovery.py)

## 1 · Protected local requests

Each of eight triplets owns 96 consecutive fine bins. The endpoints and six equal initial intervals in each region give 49 distinct starting samples across the eight teams. Each team has a deterministic stream of midpoint requests. Priority goes to equal endpoint signs, then wider gaps, then the left endpoint in a chosen cyclic ordering. The common priority is a total order. The team can issue its next request only after receiving its prior answers. Other teams cannot change this local stream. Adjacent regions share the initial boundary. Every new midpoint is interior to one region.

Write B=48 for the number of new samples. In the unrestrained global merge, let gᵢ be the requests supplied by team i. Promise each team its first q requests, 0≤q≤6. Every admissible final allocation v satisfies vᵢ≥q and Σvᵢ=B.

**Claim.** The minimum number of original global requests that must move is

    D(q) = Σᵢ max(0, q − gᵢ).

The greatest retained overlap among the B new positions is B−D(q). All 49 starting positions are retained. The first quota that forces any change is one larger than min gᵢ, if feasible.

**Proof.** Each deficient region needs at least q−gᵢ new positions outside the global selection. Since local requests are prefixes, these contributions are disjoint. For attainability, follow the global merge until its next request would cause

    Σᵢ max(q, pᵢ) > B,

where pᵢ counts requests in the proposed global prefix. Then finish only the teams still below quota, using their highest pending priority. No future answer is used in making this decision. The sum grows by at most one per request, so at the switch it is exactly B before the rejected proposal. Completion gives vᵢ=max(q,pᵢ) with pᵢ≤gᵢ. Hence all excesses over gᵢ are exactly the unavoidable ones. This also preserves the longest feasible uninterrupted global prefix. Retaining a point later in a different order and following a prefix are distinct metrics.

The sign-change total can differ by at most 2D in either direction. Refine the shared positions by either set of D extra positions. Each insertion adds zero or two sign changes. This bound concerns the number of brackets. It does not imply that any particular pair of brackets survives.

**Coverage and limits.** Protecting q requests per region guarantees q local choices and leaves B−8q unreserved. For arbitrary allocation vectors putting all B requests in one region makes D=7q, the largest combinatorial displacement. This is a bound across abstract allocations, without asserting this extreme occurs in the eight windows. The observed allocations and total scores are [filed](panel.txt). For a comparison with full hindsight, the dynamic program computes the best total over fixed local streams by combining each possible length of the next prefix with the best prior subtotal. It is an upper benchmark under that action restriction. It is unavailable to the online policy.

## 2 · Observation and storage are different stages

Assume an agreed count N, saturation on the 768-bin grid, accurate bin IDs and an initial sign on each sector chosen arbitrarily. Only relative signs matter. Each of three origin measurements in a team produces a vector of 96 relative bits. One whole vector per team may be arbitrary. The other two must return the same true vector. Bitwise majority then determines the sector. The three separate disagreement masks survive in the working trace. They are auxiliary records outside the storage bound. Two origins with a common fault defeat this step.

Acquisition of the entire map uses additional information beyond the 97-position exercise. In the integrated run the pilot schedule is checked against each team's local data, and the full sectors are used for encoding. No claim of inferring all 768 edge signs from 97 samples is made.

## 3 · Distributed construction

Sort occupied bins x₁<…<x_N, numbered from zero. Let M=choose(768,N). The combinatorial index

    R = Σᵢ choose(xᵢ,i)

ranges bijectively over 0 through M−1. Grouping subsets by their largest element z, each block has choose(z,N−1) members, and preceding blocks have total size choose(z,N) by Pascal's identity. Induction gives the formula, and greedy subtraction in decreasing order gives the inverse. This is the same ordering used in [025](../025/README.md).

The teams obtain starting indices by recursively adding subtree counts and passing offsets back down. Concretely, a right child receives the parent offset plus the left count. Each sector can now calculate its own terms without seeing any other occupied positions. For each of 24 pairwise coprime public moduli, the sector reduces its terms locally. A binary tree sums contributions modulo that modulus. Each observer receives only its final word. The archive contains no joint full-index word. Intermediate reductions are assumed reliable and separated from observer interfaces.

The abstract data flow matters. A trusted simulation harness owns the input, checks results and can inspect all data. The participant model excludes inspection of those internals, other observers' messages, private reduction nodes and the reader. Only the final separate reader explicitly rebuilds the index in the recovery protocol. This experiment provides no cryptographic confidentiality, private computation or hardware isolation.

## 4 · One erased slot per triplet and one wrong survivor

Each observer has a fixed b-bit word. Eight known erasures, one per triplet, leave 16 labeled survivors. One of the 16 words may also be replaced arbitrarily. The archive reader knows the count, grid, layout, loss locations and fault rule, with no local measurements, sector counts, query transcript or extra side information available. All M maps must be recoverable.

**Necessity.** Fix a loss mask. Two distinct messages must differ in at least three of the 16 surviving words. Otherwise a single received array can be within one substitution of each, by splitting the differences. Deleting any two further coordinates must therefore leave an injective projection. Consequently

    2^(14b) ≥ M,     b ≥ ceil(log₂ M / 14).

This is the elementary deletion argument behind the Singleton bound. Equal slot size, zero-error recovery and no data-dependent metadata at the reader matter.

**Attainment for the filed counts.** At the lower bound choose the 24 largest odd primes below 2^b. Direct integer tests verify that their smallest 14-fold product is at least M for every listed N. The code refuses unsupported layouts. Two distinct indices cannot agree on any 14 residues since their nonzero difference has magnitude below M and would have to be divisible by that product. This supplies the required distance after erasure. This is an application of established [redundant residue coding](https://people.csail.mit.edu/madhu/papers/1999/grons-journ.pdf).

The reader merges pairs of partial residues x modulo A and y modulo B into

    x + A [ (y−x) · A⁻¹ mod B ]

modulo AB, in a balanced tree. Call the final result z modulo L. For each possible bad slot with modulus p, reduce z modulo L/p. A candidate below M then agrees with the other 15 valid words. All accepted candidates must coincide by the 14-residue property. A word outside its legal residue range identifies a necessary omission. More than one such word is incompatible. The reader also identifies the changed slot when a received value differs from its proper encoding. Replacing a word by itself is unobservable.

For N=72 the message count needs 341 index bits. At b=24 the 14-word projection carries only 336 bits. At b=25 the smallest 14-modulus product has 350 bits. Thus **25 bits per observer** are both necessary and sufficient here. The 600 stored bits protect the fine map given the public information. The count, proof of saturation, slot labels and acquisition costs are additional.

**Why isolated triplets fail.** If every word in a triplet depends only on that sector and public fixed counts, compare two maps differing only in occupied positions of one sector. After erasures they can differ on at most that team's two surviving words. The same distance argument gives ambiguity under one substitution regardless of slot length. Global archival redundancy is therefore necessary under this isolation restriction, even though local control can be useful during acquisition.

## 5 · The limits are observable

**Two changes.** With the filed 72-bin layout and third slot of each triplet erased, consider indices 0 and the product of the first 13 surviving moduli. Both are in range. The words agree at those 13 slots and differ at the other three. A two-word substitution in the first message is one error from the second. The test records a plausible wrong recovery outside the model. A successful read is not evidence that the fault budget was respected.

**The view of a single observer.** Include the observer's entire sector, all sector counts and offsets, the initial sign, the local reading masks under the same fault schedule, the public histories of all seven left-first policies, and its own final residue. Local outgoing contributions are fixed by these data. Exclude other stored words and intermediate network traffic. For each observer and window, [twins.csv](twins.csv) specifies a different equal-size subset preserving that view.

The witness generator changes only unsampled interiors outside the home sector. It preserves the number of occupied bins between each consecutive pair of positions in the union of all seven queries. Consequently the endpoints agree, later binomial term indices do not move, and the delta for each changed block is additive. Two groups of local changes with opposite deltas modulo the observer's modulus preserve its word. The code reruns the histories on the alternatives and checks the actual data. This is a finite construction for each case. No single alternative is required to fool all observers simultaneously.

The alternatives are abstract occupancy records. Other information, such as access to the published 025 brackets or permission to recompute the zeta function, could distinguish them. We make no claim of multiple true zeta maps for a fixed window. The result distinguishes information accessible through specified interfaces from information available to an unrestricted observer.
