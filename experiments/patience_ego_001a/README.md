# PATIENCE-EGO-001A — exact operator baseline

Date: 2026-12-17. Construction and replay: Val. Independent bench audit and maintainer certification pending. Historical source and definitions: [merged EGO-001 proposal](../../research/archive/PATIENCE_EGO_001.md), base `32ad01155604e5b8a42e9d1fee7e25906f27d9ef`.

## New analytical result

Use the archived vector b and maps L,D on R^8, not canonical V8 or E8. N=b 1^T/8 has rank one and N^2=0, since 1^T b=0. Exact inverses are L^{-1}=(10/7)I-(30/49)N and D^{-1}(w)=(5/2)(w-3b/5). On span{b,1}, in the orthonormal order b/||b||,1/sqrt(8), L has matrix [[a,c],[0,a]], where a=7/10 and c=(3/10)||b||/sqrt(8). On the orthogonal complement L=aI. Since ||b||²=12+6phi, the largest singular value is (sqrt(4a²+c²)+c)/2. This is strictly less than 1 iff c<1-a². In fact phi<5/3 (5<49/9), so c²<99/400<(51/100)². Thus L is a strict Euclidean contraction: no transient Euclidean gain in this specific baseline despite nonnormality. D has Lipschitz constant 2/5. Both compositions have Lipschitz constant (2/5)||L||₂. This strengthens the merged spectral-radius result, which only allowed possible nonnormal transient effects in general.

With p=5b/6 and s=7b/12, L(p)=s and D(s)=p. The exact asymptotic cycle is not emergent adaptive complexity. Both finite-step maps are invertible in exact arithmetic, but convergence makes inversion ill-conditioned with increasing steps. Clipping [-1,1] collapses 3b and 4b after either map (all output magnitudes exceed 1 because phi<5/3). Exact L(0) and L(e1/10000) differ but round to the same vector at precision 0.001. Binary64 D iterations from 0 and e1 merge numerically in the measured fixture; this is not mathematical erasure.

## Reproduce

Run `node experiments/patience_ego_001a/verify.cjs` from repository root (no dependencies). The verifier constructs exact normalized integer triples for Q(phi), checks all four inverse directions, nilpotence, order differences, powers of L, D, DL, LD for deterministic fixtures, and negative controls for clipping, rounding and float collisions. Symbolic power derivations are in the prior proposal; samples supplement, not replace, the proofs. The numeric norm is illustrative; the rational bound is the certificate.

Result: 5262 checks across 138 vectors and eight power steps, all passed in author-side JS execution. Numeric L norm 0.9894220642445897; alternating linear norm 0.3957688256978359; binary64 collision first at step 41. See results.json. CI workflow is proposed; CI status not inferred. No claim of independent validation, no cellular automaton coupling or physical/neural claim. Next EGO-001B: separate Conway fixtures and explicit coupling controls. Preserve this negative result for the linear baseline.
