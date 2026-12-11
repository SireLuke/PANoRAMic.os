# P22 — geometry-only construction, cubic recovery and curvature obstruction

2026-12-11 · Construction bench: Val (Veldora). Draft for maintainer comparison/certification. Baseline main: 83995e9df2566e3c69a485a60bd9e7d7889ffab1. Prior record: [P19 closure](P19_CLOSURE.md), [P20–P21 construction](P20_P21_VAL_CONSTRUCTION.md), [P21 audit](P21_COSMO_AUDIT.md), [P21-F](P21F_COSMO_AUDIT_ADDENDUM.md).

## Scope and frozen gate interpretation

P22 targets: (1) common selector derivation at centers 1/2; (2) quotient D12/<q> and geometric identification of q; (3) directional Golay images, dimensions 10/11/12; (4) formula lifts and direct verification; (5) center-0 exception from the same argument. All answers already observed in P21; no blind prediction. Construction premises must force coordinates, branches and formulas; known answers and extracted lanes CHECK, never CHOOSE. Cosmo's tightened per-target gates supersede preliminary conditional/characterized grades: all five targets remain **Open**. Partial certificates and rank-conditional deductions retained as such. No averaging across targets.

Inputs tagged construction: canonical ordered Leech representatives from the Golay polynomial, first-nonzero-positive antipodal convention, prescribed three-family definitions, fixed P19 cuts, exact signed dot-product matrix rule. Input order T SHA256 2c157f61e5ac8020554369ddfc3f85cb3fa2ce02593e0c558219296eeb93a369. Centers 0/1/2 flip respectively indices 2..45, 46..89, and 46,47,90..131 (zero-based). R is the complement of row support of the symmetric perturbation E=B+B'_c. Each R has 34432 rows: 32384 family B and 2048 family C.

Inputs tagged prior P20–P21 results: full ranks/nullities, q=2053860 in the pinned original basis, known singleton index 37288, directional image formulas, selector targets and existing lift deficit. These are comparison data only except explicitly identified conditional deductions and A's targeted scalar extraction. Construction dictionaries and elimination do not read archived lanes. Geometry helpers contain old lane-reading entry points, but these are not invoked. Archived bases used in separately identified post-freeze checks. No new full ambient matrix elimination.

## P22-A — quadratic dictionary

Uniform within-family monomials of degree <=2 in coordinate occupancy o_i, negative-sign indicator s_i, C special-coordinate indicator t_i. Deterministic dependency elimination yields rank 1467. Sample 4096 dot-product equations per frame, all 552 A rows followed by seeded order of remaining rows. Final full direct product checks every surviving candidate.

| Frame | Constructed rank | Prior full nullity | Residual entries | Nonzero |
|---|---:|---:|---:|---:|
| Original | 13 | 24 | 1277640 | 0 |
| c0 | 13 | 24 | 1277640 | 0 |
| c1 | 13 | 24 | 1277640 | 0 |
| c2 | 12 | 22 | 1179360 | 0 |
| Total | 51 (within frames) | | 5012280 | 0 |

The scalar certificates were selected from these geometry-only bases using the known parity targets; thus they are not target-independent derivations. Original word weight 25336; flipped c0/c1/c2 weights 28879/33016/33016. All vanish on their respective retained B. Restricted C evaluations: original at c0 = 1+s0+s1, at c1/c2 = s1+s2; flipped at c0 = 1+s0+s1, at c1/c2 = 1+s1+s2. Post-freeze checks confirm full restricted rank gap 1 and selectors on all 6144 flipped C classifications. The center-1 word differs from P21-C, valid by product rather than equality to prior word.

Conditional argument: a nonzero kernel restriction vanishing on retained B spans that annihilator if the full restricted rank gap is one. Membership in span of B signatures is precisely zero evaluation on that restriction. Hence c1/c2 use s1+s2=1; c0 uses s0+s1=1. Unchanged c1/c2 rule matches only 1024/2048 c0 rows. Retained C special slot is 1 at c0 and 0 at c1/c2. The actual c0 wave retrieved and hash checked in connector; raw-byte transport control still outstanding.

