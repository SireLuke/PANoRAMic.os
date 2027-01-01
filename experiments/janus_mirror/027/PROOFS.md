# 027 · Proofs and assumptions

## 1 · Define what the witness remembers

A record is the set of changes between consecutive entries of a binary sign path of length 769. Every subset of the 768 edges has two such paths, since choosing the first sign determines the rest. The public model allows 0 through 72 changes. Rotations and reflections act on **edges** modulo 768. The equivalence class remembers the circular ordering and lengths of gaps up to reversal and starting point. Wrapping the storage labels deliberately discards the linear seam. In particular the gap across the seam need not be a physical spacing. A canonical diagram is a choice of coordinates for an equivalence class.

For each nonempty subset use every longest preceding empty run, positioning the occupied edge immediately after it at zero, in both orientations. Take the lexicographically first sorted tuple among these choices. The set of choices is unchanged by rotating or reversing the input and every choice is in its orbit. Equal canonical tuples therefore characterize exactly the same orbit. Ties and symmetric configurations are allowed. For k occupied bins on n sites the longest empty run has length at least

$$g_k=\lceil(n-k)/k\rceil=\lfloor(n-1)/k\rfloor.$$

Bin zero is occupied and the final g bins are empty. The remaining k−1 occupied positions, reduced by one, lie in a universe of size n−1−g. For their increasing zero-based indices u₁,…,uₖ₋₁ use the colexicographic rank

$$r=\sum_{j=1}^{k-1}{u_j\choose j}.$$

Indeed the subsets with largest element less than uⱼ number C(uⱼ,j). Within the next block remove the largest element and recurse. This also proves the greedy inverse by selecting the largest feasible uⱼ, including zero-sized terms. Reserve zero for the empty pattern and concatenate disjoint blocks by k, starting at one. The exclusive limit is

$$H=1+\sum_{k=1}^{72}{767-g_k\choose k-1}.$$

The inverse rejects tuples that fail recanonicalization. H is an envelope, not an orbit count. [event.py](event.py) checks the arithmetic, all 8,190 supports for n from 1 through 12 and every corresponding unused index. It also tests every rotation and reflection of all eight study maps.

## 2 · Why 24 payload bits suffice

Each node stores a distinct public prime label p and the single residue x mod p of the relative rank. See [relay.py](relay.py) for the explicit interval sieve. The product of the fourteen smallest labels is greater than H, verified by integer arithmetic. Any fourteen agreeing labels force two indices in [0,H) to be equal, since their difference is divisible by that product or a larger one. The local tree combines (u,a) and (v,b) into

$$u+a\left((v-u)a^{-1}\bmod b\right) \pmod{ab}.$$

