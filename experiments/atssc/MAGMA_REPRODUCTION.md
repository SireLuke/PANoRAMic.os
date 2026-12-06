# Native MAGMA reproduction — DUAL-CTRL-A3-NEBE

Maintainer-reported run, 2026-12-06. Witness attributed to Professor Gabriele Nebe. This records the output of the independently written MAGMA snippet, not private correspondence.

```
true
true
[
    (1 0 0),
    (1 1 0),
    (1 1 1),
    (0 1 0),
    (0 1 1),
    (0 0 1)
]
48

# 495ms · Magma V2.30-1 | 0.12s | 32.09MB | seed 1779734286
```

Checks: Gram preservation, squared identity, six shortest-vector representatives modulo sign, full automorphism group order. Direct MAGMA transversal-invariance test not performed. Output supplied by Lucas; no independent native MAGMA execution by Val.
