# The lying anchor · derivations and counterexamples

## 1 · What can move?

Work after the [036](../036/PROOFS.md) deadline in a connected bipartite graph. Its readings are sums X_i+X_j. Write s_i=+1 on the even class and −1 on the odd class. For the square grid this is (−1)^(row+column). Given consistent exact sums, choose any particular solution P. Every other solution is

    X_i = P_i + s_i θ.

Differences must flip sign along every edge. Connectivity propagates one choice throughout, and bipartiteness makes it consistent. For nonnegative readings of the field, intersect θ with the bounds X_i≥0. A boundary can force θ in special records. The uniform lower bounds below use interior fields.

Each of m anchor sources gives one extra scalar at a known site. At most f may report arbitrary values. The others obey one of three declared equations, with the same unknown b throughout a record.

| Calibration | Honest value at i | Residual after subtracting P_i |
|---|---|---|
| Fixed | X_i | s_i θ |
| Raw offset | X_i + b | s_i θ + b |
| Orientation-linked offset | X_i + s_i b | s_i (θ+b) |

The raw and orientation-linked models capture different places an offset can enter processing. The edge sums have separate calibration. Many independent instruments may occupy a site. Copies of one source share its fault. No probability law or independent sampling assumption is needed.

## 2 · The exact minimum

Two possible honest report vectors can be made identical by changing up to f entries of each iff they differ on at most 2f entries. Necessity follows by taking the union of their changed positions. For sufficiency split the disagreements into two sets of size at most f, and take one vector's entries on one set and the other's on the other. If fewer than 2f entries differ, overlapping honest sets are allowed.

**Fixed calibration.** Multiply each residual by its sign. Honest values equal θ. Distinct θ values change every honest coordinate. Thus m≥2f+1 is necessary and sufficient for uniform recovery. A strict majority gives θ whenever the data obey the model. A disagreement after recovery identifies a violated bound. A source that returned a compatible value need not be trustworthy in future.

**Raw offset.** There are two residual levels, c₊=b+θ and c₋=b−θ. Each can vary without changing the other. With at least 2f+1 anchors on each class the two majorities give θ=(c₊−c₋)/2 and b=(c₊+c₋)/2. If a class has at most 2f anchors, move just that residual level by a small amount. This changes θ but changes at most 2f honest entries. The construction above defeats uniform recovery. The minimum is 4f+2 readings, balanced between classes. At f=1 five can fail even with a global budget of just one faulty reading per world. If a known bound on b or a trusted reference is supplied, that is a different model.

**Orientation-linked offset.** For every feasible t, the change (θ,b) → (θ+t,b−t) leaves every permitted reading unchanged, even with zero faults. No number of these anchors ensures recovery. For example, alternating fields 12,8,… with b=0 and 8,12,… with b=4 have identical sums and identical raw anchor outputs. A fresh trusted scalar Σ a_i X_i fixes this ambiguity exactly iff Σ a_i s_i ≠ 0, provided θ had freedom to move. One sum between two even sites has coefficient 2. Measuring an even-odd sum again has coefficient zero. This presumes an independently calibrated route. The added pair is an extension to the instrument set.

**Recursion.** Two worlds with the same initial record and the same allowed responses on every next query give identical deterministic transcripts by induction on the query count. For randomized policies couple the random seeds. The distributions stay identical. This applies at every finite depth, including a stopping rule driven by the transcript. New calibrated measurements can violate the premise. An independent observer who can only reread the archive cannot. A calibration shared by several measurements need not be invisible. Invisibility here requires alignment with a direction the sum network cannot see.

## 3 · Exact feasible sets for one noisy archive

In [anchors.py](anchors.py) each edge error is bounded separately and each honest anchor has its own absolute error bound. All inputs use integer units, allowing rational inputs by common scaling. The fields and b are real. Enumerate sets of exactly f excluded anchors. Any smaller set can be padded without losing a feasible field. Each exclusion produces one convex set, possibly empty. Its projection onto a single site is an interval, point, unbounded interval or empty. Take their union. Intersect the feasible exclusion sets to identify the sources which must violate their bound. On an empty union report inconsistency and decline attribution.

Here is why the interval algorithm is exact. Represent each unknown x with nodes +x and −x, interchanged by a reflection r. A single zero node is its own reflection. A directed arrow u→v of weight c imposes p(v)−p(u)≤c. Include the arrow r(v)→r(u) of equal weight. A band y−e≤X_i+X_j≤y+e gives an arrow −j→+i of weight y+e and the reverse arrow of weight e−y, with both reflections. Anchor bands use zero or the appropriate signed copy of b in place of −j. Nonnegativity adds +i→−i of weight zero.

A negative directed cycle contradicts feasibility by summation. In its absence shortest paths from a free super-source give feasible potentials. Symmetrize any feasible potential by q(v)=[p(v)−p(r(v))]/2. Both terms before averaging, p and −p∘r, satisfy every arrow. The result is a legitimate assignment with opposite copies and zero fixed.

Let D denote directed shortest path cost. The tight upper bound for X_z is D(−z,+z)/2. Summing along the path proves the bound. Distances from −z attain it after symmetrization. To cover unreachable nodes, take the pointwise minimum of those distances and a sufficiently raised feasible super-source potential, leaving all finite distances unchanged. This minimum obeys each arrow. If +z is unreachable its potential may be raised arbitrarily this way. The tight lower bound is −D(+z,−z)/2 by the same argument. The code verifies every finite endpoint witness against the original inequalities.

Example with fixed calibration and exact sums of 20. After sign adjustment, three estimates of X₀ are 10, 11, 13, each accurate within one if honest. Ignore at most one. The surviving intersections give [10,11] ∪ {12}. The midpoint 11.5 is excluded even though the endpoints 11 and 12 occur. Taking a single enclosing interval would lose that fact.

