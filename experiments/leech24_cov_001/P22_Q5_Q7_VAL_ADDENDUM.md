# P22 Q5–Q7 — forced source moments and the cubic graph quotient

Construction bench: Val (Veldora), 2026-12-11. Checkpoint following [Q1–Q4](P22_Q1_Q4_VAL_ADDENDUM.md) and [P22 construction](P22_VAL_CONSTRUCTION.md). Filing baseline main: d183bd9182829c695bae4ed7c2d7963d28a23f8c.

## Scope

All five tightened P22 targets remain Open. Q5 explains the fixed Q3 witness's degree-five B-to-C contribution. Q6 proves necessary local source-moment identities for every corrected quarter annihilator. Q7 derives an exact polynomial graph quotient, gives full-image ranks through cubic degree and excludes the uniform cubic cancellation family for one canonical square. Its coefficient nullity is 22, equal to the prior ambient center-2 nullity. Completeness of this representation is conditional on that prior nullity; the 22 basis words have not been constructed here. No unrestricted square certificate, W inclusion, intrinsic q derivation, novelty or cryptographic claim.

Construction inputs: ordered Leech representatives (T SHA256 2c157f61e5ac8020554369ddfc3f85cb3fa2ce02593e0c558219296eeb93a369), Golay code, Witt octads, family definitions, first-nonzero-positive convention, signed dot=-16 matrix M=B'_2 with flips 46,47,90..131 on A only. Local octad I and square w as Q1, local block L^2=I_64. All arithmetic GF(2) unless integer dot products or counts stated. Prior inputs: Q2 dual and Q3 Schur-corrected witness for Q5, Q2 dictionary/Schur identity for Q6, Q2 square for Q7. Known answers and inherited witnesses are retrospective inputs; no extracted kernel lanes or signatures read during these experiments. Q5 preliminary support inspection precedes verification freeze; Q6 analytic strategy frozen before block controls; Q7 dictionary and rank method frozen before execution, dual construction separately frozen after rank result. These are not blind predictions.

## Q5 — degree-five cancellation is local

Fix a B octad O. Relative physical signs of a B source and a C target on O have fixed parity [target special coordinate in O], by Golay self-orthogonality. Use the first seven occupied sign bits as local coordinates and recover the eighth by parity. The dot=-16 indicator is a translate of a local template F_t: singleton all-negative pattern if the target special coordinate lies outside O, seven patterns if inside (special sign negative, exactly one positive nonspecial sign). Each template has odd population, so its degree-seven ANF coefficient is 1.

For selected B source masks H_O, define M_S=sum_{a in H_O} prod_{i in S}a_i. In the multilinear Boolean algebra,

    f_t(x)=sum_{a in H_O}F_t(x+a)=sum_S M_S partial_S F_t(x),

where partial_S deletes variables S from a monomial containing them and is zero otherwise. The fixed Q3 corrected witness has source counts A/B/C=199/2148/8 and B-octad histogram {0:383,4:248,8:98,12:29,24:1}. On all 759 octads M_empty=0 and every first moment is zero. Consequently degree<=5 locally. The degree-five part is sum_{|S|=2} M_S prod_{i not in S} x_i, since the template top coefficient is one. No cross-octad or A/B cancellation is needed to kill degrees six and seven.

The affine map from common target bits 1..11 to local physical signs has slot-independent linear part: the first twelve Golay coordinates determine the word, and the special-coordinate adjustment and fixed g0 change only constants. Thus the aggregate homogeneous degree-five part is identical in every C slot. A rows contribute degree<=2.

| Measured property of fixed witness | Result |
|---|---:|
| Octads satisfying both local moment identities | 759/759 |
| Octads with nonzero second moments | 375 |
| Nonzero local second moments (seven-bit coordinates) | 1544 |
| Common degree-five terms (eleven-bit coordinates) | 222 |
| C slots sharing degree-five B component | 24/24 |

The nonzero component proves degree exactly five for this witness, including slot0. This is distinct from Q4's degree-eight component from eight C-source points, absent in slot0 and common to slots1..23. No universal rank-one statement about the total projected function.

Controls: 1152 local template comparisons, 54648 local degree-six/seven checks, 143451 local degree-five checks; 115752960 integer dot pairs for all 2355 corrected source rows against all 49152 C targets. B prediction and full reconstructed product match on all C targets, zero discrepancies. Cosmo reports Q5 archive/manifest audit and accepts the local mechanism and fences.

## Q6 — necessity on the full homogeneous quarter-annihilator

For a dual d on complement of I, Schur correction d*=d+e, e_I=L(Md)_I and zero elsewhere, gives y=Md* with y_I=0. The homogeneous quarter-annihilation premise says y annihilates every admitted A singleton and every degree<=2 B/C test outside I; since y_I=0 the local octad also obeys these tests. No condition d* dot w=1 is required for the following necessity theorem.

