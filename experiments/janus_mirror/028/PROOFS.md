# 028 · Arguments and scope

## 1 · Which sources can distinguish two histories?

Fix a finite family of possible histories, known response functions, and a nonempty set of failure domains for each report. A failed domain can change any subset of reports touching it, independently and arbitrarily. A healthy path returns the specified response. Trust the ancestry labels. This is a worst-case model, with no probabilities. The same sources may be shared by many paths.

For a set of reports S, write τ(S) for the minimum number of domains meeting every path in S, with τ(∅)=0. Given a proposed history x, form S from its disagreements with the observed reports. Then x is feasible for a budget of f domains exactly when τ(S) ≤ f. Necessity follows by covering every discrepancy with its cause. For sufficiency choose such a cover, change the discrepancies and leave all other replies alone.

**Separation test.** For each pair x,y take D to be the paths on which their healthy replies differ. A decoder can guarantee exact recovery iff every such pair satisfies τ(D) > 2f.

If two worlds fit the same data, the union of their fault sets meets every distinguishing path. Conversely split any cover of D of size at most 2f into two sets of at most f each. On paths touched by the first set return y's reply. On all remaining paths return x's. Either x with the first failures or y with the second explains that record. An unanswered query simply removes a path. With up to e erasures the criterion must hold after every permitted deletion.

### Consequences

- A single trusted distinguishing check settles a binary dispute. With one possible failed domain, three checks on distinct singleton domains are necessary and sufficient in that design. A particular record can decide sooner. Two agreeing distinct checks suffice under one fault, while two opposing checks leave a tie. The same logic gives 2f+1 in the worst case for distinct singleton checks without losses.
- Multiplying a source into 1,000 copies leaves its cover size unchanged. For 1,000 copies of A from source 1 and B from sources 2 and 3, A needs two failed sources and B needs one. With a one-source limit only B fits. If both B checks also have a single common possible cause, both histories fit.
- Independent paths are sufficient and sometimes unnecessary. Use all six two-element paths on four domains, all distinguishing. Two failed domains miss the edge on the other two vertices. Three meet all edges. Thus one fault is correctable, although three disjoint paths would require six domains. Remove any edge and the other two vertices cover all remaining paths, defeating the guarantee.
- A conclusion alone need not be a measurement. When the same inherited assertion could have arisen in either world, it contributes no distinguishing path. Fix any internal randomness. A computation on identical inputs produces identical outputs, so descendants cannot guarantee a decision without additional distinguishing information. Evidence can have existed all along in separate logs.

[ancestry.py](ancestry.py) compares this criterion with explicit output generation for all ordered designs of one through five paths on three domains. Each path can be any of the seven nonempty subsets. [dissent.py](dissent.py) applies the criterion to separate logs. These are mathematical failure assumptions, without a trusted implementation of source labels.

### When the alternatives are unknown

For the full 027 event family there are more than 2^329 relative classes. Restrict the interface to queries of fixed public tags with one 24-bit payload each and one arbitrary wrong response. Give the inherited claim no reliability guarantee. Even for adaptive deterministic queries, 13 honest responses leave two possible classes on some branch because there are at most 2^312 such transcripts. Answer query 14 according to one class and 15 according to the other. Either can explain the record. Padding shorter paths does not change this lower bound. The [027 product argument](../027/PROOFS.md) makes 16 distinct registered tags sufficient because two compatible ranks agree at 14. If the earlier archive already guarantees two alternatives, the smaller binary test applies. The three-tag test alone cannot validate that premise.

## 2 · Closing the 027 storage gap

**Claim.** For the exact fifteen tags used in 027/disputes.json, protecting the complete candidate list for every possible one-error transcript takes exactly **26 equal payload bits per observer** in the 027 second archive. There are 24 slots, 16 available, and up to one changed word among the 16. All side information is fixed independently of the hidden transcript. The recovered object is the unordered candidate set, with no obligation to return the original transcript. The lower bound also applies to any design required to support this schedule. We do not claim it separately for all conceivable schedules or alternative event encodings.

### A. A dense interval inside the rank space

Use only patterns with exactly 72 marks in 768 circular bins and with at least one run of 42 empty bins. The 72 nonnegative gap lengths sum to 696. Inclusion-exclusion counts the ordered gap sequences in this subset. There are at most 144 choices of starting mark and direction for one relative pattern, including the symmetric cases. Hence at least

$$m=\left\lceil\frac{1}{144}\sum_{j=1}^{16}(-1)^{j+1}{72\choose j}{767-42j\choose71}\right\rceil$$

distinct classes qualify. Select exactly m, arbitrarily, to avoid needing an upper estimate of their number. A selected rank places a mark at zero after a longest gap. The last 42 bins are empty. The other 71 marks lie among positions 1 through 725, so the colex ranks in the fixed 72-mark block all lie in its initial interval of length H = C(725,71). Subtracting the block start changes no rank differences. We need neither every integer in this interval to be valid nor the selected classes to be uniformly distributed.

