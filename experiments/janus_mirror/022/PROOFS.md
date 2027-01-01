# The mirror as an observer · Conditional results

[Report](README.md) · [Implementation](mirror.py) · [Delivery census](census.py) · [Feedback](budget.py)

## 1 · What the mirror measures

In each round two separately commanded elements A and B have signs a,b ∈ {−1,+1}. Mode m is 1 for live and 0 for a bypass of B. B still receives its electrical command. The requested net sign is a b in live mode and a in bypass. The transformation on a test input z is z ↦ s z with actual net sign s ∈ {−1,+1}. Only this net effect is measured. Even ideal observations cannot determine which of two serial elements failed from the product alone.

The mirror carries a differential readout M. Two additional taps U and V independently measure the same transition. Each sends input and output readings of two labeled pulses of opposite polarity. At a good origin these four values are

    u + p r,   u − p r,   v + q r s,   v − q r s

plus individual errors of magnitude ≤ η. Here u and v are arbitrary offsets stable within the pulse pair. Gains p,q are positive, and r is an unknown common orientation ±1 for this origin. When η < min(p,q), the product of the two within-pair differences has sign s. Offsets and r cancel. A zero product counts as an abstention. The strict boundary matters. With unit gains and unit noise, the two input values can both read u and both outputs v under either sign.

A majority of 2g+1 separate origins recovers s with g arbitrary origin faults per good round. With at most 2g origins a split into two sets of size at most g can be explained by either sign, even with perfect good pulses. This is a worst-case origin count for binary witnesses of unknown reliability. Copying a witness to arbitrary depth leaves these two explanations intact. The example uses g=1. A bad origin may change between rounds. No statistical independence is used. Three different labels alone give no fault-separation guarantee.

All good origins must see the same transformation as the targets, with consistent input and output orientation. Replace s by −s and reverse every output tap's relative polarity. Every pulse remains identical. Negating the target coefficient too preserves the target readings. A pilot path that diverges from the target can give a similar ambiguity. These are explicit failures beyond the assumptions. Self-observation certifies neither its own wiring nor physical causation.

## 2 · One target, then many

Set j=(a,b). For each target assume

    y = cⱼ + d m + θ s + e,     |e| ≤ ε.

The four command offsets cⱼ can include any stable command interaction, including a b. A single extra offset d covers mode pickup. θ is the target's net signed response. Values can differ across targets. Up to f entire rounds may replace all measured channels including the pilot log. IDs and commanded settings remain correct. A good round can also deliver an unintended sign. Unless specified, no limit on those delivery changes is used by the decoder. For the schedule guarantees ε>0. At ε=0 all finite error radii become zero.

The sign decoder reduces each pulse log to a majority sign or an erasure. An erasure consumes a bad round in the subsequent fit. Exact feasibility below refers to these reduced data. It does not establish that every raw pilot amplitude is compatible with a specified analog instrument.

### Exact projection for a proposed good subset

For a proposed θ, subtract θs. Within each setting and mode, the adjusted readings must have range at most 2ε. This is necessary and sufficient for an interval of possible levels. To use a single d across settings, form every within-setting live-minus-bypass pair. Write Y for its observed difference and 2k for its sign difference. Each pair requires

    |Y − 2k θ − d| ≤ 2ε.

The possible d values are precisely the intersection of those intervals once the within-cell tests hold. Indeed, in each setting the live level interval minus the bypass level interval gives exactly these constraints. A missing mode leaves d free in that setting. Intervals on a line intersect if every pair intersects. Thus enforce

    |(Y − Y′) − 2(k − k′) θ| ≤ 4ε

alongside the within-cell tests. All are scalar interval constraints in θ. For fixed d the level intervals now supply each cⱼ. This proves sufficiency as well as necessity.

Try each omission of exactly f rows, which covers fewer faults by padding. Retain the union, including any gaps. With multiple targets first intersect the lists of feasible omission sets across targets. For a fixed omission the remaining parameters are independent between targets. Projecting each target over those shared omissions is therefore exact. Mixing endpoints across targets need not be jointly feasible. The code keeps the omission list. An empty set signals incompatible assumptions. An unbounded set permits no finite point guarantee.

## 3 · Sharp error radii

For a fixed clean sign table, define the radius as the least worst-case absolute error in θ. Other coefficients are unrestricted. In units of ε the radius is

1. **One** if a setting-mode cell contains both signs. Half the difference cancels everything else.
2. Otherwise every occupied cell has one sign. Collect k=(s_live−s_bypass)/2 for every setting having both modes. The radius is **one** for both extremes −1 and +1, **two** for exactly two adjacent k values, and **unbounded** for zero or one distinct value.