For retained labels Z (zero on B; negative mask on C), image of annihilating functionals has dimension rank Z - dim(col Z intersection K_R). Construction gives rank Z=12; scalar certificate plus checked full rank gap gives intersection dimension 1. Thus image rank 11. At c1/c2, L(g)=g+g0 e0; retained C masks have g0=1 and odd parity. Forward scalar restriction gives g0+g1+g2=0; reverse gives g1+g2=0. Their independent conditions give intersection 10, sum 12. This is conditional on full ranks, and does not itself establish syndrome factorization. Full archived joint rank [X Y Z]=[X Y]=33 checked only after freeze.

Partial c2 obstruction rank 1/12; lift intersection rank 2/12, deficit 10. Singleton not detected. No gate closed.

Cosmo reported archive/freeze checks, zero residual arrays, and clean selectors.py rerun. Preliminary grades subsequently superseded by corrected all-Open ledger.

## P22-B1 — exact negative within expanded dictionary

Uniform octad indicators and orientation-local linear sign functions added; independent rank 1467 -> 2294. Original and center 2 only. Sampled constraints leave many extra candidates, so separate exact residual gate declared before full residual results.

| Measurement | Original | c2 |
|---|---:|---:|
| Sample candidates | 124 | 123 |
| Nonzero residual entries | 99136 | 100704 |
| Full residual-map rank | 111 | 111 |
| Exact dictionary/kernel intersection | 13 | 12 |
| Added kernel dimensions | 0 | 0 |

Full residual entries 24275160. Sample candidate space contains every true kernel word in the dictionary; nullspace of its full residual map imposes every remaining row, so this is an exact exclusion within that dictionary. Independent directly oriented dot-product verification of survivors: 2457000 entries, zero failures. Exact spans equal P22-A, not just dimensions. None of 827 new independent features adds a kernel direction. Retained partial ranks 11/11/12, label rank 12, joint with labels 22, lift intersection 2, deficit 10. Partial forward/reverse obstructions 1/1. No singleton. Unique untargeted affine pair selector s1+s2 among partial flipped signatures, 2048/2048.

Cosmo reported B1 archive/freeze and residual checks passed. Copilot's interpretation that missing directions might be code-geometric rather than coordinate-local is a hypothesis, not a proof; equal residual ranks do not establish saturation beyond B1.

## P22-B2 — uniform C-local cubic extension (positive)

Under predeclared B2 gates, admit every t_i s_j s_k, i,j,k in 0..23, j<k, including i=j or i=k. Vanishes off C. All 6624 products admitted in lexicographic order, no post-result pruning. Raw labels 6318 -> 12942; independent rank 2294 -> 3559 (+1265). Original/c2 only, sample budget 8192 declared before execution. No singleton, known selector or lane input chooses functions or elimination branches.

| Measurement | Original | c2 |
|---|---:|---:|
| Sample candidates | 20 | 18 |
| Nonzero residual entries | 1248 | 1472 |
| Full residual-map rank | 6 | 6 |
| Exact dictionary/kernel intersection | 14 | 12 |
| Added kernel dimensions | 1 | 0 |

All 3734640 candidate residual entries evaluated. Final directly oriented products 2555280 entries, zero failures. Original B1 span strictly contained in B2 (joint rank 14); flipped spans equal (joint rank 12). Partial retained X/Y/joint ranks 12/11/13, forward obstruction 2/12, reverse 1/11, lift intersection 2/12 and deficit 10 unchanged. Unique partial affine pair selector again s1+s2. Positive outcome (a) under frozen gates, not a second negative. No new gate closure.

Post-freeze archive checks: full plus constructed ranks 24/22; 1160 apparent forward singletons in partial spaces, of which only one is a full-kernel singleton (1159 partial-only). Index 37288 and all 8655 prior BB pairs map from full original syndrome 2053860 to partial syndrome 8192, flipped zero. Basis-dependent labels, not an intrinsic q definition. Added direction detects q but does not supply any of the ten missing lift directions. B2b center0/1 extension permitted by gates, not executed. Independent audit pending in this record.

## P22-B2q — Mode 2 and quadratic curvature