Intersect each full candidate list with these m selected classes. Distinct resulting lists imply distinct full lists. We count projected lists of size at least two. All words of transcripts contributing such lists are genuine residue values, since two candidates cannot both disagree at the same slot and agree on the other fourteen.

### B. Count pairs with their multiplicities

Write P for the product of the fifteen original prime tags. Letters i,j,k below denote prime values. The smallest fourteen-fold product exceeds the full 027 rank envelope. Two different candidates in a common list differ at exactly two positions. Each misses its own unique position. A pair differing at i,j gives exactly two mixed transcripts, by taking one of the conflicting responses from each.

Let I and T sum C(r,2) and C(r,3) over received transcripts, with r the projected list size. For each i<j group the m ranks by their residue modulo d=P/(ij). If bin sizes are b, the number of ordered pairs in common bins is Σ b(b−1) ≥ m²/d−m by the sum of squares. Those ordered pairs count the two mixed transcripts per unordered pair exactly. Thus

$$I\ge I_0=\sum_{i<j}(m^2/(P/(ij))-m).$$

### C. Bound triple multiplicity by integer rectangles

Fix three missing positions i<j<k. Name the respective candidate ranks A,B,C according to their unique misses. Subtract the common block offset first. Since B agrees with A everywhere outside i,j and C agrees with A outside i,k,

$$B=A+ds,\quad C=A+eu,\quad d=P/(ij),\quad e=P/(ik).$$

B and C agree at i. Cancel P/(ijk) modulo i to obtain k s ≡ j u (mod i). Consequently u ≡ c s (mod i) for c=k/j modulo i. Every triple of candidates in one transcript determines these data and in reverse the three ranks determine at most one transcript by coordinate-wise majority.

Divide [0,H) into eight integer slices using endpoints floor(h H/8). For A in an inclusive slice [L,U], overcount its possible shifts with the rectangle

$$-\lfloor U/d\rfloor\le s\le\lfloor(H-1-L)/d\rfloor,\qquad
-\lfloor U/e\rfloor\le u\le\lfloor(H-1-L)/e\rfloor.$$

Count congruent points, discard (0,0), then take the largest count among the eight slices. This is an upper bound per A even when some shifted ranks are invalid. The sum of these maxima over the 455 triples of tags is **17,485,840**. Thus T ≤ T₀ = 17,485,840 m.

For u between v and w, the count for a fixed s is floor((w−cs)/i) − floor((v−1−cs)/i). [count.py](count.py) sums these exactly. Its floor recurrence first divides the slope and intercept by the denominator and adds the two quotient contributions. For remainders 0≤a,b<M, write an+b=qM+r. Count rows 1 through q of the lattice under y=(ax+b)/M for x=0,…,n−1. Row j contains n−ceil((jM−b)/a) points, or floor(((q−j)M+r)/a). Summing reverses the rows and exchanges a and M. If q=0 stop before division. This explains the integer loop including negative initial slopes.

[verify.py](verify.py) checks the floor arithmetic by direct enumeration, uses a bounded-composition recurrence for m, and verifies a weaker pair bound using the largest 13-tag product. [scan.cpp](scan.cpp) separately walks every s in each rectangle, using guarded floating endpoints and modular integer stepping. Its agreement is a cross-check. The proof's bounds use integer endpoints in Python.

### D. Remove repeated lists and conclude

If r=2, the same projected set can occur for at most two transcripts. One mixed transcript may have a third candidate and become a larger list. For r≥3 each projected set determines its transcript by majority, since at any coordinate at most one candidate disagrees. Assign each transcript weight

$$w(r)=(3{r\choose2}-2{r\choose3})/10.$$

The weight is zero at 0 and 1, 0.3 at 2, and at most 1 for every r=3,…,15. Negative weights are harmless for a lower bound. Thus each distinct projected ambiguous list receives total weight at most one, even when a pair occurs twice. The count N of distinct full ambiguous lists satisfies

$$N\ge(3I-2T)/10\ge(3I_0-2T_0)/10 > 1.460556\cdot2^{350}.$$

The [integer receipt](count.txt) verifies the strict comparison with 2^350. Restrict a proposed archive to any 14 of the 16 surviving slots. If two different lists had identical words there, mixing their two remaining words produces a received record within one error of both. Hence 25-bit slots permit at most 2^(14×25) = 2^350 lists. They cannot suffice.

Conversely [027/memory.py](../027/memory.py) stores the original 15 × 24 = 360 bits using 26-bit residues. Any fourteen such moduli have product exceeding 2^360. With one substitution among 16 the original transcript is uniquely recoverable and determines the list. This proves the matching upper bound. Metadata, transient work space, individual answers about one known pair and average compression are separate questions.
