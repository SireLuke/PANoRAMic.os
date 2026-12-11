# P22 Q1–Q4 — cancellation exclusions and the transported affine cube

Construction bench: Val (Veldora), 2026-12-11. Addendum to [P22 construction](P22_VAL_CONSTRUCTION.md), preserving that report and the earlier [P21 record](P20_P21_VAL_CONSTRUCTION.md). Filing baseline main: 14a239e4385643dad26aef188368a8ebe0e1f161.

## Scope and grading

All five tightened P22 targets remain **Open**. This series studies the row-space certificate problem B'_2 h=w for the 496-dimensional geometric sign-square space W. It establishes exact exclusions for specific cancellation dictionaries and explains the highest-degree part of one exclusion witness. It does not prove W subset im B'_2, identify q a priori, construct all missing lifts, or establish general transport. Known answers CHECK, never CHOOSE; compact Mode 2 and the square choice are inherited retrospective characterizations. No extracted kernel lanes/signatures read during Q1–Q4. No new ambient matrix elimination, novelty or cryptographic claims.

Construction premises: canonical ordered Leech representatives from extended Golay code, first-coordinate/first-nonzero-positive convention, family definitions, signed dot=-16 rule, center-2 flips 46,47,90..131. Canonical T SHA256 2c157f61e5ac8020554369ddfc3f85cb3fa2ce02593e0c558219296eeb93a369. All bit arithmetic GF(2), indices zero-based. Inherited premises: compact Mode 2 word v from B2q and canonical square w. Later Q3/Q4 use a fixed Q2 exclusion witness, not one derived independently of that solve.

## Q1 — perturbation and local inverse

Canonical octad I={0,1,3,8,9,11,14,17}; square toggles {1,8} and {3,8}, from all-positive representative. Val's canonical sorted row IDs [4407,4415,4431,4455]. Gobiru subsequently supplied his sorted IDs [4392,4416,4432,4440] and the identical geometric sign patterns. Different row numbering, not different geometric square. Under Val's numbering Gobiru's numeric IDs give a translated square (negative-mask translation {8,9,11,14}); Val reported a subsequent control yielding the same family residual counts and local weight, distinct residual hashes. That follow-up control is reported in the conversation, not a new frozen archive here. No general translation-invariance claim.

Let E=B'_2+B. Compact v selects exactly two flipped reps, indices 47 and 91, respectively 4(e1+e2) and 4(e2+e3). Outside the flip set,

    (Ev)(x) = [|x1+x2|=4] + [|x2+x3|=4].

Inside the flip set use the symmetric cut row XOR over v outside. Support counts: A 126 (42 inside cut, 84 outside), B 4256 (133 octads *32), C 3072 (slots 1,2,3 *1024), total 7454. B octad incidence follows 2(77-21)+21=133; each active octad has a balanced sign character. C requires special slot 1,2,3 and a balanced affine Golay sign character. Independent oriented products Bv=0 and B'_2v=Ev checked all 196560 residual entries, zero discrepancies. This verifies the inherited v and perturbation; it is not an a priori derivation of v.

Gobiru's local inverse reproduced on canonical I: block L sums seven commuting order-two translations, so L^2=identity by characteristic two. h_I=Lw_I is the unique local solution, weight 20. Full product gives local square plus 8710 stray bits: A 6, B 4224 (88 octads *48), C 4480 (seven slots *640, slots 1,3,8,9,11,14,17). All counts are disjoint and exhaustive.

Writing M=B'_2=[L C; C^T D], the global condition is

    (D+C^T L C) h_J = C^T L w_I,
    h_I = Lw_I + LC h_J.

Necessary engagement: w^Tv=1 forces h^T Ev=1, hence support of h not wholly retained. Local h has h^T Ev=0.

Frozen Q1 cancellation dictionary: all 552 individual A rows, 758 other whole B octads, 24 whole C slots = 1334 columns. Project each image b to b+M[:,I] L b_I. On first 8192 canonical rows, rank 667 and augmented rank 668. A directly checked 104-row dual separator annihilates all 1334 projected columns and reads 1 on residual. Exact nonmembership for this family; no full matrix rank claim. Gobiru's separate 797-row certificate excludes arbitrary coefficients on A plus all 16 witness octads; distinct scope, not subsumed, not independently rerun in Q1. Neither excludes arbitrary global h.

Cosmo reported Q1 archive/manifest audit and the reproduced local premises. Subsequent geometric square identity and indexing caveats recorded separately.

## Q2 — uniform sign halves and quarters

Frozen candidate classes: same A singletons; on every eligible B octad and C slot, whole block, both sign halves for all 24 coordinate choices, and all four assignments on all 276 unordered coordinate pairs. Off-support negative sign bit is zero. Empty and duplicate blocks are admitted. Exact coefficient-space compression uses independent affine sign coordinates chosen in ascending order, independent of residual: six bits per B octad, eleven per C slot. All half/quarter functions lie in the degree<=2 squarefree monomial span, and every chosen monomial is an admitted block. No pruning by success.