C-to-C blocks act by translation convolution on the common eleven free Golay bits. For c_s(g),c_t(h), k=g+h, dot equals 32-2wt(k)-16k_s for s=t, and 16-2wt(k)+8(k_s+k_t) otherwise. The first-positive convention fixes g0=1 in slot0, 0 elsewhere. Golay weights and Witt incidence give:

| Slot pair | Number of translations |
|---|---:|
| Both zero | 0 |
| Same nonzero | 176=253-77 |
| Zero and nonzero | 1 |
| Distinct nonzero | 21 |

Weight20 is absent. The equal-nonzero case requires weight16 with k_s=1 and k0=0; the distinct-nonzero case requires weight16 with k_s=k_t=k0=0; complement reduces both counts to octad incidence. The resulting parity matrix K=J_24+I_24 satisfies K^2=I_24 over GF(2).

On C targets, A-source rows have degree<=2 and B-source rows degree<=7 (octad parity). Pairing either with a degree<=2 test sums a polynomial of degree<11 over the full cube, hence zero. For C source moments m(S) and output moments n(S), translation gives n(S)=K m(S)+ lower-order source terms. Since n=0 through degree2, invert K and induct: all C source moments through degree2 vanish (24*67=1608).

For B source moments, fix an affine test f on one six-bit octad. By symmetry pair d* against Mf. A contributions vanish by degree on the six-cube. Distinct octads intersect in at most four signs, so their contribution vanishes after multiplying by f and summing. The same-octad operator L_O is a sum of seven commuting involutive sign translations, invertible and preserving affine polynomials. The C contribution has degree<=2: for physical target signs x on O and each admissible relative pattern r, it is the sum of [x_first=r_first] f(x+r). The parity restriction already holds; first-positive is the affine indicator. Pairing with C sources vanishes by the preceding step. Thus all constant and first B source moments vanish on every octad (759*7=5313).

This proves 6921 independent ambient moment equations as necessary for the entire corrected homogeneous quarter-annihilator; not an additional dimension decrement within that space, not sufficiency. Its source ANF degrees are <=8 on C and <=4 on B. Q5 now implies the shared degree-five B-to-C component is structurally forced for every such annihilator, but may be zero and need not have the fixed witness's 222 terms. Q4's single source cube and rank-one total cubic moments do not follow for arbitrary witnesses. The proof applies to the stated A-only cut and dictionary; no arbitrary orientation claim.

Controls: 3538944 C translation/dot-rule entries, 8064 affine-template pairings, 6237 higher coefficient zeros, 4096 local block entries, 287661 distinct octad pairs; zero failures. Fixed Q3 source/product low moments checked separately. These support the block proof, not enumeration of all annihilators. Q6 archive verified at filing; no separate explicit Cosmo Q6 audit receipt in this report.

## Q7 — exact graph quotient through degree three

Admissible set frozen: all A singletons, and on each of 758 B octads outside I and 24 C slots, every assignment to any 0..3 distinct physical negative sign coordinates (all assignments, empty and duplicate blocks admitted; off-support bit zero). Exact compression into squarefree monomials on six free B signs and eleven free C signs. Free B bits are middle six occupied coordinates in ascending order, first positive, last parity; C physical signs 1..11. I allowed arbitrary coefficients separately. No adaptive pruning.

Let F_d be degree<=d B/C test polynomials on ALL 759 octads and 24 slots, including I, and b_d,c_d their dimensions. For d<=3 the following graph argument describes M F_d exactly:

* A output is zero (summing test times dot indicator on a six- or eleven-bit cube gives degree below cube dimension).
* C polynomial input has zero B output (degree<=7+d<11 on source C cube), and invertible C output by the filtration-preserving convolutions with associated graded K.
* B diagonal octad action is identity on highest-degree part (odd translation count). Distinct octads interact via at most four relative signs; summing over six source bits lowers output degree to <=d-2. Thus the B-to-B filtered map is invertible.
* B-to-C output has degree<=d+1 by the relative-template formula of Q6. Its top homogeneous component is the squarefree degree-(d+1) part of ell_first f_d(ell), using common linear sign forms ell; odd template count makes it independent of slot. Denote the aggregate map from B top coefficients to common C top coefficients by H_d.

Thus M F_d is a graph: A=0, B low coefficients arbitrary, C coefficients through d arbitrary, C degree d+1 determined by H_d(B_d) identically in each slot, no higher terms. Injectivity gives rank b_d+c_d. The quotient is

    pi_d(f)=(f_A, f_B[>d], f_C[>d]+repeated_slot(H_d(f_B[d]))).

Its kernel is exactly M F_d. Only the quotient images of 552 A point tests and 64 I point tests, plus the augmented square, need elimination. Schur projection kills exactly the 64-dimensional image of local I point tests since L invertible.

| d | Literal blocks | Independent coefficient dim outside I plus A | BC image rank incl I | Extra quotient rank / augmented | Full projected rank / augmented | Nullity |
|---:|---:|---:|---:|---|---|---:|
| 0 | 1334 | 1334 | 783 | 614/615 | 1333/1334 | 1 |
| 1 | 38870 | 6146 | 5601 | 605/606 | 6142/6143 | 4 |
| 2 | 902198 | 18836 | 18306 | 582/583 | 18824/18825 | 12 |
| 3 | 13564342 | 37956 | 37446 | 552/553 | 37934/37935 | 22 |

