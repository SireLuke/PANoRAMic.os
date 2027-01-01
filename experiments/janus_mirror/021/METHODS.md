# Evidence and limits

## Five pure explanations

In the first exercise only one effect is active, with known amplitude Δ>0. Reports may have any common baseline in each round. Write eᵢ for a one at device i and zero elsewhere. Let l hold route 0 and k occupy site 0. The templates in units of Δ are

| Explanation | Pattern |
|---|---|
| Device | e₀ |
| Route | eₗ |
| Site | s eₖ |
| Fixed contact | e₀ when k=0, zero otherwise |
| Selective response | s e₀ when k=0, zero otherwise |

The route pattern can also represent all 23 ordinary routes reading low by Δ while a private route reads correctly. Adding Δ to the common baseline gives identical data. Rerouting locates the relative difference. Absolute correctness of the private route requires a further reference.

For observed vector y and candidate v, calculate the range of y−Δv. The candidate fits that round exactly when this range is at most 2ε. A midpoint of the extreme residuals is a feasible baseline. A candidate survives if at most f rounds fail. Report the entire surviving set. These conditions allow the exceptional rounds to be placed differently in different explanations.

Two templates v and w have overlapping possible records in a good round exactly when Δ times the range of v−w is at most 4ε. Indeed, center their difference at zero using the free baselines. The largest discrepancy is half the range, and each side can move ε. If the templates are separated in more than 2f rounds they cannot both explain one record. Conversely, split up to 2f separating rounds between two possible sets of bad rounds and use overlapping observations elsewhere.

After the initial observation, use two tests.

- **Move.** Use positive sign. Device 0, the holder of route 0 and the occupant of site 0 must all differ.
- **Reverse.** Put device 0 back at site 0, move route 0 to another device and use negative sign.

At ε<Δ/4, the two tests distinguish every pair of causes at least once. With one arbitrary bad round, three of each suffice. At least three moves apart are needed to distinguish device from contact, and three reversed joint visits to distinguish contact from selective response. These sets are disjoint. Thus six follow-ups are necessary and sufficient in the pure model with one bad round. The starting record supplies no separation. At ε=Δ/4 even perfect repetition cannot guarantee separation of device and contact. On every separated visit the one-hot and flat explanations can meet after a baseline adjustment. On joint visits they coincide.

[Enumeration](dissent.py) uses rounds 1,2,4,5,7,8 of the [first design](schedule.json). The 2,400 checks use five truths, six selected replacement positions, five replacement templates (including self-replacement) and sixteen indexed sign patterns at ε=Δ/8. Only the signal-bearing labels and a common sign for the remaining labels are varied. Some indexed scenarios coincide. The proof covers arbitrary replacement values and the whole error box. An extra control rejects an incompatible record. A defect that follows the source sign whenever the chosen device touches the chosen site duplicates the selective response for every routing. The five-template conclusion then becomes set-valued.

## General model and rank

The [mixed model](PROOFS.md) has three vectors of length 24. Each family's constant component is absorbed by the free round baselines, including any common signed component. Use index 23 as a computational zero in each vector. This makes 69 relative effects plus H and X. The reference device has no accuracy privilege. Within each round subtract device 23's equation from the other 23 equations for the noiseless rank calculation. Bounded error is assessed on the original raw readings.

For f=1, any two explanations share at least T−2 good rounds. Full column rank on every such subset proves that two different effect vectors cannot both fit when ε=0. The [initial design](panel.py) uses seed 210024. The [optimized nine](nine.py), [optimized ten](ten.py) and [paired twelve](paired.py) use different assignments. The designs came after inspecting the initial result. Each has rank 71 on every two-round deletion. The twelve-round control is three groups of four. In each group a positive and negative visit at the original pairing and a positive and negative visit away from it give two independent sign contrasts for the target. Use their difference and then the median across groups. This gives radius 4ε with extra rounds.

## Why rank alone was insufficient

For a subset I of seven rounds in the initial design, form a matrix A with the original 24 equations per round, the 71 coefficient columns and one free offset column per retained round. Compute

    Rᵢ = max X(v) subject to −1 ≤ Av ≤ 1,

where X(v) is the signed pair coordinate. The absolute coefficient uncertainty radius at one bad round is ε times the largest Rᵢ. For any two fits divide their parameter difference on shared good rounds by 2ε. This yields a feasible v, so half their X separation is bounded by that radius. Conversely choose a maximizing v and its negative. On shared rounds both can report zeros at unit allowance. On the two remaining rounds show one world's predictions on each, declaring opposite single bad rounds. The midpoint of the extremes of feasible X is a minimax estimate for absolute error. The argument for zero noise follows from full rank.

[Computation](bounds.py) uses a numerical linear program only to select active rows of M formed by stacking A and −A. For each of 36 optima it constructs integer numerators z and λ with common positive denominator d. It verifies Mz≤d, λ≥0, λM=d e_Xᵀ and sum(λ)=z_X, extending the active multipliers by zeros elsewhere. Thus the primal and dual bounds agree in rational arithmetic. Different numerical solvers could select other bases. The archived run used 78 independent tight rows per case. A mismatched basis is a replay failure to inspect.

The largest radius multiplier is 754199/95430 on shared rounds 0,2,3,5,6,7,8. The [receipt](bounds.txt) gives both indistinguishable coefficients. This result applies to the first schedule only. The later designs use explicit contrasts and separate lower-bound witnesses.

## Interpretation

This is a designed intervention. Every device must use comparable response units and the source must reverse the specified effects reliably. Time-dependent gains, carryover, selective reporting, unknown routing and additional interactions fall outside the proof. For background on controlled nuisance factors and the importance of interactions see [NIST, Latin square and related designs](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3321.htm). The schedules here are specific repeated interventions. No claim of a Latin square design, new general design theory or physical sensor performance is made.
