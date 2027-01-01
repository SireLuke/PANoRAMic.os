# How many observers are needed to expose a contradiction?

[Construction](witness.py) · [Exact checks](witness.txt) · [Feasibility calculations](regions.py) · [Results](regions.txt)

## 1. A clock contributes a convex set

There are m≥3 shared, ordered event labels. Write their unknown times as 0=t₀<t₁<…<tₖ=1 with k=m−1. Fixing the endpoints removes the free common offset and positive scale. It supplies no duration or exact clock readings. Display j is compatible if some real offset aⱼ and positive rate bⱼ give

    |yⱼᵢ − aⱼ − bⱼ tᵢ| ≤ εⱼᵢ

at every measured label i. The bounds are supplied in display units. No distribution or independence assumption is used. The model allows any collection of errors within the stated intervals. A missing reading removes its inequality.

For fixed measured numbers write vⱼ=1/bⱼ>0 and wⱼ=−aⱼ/bⱼ. Equivalently,

    wⱼ + vⱼ(yⱼᵢ−εⱼᵢ) ≤ tᵢ ≤ wⱼ + vⱼ(yⱼᵢ+εⱼᵢ).

The inequalities in (t,vⱼ,wⱼ) are linear. Project them and the order constraints onto the m−2 free time coordinates. Each observer gives a convex set of possible timelines, and each can choose its own rate and offset. A joint fit is exactly a point of intersection.

**Bound.** If any finite collection is inconsistent, some subcollection of at most m−1 observers is inconsistent. Apply the finite [Helly theorem, Theorem 5.10](https://ti.inf.ethz.ch/ew/courses/Geo22/lecture/gca22-5.pdf) in dimension m−2. The finite version allows open constraints. If fewer than m−1 displays exist, take the entire collection. The bound is a worst-case witness size. It gives no majority rule, guarantee of uniqueness, or test of whether the assumed errors are correct.

## 2. Attaining the bound with complete displays

Choose any schedule 0=s₀<…<sₖ=1 and E>0 less than half the shortest gap. Use k displays with all labels. Start every row at s and make just the following changes.

| Display | Subtract E | Add E |
|---|---|---|
| i=1,…,k−1 | labels 0 and i+1 | label i |
| k | label 1 | labels 0 and k |

At tolerance E the baseline timeline with unit rates and zero offsets fits every row. Below E a predicted reading at a raised label must be strictly above baseline. One at a lowered label must be strictly below. For display i<k the affine prediction at tᵢ interpolates the predictions at 0 and tᵢ₊₁. This forces

    sᵢ < (tᵢ/tᵢ₊₁) sᵢ₊₁,   hence   tᵢ/sᵢ > tᵢ₊₁/sᵢ₊₁.

The chain implies t₁/s₁>tₖ/sₖ=1. The last display interpolates between predictions above 0 and 1 and requires t₁<s₁. This is impossible. At E the corresponding weak inequalities force t=s. The full panel has sharp threshold E and a unique timeline at that threshold.

### Every single deletion admits a common smaller budget

Delete display j, indexed from 1. Put h=E/(8k), δ=s₁h/4, and use tᵢ=sᵢ(1+h pᵢ). Take p₀=pₖ=0. For interior i take pᵢ=−i if i≤j<k, and k−i otherwise. In particular, deleting the closing display k uses the positive branch throughout.

The perturbation of each time is at most kh=E/8, so order is preserved. For each remaining i<k use the prediction

    Pᵢ(t) = −δ + sᵢ₊₁ t / tᵢ₊₁.

It undershoots baseline at its two lowered labels by δ. At i the excess over baseline is

    −δ + sᵢ h (pᵢ−pᵢ₊₁)/(1+h pᵢ₊₁) ≥ −δ + s₁ h/(1+kh) > δ,

because the possible break in the descending chain was deleted. At any label the absolute displacement from baseline is bounded by δ+2kh/(1−kh)<E/2. For the closing display, when present, use Pₖ(t)=t+δ. It raises the endpoints by δ and undershoots s₁ by s₁h−δ=3δ. Its baseline displacements are also below E/2. All rates are positive. Thus each changed label has residual at most E−δ, and each unchanged label has residual less than E/2.

Every proper subcollection is contained in one of these deletions. The same tolerance E−δ works for all of them, with potentially different timelines. This proves sharpness for every m≥3, including arbitrary nonuniform schedules. E−δ is a sufficient deletion budget. No claim is made that it is the smallest one.

## 3. The smallest example with a genuinely three-way contradiction

Multiply the k=3 regular construction with E=1/30 by 30 in display units.

| Display | Start | First | Second | End |
|---|---:|---:|---:|---:|
| A | −1 | 11 | 19 | 30 |
| B | −1 | 10 | 21 | 29 |
| C | 1 | 9 | 20 | 31 |

At ±.95 the pairwise interior-time witnesses are AB=(11/30,67/100), AC=(33/100,19/30) and BC=(33/100,209/300). The [exact offsets and rates](review.txt) verify every reading. A requires t₁>t₂/2, B requires t₂>2/3 and C requires t₁<1/3. They cannot all hold. Any single display could be the one outside its allowance. At ±1 the common point is (1/3,2/3).

## 4. Two independent computational formulations

For the four-label examples all adjacent reading bands are strictly separated. For one display and three labels i<j<l, the best vertical affine fit on those positions needs half the absolute residual of the middle reading above its chord. The chord weights have absolute sum two. Shifting the outer chord by half the residual in the middle direction attains the bound. Its rate is positive. With uniform display allowance ε the resulting inequalities are

    |(yⱼ−yᵢ)(tₗ−tᵢ) − (yₗ−yᵢ)(tⱼ−tᵢ)| ≤ 2 ε (tₗ−tᵢ).

They are linear in the unknown times. At fixed strictly ordered times each observation restricts a line's offset and slope to a strip in two dimensions. Helly in dimension two makes all triples sufficient for one line. Separated readings force positive slope. The closed initial order triangle used for clipping adds no boundary solutions here. If adjacent times coincide, choose a third point distinct from them. The displayed inequality would require overlap of their reading bands.

The rational clipping routine intersects all these half-planes. A second calculation uses numerical linear programming on the inverse displays from §1, without the triple reduction. Endpoint equations rule out zero inverse slope. The LP checks are numerical comparisons. The witnesses and contradiction above use exact arithmetic. All assumptions concern common event labels, order, affine behavior and stated error bars. A failure can also indicate mislabeled events, propagation effects or underestimated error.