Reduction modulo each factor verifies both child constraints. Disjoint labels ensure coprimality. This is ordinary redundant residue coding. For background on related codes see [Goldreich, Ron and Sudan](https://people.csail.mit.edu/madhu/papers/1999/grons-journ.pdf). This proof uses only the product bound.

Among 16 distinct reports with at most one wrong value, two compatible records must agree on at least 14. There is exactly one if the premise holds. For 15, omitting one possible fault leaves 14 and hence at most one candidate per omission. Combine the residues once and reduce modulo the product excluding each suspect in turn. Filter by range and canonical validity and deduplicate. A word outside its tag's residue range consumes the fault. A malformed tag is outside the model. Every compatible answer is enumerated because some omission removes all disagreements. A singleton suffices and multiple answers trigger a request for slot 16. Zero answers indicate a violated premise.

The first generation has a correct encoding by construction. If a receiver sees a permitted view of the prior encoding, it recovers x and emits the correct value for its new tag. Unchanged members still agree. Induction covers any finite succession of such steps with available tags and honest updates. New nodes can act separately given a common predecessor snapshot. The proof includes any eight erasures. The simulation takes one from each triplet. No lasting leader or origin is needed. Every new node temporarily learns the entire relative rank. There is no privacy or bounded-working-memory result.

## 3 · Matching lower bounds

Use fixed public metadata independent of the hidden pattern. Suppose any designated 16 survivors must tolerate one changed payload, each of b bits. Distinct codewords restricted to any 14 of them must differ. Otherwise take the 14 shared answers, one remaining answer from each codeword, and both fit. At most 2^(14b) records can be protected. There are at least

$$m=\left\lceil{768\choose72}/1536\right\rceil > 2^{329}$$

relative classes, since every orbit has size at most 1,536. Thus 23 bits fail and 24 suffice. Even keeping just the labeled edge set with 72 changes requires at least 25 per survivor because C(768,72) exceeds 2^336. The cost comparison assumes the entire model, with public cap. If only the eight examples were possible, a tiny lookup table would change the question.

With 24-bit words even a deterministic adaptive reader cannot guarantee recovery in 15 distinct replies. Consider 13 honest replies to its adaptively selected tags, padding shorter paths if necessary. There are at most 2^312 branches. Two different classes follow the same path. Supply the 14th answer from the first class and the 15th from the second, using whichever tags the reader asks for on that path. Either class explains the transcript with at most one error. This establishes a worst case. We did not optimize average stopping time.

## 4 · How a split can outlive its creators

For each example with index A, search canonical B distinct from A in the same residue class modulo the product of the first 13 selected tags. They differ at every remaining tag by the fourteen-factor bound. Take reply 14 from A and reply 15 from B. Either explains the disagreement. [forks.py](forks.py) verifies that exactly these two remain for each selected case. One further report from that snapshot distinguishes the two within the same one-error budget. In these examples the budget is already spent in both worlds.

Any downstream calculation taking just that common transcript and public information has the same input in both worlds. Fix any random coins to see why a guaranteed decision is impossible. Agreement among descendants of a forced choice can therefore coexist with loss of the correct record. If no event-dependent trace crosses a handoff at all, even two different initial patterns cannot be distinguished. Conversely an old complete codeword is still valid algebraically. No internal check here establishes freshness or truth at acquisition.

## 5 · How much does it cost to remember the disagreement?

Fix the original fifteen tags and their order. A *list* is the complete set of valid relative patterns compatible with a particular received transcript under at most one substitution. We want to preserve any such list against a fresh eight erasures and one substitution per new receiver. This question includes lists that were never seen in the eight runs.

Partition m distinct size-72 classes by the first 13 words, into at most Z = 2^312 bins with sizes nᵢ. Pad with zeros. The number of unordered pairs sharing these words satisfies

$$\sum_i {n_i\choose2}\ge (m^2/Z-m)/2,$$

by the nonnegativity of the sum of squared deviations from m/Z. Each such pair occurs together in a valid list, by mixing replies 14 and 15. Each list covers at most C(15,2) = 105 pairs. Hence the number of distinct ambiguous lists is at least

$$\left\lceil\frac{m^2-Zm}{210Z}\right\rceil>2^{336}.$$

The same 14-word bound now rules out **24 bits** for an archive of arbitrary lists of this code. This lower bound is specific to protecting every possible list with independent public metadata. It does not charge 25 bits for a known pair, nor is it a universal cost of uncertainty.

For an upper bound retain all fifteen incoming 24-bit words in known order as a 360-bit integer, including any disputed word. Encode that integer in a fresh 26-bit prime-label pool. Fourteen of these labels have product greater than 2^360 even in the smallest case. Repeat the same 16-report decoder and recover the original list from the unchanged transcript. Neither the selected original tags nor other provenance costs are included in the payload. [memory.py](memory.py) checks both inequalities and the eight examples. The 25-bit possibility remains open for preserving the list alone.

## Limits of the model

Tags, public code, membership, message boundaries and cohort association are reliable side information. A self-contained 24-bit tag and 24-bit word already cost 48 bits before other metadata. Faults count against a single total per view, including storage and communication together. Observers are simulated, with a scheduler, a synchronized handoff and a finite tag pool. Reusing tags after retirement would require trusted cohort separation. The experiment provides no provenance service, asynchronous agreement protocol, independent acquisition, physical implementation or mathematical conclusion about unobserved zeros.