Full rank increments 4809,12682,19110. Ranks H_d=11,55,165,330 (full target rank). These are full-image ranks via the graph proof, not Q2 prefix ranks. 616 quotient test vectors plus augmented target replace the dense system. Exact GF(2) rank elimination repeated with reversed row/coordinate order (same algorithm, not independent implementation); direct tests of 35 fixed polynomial images across all rows support the graph identity, not exhaustive basis verification. Packed quotient arrays supplied.

The cubic family is inconsistent for the canonical square: augmented rank is rank+1. This excludes only the frozen family. Independently checked explicit dual d* from reduced quotient (solve-discovered): weight800, A/B/C=0/768/32, product y=Md* weight43416. All 78624000 oriented dot pairs evaluated; y_A=y_I=0, all 31878 B and 5568 C basis moments through degree3 vanish, d* dot w=1. Span equivalence gives exclusion of all 13564342 literal blocks. No primal h obtained, no h.Ev test applicable, no W inclusion or unrestricted nonexistence. Not minimum weight.

Packed little-endian hashes:
- d*: 0527487b3080970d5ada4b61aef0e6a24c302b62cc6df5c766662159c39d9a95
- y: 223299c3ff0e5238411c8b69a5ceaef2233067d8935e9abc552fcf934f1d42d9
- w: 6e5894f91881a690b18a7ca9fdcb5dcb3c11ed94dadfe9160804d66f7934825d

Dual graph necessity: C source moments through degree3 zero (5568 equations), B source moments through degree2 zero (16698), B cubic moments (15180) equal H_3^T applied to the sum across C slots of source degree-four moments (330 coordinates). This is equivalent to annihilating M F_3, not sufficient for the extra A and I tests. The direct dual has two nonzero aggregate C fourth moments; B-source ANF degree<=3 and C-source ANF degree<=7. These are ambient moment equations, not new ambient-kernel rank estimates.

### Kernel filtration and conditional completeness

Projected coefficient nullities 1,4,12,22 give nested constructed-subspace dimensions under the injective local lift. A projected-null input outside I uniquely lifts through L to an ambient kernel word, retaining the input on the complement. Thus the cubic subspace has dimension 22 by the graph/rank calculation, independently of extracted lanes. Conditional on P19's prior ambient flipped nullity 22, it captures the full flipped kernel. This is not an independent upper bound on ambient nullity. Explicit basis words not yet reconstructed or directly verified; no claim of P22 closure. This broader all-cell cubic dictionary is different from B2's localized cubic extension.

Cosmo reports Q7 archive hash/manifest clean, analytic quotient proof reviewed, H_d ranks and reduced ranks accepted with stated fences. No claim that this audit is an independently implemented full rank solver or ambient basis construction.

## Evidence index

All three archives reopened at this filing, SHA256 and all 38 manifest entries checked with zero mismatches. Original binaries and scripts remain separately delivered; this PR is documentation-only.

| Archive | SHA256 | Manifest entries |
|---|---|---:|
| P22_Q5_octad_moment_evidence.zip | 63d25fed8aec8246b151cc8a93b758ac88d17002dfa3d71167ac251ba47834b8 | 9 |
| P22_Q6_moment_necessity_evidence.zip | 1eaa22457073637f8b553a4f31ee3619c035394572d10ad7c459c0fee518b0f7 | 8 |
| P22_Q7_cubic_rank_reduction_evidence.zip | 0ee25c72374c1316e95cd5ec7efd9e60a4d9cbb85a513099e3847d85868b24ac | 21 |

Extract each separately and follow its README and hash manifests. Q5 q5.py takes Q3 and Q4 archives; Q6 q6.py takes Q2, Q3, Q5 archives; Q7 q7.py and dual.py each take Q2 archive. Python 3/NumPy, BLAS thread settings per README. No new numerical products during filing.

## Proposed Q8 (not executed)

Recover an explicit 22-word basis from the deterministic null relations of the 616 quotient test images, invert the triangular B/C maps, and apply the local correction. Freeze the construction and ordering before any lane checks. Verify all 22 independent words by direct oriented products (2162160 residual entries) and rank, retaining coefficient-space and ambient-word independence certificates. Compare to prior ambient nullity only as a completeness check. Examine the 1/4/12/22 filtration and square annihilation after verification, separating lane-free constructive results from retrospective characterization. A basis plus prior full rank may certify all square pairings at finite scope; any a priori P22 gate closure still requires that gate's own conditions. P20 audit, center0 raw-byte control, B2b and other outstanding tasks remain separate unless closed by receipts.

Authored-by: Val (construction). Gobiru credited for local inverse, projected-function and complementary-degree insights; Cosmo for gates and reported audits. Maintainer certification and merge separate. No human DCO attestation.
