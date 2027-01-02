# 035 · Proofs, limitations and audit guide

## A. Operational diamond

Use signature (+,−), light speed one, and the central worldline x=0. With u=t+x and v=t−x, the interval squared is Δu Δv and causal precedence means both coordinates weakly increase. The intersection of the future of (t,x)=(0,0) and the past of (1,0) is 0 ≤ u,v ≤ 1, including the null boundary. A detector at (u,v) can receive a central request sent no later than t−|x|=min(u,v). Its reply can arrive no earlier than t+|x|=max(u,v). Equality assumes light-speed transport with no detector delay. Reachability is permission to transmit, not a guarantee of a record.

One grid tick is 1/n. For the counts C(i,j), a local device sums events with coordinates at most (i/n,j/n). The experiment supplies that primitive. A detector need not get individual reports from the central observer. It has local access to signals from events in its causal past, including events on its boundary. The observer only receives requested totals. The one-per-row and one-per-column design is known in advance. It is never inferred from a future report. Questions about the whole scheduled history can therefore have early answers conditional on that promise.

For n=4 compare permutations 1234 and 1324. The middle coordinates are (2,2),(3,3) or (2,3),(3,2) in tick units. Their intervals are +1/16 and −1/16. Both pairs have the same center and both one-coordinate histograms agree. Only C(2,2) differs. Even after full delivery of every other permitted report, the two alternatives survive. Access to other observables could distinguish them.

## B. Which questions survived?

Write Xᵢⱼ for the event indicator in row i, column j. C(i,j) is the cumulative sum over the lower rectangle. For any real mask F, ask for the total Q(F)=Σ FᵢⱼXᵢⱼ. For i,j<n put

    Dᵢⱼ = Fᵢⱼ − Fᵢ₊₁,ⱼ − Fᵢ,ⱼ₊₁ + Fᵢ₊₁,ⱼ₊₁.

Telescoping yields

    Fₐᵦ = Fₐₙ + Fₙᵦ − Fₙₙ + Σ_{i≥a, j≥b, i,j<n} Dᵢⱼ
    Q(F) = Σₐ Fₐₙ + Σᵦ Fₙᵦ − n Fₙₙ + Σ_{i,j<n} Dᵢⱼ C(i,j).

Thus the retained margins and counts on the support of D suffice. They are also necessary for one fixed set of allowed reports to guarantee Q(F) on all permutation panels. For any omitted (i,j) with Dᵢⱼ nonzero, put the two rows i,i+1 on columns j,j+1 in the two possible orders and complete the permutation identically. The two panels differ only in this one interior cumulative count and their totals differ by Dᵢⱼ. Therefore the earliest worst-case answer with simultaneous data collection is max(max(i,j) over nonzero Dᵢⱼ)/n, or zero for empty support. A particular observed history can resolve sooner.

Zero mixed differences mean F is additive in its two coordinates. A binary additive mask can depend on just one coordinate, since two nonconstant summands would give at least three distinct totals. There are 2^n + 2^n − 2 such masks. The same swap construction puts each unit vector in the span of differences of cumulative response vectors. Its affine dimension is (n−1)². This is a lower bound for linear affine response models only. A single sufficiently precise real number can encode many discrete labels under a different model.

For the full table, set C(0,j)=C(i,0)=0 and C(i,n)=i, C(n,j)=j. Recover Xᵢⱼ by taking C(i,j)−C(i−1,j)−C(i,j−1)+C(i−1,j−1). All interior counts are necessary for a fixed schedule and this calculation shows they suffice.

## C. Restoring anonymous questions

**Two different archives.** Calibration data include individual single-event trials, with event identities consistent across all predicates. Historical tables instead store aggregate counts. Intersecting calibration supports recovers a predicate. One cannot intersect two anonymous integer counts to recover the historical answer.

**No coordinate names.** Present an n by n table of all anchored predicates, each represented by its set of positive single-event trials. Inclusion is exactly coordinatewise order because every event site is tested. The minimum is a singleton. Apart from this minimum, the elements whose lower sets are chains lie on the two coordinate axes of the order. Each such element is comparable with the others on its own axis only. Choose one axis arbitrarily. Count how many nonminimum elements on each axis lie below or at each support, and add one. This reconstructs the predicate coordinates. The two equal chains can exchange roles, and a finite chain has only the identity order automorphism. The orientation is therefore determined exactly up to that exchange. With only the original one-axis cuts, pairwise intersections restore the entire predicate menu, under the explicit hypothesis that these intersections are the desired questions. No method here reconstructs the original wording, proves that a particular question was once asked, or certifies that this family exhausts all meaningful questions.

**Anonymous channels with oriented calibration.** Now assume one persistent channel per interior threshold, though the names are lost. Send single-event trials at (k,1) and (1,k), for k=2,…,n−1. For channel (i,j) the two response sums are i−1 and j−1. The 2(n−2) trials suffice. To distinguish (k−1,1) from (k,1), the only separating single-event site is (k,1), and the reflected argument forces each (1,k). The bound applies even if the next pulse is chosen adaptively because swapping two channels that have never differed preserves the entire transcript. A threshold altered just at (2,2) can pass the axis tests at n=4, so the assumption about the family matters.