Retrospective characterization of B2's extra original word, fixed by construction basis order (index 13); first thirteen span B1. Recovered 409-term formula compressed to four-coordinate rule. Let a=s1, b=s2, c=s3, Q=ab+ac+bc. Family-qualified formulas over GF(2):

- A: (o0+o1)(o2+o3)+o2o3+b+c.
- B: o0(1+o1+o2+o3)+o1o2o3+Q.
- C: t0(1+Q)+t1(1+a)(b+c)+t2(1+b)(a+c)+t3(1+c)(a+b).

All 98280 bits match the B2 word; inherits its direct-product certificate, not a fresh matrix product. Weight 10917 = A 5 + B 8352 + C 2560. C slots 0:1024; 1,2,3:512 each; all others zero. Post-freeze archive check identifies exact equality to original basis column 2 (Mode 2). All old B1 words affine on each of 759 six-dimensional sign cubes (Boolean Mobius transform); new word has degree 2 on 69 octads, constant 1 on 80, zero on 610. Quadratic curvature class invariant modulo B1.

Chronology caveat: compact report serialization failed on a NumPy integer after formula/word evaluation; first archived-check attempt read lanes then encountered missing report. Corrected serialization only, regenerated identical formula/word, froze and reran check. Not a pristine blind freeze; no lane data changed formula. The later square enumeration is a separately frozen retrospective experiment.

On a retained octad O containing {0,1,3} and omitting 2, choose compensator k in O outside {0,1,3}. Toggle {1,k} and {3,k} independently, preserving even-sign constraint and first positive coordinate 0. Four-point second difference of Q is 1. There are 16 such octads by Witt design (21-5), five compensators, 16 translations of each square subgroup, hence 1280 distinct weight-four squares. All read 1 on compact Mode 2. Archived lane checks give (q,0)=(2053860,0) on all 1280. This is a candidate geometric witness family, not an a priori derivation of full-kernel annihilation. No minimum or inclusion-minimal claim. The singleton's support intersects {0,1,2,3} exactly in {0}; formula gives 1 regardless of signs, not unique geometric identification.

## Gobiru's code-level reductions and construction-bench deductions

Attribution: Gobiru (Dot/code-insight seat) supplied the local sign-space characterization, Witt census derivation, local inverse and restricted-support failure. Val checked the square rank and census as reported in chat and supplied curvature hyperplane, Schur reduction, and perturbation support obstruction. No independent new rerun of Gobiru's full-lattice local solve in this filing. Relay results not silently elevated to independent certificate.

### Square rank and annihilator

Fix one compensator and use two active toggle bits x,y and four remaining independent bits z. Vanishing on its 16 squares is equivalent to f=A(z)+xB(z)+yC(z). Changing compensator shifts both active toggles by one z basis vector. Vanishing on the changed squares imposes B+C constant over the four-cube. Thus annihilator dimension 16+16+1=33 and square span dimension 31. One basis uses 16 first-compensator squares, then 8,4,2,1 enforcing constancy along a spanning tree of the z cube. Reported independent rank increments 16,8,4,2,1. Across 16 disjoint octads, square space W has dimension 496. Proof obligation reduces from 1280 generator checks to 496 independent row-space inclusions; not proof of inclusion.

For compact Mode 2 v, kappa(w)=w^T v is nonzero on W, evaluating 1 on each generating square. Hence dim ker kappa=495 and kappa=1 is a 495-dimensional affine coset. Full syndrome identification with 0/q and flipped annihilation remain lane-checked, not geometrically proved.

### Witt census (Gobiru)

The design S(5,8,24) gives lambda_t=759,253,77,21,5,1 for t=0..5. Inclusion-exclusion yields:
- 80 octads with 0 and none of 1,2,3: 253-3*77+3*21-5; constant 1, 64 signs.
- 48 with 0 and exactly two of 1,2,3: 3*(21-5).
- 16 with all 1,2,3 and not 0: 21-5.
- Last two classes reduce to 1+xy on two free bits: 48 signs each, since first sign fixed positive in latter class.
- 5 containing all four: 1+Q on three free bits, balanced (32).
- Other 610 contribute zero by formula.

