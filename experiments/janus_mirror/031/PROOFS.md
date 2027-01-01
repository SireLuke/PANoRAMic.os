# JANUS 031 · What the measurements determine

## 1 · An untrusted reset on the 030 ring

Use the archived schedules starting in phase 0 with bit 0. The display is q+b modulo n. M advances phase at displayed site g. For phase bit r, X moves q by 1−2r in the body model. In the reader model X moves q by 1 and b by −2r. S resets phase if its target set includes the phase owner. Hence the pair (display, phase) follows the same recursion for any two models with the same reset hit flag. Induction gives identical observations forever, even if commands depend on previous displays.

For opposite flags and first 1 at zero-based index k, do g forward steps, k advances, S and X. This separates the two displays on these rings. Reaching the gate needs g steps, reaching a 1 needs at least k advances, and a reset and an exposing X are both necessary. This gives the shortest length g+k+2. With all bits zero no separation is possible. The paired-state breadth-first search in reset.py tests all 28 pairs per row until disagreement or exhaustion.

## 2 · A different model with serial probes

Write tᵢ=x₀+bᵢ for initial display i, d for drift, aⱼ for common probe kick and Lᵢⱼ for the private shift. Each column of L has at most one nonzero entry. Define Kᵢⱼ=d+aⱼ+Lᵢⱼ. At each probe i, counts refer to the prefix strictly before the reading. With w waits and counts nⱼ the exact reading is

    y = tᵢ + Σⱼ nⱼ Kᵢⱼ + w d.

This gives a design matrix H on 13 ambient coordinates (three blocks of an intercept and three slopes, then drift). The common kick equals medianᵢ Kᵢⱼ − d. Neither x₀ nor the absolute private offsets are unique. A wait is our baseline. If it also kicks, all effects are relative to it.

**Upper bounds.** Exact elimination in scan.py certifies rank 13 on the short tape and after deleting any two rows on the long tape. Two explanations with at most one damaged reading coincide outside their two exceptional positions, hence must agree everywhere on the parameters. Trying each single deletion and checking all residuals recovers the unique vector. For a reset with added common kick ρ, compare the predicted endpoint of the first scan with the starting displays of the second. Subtract the usual drift. At least two differences equal ρ if at most one offset was rewritten.

**Difference lemma.** Every ambient difference z can be realized by two admissible parameter vectors. Choose an index i to be unaffected in both models. In each slope column put common values zᵢⱼ and 0 respectively. For one of the two other rows put its residual zₖⱼ−zᵢⱼ into the first model, and for the remaining row put the negative of its residual into the second. Set intercept and drift differences freely. Thus the kick difference in column j is zᵢⱼ−z_d. We may select i to expose any discrepancy of a slope from the drift difference.

**Fixed-schedule lower bounds.** Without waits, changing d and subtracting the same amount from every kick is invisible. With at most 12 clean readings pad to 12 probes if needed. If a reader is missing, changing just one of its slopes is invisible and the lemma applies. Otherwise H has a nonzero kernel vector. If every slope difference equalled the drift difference, each row equation would be an intercept difference plus elapsed ticks times z_d. A repeated reader forces z_d=0. Every reader is present, forcing all intercept differences to vanish as well. This contradicts nonzero kernel. Thus two legal observations coincide with different kicks.

With one wrong reading, fewer than 18 probes give some reader at most five visits. Delete up to two of those visits to leave at most three equations on its four local parameters. Take a nonzero local kernel direction with a nonzero slope, setting drift difference to zero. If no local rows survive, choose any local slope. By the lemma two models now differ on a kick and on at most two reports. Copy one disputed entry from each to form a transcript within one substitution of both. Thus at least 18 reports and one wait are necessary.

## 3 · Sharp error radii on the specific 19-tick schedule

For two explanations of one record, omit the union of their gross-error positions and pad the omissions to two. Remaining predictions differ by at most 2ε. In a given column both worlds have at least one common unaffected reader i. Its difference in Kᵢⱼ−d is exactly the kick difference. Scale the parameter difference by 1/(2ε) for ε positive.

A linear combination of remaining rows giving the target bounds its scaled difference by the sum of absolute weights. Invert any nonsingular five local rows including the wait column to obtain such a formula, or obtain a drift estimate with least absolute weight sum D among all available five-row inversions. If v extracts Kᵢⱼ from four local rows after drift removal, its combined cost is at most

    ||v||₁ + |1 + v · w| D.

Take the smallest available bound, then the maximum over omissions and unaffected reader for each kick. The program checks 153 × 3 × 3 cases using fractions. The resulting scalar radii per ε are 74/3, 93/4, 104/3. Half the range of each feasible scalar is attainable as a worst-case error bound by using its midpoint. The three midpoints need not form a jointly feasible world.

