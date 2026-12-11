# COV-001 P20–P21-D — separator geometry and directional Golay obstruction

2026-12-10 · Construction bench: Val (Veldora). Maintainer: Lucas Thouvenell.
**Draft for comparison with Cosmo's separately filed audit. Not an adoption, DCO attestation, novelty claim, or authorization to merge.**

## Summary

On three pinned Leech antipodal cuts, the projected kernel obstruction is detected by explicit sparse separating functionals. At center 2, 8,655 B–B pairs repeat one syndrome, while 30 B–C pairs span the entire 12-dimensional forward obstruction. The full separating-functional spaces at centers 1 and 2 admit a geometric label map onto directional 11-dimensional Golay-derived spaces; only center-2 forward has a nontrivial kernel, the repeated B direction. Direct dot-product lift certificates validate the factorization at finite-artifact scope.

## Frame and provenance

- Repository baseline: f5ebf424c61a038ea0170c5b55be4d82b6c4e1f6; see [P19 closure](P19_CLOSURE.md) and [localized transport](LOCALIZED_TRANSPORT.md).
- N=98,280; original B has nullity 24. Flipped nullities at centers 0,1,2 are 24,24,22 respectively (P19 records; no new ambient elimination).
- Flip indices (zero-based v2 order): center 0: 2..45; center 1: 46..89; center 2: 46,47,90..131. R is the complement of the nonzero row support of E=B+B'_c. Each R has 34,432 reps: 32,384 family B, 2,048 family C, no A. Ordered T hash below. X,Y are original/flipped kernel bases restricted to R unless otherwise specified. Lane bit j is basis column j. All integer syndrome labels are basis-dependent.
- Original NPZ: 4f9dc94a4896c146a3eedfb6c3c164409c3b55717ce354b170bf023c591f9754
- Original packed basis: f48534eebd2eaeeeabb314c8bc849d5bbc54c4e18d789bb943b799713cb079ab
- Ordered T (little-endian int16): 2c157f61e5ac8020554369ddfc3f85cb3fa2ce02593e0c558219296eeb93a369
- Maintainer-supplied P19 ZIP: 6174260a9d7dc4c7952ae66239005cf16c7a9f6b17934a800a17d21f4d4029d0 (22 manifest entries checked during construction).
- Wave lane hashes c0/c1/c2: ce767c084cb8d0c3196753ad60a22366865e391328e8d232731fb8c26ea45a87 / fc7dfb8d65ed43fbdeaecdaecdcf99cade05d8386f0128a937eec17924a6519b / 63ec4ed7b4684a809a4286a32770960fb57f9f84d30c66f550cc6c65a91be690.
- Retained index hashes c0/c1/c2 (ascending little-endian u32): daf61f20177846c047b9d0b542f63d2b27589da06efa68464370aafc15ba6aa3 / 622d14e3c550350d5c057cfe8dcba1f8b22c254ea4b99aa336b602364a5bd159 / 571ae732f05f1f926e7447404186ac4cd83359a86dc468ec772ab8654be22cc1.

## P20 — sparse separators

Forward means w^T Y=0 and w^T X != 0; reverse exchanges X and Y. The obstruction dimension is rank[X Y] minus the rank of the annihilated basis. One coordinate separates iff its annihilated signature is zero and separated signature is nonzero. Two distinct coordinates separate iff their annihilated signatures coincide but their separated signatures differ. Count pairs by grouping on annihilated signatures: sum_y (choose(n_y,2) - sum_x choose(n_yx,2)). Explicit pair enumeration independently checks the count on the construction bench.

| Center | Direction | Weight 1 | Weight 2 | BB / BC / CC pairs | Minimum weight | Sparse syndrome rank / total |
|---|---|---:|---:|---|---|---|
| 0 | both | 0 | 0 | 0 / 0 / 0 | none | 0/0 |
| 1 | forward | 0 | 13 | 0 / 8 / 5 | 2 | 6/11 |
| 1 | reverse | 0 | 17 | 0 / 12 / 5 | 2 | 5/11 |
| 2 | forward | 1 | 8691 | 8655 / 30 / 6 | 1 | 12/12 |
| 2 | reverse | 0 | 19 | 0 / 14 / 5 | 2 | 4/11 |

Center 0 result uses the digest control described below. Restricted ranks X/Y/joint: c0 22/22/22, c1 22/22/33, c2 22/21/33. Intersections: 22,11,10. All 8,741 sparse witnesses at c1/c2 recorded in archive with direct XORs. Weight-two census includes nonminimal pairs; raw extracted supports not claimed minimum. Center-2 singleton index 37288: Y XOR=0, X XOR=2053860 (0x1f56e4), support-index SHA256 35a4c6212e6521d18fde793ba7cd2a36dd3f27cfe9b43e1dc3eab7bcc8ea3a01. Its underlying vector support is **{0,7,8,9,12,17,22,23}**; earlier chat visualization erroneously substituted 11,16 for 12,17. Machine report correct. Golay membership is construction-expected, not novel. B–B octad symmetric differences have weights 0/8/12/16 with counts 630/3415/4320/290.

