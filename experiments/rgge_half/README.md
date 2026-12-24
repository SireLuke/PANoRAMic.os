# RGGE-HALF-001/002 — analytical population and moments

Proposed by Lucas (half-weight enumeration); derivations Val; E2A construction Cosmo. Draft, independent audit pending. No novelty or physical claim.

Sources: ../rgge_001/rgge.py (canonical doubled roots, squared norm 8), ../rgge_e2a/e2a.py (prefix permutation theorem), ../geo_light_001/README.md and ../geo_light_002/README.md (symmetry and design controls), ../../core/geometry/rgge_address.py (depth cap 4).

For uniform independent root digits, N=240^d, cumulative including root=(240^(d+1)-1)/239. Pair sequences 120^d with 2^d orientations, each weighted 2^-d conditionally. Retaining one orientation gives 2*120^d representations but is not a lossless quotient; global sign reversal alone reduces by two. Counts are addresses, not distinct points.

For unit roots U, X=sum q^k U_k, S_j=sum q^(jk). Mean zero, covariance S_2 I/8, E|X|²=S_2, E|X|⁴=(5 S_2²-S_4)/4. Proof: cross terms with unpaired independent centered roots vanish; E(U_i dot U_j)^2=1/8 by isotropic covariance. Thus E|X|⁴=S_2²+ (1/2) sum_{i<j} q^(2i+2j). Prefix-dependent root permutations preserve the uniform digit distribution by sequential inversion (E2A), so all population moments transfer. Canonical q=(3-sqrt(5))/2.

At q=2/5, depth 2, second=29/25, fourth=891/625. Coordinate moments for unit E8 roots: degree 2=1/8, 4=3/80, 6=1/64, 8=3/320 (sphere degree 8=1/128). Earlier chat's degree-eight value 19/2560 was incorrect. Sphere moments follow (2m-1)!!/[8*10*...*(8+2m-2)]. GEO-LIGHT-002 records Leech first discrepancy at degree 12. No new design theorem claimed.

Run python experiments/rgge_half/verify.py from repository root. Runner is proposed; execution and CI pending at filing. Depth >4 is analytical extrapolation, not supported address serialization. Collision reduction, minimum separation, and lossless orientation reconstruction are open. HALF-003 candidate: directional eighth-moment difference from independent spherical increments scales by S_8, since lower moments match; verify separately.