## 4 · Sharp error before seeing a record

Fix a target z. The minimax radius is the smallest worst-case absolute error of any estimator over all admissible fields and reports. For a bounded record the midpoint of the extreme possible values minimizes that loss, even if the midpoint itself is impossible. Keep the feasible set separately. For the uniform radius, form an auxiliary graph as in section 3 with the following changes.

1. Delete min(2f,m) anchor responses. Keep all edge reports. Use each error bound as the weight of an undirected link with its reflection. All measurement centers are zero. Omit nonnegativity in this auxiliary problem.
2. Compute half the distance from −z to +z. A disconnected pair gives infinite radius.
3. Maximize over all deletion sets. This is the exact uniform radius.

**Upper bound.** Take two worlds producing one record. Their half-difference obeys every centered edge bound. Outside the union of faulty positions it also obeys the centered anchor bounds. The union has size at most 2f. Pad as necessary and apply section 3.

**Attainment.** Take an extremal centered solution (H,b) of one deletion problem or an arbitrarily large one if unbounded. Construct two fields M±H with offsets ±b and M large enough to make all field values nonnegative. Their common pair reports can be 2M, their retained anchor reports M. Split the deleted positions between the worlds in groups of at most f. At each deleted position use the honest prediction from the world required to be honest there. Both worlds fit a single record and differ at z by twice the claimed radius. No assumption of a fixed field cap is made.

For a raw bias the extra variable is an ordinary vertex receiving sum edges from the anchors. Passing along an edge changes the sign copy. A route connecting the two copies of z is precisely a closed walk of odd length in the augmented graph, starting at z. Its cost is the sum of error bounds with multiplicity. Thus a surviving odd cycle is the calibration test in this connected raw model. The odd walk can be distant from the target. For fixed calibration the ground node identifies both signs and the odd-cycle condition is unnecessary.

### Two formulas for the 036 networks

Let d denote graph distance with edge costs equal to the pair error bounds. Before deleting any anchors, form d(z,i)+η_i for every fixed-calibration anchor i with honest error η_i. The uniform radius is the (2f+1)-st smallest value, infinite if there are too few. Indeed the shortest route via ground costs twice the smallest remaining value. Removing the nearest 2f maximizes it. For three anchors and one fault the farthest of the three therefore matters.

For raw offset and common honest error η, consider a retained set after deletion. Let p and q be the distances from z to the nearest even and odd anchors respectively. Let c be the shortest distance between any retained even and odd anchors. With both classes present the centered radius is

    R = min( η + (p+q)/2,  2η + min(p,q) + c/2 ).

If a class is absent, R is infinite. To see the formula, put h_i=s_i H_i in the centered problem. Now |h_i−h_j|≤d(i,j) and |h_i+s_i b|≤η at retained anchors. Compatibility requires |b|≤η+c/2 by comparing opposite classes. For any b in this range the upper envelope

    h(v) = min over retained i of [η−s_i b+d(i,v)]

is Lipschitz and satisfies the lower anchor limits by that same bound. It attains the largest possible h(z). Maximize min(η+p−b,η+q+b) by clamping (p−q)/2 to the allowed b interval. This yields the displayed expression. Reflection of all centered variables handles either sign of the target. Maximize R over deletion sets for the fault guarantee.

## 5 · A distant calibration pair

Use an 8 by 8 nearest-neighbor network with pair errors at most 1. Every sum reads 20. Anchors share an unknown raw offset, with no other error and no faults. All anchors read 10.

Start with anchors at z=(0,0) and (7,6), thirteen steps apart. Repeated subtraction along a shortest path determines their sum within 13. Comparing with the two anchor readings bounds b within 13/2. Add a third anchor at (7,7). The last two anchors now share a directly observed edge. Its single error bounds 2b within one, giving |b|≤1/2. Since X_z=10−b, this improvement propagates without accumulating thirteen more errors.

For the first pair take H(i,j)=(−1)^(i+j)[13/2−min(i+j,13)]. Both anchor values of H are 13/2. For the triplet take H=1/2 everywhere. In each case use X=10±H and offset equal to the opposite of the signed perturbation at z. [remote.py](remote.py) checks all 112 edges in each of the four fields. Convexity fills the intervals. The factor thirteen concerns these particular records with common offset and no faults. It is separate from the one-fault theorem.

## 6 · Why the best triplet moves to the corners

Suppose n=2^k, k≥1, all edge error bounds are one, the three calibrated anchors occupy distinct sites, honest anchor error is zero, and one anchor may fail. Require a guarantee over every target. By section 4 the worst radius is the maximum of the three anchor eccentricities, where eccentricity means greatest graph distance to another site.

Both grids are Cartesian products of two identical line graphs. Each edge changes just one coordinate. Distances add by projecting a path to each line and concatenating optimal line paths. Eccentricities also add since the two farthest coordinates may be selected independently.

On a local line, eccentricity is max(i,n−1−i), minimized precisely at the middle two sites with value n/2. On the nested line, the two halves are linked by the single edge between 0 and n−1. The endpoints have eccentricity k by induction, starting with two sites. Each can reach the opposite half's farthest site in one step plus k−1, while its own half costs at most k−1. Every other site must first travel a positive distance to its own half's outer endpoint before making that same crossing. Its eccentricity is strictly larger.

The local grid therefore has four central minimizers of eccentricity n. The nested grid has four corner minimizers of eccentricity 2k. In either case precisely four distinct unordered triplets attain the optimum, by choosing any three of the four minimizers. For n=2 both sets coincide. This is a full-deadline result. At an earlier time some corners need not be available.