For sharpness, sensitivity.py includes three proposed directions from numerical optimization. Only rational verification is needed. For each z it checks |Hz|≤1 outside the selected omissions and splits 2z into two legal worlds. Give both the midpoint transcript on the retained rows. Use one world's exact reading on the first omitted row and the other's on the second. Each world now needs at most one arbitrary error, and the separation is exactly twice the stated radius at ε=1. Scaling proves sharpness. This proves scalar minimax bounds for the given schedule. It does not optimize the schedule for noise.

## 4 · A small language of experiments

Let F(h) be the three endpoint readings after command string h. Work over rational formal sums of strings, with left-to-right concatenation, empty word I and Δu=u−I. Extend F linearly. For a proposed expression P use the 300 coordinates F(l P r) with l,r empty or single letters. Keep independent signatures by elimination, try their right products with each Δu, and reduce dependent candidates to the basis. This process terminates since at most 300 independent signatures can occur. Use u=I+Δu to evaluate ordinary strings. Each basis dimension here measures independence of context signatures.

**Training access.** Each query starts from (x,α,β,γ)=(11,3,−5,9). Read out x plus each of the three offsets. Every command increases x by 3. Commands a,b,c additionally move x by 4,−2,0 respectively and the corresponding offset by 7,−6,5. Commands d,g,h clear the corresponding offset and move x by an extra 7,0,−4. Command i idles. The plain device has no further effects. The echo device adds α to β under e and β to γ under f.

**External check of the rules.** Finite context agreement alone need not persist. For each reduction compare both sides on homogeneous states (1,x,α,β,γ) at the origin of the four variables and their four unit vectors. Each command is affine, hence these equalities make each reduction a true operator identity. Repeated right multiplication proves all-word correctness on those simulators. The delayed exception in language.py shows exactly where induction would fail for an unrestricted apparatus.

**A notation for using the result.** Define [u,v]ᵢ(h)=Fᵢ(h u v)−Fᵢ(h v u). The learner chose G10=Δe Δf on the echo device. Applying e then f contributes an extra α to γ. Reversing the order contributes none. Consequently Δf Δe=0, and [e,f]_C(h)=α(h). This is a commutator in execution order. It presumes a repeatable prefix if measured directly. We write

    [e,f] at C  ←  (tape, weights | assumptions)

when a single run of the tape and a weighted sum of its pre-c readings agree with that contrast for every allowed starting state. The following argument checks this replacement. The notation is author-supplied. The dictionary and the coefficients are computed.

## 5 · When a repeated comparison fits on one path

Use the restricted c,e,f,i interface of the README. Every c adds a fixed private increment to γ and may also add σ to β. For the prefix p preceding a reading let Nᵤ count u and Nᵤᵥ count ordered pairs of positions with u earlier than v, including nonadjacent pairs. Summing the current β at every f gives

    y(p) = k₀ + Σᵤ kᵤ Nᵤ(p) + α N_ef(p) + σ N_cf(p).

Here the pair counts are for e before f and c before f respectively. Initial β contributes to the f coefficient. The constant direct c effect absorbs the private increment. All nuisance coefficients are free because arbitrary fixed per-key shifts and an arbitrary starting level are allowed.

A target coefficient is recoverable exactly when its coordinate vector lies in the row span of the prefix features. A linear combination then reads it. Otherwise a kernel vector changes the target while preserving every reading, defeating even nonlinear processing of that fixed tape. When σ is stipulated zero, drop its column. The original search in design.py imposes necessary cancellation conditions and endpoint equations from the learned model. Its four solutions satisfy the feature identity directly, as the table in the README shows. Fewer than three readings cannot cancel both constant and previous-c count nontrivially.

For unknown σ the second search uses both pair columns. A shortest tape ends at c and needs both e and f. Deleting i throughout drops a nuisance column and preserves every other feature, so idle cannot help. Exact enumeration in challenge.py checks the shorter possibilities and finds two shortest joint tapes at length nine. For cfcecfcfc the five rows in order (1,c,e,f,cf,ef) are

    (1,0,0,0,0,0)
    (1,1,0,1,1,0)
    (1,2,1,1,1,0)
    (1,3,1,2,4,1)
    (1,4,1,3,8,2)

Multiplying by the two weight rows in the README selects ef and cf respectively. If e adds α+τ instead, the columns for α and τ coincide on every tape. Replacing (α,τ) by (α+r,τ−r) leaves every possible record invariant.

## Background

The use of word contexts and linear representations has established precedents in [weighted automata learning](https://www.cs.ox.ac.uk/james.worrell/MA-learning.pdf) and [syntactic algebra](https://reutenauer.math.uqam.ca/wp-content/uploads/2024/04/Semisimplicity.pdf). The proofs and finite experiments here stand on their stated assumptions. No priority claim.