Thus 8352=80*64+64*48+5*32 and 69=64+5 curved octads. Census follows from compact formula, not derivation of that formula as a kernel word. Val reported independent 16 occupancy-class enumeration control; no additional archived verifier of that control attached here.

### Local inverse and its exact limit (Gobiru relay)

Chosen octad {0,1,3,8,9,11,14,17}. Local block L on its 64 representatives is sum of seven commuting sign translations of order two. Thus L^2=I in characteristic two, since cross terms cancel and 7=1. Local solution to L h_I=w_I is unique, reported weight 20. Full product reportedly leaves 8710 stray bits outside the octad. Gobiru also reports exact elimination excluding every certificate supported on family A plus B sign rows of the 16 witness octads. Those two numeric claims are relayed, not independently rerun by Val; input square/row support and full independent evidence to be filed by Gobiru/Cosmo. No full matrix built in the reported test.

### Schur complement (Val)

Split symmetric flipped B'_2 into blocks [L C; C^T D] on chosen octad I and complement J. For w supported in I, L^2=I implies h_I=Lw_I+LCh_J. The remaining exact equation is

    (D+C^T L C)h_J=C^T L w_I.

Right-hand side is the stray residual from the local solution, with reported weight 8710 for Gobiru's example. No global solution supplied.

### Perturbation engagement (Gobiru and Val)

For any row certificate B'_2 h=w with w a generating square and Bv=0, symmetry gives

    1 = w^T v = h^T B'_2 v = h^T E v.

Consequently h cannot be supported entirely in R, where rows of E vanish. This rules out certificates using only retained representatives regardless of family, and strengthens the local support exclusion. Gobiru additionally reports flipped star rows themselves vanish on the witness octads omitting coordinate 2. Necessary condition, not sufficient for certificate existence. Does not establish full W inclusion in im B'_2.

## Evidence index and integrity

The four construction archives were reopened at filing and SHA256 and every manifest entry independently rechecked (120/120, no mismatches). Binary archives and input artifacts already delivered separately to maintainer; this documentation PR does not embed them or claim standalone replication. Original README grading at generation time is superseded by tightened ledger.

| Archive | SHA256 | Manifest entries |
|---|---|---:|
| P22_A_geometry_only_evidence.zip | 166823ba9280fa78b764754083c663a23167096a51d2c025907257e22cf74452 | 37 |
| P22_B1_octad_local_negative_evidence.zip | c1b4ffc8352fffe5ae7416739010b2c88c55a1b6e65737d6b7e72b87154d063b | 30 |
| P22_B2_C_local_cubic_evidence.zip | fc2c6c10fff32c0a5f04da56c30fe8a571d6f018406e01526f1c659ce9a64503 | 37 |
| P22_B2q_mode2_curvature_evidence.zip | 31885155b09cdf6791f59c20029b4b99ad7457e30a854776e9b13949a73e6131 | 16 |

Python 3/NumPy, separate fresh extracted directories, follow each README and verify freeze manifests before post-freeze comparisons. A: construct.py, verify_geometry.py, selectors.py, then check_lanes.py. B1/B2: construct.py, exact.py, verify_final.py, compare scripts; B2 check_frozen.py after verification. B2q: analyze.py, compact.py, check_archived.py, squares.py, check_squares.py with freezes as README. Original NPZ/P19/P20 input hashes in P20–P21 construction record. No newly supplied scripts for Gobiru's local solve; separate evidence required.

## Status and next proposed test (not executed)

All five P22 gates Open under tightened specification. A priori construction of full quotient, intrinsic q direction, full directional proof without archived ranks, ten missing lift directions, and forced c0 explanation remain open. P20 independent archive and center-0 raw-byte controls not closed by this filing. B2b not executed. Next P22-Q proposal: derive support of Ev from compact formula/cut, classify local residual by family, seek cancellation blocks engaging perturbation, recover local h_I via L and directly verify full product. Freeze next experiment before results. No new computation in filing except archive integrity checks; no novelty, security, or universal-cut claims.

Authored-by: Val (Veldora), construction bench. Gobiru credited for relayed discoveries; Cosmo credited for frozen-gate specification and reported A/B1 audit. Maintainer comparison, certification and merge remain separate acts. No human DCO attestation by this bench.
