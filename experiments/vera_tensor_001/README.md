# VERA-TENSOR-001 — evidence placement span diagnostic

Status: synthetic computational experiment; **not a Lemma Vera implementation or certification**. Concept/direction: Lucas; experiment and source review: Val (ChatGPT assistance). Independent audit requested, not yet performed.

## Source and boundaries

[OpenAI Math family 379 scope](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/379.md) describes geometric pricing of shared bits, including normalized mean width of the convex hull under specified assumptions. This pilot borrows the one-dimensional width idea only: the width of a nonempty set of points on a line is its maximum minus minimum. It does not port the tensor theorem, its axioms, proof, or arithmetic complexity consequences. Source scope read; upstream proof not compiled or independently checked. No claim about transcendence.

## Model and controls

Eight labeled consumers occupy distinct equally spaced sites 0..7. A demand is a shared evidence item with a fixed consumer subset S and positive integer weight w (synthetic reuse count). The modeled cost is sum w*(max position(S)-min position(S)). This is a weighted hyperedge span objective, equivalently the sum of crossing demand weights across seven cuts. It is neither elapsed time, memory bytes, measured retrieval latency, actual traffic, nor a security measure. We use a fixed hand-authored workload to show existence and a negative control; it is not a representative workload or preregistered blinded evaluation.

All 8! permutations are enumerated. Alphabetical order is a transparent baseline; the exact uniform mean and worst training cost are also recorded. Optimize only training cost, resolve ties lexicographically. Matched control reuses training associations; shifted control deliberately changes them and is known to the experiment designer. Neither is a statistically independent test. Report the shifted-cost range across ALL training optima to avoid hiding tie sensitivity.

## Reproduce

```sh
node experiments/vera_tensor_001/span.js > /tmp/vera-span.json
diff -u experiments/vera_tensor_001/results.json /tmp/vera-span.json
```

Executed the same pure JS experiment and verification functions in the tool JS runtime before staging. PASS: census, parity, fixed fixtures, reflection, 3 invalid controls. No Node CLI or CI execution claimed here.

| Metric | Alphabetical | Training-optimal |
|---|---:|---:|
| Training | 111 | 36 |
| Matched control | 32 | 8 |
| Shifted control | 19 | 67 |

Exact uniform training mean 88.5, worst 123. There are 32 training-optimal placements, with shifted costs 39..69; none beat alphabetical on the shifted workload. All 40320 training objective values agree with the independent cut-count calculation. This is a finite census in the toy model, not a generalization claim.

## Interpretation and next gate

Locality can reduce an explicit geometric proxy under one workload and worsen it under changed demands. Never infer evidence validity from proximity. Integrity/checksum, dependency versioning and revocation remain independent of layout. This model says nothing about actual compression, inference quality, or E8/Golay advantages. A next study should freeze anonymized/synthetic workload generators before looking at results, compare indexed/hash and graph-partition baselines, account for relocation and update cost, then test exact decision-certificate validity across corrections and revocations. Only after that consider 2D/8D placement and real runtime measurements. Do not change Vera runtime without locating and reviewing its source and obtaining maintainer authorization.

Vera/Fold source was not identified among accessible repositories in this run. This experiment lives in PAN's research area and does not depend on them. No change to canonical data or production code.
