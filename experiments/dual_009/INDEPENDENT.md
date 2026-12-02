# DUAL-009 independent exhaustive census

Completed 2026-12-02. Input conventions and the pilot fixture are pinned to
`c44de448b9f8b81980b279a9d746b1c169353ca4`. The ongoing direct census and its
outputs were withheld. This run reproduced the filed DUAL-008 pilot using
both the original runner and the new implementation. All five joint counts
and smallest witness masks agreed.

## Symmetries

With zero-based coordinates and pair bits in DUAL-008 order:

```text
g(v) = (v1,v2,v3,v4,v5,v6,v0,v7)
h(v) = (v0,v6,v5,v4,v3,v2,v1,v7)
h^2 = 1, h g h = g^-1
A(m) = m XOR 0x3ffff
h(m) = swap_bits(m,13,15) XOR 0x0002a
```

The signed map was derived from the 240 roots and checked at every selected
root position. Global negation preserves both arguments of every inner
product up to a common sign, and the parity functionals are sign invariant.
Reflection preserves dot products and transports the root functionals and
their span. It conjugates the cyclic action to its inverse, exchanging the
two cubic factors and fixing the trivial factor. This applies to the kernel,
functional span and quotient.

Negation complements all bits. Reflection fixes pair 1 as a pair and flips
its selected sign, for example using the root below. Reflection fixes the
all-ones representative of pair 17, so the composite with negation flips
that pair's selected sign. Thus each nonidentity element is fixed-point
free. All mask identities and fixed-point counts were also checked directly.

```text
Pair  1: v = (-2,2,0,0,0,0,0,0), h(v) = -g(v)
Pair 17: (1,1,1,1,1,1,1,1) in doubled coordinates
Fixed masks: A=0, h=0, Ah=0
```

## Exact census

Each matrix row uses four packed 32-bit lanes. Forward elimination and
free-column back substitution compute a kernel basis. The implementation
tests membership for the actual root parity functionals, using one probe
per functional orbit, then takes the span of all passing orbits. The pilot
and the symmetry images of each witness also use direct dot products to
check matrix entries and individually filter every distinct functional to
check the span. Every evaluation checks cyclic invariance, even rank,
decomposition dimensions and quotient nonnegativity.

The census evaluated 65,536 canonical orbit representatives. It assigned
the unchanged label to the antipode and the reflected label to both
reflected masks. Every mask received one assignment. A second pass directly
evaluated all 262,144 masks with the same evaluator, without symmetry
reduction, and matched the reconstructed label at every mask.

```text
Component order: (trivial,U,U*)
Components are binary dimensions, so one cubic contributes 3.
K       | F       | Q       | Count  | Smallest mask
0,0,0   | 0,0,0   | 0,0,0   |  49152 | 256
0,3,3   | 0,0,0   | 0,3,3   |  16384 | 261
2,0,0   | 0,0,0   | 2,0,0   |  98304 | 0
2,0,0   | 1,0,0   | 1,0,0   |  49152 | 1
2,3,3   | 0,0,0   | 2,3,3   |  32768 | 5
2,3,3   | 1,0,3   | 1,3,0   |   8192 | 16
2,3,3   | 1,3,0   | 1,0,3   |   8192 | 6
Total                       | 262144 |
```

```text
Node.js 24.21.0 / Windows x64 / AMD Ryzen 5 5600X
Independent pilot with direct dot checks:  0.424 s
Klein-four evaluation and assignment:      4.824 s
Direct full-population cross-check:       24.660 s
Timings cover the named loops and exclude initialization.
```

From the repository root:

```text
node experiments/dual_009/census-independent.cjs dual009-output experiments/dual_008/PILOT.json
```

`INDEPENDENT.json` records the signed pair map, counts, witnesses, hashes,
and timings. The label stream has one ASCII label per line in ascending
mask order, with a final LF. The histogram uses sorted labels, a tab before
each decimal count, and LF including the final line.

```text
SHA-256 mask labels: 3c200de4e1995f2fe26e84d800185d926ca294b3fddf7895b1b85f27be48fd67
SHA-256 histogram:   3d9b9d6ea8ab2b900426f675b713daf0a3376acfe1d3acd4ad303be615b0550b
```

Comparison with the separately running census remains pending.
