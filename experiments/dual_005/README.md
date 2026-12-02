# DUAL-005 — odd-order stabilizer obstruction

Let R be the E8 roots and T choose exactly one root from each antipodal pair. H={w in W(E8): wT=T}. Claim: |H| is odd.

Self-contained proof: Suppose w in H is a nonidentity involution. In the real reflection representation let V+ and V- be its +1 and -1 eigenspaces. If no root lies in V-, then every root hyperplane intersects V+ in a proper subspace (orthogonality of eigenspaces). Choose x in V+ outside their finite union. Then x is regular, hence lies in a unique open Weyl chamber. Since w fixes x it preserves that chamber. The Weyl group acts simply transitively on chambers, so w=1, contradiction. Thus some root a lies in V-, and w(a)=-a. Either a or -a belongs to T, so wT=T is impossible. By Cauchy's theorem an even-order finite H contains an involution. Therefore H has odd order. This proof uses standard chamber theory and Cauchy, not a classification of involutions.

More generally a subgroup admits an invariant antipodal transversal iff no orbit on R contains a root and its negative: necessity immediate; sufficiency choose one orbit from each paired orbit. For W(E8), odd order suffices since an element sending a to -a has even order. Thus subgroup admits invariant transversal iff its order is odd. Applies to any finite real Weyl group with its full root system. Novelty not established; grade known-theory deduction, independent certification pending.

Over GF(2), odd-order H representations are semisimple by Maschke. For invariant named subspace F of kernel K, K/F splits as an H-module (not canonically). This does not force trivial action. DUAL-002 through 004 bounded negative results remain bounded. Projection extension pending. No merge or enshrinement. CI not verified.
