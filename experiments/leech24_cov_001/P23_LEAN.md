# P23 · Lean foundations for Q10

This first formalization covers algebraic steps of the [Q10 proof](P22_Q10_PROOF.md)
and two concrete finite certificates. The full Leech adjacency theorem remains open in Lean.
The source baseline is PR #302 at `10cf57d8`.

## Sign correction

For the actual second negativity bit b and rⱼ = pⱼ¹, the second incident
sum pⱼᵇ is rⱼ + (1+b)tⱼ. The original prose used b in the coefficient.
For example, if rⱼ = 0, tⱼ = 1 and b = 0, that term must be 1.
The sibling equation in [Endpoint.lean](../../lean/GossetOrthoplex/P23/Endpoint.lean)
proves the corrected expression for all Boolean inputs. The archived solver already
selects pⱼᵇ. Its B input substitutes b = 1+sⱼ, so the B source coefficient is sⱼ.
The original Q10 archive, including its historical PROOF.md, is preserved by digest.

## Proof boundary

All paths below are relative to [the P23 library](../../lean/GossetOrthoplex/P23).
Packed masks are natural numbers with XOR addition. Coordinates are zero-based.

| Module | Checked in Lean | Remaining connection to Q10 |
|---|---|---|
| Filtration | Graded square from J² = JH = 0 and additivity of J. Filtration descent implies E³² on level 12 and E⁸ on level 4 act as identity. The block kernel is the graph of E⁷Dᵀ under the low-degree and vanishing hypotheses. | Model the actual sign cubes, derive the graded action, stability, low input and D cancellation from the signed dots. |
| Endpoint | Sibling removal, paired total and negative incidence equations, constraints on the three stars, and exact indexing of the allowed 24/24/24/22-bit parameter sets. | Prove equivalence of all 552 adjacency equations and the packed parametrization, including independence. |
| Geometry, Coverage | The cyclic generator with parity extension and the twelve tests give mutually inverse message and test coordinates. Sixty regenerated octad witnesses cover positions 3, 5 or 7 for every coordinate 3–22 at each center. | Prove the remaining design and convolution counts and connect octad coefficients to the trace. |
| Selector | A separating linear functional for any signature outside a finite XOR span. A realized unique nonzero trace gives the membership criterion. | Prove the trace hypotheses from the actual B and C restrictions. |
| Quotient | On even B masks removing bits 0 and 1 identifies exactly the pairs differing by 0 or 2. General fibre theorem for additive maps with a specified kernel. | Derive the image and kernel of the geometric syndrome map and the nonzero q witness. |
| Directional | Physical parity checks and explicit inverse enumerations of size 2¹¹, 2¹¹ and 2¹⁰. Every 12-bit coordinate is a sum of forward and reverse elements. | Identify the actual obstruction images with these hyperplanes. |
| Lifts | The 24-bit decoder gives the Golay word with bit zero cleared for every message. B cancellation and C reconstruction follow from the matched inputs and the stated star difference. | Derive those inputs and the star difference for all retained rows. |
| CenterZero | Pairwise cancellation for the stated 56 and 21 multiplicities and the zero-trace criterion. | Obtain the multiplicities and leaf terms from the geometry. |

## Reproduction

From `lean/` with the pinned Lean toolchain and Python 3.10 or newer, run

```sh
lake build
python3 check_p23.py
```

[P23Audit.lean](../../lean/P23Audit.lean) prints the axiom dependencies of the
listed results. The checker allows only Lean's standard `propext`,
`Classical.choice` and `Quot.sound`. The finite certificates use kernel reduction.
The executable replay separately compares 2,208 A masks and 4,096 decoded labels
against the digest-pinned Q10 archive. Replay is a regression test outside the kernel.