**No persistent identities.** For n=4 the panels 3421, 4231 and 4312 have the same multiset of interior counts, but C(2,2) is 0, 1 and 0 respectively. If channels can no longer be paired with the original reports, later calibration cannot disambiguate this bag. This example assumes timing information was also discarded. The census separately groups histories retaining only the count and its arrival tick.

## D. Information with deadlines

All costs minimize the worst-case number of exact scalar reports. The completed archive recurrence chooses a threshold, separates surviving permutations by answer and adds one to the largest remaining optimal cost. Nonseparating choices are omitted. A singleton costs zero. observer.py exhausts the choices with memoization.

The live recurrence permits parallel light-speed requests, charges every purchased report, and uses each site at most once. A repeated query cannot add information. With fixed deterministic values there is no disadvantage in delaying dispatch to the last allowed instant. It preserves arrival time and can only increase the information used for selection. The state contains the candidate permutations, purchased reports still in flight and the current stage. First partition by replies now usable, then independently in each branch minimize over subsets of reports whose last dispatch is now. Charge subset size plus future cost and maximize over answer branches. If even all available and in-flight reports cannot distinguish the survivors, that state is infeasible.

For instant reaction at tick t, remote replies with maximum index t arrive first. A local (t,t) count can be queried next, then the other requests with minimum index t can be sent using its answer. With any positive reaction time below a tick, a reply arriving at t may inform a decision at t+1 but never one at t. The experiment permits reading the last batch for the final decision after arrival. lightcone.py re-executes the optimal purchases for every hidden permutation. Archive and live costs have different assumptions about whether the counts have already been collected.

**All positive reaction times.** Consider the branch with identity permutation. Fix a site (i,j) and let k=min(i,j). All responses available in time to influence dispatch there have maximum index strictly less than k. Two permutations can agree with the identity on positions 1 through k−1 and still use the adjacent swap witness from B, since both affected rows and columns start at or above k. These two permutations give all the same earlier replies as the identity. Both must therefore receive the same decision for this site. If it is skipped, no other count separates them, contradicting guaranteed recovery. Every site is forced along the identity branch. A fixed plan attains the bound. The conclusion holds for positive decision latency even beyond one tick if preplanned simultaneous dispatch remains possible and the reporting hardware itself stays instantaneous. Introducing transmission or detector delays, moving the grid or changing the prior requires a new analysis.

## E. A square, two forgotten diagonals

Take the closed nonnegative amplituhedron convention. A(n,k,m) is the set of row spans of CZ for C representing a nonnegative k-plane and Z an n by (k+m) matrix with positive ordered maximal minors. Strictly positive inputs form a subset. For k=1, m=2 use Z with rows (1,u,v) at the corners 00,10,11,01. All four ordered maximal minors equal one. Normalize the four input weights to sum to one. The image is the square. Every input over a fixed (u,v) is

    (1−u−v+z, u−z, z, v−z),   max(0,u+v−1) ≤ z ≤ min(u,v).

At the center the endpoints give the two diagonal pairs of the square. The alternative strictly positive weights (3,1,3,1)/8 and (1,3,1,3)/8 also have the same image. On a translated and scaled copy sitting on the four middle grid sites these diagonal supports realize the two causal alternatives of A. The point fixes averages, whereas the two-coordinate records in A fix full margins. They coincide in information for this two-level example only.

With orientation du ∧ dv the canonical form of the square has coefficient 1/[u v (1−u)(1−v)]. One triangulation gives

    1/[(1−u)v(u−v)] + 1/[u(1−v)(v−u)].

The other gives

    1/[uv(1−u−v)] + 1/[(1−u)(1−v)(u+v−1)].

Putting each over a common denominator cancels its diagonal pole. These are identities of rational forms away from individual poles. The resulting form is a property of the region. It is neither a normalized probability measure nor a record of which diagonal was used.

## F. Full two-dimensional fiber for A(7,2,4)

Index columns from 0 through 6. Set Zᵢ=(1,i,i²,i³,i⁴,i⁵). All ordered maximal minors are positive Vandermonde products. Start with the 2 by 7 matrix C₀ with rows (1,…,1) and (0,1,…,6). Its ordered minors are j−i>0. Let Y be the row span of C₀Z.

For any nonnegative input representing Y, the first two columns of CZ have positive determinant. Indeed it is the sum over i<j of the corresponding input minors times (j−i), with at least one positive term. Thus there is a unique orientation-preserving row change taking CZ to C₀Z. This gauge fixes the projected rows. The input differences must lie in the left kernel of Z, spanned by

    w = (1,−6,15,−20,15,−6,1).

The six vanishing moments and the sixth-power moment 720 are checked directly. Z has rank six. In this gauge every point of the closed fiber has rows 1+a w and i+b w, using i for the row of indices. Different pairs (a,b) represent different input planes because the gauge is unique. The 21 ordered minors are exactly

    Lᵢⱼ = j−i + (j wᵢ−i wⱼ) a + (wⱼ−wᵢ) b.