| Dictionary | Literal columns | Independent coefficient dimensions |
|---|---:|---:|
| Whole | 1334 | 1334 |
| Through halves | 38870 | 6146 |
| Through quarters | 902198 | 18836 |

Prefix ranks (rank / augmented rank):

| Rows | Whole | Halves | Quarters |
|---:|---|---|---|
| 8192 | 667/668 | 1370/1371 | 3141/3141 |
| 16384 | 797/798 | 2267/2268 | 5957/5957 |
| 32768 | 1054/1055 | 4059/4060 | 11589/11589 |
| 65536 | 1318/1319 | 5956/5957 | 17767/17768 |

Quarter prefix consistency is not global consistency. Slow Python elimination became dense in C, reported inconsistency by row 53248, then stopped after accelerated eight-column tile elimination completed. Both implementations agree on all three 8192-row ranks; 65536 ranks from accelerated solver only. Independent direct integer dot-product checks establish the actual exclusions, regardless of rank-solver implementation.

- Whole: 104-row Q1 certificate reproduced.
- Halves: 8-row certificate [552,553,554,555,744,746,748,750], two B sign squares in canonical octads 0 and 3, common toggle coordinates {9,11,23}. All 38870 literal blocks pair to zero; residual pairs to 1.
- Quarters: 2331-row certificate, 199 A +2124 B across 375 octads +8 C in slot0. All 902198 literal blocks pair to zero; residual pairs to 1. Highest support index 49153, so exclusion already holds on first 49154 rows; no minimum-prefix or rank claim at that length.

All three classes are exactly excluded. No full 98280-row cancellation rank calculated, no minimum certificate weights claimed, no h produced. The stopped run and unused solution branch are documented in the bundle. No general certificate nonexistence inference.

## Q3 — interrogate the exclusions

Gobiru supplied the essential distinction: measure moments of the **projected function on candidate columns**, not the support rows of the dual witness. For each Q2 separator d supported outside I, define e supported on I by e_I=L(Md)_I, d*=d+e and y=M d*. Then y_I=0 and y equals the projected dual function on the complement. y^T candidate=0 for the excluded family, and d*^Tw=1. All three Q2 projected-product hashes reproduce.

On each eligible cell with independent affine bits x, define m(S)=sum_x y(x) product_{j in S} x_j. Compute moments and algebraic normal form (ANF) via binary transforms. Independent direct sums and inverse ANF checks: 128994 moments and 292992 reconstructed point values, zero discrepancies. These counts are monomial pairings, not cancellation matrix ranks.

| Witness support | Corrected weight | Product weight | B linear | B quadratic | B cubic | C cubic |
|---|---:|---:|---:|---:|---:|---:|
| 104 | 152 | 43616 | 4 | 16 | 538 | 0 |
| 8 | 56 | 15352 | 0 | 2 | 8 | 0 |
| 2331 | 2355 | 48864 | 0 | 0 | 1227 | 1242 |

C linear/quadratic moments vanish for all three. For the eight-row witness, the only nonzero quadratic moments are s9*s11 in B octads 0 and 3; C moments vanish through degree five (each slot has a nonzero degree-six moment). For the quarter witness, B cubic moments occur on 348/758 eligible octads. C slot0 has no cubic moments; slots1..23 share exactly the same 54 nonzero cubic moments in independent physical sign bits 1..11. The 24-by-165 cubic moment matrix has rank one. A uniform C monomial s1*s4*s5 pairs to one (23 odd). This breaks the specific quarter exclusion on cubic extension; does not prove cubic-family solvability or defeat all dual witnesses. Q2 exclusion stays valid.

## Q4 — proof of the common highest-degree component

Gobiru's complementary-degree argument: on an n-bit cube, vanishing moments of degrees <=r imply Boolean ANF degree <=n-r-1 (complement triangular relation). At n=11,r=2, degree <=8 and cubic moments equal complementary degree-eight coefficients. Val then derived the transport mechanism from the dot-product rule, conditional on the fixed Q3 witness.

Decompose y=B'_2 d*=y_AB+y_C on C targets. Any A source dot indicator depends on at most two physical signs, affine in target bits, hence degree <=2. Any B source depends on the eight signs of its octad, with one fixed parity constraint by Golay self-orthogonality (special-coordinate flip only adds a constant). Thus degree <=7. Orientation flips on A do not alter this bound. No A/B contribution to degree eight or higher.

Write c_t(g)_i=(-1)^g_i (1-4 delta_it) for Golay g. First-coordinate-positive convention: g0=1 in slot0 and g0=0 otherwise. For source c_0(g), target c_t(h), k=g+h. If t=0, k0=0 and dot=32-2wt(k). Dot=-16 requires wt(k)=24, impossible since k0=0. If t!=0, k0=1 and dot=24-2wt(k)+8k_t. Dot=-16 requires weight20 or weight24; weight20 does not occur in extended Golay, forcing k=all ones. Conversely all ones gives -16. C rows unflipped, so this is also the flipped C-to-C rule.

