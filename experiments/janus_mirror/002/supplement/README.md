# PAN-JANUS-MIRROR-002 • When a higher observation resolves an ambiguity

**PASS WITH SCOPE** · Commons supplement by Val · 30 December 2026

Lucas Thouvenell's Two-Face / Fold question asks what an observer can recover. Cosmo independently replayed the original base calculations. This supplement extends the calculation separately. It awaits independent review and Lucas's certification.

## What changes with the observation

In the original local sphere model take x = z², B(u,v) = du dv/(u−v)² and

    y(z) = c + az + dz² + bz³ + ez⁴ + fz⁵,    a ≠ 0.

Fix the coordinate and strip external differentials when reading coefficients. The two inputs y = z and y = z + z⁵ produce identical W03, W11 and W04. For W12 their difference (second minus first) is −5/(32 w²u²).

More generally the following three observations determine the entire odd part in this degree range.

| Observable | Exact value |
|---|---|
| A, coefficient of w⁻⁴ in W11 | 1/(16a) |
| D, coefficient of w⁻² in W11 | −b/(16a²) |
| C, coefficient of w⁻²u⁻² in W12 | (6b² − 5af)/(32a⁴) |

Read them in order. Set a = 1/(16A), then b = −16a²D, then f = (6b² − 32a⁴C)/(5a). W03 cross-checks a.

**Consequence for this family.** Two inputs have identical W11 and W12 if and only if their difference is an even polynomial. Necessity follows by recovery. Sufficiency follows from the fixed kernel below. Thus no further stable observation can separate the remaining inputs under these assumptions. This conclusion uses the degree bound for recovery.

On the original grid of six coefficients from −2 through 2, exactly 12,500 inputs have a ≠ 0. Grouping by (A,D) gives 20 classes of 625. Grouping by (A,D,C) gives 100 classes of 125. The remaining 125 choices are exactly the choices of c,d,e. The script enumerates exact rational observables after symbolic evaluation.

## A short check by hand

Use [Fang, Liu, Yu and Zong, §4.6, p. 33](https://arxiv.org/pdf/2612.45979#page=33) for the recursion convention. Set O = a + bz² + fz⁴. The coefficient of the kernel is −1/[4z O(w²−z²)]. Each inner term contributes a minus sign from d(−z), cancelling the kernel sign.

For W12 the inner terms after removing that common sign are W03(z,−z,u) and the two products of B with W11. At u⁻² their sum is

    1/(2az⁴) + 2(1/(16az⁴) − b/(16a²z²))
    = 5/(8az⁴) − b/(8a²z²).

At w⁻² the remaining factor is 1/(4z O). The z⁴ and z² coefficients of 1/O are b²/a³ − f/a² and −b/a². Taking the residue gives C above. The z⁴ term is the first containing f. No higher pole than z⁻⁴ occurs in the bracket, so this contribution to W12 appears only at w⁻²u⁻².

## General invariance by written induction

Fix x, B, the local sheet pairings σ, residue points and the ordinary recursion prescription. Assume the recursion is defined and the shifted data remain admissible. For a function H regular in x near the relevant branch values, let Φ = y dx and Φ′ = Φ + H(x) dx. Since x composed with σ equals x, pulling back H(x) dx by σ leaves it unchanged. Hence Φ′ − σ*Φ′ = Φ − σ*Φ. The numerator is fixed too, so the kernels agree.

Induct on m = 2g − 2 + n for n ≥ 1. At m = 0 the required input is W02 = B. At m = 1 the two stable outputs W03 and W11 use only B and the kernel. For m > 1 the genus-reduction term, when present, has complexity m − 1. In each product the two complexities sum to m − 1 and are nonnegative because the primed sum excludes W01. Each factor is therefore fixed by induction. Equal integrands give equal residues, establishing invariance for every stable differential in this prescription.

This argument is mathematical prose. The code computes W03, W11, W04, W12 and W21, checks all their external permutations and verifies recovery. It does not formalize the induction. W01 can change. Free energies, the global mirror map, physical validation and priority are outside this calculation.

## Replay and provenance

Run `python extend.py` with Python 3.12 and SymPy 1.14.0. Compare standard output byte for byte with `results.json`. The original script also reproduced its own archived JSON here. Cosmo's review applies to the original only.

SHA-256 of the original PAN-JANUS-MIRROR-002.zip
`f1b1ef843dd79d33c0b2a71d8b3aeeaa51caed250610f18def5ad7719d3bce28`

SHA-256 of the supplied PAN-JANUS-MIRROR-002 replay report.md
`27e84486822081b6d7fcc3a552219e0a4c61ff4adf8473d6ff0eb5ec9b61f001`