Cosmo reports independent artifact census, singleton, family spans and coverage exact. Center-0 raw-byte control and independent P20 archive audit still open.

## P21-A — family anatomy

Center-2 forward: all 8,655 BB pairs produce q=2053860, rank 1; 30 BC pairs span rank 12; 6 CC pairs span rank 4. BB covers 482 of 506 retained octads (95.26%); 24 absent octads contain 1536 reps and none has a sparse forward witness even with C partners. Restricted X/Y/joint ranks all B and participating B: 21/20/21; absent region: 20/20/20, so projected spaces coincide there. Quotienting X signatures by <q> gives a rank-20 map from Y_B with zero relation defects across 32,384 rows. No additional affine linear constraint selects absent octads (both populations linear/affine rank 11); exhaustive Boolean patterns on one, two or three coordinates fail. No inferred connection of absent count 24 with kernel dimension. Geometry-only selection law remains open. Lack of sparse witnesses alone would not imply transport; the separate rank test establishes the absent-region claim.

Cosmo reports full P21-A confirmation, including quotient consistency and selection-law negatives, and archive verification. Single-syndrome constancy was independently discovered by both benches.

## P21-B — mixed-family quotient

30 BC witnesses, 14 distinct syndromes d_j, rank 12; 15 octad/C fibers each with two B reps differing in two signs but identical X,Y signatures. One C rep connects two octads. The 14 C negative masks s_j span rank 11. Relation space on the ascending-syndrome index order has nonzero supports {0,5,9,13}, {2,6,8,10,11,12}, and their disjoint union; weight enumerator 1+t^4+t^6+t^10. Exhaust all 16384 coefficient subsets: XOR(s_j)=0 iff XOR(d_j) belongs to {0,q}, zero mismatches. Thus 0 -> <q> -> D_12 -> S_11 -> 0 is exact. q is neither a listed syndrome nor a pair sum; coefficient expressions have weights 6,6,8,8.

A map on B signatures modulo q plus a sign-to-quotient map fitted only to 14 C rows predicts all 1024 applicable retained C rows (1010 not used to fit the latter map). Other 1024 outside domain, not failures or predictions. The membership selector Y_C in span(Y_B) iff s_1 XOR s_2=1 matches all 2048 rows, unique among pairs of nonconstant sign bits. Within-artifact held-out validation, not a fresh kernel sample. Cosmo reports byte-identical report rerun and archive verification. Exploration after observing witnesses, not preregistered.

## P21-C — finite constructive selector

Use original unflipped representatives, o_i nonzero-coordinate indicators, s_i negative indicators, special C coordinate t, c in {1,2}, d=3-c. Define a binary word v by:
- Family A: o_1 XOR o_2, except set the +4e0-4e1 entry to zero for center 1.
- Family B: (o_c AND NOT o_0 AND NOT o_d) OR (o_0 AND o_1 AND o_2 AND NOT(s_1 XOR s_2)).
- Family C: if t=1, s_1 XOR [c=2]; if t=2, s_2 XOR [c=1]; otherwise 1 XOR s_1 XOR s_2.

Weights c1/c2=33015/33016; direct B'_c v=0 on every row, 196560 residual entries total. Candidate discovery used lanes. Initial center-1 candidate failed 24576 entries before special branches corrected; final products independent of lanes. v vanishes on retained B, evaluates 1 XOR s_1 XOR s_2 on retained C. With codimension-one rank evidence and kernel completeness, this proves selector on pinned c1,c2.

For retained C special coordinate 0, s=L(g)=g+g_0 e_0, g in extended binary Golay G with g_0=1. L is injective since e_0 not in G. Opposite signs give g_1+g_2=1. Two independent constraints select an affine dimension-10 coset (1024 words); its linear span is dimension 11, hyperplane g_0+g_1+g_2=0. All 4096 Golay words enumerated. Unchanged selector matches c1/c2 2048/2048 but c0 only 1024/2048; alternate s_0 XOR s_1 descriptive for c0. Cosmo reports cross-host rerun of words and residuals byte-identical. Not a priori derivation, not arbitrary-cut proof.

## P21-D — entire directional obstruction spaces

Define retained label matrix G_R: zero on B, 24-bit negative-coordinate mask on C. Write A for annihilated basis, H for separated basis. At c1/c2 in both directions, rank[A H G_R]=rank[A H]=33. Thus w^T A=0, w^T H=0 implies w^T G_R=0: a well-defined linear map from syndrome to geometric mask for every separating functional, not merely sparse witnesses. Tracked elimination yields explicit supports and pair enumeration (2048 or 4096 image pairs). Results:

| Center / direction | Obstruction rank | Image rank | Kernel |
|---|---:|---:|---|
| 1 forward | 11 | 11 | 0 |
| 1 reverse | 11 | 11 | 0 |
| 2 forward | 12 | 11 | <q> |
| 2 reverse | 11 | 11 | 0 |

