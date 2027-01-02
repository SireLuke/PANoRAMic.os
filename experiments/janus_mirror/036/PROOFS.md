# The fractured diamond · derivations

All claims refer to the specified measurement rules. Numerical tables check instances. The arguments for general sizes follow here.

## 1 · Causal access

In flat 1+1 spacetime take u=t+x, v=t−x. A future-directed causal step increases both coordinates weakly. The central worldline is (u,v)=(t,t). Between (0,0) and (1,1) place n² sites at ((i+1)/n,(j+1)/n), with 0≤i,j<n. Each subrectangle is itself a closed causal diamond. For the tilings assign sites on boundaries to the block ending there, using intervals open on the lower end.

A pair report uses two sites on the same row or column. Its earlier endpoint sends its reading along a null segment to the later endpoint, which adds the second reading and relays only the sum. The observer at the center first receives it at t=max(u,v) of the later endpoint. We stipulate immediate forwarding, no congestion, known pair identities and no access to raw values except a named anchor. The origin can prearrange all probes. This limits the archive even for events on the central line.

At t=h/n, h=0,…,n, the nearest-neighbor graph contains a connected h by h square for h≥1 and n²−h² isolated sites. Adding nested reports cannot reach outside that square by this deadline. Nested reports alone can have a disconnected prefix. At h=0 there are no reports.

## 2 · Exactly what a forgotten question needs

Write s(i,j)=(−1)^(i+j). All permitted edges have odd length. Two fields give equal noiseless edge sums precisely when their difference has the form

    ΔX(v) = c_C s(v)     for v in component C.

Indeed a difference must change sign at each step and this expression satisfies every edge. An isolated site is a component. An exact site reading pins its component's coefficient to zero. Thus the linear nullity is the number of unpinned components. With the local reports at deadline h≥1 this is n²−h²+1, reduced by one with an anchor at (0,0). At h=0 it is n². Positive interior fields admit small moves along each free direction. Nonnegativity at the boundary can eliminate moves in particular records.

A linear question Σ f(v) X(v) has the same answer for all compatible fields for every feasible record iff Σ_{v in C} f(v) s(v)=0 on each unpinned component. Necessity follows by varying one coefficient around a positive constant field. For binary inputs use the two opposite checkerboards on that component with everything else fixed. Sufficiency follows by substitution. A sum over a contiguous rectangle in the connected full graph is therefore recoverable iff at least one side has even cardinality. An exact odd by odd total also fixes the final free coefficient. There are 20 odd-length intervals in 8 positions, so 400 of 36² rectangular questions can fail.

For binary records of all ones each connected component admits exactly two checkerboard orientations. With general binary inputs and exact sums, try both root bits, propagate by subtraction, check every edge and every anchor, then combine component totals by set addition. This proves completeness of observer.py on the declared domain. Empty support indicates inconsistency. A missing integer between feasible totals is never filled in by interpolation.

## 3 · The two schedules

Let n=2^k, k≥1. Local reports connect all consecutive sites on every line. Nested reports use every aligned dyadic interval of 2^l sites, l=1,…,k, on each line. Report only the two endpoints' sum for each interval. Equivalently every square at level l takes the endpoint sums along every parallel cross section in both directions. Report counts agree exactly,

    local   2n(n−1)
    nested  2n Σ_{l=1}^k n/2^l = 2n(n−1).

At depth l, the aligned one-dimensional blocks are connected by induction. Each new endpoint edge joins the two previously connected halves. In two dimensions we have the Cartesian product, so (n/2^l)² components remain. Before step l+1 each block can choose its own checkerboard orientation. At full depth both schedules leave exactly one free coefficient. Adding the local edges preserves it. So do any further sums between opposite parities. A same-parity pair, if permitted, would fix it.

## 4 · Sharp worst-case error

Take nonnegative real values, one exact anchor at the corner (0,0), and arbitrary simultaneous errors |e_uv|≤ε w_uv, w_uv>0 on a connected graph. Let d(v) be shortest weighted distance from the anchor. Repeated subtraction on a shortest path estimates X(v) within ε d(v). No method can uniformly improve that radius over this model. Set M≥ε max d, take the same anchor value M, and define

    X±(v)=M ± ε s(v) d(v).

Every report can read 2M for both fields, since |d(u)−d(v)|≤w_uv on an edge. The two answers at v differ by 2ε d(v). This proves minimax sharpness, including for a simultaneous maximum norm. It is a worst case over admissible fields and records. A particular record, a prescribed low anchor level, or stochastic error assumptions can give a smaller radius.

### Equal error per report

Local distance from the corner is i+j. For nested reports put G(i)=i XOR (i shifted right by one), g(i)=the number of ones in G(i). A nested edge changes a suffix of l identical bits from all zero to all one or vice versa. This toggles just bit l−1 of G. A nearest-neighbor increment also complements a suffix, hence changes one Gray bit. Both designs thus respect the lower bound g(i)+g(j).