For the upper bound subtract the Y values at the extreme k values and divide by twice their separation. For sharpness, take ε=1 and make the entire reported array zero. θ=±1 with zero nuisance terms always fits. In homogeneous cells choose d=−(min k+max k)θ. Each within-setting difference of ideal levels then has magnitude at most (max k−min k)|θ|. Center each pair about zero with cⱼ and set singleton levels to zero. Thus θ=±2 fits for adjacent k values, and arbitrary θ fits for one k or no pairs. Scaling gives the stated bounds.

### Whole-round replacements

For a given reported binary sign table the robust radius is the largest clean radius remaining after any 2f deletions. If 2f reaches the table length there is no finite guarantee. For the upper bound, any two explanations share all but at most 2f good rows, where their signs must agree. Their θ values differ by at most twice the clean radius there. The midpoint of the outer endpoints gives the guarantee even with disconnected feasible sets. Use the reported table here. A misleading bad log can change its deletion margins. Do not substitute an unseen true sign table. Erasures require omission, so filling them arbitrarily gives a conservative bound or one can first remove them and reduce f accordingly.

For sharpness use the twins above on a worst remaining subset. Extend the same parameters to all deleted rows. Split those rows between the two worlds, at most f each. Report one world's ideal data on one part and the other's on the rest. Each declares the other part bad. Both can supply the same sign log. Extra targets with identical zero parameters cannot prevent this ambiguity. This argument needs no assumption that the two worlds blame the same rows.

The census computes the minimum deletions to lose precision or lose boundedness. To force all surviving k values into a set K, each setting must be homogeneous within modes. Keep the largest single sign cell, or one sign per mode whose difference gives a k in K, whichever retains more rows. Sum deletion costs across independent settings. Minimize over adjacent pairs K for loss of precision, or singleton K for loss of boundedness. Compare the result to 2f. See [checks](census.txt).

## 4 · Fixed schedules

Under requested delivery each command pair has a fixed k. Settings (−,−) and (+,−) give +1 and −1 respectively. Both b=+1 settings give zero. In each setting count the smaller of the two mode counts. Sum those counts by k to obtain C₋, C₀, C₊. Each is the minimum number of deletions required to remove that k. Write n=2f+1.

A finite bound requires the sum of the two smallest capacities to be at least n. Adding the three pair inequalities gives total capacity at least ceil(3n/2)=3f+2. Capacities f,f+1,f+1 attain this with equal mode counts in each used setting. Each unit costs two rounds. The minimum is **6f+4**. Sharp radius ε requires C₋ and C₊ both at least n, costing **4n** rounds. These minima allow some command pairs to be absent.

Now allow at most h good rounds to deliver the opposite of the request. A sharp fixed schedule needs and suffices to have at least n+h visits to each of the four cells at b=−1. For sufficiency, any two budget-compatible explanations share all except at most 2f good rows. Among the shared rows at most h signs differ from the request. All four nominal cells therefore remain represented by correct deliveries. When applying this guarantee, restrict candidates to those with at most h mismatches on their good rows. Pass h to mirror.decode for this restriction. The unrestricted CSV reader can return a wider set. For necessity, suppose one such cell has at most 2f+h visits. Flip up to h of its visits and delete the remaining visits of that cell, at most 2f. Flipped visits agree with the opposite mode in the same setting. The remaining homogeneous settings lack one extreme. The two-world lower bound applies, with identical sign changes in both worlds, within each budget. Thus the sharp fixed minimum is **4(n+h)**.

## 5 · Feedback from the observing mirror

A hit means majority sign equals requested sign. It may still be a corrupt row. A mismatch includes an erasure. Good mismatches cost one of h delivery changes. All remaining mismatches must consume bad rounds. Decisions use only the pilot reports and requests. The target values stay hidden from scheduling.

**First rule.** Collect n hits in each of the four b=−1 cells, retrying misses. Finish by 4n+h+f because at most h+f misses are possible. Fit the hits with up to f omissions. The complete log is retained.

**Balanced rule.** Always visit a cell with fewest hits, breaking ties by the filed order. After M misses, at most

    F = f − max(0, M−h)

bad rounds remain among the hits. If F<0 reject the model. If every cell has at least 2F+1 hits, stop and fit hits with F omissions. Any two surviving histories share both extreme contrasts. The error radius is at most ε.

By round 4n+h, if M≤h, at least 4n hits have accumulated. Otherwise let u=M−h>0. At least 4n−u hits have accumulated and the smallest cell has at least floor((4n−u)/4)=n−ceil(u/4) ≥ n−2u=2F+1 hits. Thus the balanced rule finishes by **4n+h** under the model. An all-zero target record with θ=±ε and identical pilot traces still forces error ε. This proves sharp precision. We have no matching lower bound on adaptive round count.

For f=1,h=2 the fixed minimum is 20. The first rule needs at most 15. The balanced rule needs at most 14. The stop counts use padded scripts, so multiple scripts may share one observed prefix. If h is understated, excess mismatches may be incorrectly attributed to corruption. The second rule must not be used without that budget. Neither rule establishes a causal interpretation for θ.