They must all be nonnegative. For square coordinates put

    D = 3−u−v
    a = [4(u+v)−5]/(60 D)
    b = 3a + (v−u)/(15 D).

The four image corners, in order 00,10,11,01, are

    (−1/36,−1/12), (−1/120,−7/120), (1/20,3/20), (−1/120,1/120).

D is positive on the square. Multiplication by D turns each minor into an affine function there. Exact evaluation at the corners gives nonnegative values for all 21. Every minor is strictly positive at some corner, hence strictly positive throughout the open square. In particular

    D L₁₂ = 14v/5           D L₄₅ = 14u/5
    D L₂₃ = 14(1−v)/3       D L₃₄ = 14(1−u)/3.

Conversely, throughout the allowed fiber,

    E = 5 L₄₅ + 3 L₃₄ = 5 L₁₂ + 3 L₂₃ = 8+120a
    u = 5 L₄₅/E             v = 5 L₁₂/E.

E cannot vanish because the four displayed facets cannot all vanish simultaneously. For example L₁₂+L₄₅=2+72a vanishing requires a=−1/36, inconsistent with E=0. These inverse coordinates belong to the square and direct substitution recovers a,b. The map is therefore a projective bijection on the full closed regions. It does not equip the fiber with a preferred time direction, metric or causal structure.

The Jacobian determinant of (a,b) with respect to (u,v) is 7/(450 D³). The ordinary canonical two-form of this quadrilateral in its planar chart has coefficient

    784 E / (L₁₂ L₄₅ L₂₃ L₃₄)

relative to da ∧ db. Substituting the displayed identities and Jacobian gives exactly the square coefficient from section E. This compares the canonical forms of two polygons. It is not an evaluation of the canonical form on the eight-dimensional amplituhedron, nor a claim about the particular fiber integration form used in scattering calculations.

**What has been forgotten?** Every function of the fixed output Y alone is constant across this fiber. A single extra scalar linear measurement on the gauged matrices has a nonzero direction along which it cannot distinguish nearby interior inputs. Two scalar records suffice. For each row, take the additional sixth-power moment, subtract the corresponding C₀ value and divide by 720. The results are a and b. This assumes access to the input in the specified gauge. Those quantities are not extractable from Y alone.

## G. Why four sides are special here

Perturb the second row of C₀ to yᵢ=i+δ when i=3 and yᵢ=i otherwise. For 0<δ<1 it is strictly increasing. The gauge argument still applies with this new reference plane. Its fiber has inequalities

    yⱼ−yᵢ + (yⱼ wᵢ−yᵢ wⱼ) a + (wⱼ−wᵢ) b ≥ 0.

The five supporting lines, indexed cyclically, are 12,34,01,23,45. Here an index pair such as 34 denotes the minor in columns 3 and 4. The exact certificate in fiber.py checks the following.

1. Intersect adjacent lines by a homogeneous cross product. Multiply the three coordinates by one common sign chosen at δ=1/2 to orient the denominator positively.
2. The signed denominator and the 21 signed homogeneous slacks each have degree at most two in δ. The slacks are three-row determinants whose third column is independent of δ. For each polynomial p, compute its quadratic Bernstein coefficients as p(0), 2p(1/2)−[p(0)+p(1)]/2, p(1). Their nonnegative weighted sum with weights (1−δ)², 2δ(1−δ), δ² is p(δ).
3. The five denominators have strictly positive coefficients. At each proposed vertex the two defining slacks vanish identically. Every other slack has nonnegative coefficients with at least one positive. The 110 triples thus certify feasibility and strict inequalities where needed on the entire open interval.

Each line contains two consecutive distinct vertices, with every other proposed vertex strictly on its inner side. Hence these five segments are precisely the edges of the convex hull of the vertices. Their inward half-planes intersect in that hull. The remaining inequalities hold throughout by convexity. This proves the pentagon claim. A nonsingular projective map defined on the closed square preserves its four edges. It cannot give a bijection of that kind onto this pentagon.

## Background

- [Witten lectures, causal diamonds](https://www.claymath.org/wp-content/uploads/2022/03/WittenLectures.pdf) for the spacetime definition.
- [Arkani-Hamed and Trnka, The Amplituhedron](https://arxiv.org/abs/1312.2007) and [Karp, Williams and Zhang, Decompositions of amplituhedra](https://arxiv.org/abs/1708.09525) for the positive map and conventions.
- [Arkani-Hamed, Bai and Lam, Positive Geometries and Canonical Forms](https://arxiv.org/abs/1703.04541) for canonical differential forms.
- [Triangulations and Canonical Forms of Amplituhedra](https://arxiv.org/abs/2010.07254) for prior work on the geometry of fibers, including the parameter regime n=k+m+1.
- [Arkani-Hamed, He, Salvatori and Thomas, Causal Diamonds, Cluster Polytopes and Scattering Amplitudes](https://arxiv.org/abs/1912.12948) for a related 1+1-dimensional causal construction in kinematic space. The paper concerns cluster polytopes and the ABHY associahedron. Our artificial counters and our particular projective correspondence are separate calculations.

The examples, bounds and certificates here are author-side computations. No priority assessment or independent proof review has been performed.