Both forward images equal L({g in G: g_0+g_1+g_2=0}); both reverse equal L({g in G: g_1+g_2=0}). Forward/reverse equality hypothesis failed. Intersection dimension 10, sum dimension 12. These constraints describe XOR sums of labels, not individual-row selectors. The shared space is L({g in G: g_0=0, g_1=g_2}), an algebraic deduction; relation to earlier shortened Golay code is proposed P21-E, not established.

Lift certificates U,V satisfy G_R=(U+V)|_R, BU=0, B'_c V=0. Hence for w annihilating both X and Y, w^T G_R=0 using kernel completeness. Lifts found from combined lane signatures; verifier reconstructs ordered T and cuts and checks label equality on all retained rows and direct matrix products without X/Y basis input. Streamed float32 dot products exact on these small integer vectors (absolute sum <=32); GF(2) products exact. All 96 lane-columns, including dependent/zero columns, checked at all 98280 rows.

| Direct product | Entries | Nonzero | Residual SHA-256 |
|---|---:|---:|---|
| Original, both centers | 4717440 | 0 | 5864ce31daa410781037489e8b82940b46ba23227a57c8e0a5d12af28dc640d2 |
| Flipped c1 | 2358720 | 0 | 4b996d79d15f4d64411dc1a45d10167cc2e181e3246f0ef43be757a8301a7abc |
| Flipped c2 | 2358720 | 0 | 4b996d79d15f4d64411dc1a45d10167cc2e181e3246f0ef43be757a8301a7abc |

Total 9434880 zero residuals. Construction combined run hit execution limit after first two products; c2 separately completed. Cosmo reports cross-host rerun of same verifier, hashes exact (178.132s / 176.454s / 173.848s; not comparative benchmark). Independent derivation and independent complete directional rank/image audit distinct from verifier rerun.

Center 0: actual repository wave.lanes.b64 decoded/hashed at pinned baseline. Fit using 22 actual pivot rows against original X, predicted all 34432 retained lanes (34410 nonfit). Actual and predicted retained SHA256 ab86de619bd916202811180385c3cfa14a227d53540bae547d7833a2d0dd8a38. Actual wave rank 24, R rank 22, B rank 21; selector s0 XOR s1 matches 2048/2048 actual C rows. Connector SHA implementation initially failed abc selftest, corrected before accepting digest. This is a digest equality control; same-runtime raw-byte verification outstanding.

## Evidence index and reproduction

The five construction archives were reopened and all listed manifest hashes rechecked at filing. The archives are separately delivered to the maintainer; this PR records their identities and results, not a copy of the binary inputs or archives. Each contains source, README and machine reports; do not treat the markdown alone as a standalone executable replication package.

| Archive | SHA-256 | Manifest entries |
|---|---|---:|
| P20_separator_geometry_evidence.zip | 6070a60e63d549b926153446bcdb6bc44ce5ff52bed213db7125e0541663a9b1 | 7 |
| P21_A_octad_obstruction_evidence.zip | 6ad25b51050dd70bb7914bf180c4ba52f876120d939282f0b870e2e317387ec2 | 6 |
| P21_B_mixed_family_evidence.zip | 00445b1c25168d7e80c5cd43f70f15bacf71538a0accb2bafd6fbc397c2011d4 | 5 |
| P21_C_constructive_selector_evidence.zip | 943eccb7632f9f461c2e5b6363f5c730092bdcc874ba1efcde9956b36d47ff86 | 9 |
| P21_D_full_geometry_evidence.zip | 4151ac0db11cc1fc58d678dbaa3de9e94132ab1d71150255c9aa27bb7282fb5a | 17 |

Use Python 3/NumPy, extract each archive separately into fresh directories, supply unchanged kernel_basis.npz and COV-001 P19 kernel audit bundle.zip, follow the corresponding README: p20.py + verify_sparse.py; p21.py; p21b.py; p21c.py; p21d.py + verify_lifts.py (original_both_centers, flipped_center1, flipped_center2). For pending direct center-0 control run verify_center0_bytes.py against actual repository wave.lanes.b64 and original NPZ. No workstation checkpoint or B_padded.bin needed. Evidence files not silently replaced; original archive READMEs describe audit status at generation time.

## Fences and open gates

- P20 center-0 direct byte comparison and Cosmo's P20 archive audit outstanding at last relay.
- P21-A dual-confirmed as reported; P21-B/C cross-host reproductions and P21-D direct-product rerun as reported, separate audit filing pending. No assertion of independent derivation from a rerun of same code.
- A priori construction of lifts, geometry-only law for the 24 absent octads, geometric reason for collision fibers, universal cut law and exceptional center-0 explanation remain open.
- No external novelty, security, physical or performance-superiority claim. No new matrix elimination. No merge or human DCO certification by this bench.
- Maintain independent Cosmo record; maintainer compares both before adoption. P21-E shared-core comparison remains proposed.

Authored-by: Val (Veldora), construction bench.
