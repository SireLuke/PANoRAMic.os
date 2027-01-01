# Which reading should the mirror ask for?

## Problem

Use [022](../022/PROOFS.md) unchanged for one target. An action chooses (a,b,m), with a,b ∈ {−1,1} and mode m ∈ {0,1}. Its requested sign is r=a when m=0 and r=ab when m=1. In a good round the three-origin pilot reports the actual sign s correctly and the target returns

    y = c(a,b) + d m + s θ + e,     |e| ≤ ε.

The four command offsets, the shared mode offset and θ are unrestricted stable reals. At most h good rounds have s≠r. At most one further round may corrupt the entire record, including its pilot. The command log is reliable. ε>0 and h≥0 integer are known. A pilot erasure counts as a mismatch. We ask for a point estimate of θ within ε on every admissible history. The cost is worst-case visits. No random failures or probabilistic prior are assumed.

**Claim.** The minimum for deterministic adaptive policies that see both pilot and target readings is **9+h**. For policies that choose and stop using pilot information alone it is **12+h**. The fixed minimum is **12+4h** from 022. The distinction concerns scheduling. All three estimators can use the target values. Extra costs of taps and time to switch are excluded.

## The target-aware rule

Use the four cells with b=−1. Orient a matching report by multiplying y by r. Its nominal mean is

    x(a,m) = r [c(a,−1) + d m] + θ.

The four x values sum to 4θ. Conversely any four values occur. Set θ to their mean, c(a,−1)=a[x(a,0)−θ] and d=a[2θ−x(a,0)−x(a,1)]. Both choices of a yield the same d. A good mismatch in a cell has oriented mean x−2θ.

Ask the least filled cell for a match until each has two matches. Save every disagreement separately. If h+1 mismatches have been observed, the bad round is among them. In this case one match per cell suffices. More mismatches violate the model.

For the retained matches, try omitting no row or one row if still permitted. Within each cell the feasible interval for x is [maximum−ε, minimum+ε]. Reject empty intersections. Average the four lower and upper endpoints separately. Keep the union over omissions, including gaps. This is exact for the retained matches with that remaining budget. It can be wider than the full feasible set because the values of mismatches are set aside. If the union spans at most 2ε, return the midpoint of its extremes.

Otherwise request one further match in the cell of largest pair spread. Why does this suffice? Compare any two possible worlds.

- If each cell has a match trusted by both, the two x values in each cell differ by at most 2ε. Averaging gives separation at most 2ε in θ.
- Otherwise a two-match cell i has no common trusted reading. Each world must have spent its only omission on a different visit there. Its possible means differ by at most 2ε plus the original spread Rᵢ. In the repeated cell j all readings are then trusted in both worlds, so its separation is at most 2ε−Rⱼ. The three-match cell cannot be i. Since Rⱼ≥Rᵢ, the total separation is at most 8ε across four cells. If a spread exceeds 2ε the corresponding all-trusted case cannot arise.

The rule needs at most nine matches and h ordinary misses. If the extra bad round also misses, the rule stops by eight matches and h+1 misses. Thus it always finishes by **9+h** visits. The midpoint guarantee applies even if that midpoint lies in a gap. The interval union is the appropriate object for sign or exclusion questions.

## Why no shorter deterministic rule works

Scale to ε=1. Give the policy seven visits with all requests satisfied and y=0. Among the four b=−1 cells choose one, J, requested at most once. In the next h+1 visits flip the first h requests to J, if made. All other deliveries match. Keep reporting y=0 except on a second matching visit to J, when report y=2r. That second match, if it occurs, must be the last visit. The replies depend only on past choices and the current request.

Two stable worlds fit this same transcript. In A set xⱼ=3 and the other three x values to 1. In B all four are −1. Then θ is 3/2 and −1 respectively. The construction above supplies c and d. For b=+1 use c(a,+1)=−aθ−d/2, so the two mode means are ±d/2 with magnitude at most 1. Check the reports.

- Outside J every matching mean lies within one of zero. On flipped visits to J the oriented means are 0 and 1. Both can report zero.
- A can reject the first matching zero in J as bad. B can reject the second matching report if it occurs. The second oriented report 2 is within one of A's 3. If only one or neither occurs, fewer omissions suffice.

The chosen worlds can be specified after seeing the deterministic prefix since both realize it. Raw pilot pulses can also be identical across worlds. The response gap 5/2 exceeds 2. No estimate can meet both error requirements by visit 8+h. Earlier stopping cannot help because the same prefix admits both continuations. This argument covers all eight actions, including b=+1, and any choices driven by past target readings.

## Why a pilot-only controller needs more

Use eleven nominal visits to the controller. It never sees y for planning. A cell J has at most two visits. Flip all requests to J in the remaining h visits. Use the same two worlds, with zero and then 2r on the first and second matching visits to J. Those earlier y values can be assigned after choosing J because the controller ignored them. This gives a common transcript through 11+h. The balanced rule in 022 supplies the upper bound 12+h. The same argument with 4(2f+1)−1 nominal visits, up to 2f matched visits to J and a split of those visits between two worlds also gives the pilot-only minimum 4(2f+1)+h for general f. The target-aware theorem above is restricted to f=1.

## Boundary

The result assumes the origin and error budgets from 022, a stable mode offset and one named target. A single decision to revisit a cell need not protect all 24 targets simultaneously. It also cannot resolve an artifact that follows s exactly. In that larger model, (θ,artifact) and (θ+q,artifact−q) agree for every possible action, so no adaptive transcript can bound θ without further restrictions.