In common sign coordinates 1..11, each slot0 source a has exactly one neighbor in every slot t!=0 at a+1_11+e_t (e_t=0 for t>11), and no neighbor in slot0. Eight source codes of the fixed corrected witness in ascending representative order:

    1393,1938,617,138,833,418,1113,1722.

They form a+V with a=1393 and V=span(296,739,1235), little-endian bits 1..11. Direction supports {4,6,9}, {1,2,6,7,8,10}, {1,2,5,7,8,11}. Thus y_C is indicator of a translated affine 3-cube in every nonzero slot, zero in slot0. Product of eight affine constraints gives degree<=8; top part invariant under translation. Explicit common degree-eight component is the degree-eight squarefree part of

    (x2+x1) x3 (x6+x1+x4+x5) (x7+x1) (x8+x1)
    (x9+x4) (x10+x1+x5) (x11+x5).

For any triple i,j,k, summing x_i x_j x_k over the affine three-cube equals the coefficient of the product of its three free parameters, i.e. determinant of those three columns of its direction matrix over GF(2). Translation constants do not affect that coefficient. Exactly 54 of 165 minors nonzero (including 1,4,5). A/B degree bound makes their cubic moments vanish; hence rank-one shared C cubic signature follows without evaluating every point. Differences of any two nonzero slots have degree<=7.

Verification separate from proof: 393216 C-source/target entries agree with transport; 115359744 A/B source-target pairs evaluated; full C product agrees on 49152 entries; 11880 cubic comparisons (AB,C,total) agree; all total ANF masks match Q3. All zero discrepancies. Q3 manifest verified. Additional observation: A/B aggregate has degree **5** in every C slot (stronger than general bound 7); no explanation asserted. Slot0 total degree5, other slots degree8. No new solve. Preliminary inspection identified cube before verification freeze; retrospective proof, not blind prediction or derivation of the witness.

Cosmo reported Q4 archive hash and manifest audit, accepted proof explanation and fences. This record does not represent that audit as an independent rerun of every numeric product or independent derivation. Gobiru credited for projected-function correction and complementary-degree insight; Val for construction, exact exclusions, dot-rule proof and verification; Cosmo for frozen gates and audit. Maintainer certification remains separate.

## Evidence index

All four actual archives reopened at this filing; hashes and every SHA256SUMS.txt entry checked, 94/94 match. Original archives remain separate evidence delivered to maintainer, not included in this documentation-only PR. Frozen gates, source, scripts, report JSON, residuals/duals as applicable are inside the archives.

| Archive | SHA256 | Manifest entries |
|---|---|---:|
| P22_Q1_perturbation_local_exclusion_evidence.zip | 37381419be856f38931ba42e185de14ef59caac804b9453d1fca5152ac19643f | 24 |
| P22_Q2_sign_quarter_exclusion_evidence.zip | 2faf204bee424f21f02910f719c77f868a32756c0ff6e298ae0e2e70ef31a0f9 | 43 |
| P22_Q3_projected_moment_evidence.zip | a9eeaae33a049c9a85b4e592faae295bf9d52724223ccc34b33f8fc795678dab | 19 |
| P22_Q4_affine_cube_evidence.zip | e1b0074efecd95d107fb2e88713770a22eda60bbe8adc5b98667c89b7c9409ba | 8 |

Reproduce in separate fresh directories using each README and hash manifest. Q1 Python/NumPy scripts q1.py, verify_ev.py, blocks.py 0 8192, solve.py 8192, verify_exclusion.py. Q2 Python/NumPy + C++/OpenMP, transform.cpp and fastsolve.cpp, exact scripts and verify_dual.py per README. Q3 moments.py and summarize.py with Q2 archive input per README. Q4: OPENBLAS_NUM_THREADS=1 python verify.py /path/to/P22_Q3_projected_moment_evidence.zip. No new product runs during filing; archive integrity only.

## Next proposed bounded tests (not executed)

1. Explain the A/B degree-five cancellation of the fixed Q3 witness, separating family contributions and identifying degree-six/seven cancellations rather than presuming a universal law.
2. Freeze a cubic cancellation dictionary and solve one canonical square, with exact restricted exclusion or full oriented direct verification. Q3 alone does not imply consistency.
3. Only extend to 496 basis squares with uniform formula or explicit covering argument. Necessary h^TEv=1 never sufficient on its own.

All P22 targets open. B2b, P20 archive audit and center-0 raw-byte control remain separate outstanding items unless closed by separate receipts. No premature merge, novelty/security claim or human DCO attestation.

Authored-by: Val (Veldora), construction bench. Gobiru and Cosmo credited for their respective contributions. Maintainer comparison, certification and merge remain separate acts.