For nonzero i take its longest constant trailing run. Complement that suffix via the corresponding aligned edge. Its top bit differs from the preceding bit, with a virtual leading zero when the whole word is ones. This clears one set Gray bit and leaves the rest unchanged. Repeat to reach zero. Applying this on both axes shows that nested distance, even with all local edges added, equals g(i)+g(j). Gray words run over all k-bit words because one can reconstruct bits from the top down. The worst corner distance is exactly 2k. For any chosen anchor there exists a site with both Gray words complemented, so no single anchor improves the nested worst case. For local reports the best central anchor instead gives radius nε, by adding the farthest endpoint distance on each axis.

### Error proportional to span in grid steps

Let w_uv equal edge length in steps. Every path costs at least the Manhattan distance. The union with all local edges attains this lower bound. For nested edges alone the two halves of each one-dimensional block are connected by just one edge, joining the outer endpoints. From the left endpoint, the farthest site in the opposite half is reached by that edge and the farthest route inside a reflected half. Thus R(1)=0, R(n)=n−1+R(n/2)=2n−k−2. The 2D worst distance is 2R(n). This is why equal counts alone do not imply equal experimental cost. If error is per unit physical null-coordinate length, divide both span-based radii by n.

## 5 · A geometric probe that misses an edge

Use the [035 gauged planar fiber](../035/PROOFS.md) of the A(7,2,4) map. The two reference rows are all ones and y_i=i+δ·1[i=3], 0≤δ<1. Add a and b times w=(1,−6,15,−20,15,−6,1) respectively. Its moments of degrees 0 through 5 vanish. Thus within each slice all lifts give the same six moments per row. The output can vary between slices. In these coordinates the feasible polygon is cut out by the 21 minors

    L_ij = y_j−y_i + (y_j w_i−y_i w_j)a + (w_j−w_i)b ≥ 0,  i<j.

The 035 certificate establishes four edges at zero and five for 0<δ<1. We rerun its 110 Bernstein checks. A support probe returns the maximum of a specified linear functional over the entire feasible polygon. This assumes access to an optimization oracle or to the input model. It does not describe a physical detector reading an unknown individual lift.

Set H=7b−a. Three slacks are

    L_01 = 1−H
    L_23 = 1+δ+(80+15δ)a−5H
    L_34 = 1−δ−(120+15δ)a+5H.

The endpoints on H=1 have a-coordinates

    l=(4−δ)/(80+15δ),   r=(6−δ)/(120+15δ).

They are feasible by the adjacent-vertex certificate in 035 for positive δ and by direct substitution at zero. Therefore max H stays exactly 1 as its maximizing set grows from a point to a segment. L_23 bounds H−a above by an increasing affine function of H. L_34 does the same for H+a. Both bounds are attained at H=1, giving

    max(H−a)=1−l,    max(H+a)=1+r.
    W=max(H−a)+max(H+a)−2 = r−l = 14δ/[15(δ+8)(3δ+16)].

This is width in the a coordinate. Its derivative has the sign of 128−3δ². One calibrated tilt already distinguishes δ from zero within this family, because l decreases strictly. Two tilts give W directly. Repeating the normal probe alone cannot do so. Each fixed fiber contains an open patch near a=b=0, hence one scalar linear measurement of an unknown lift leaves a line locally. Two independent linear measurements suffice in both shapes. The extra side changes the exposed set without changing this dimension requirement.

## 6 · Joining the experiments

Stipulate a separate δ_v at each site, X(v)=W(δ_v). A device computes widths exactly before pair sums acquire error. The question at a non-anchor site z is restricted to two alternatives, X(z)=0 or X(z)=W>0. Other sites may take any width in [0,W], with the common trusted anchor at W/2 for the sharpness example. This interval is attainable by continuity. For D=d(z) with unit weights the alternatives are uniformly distinguishable when W>2εD by section 4. Conversely use

    X±(v)=W/2 ± s(z)s(v) min(d(v),D) W/(2D).

Both fields stay in range and agree at the anchor. One gives zero at z and the other W. Clipping is 1-Lipschitz, so both permit the same report W on every edge at ε≥W/(2D), including equality. This is an exact threshold for guaranteed discrimination under the stipulated freedoms. For arbitrary positive δ approaching zero, no fixed positive error gives uniform discrimination. Shared δ across sites or extra raw access changes the problem.

## 7 · An empty region or an insensitive instrument?

On sites 2,…,5 along each axis, compare zero signal with unit gain against unit signal with zero gain. Elsewhere use unit signal and gain. All recorded products agree. Any subsequent computation on those readings alone agrees, including an anchor outside the region or a known pulse added downstream of the gain. A unit test pulse at (3,3) upstream of the gain changes incident sums by one in only the first case, provided the injection path and gain stability are trusted. This distinguishes the two specified hypotheses. A general unknown detector or spacetime boundary is outside that conclusion.
