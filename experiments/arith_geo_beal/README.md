# ARITH-GEO: BEAL-001–003 (2026-12-16)

Research direction: Lucas (maintainer); implementation, analysis and filing: Val (ChatGPT, AI-assisted). Source mathematics and claimed Beal proofs: OpenAI Math family 385 authors; external Lean verification: Andrew Sutherland / MIT. Classical Eisenstein arithmetic and E8 root-system facts are imported mathematics, not PAN discoveries. Cosmo and Diablo independent audit requested in prose only; neither has yet audited this bundle. Maintainer certification and merge separate.

## Scope and sources

Beal asks whether positive integers a,b,c and exponents x,y,z>=3 with a^x+b^y=c^z must share a prime in all three bases. A primitive solution would have pairwise coprime bases, since any prime dividing two terms divides the third. The written proof and separate Lean proof are distinct. We reproduce a conditional finite component, not the full conjecture or the analytic height bound.

- [Written manuscript and verification](https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026)
- [Upstream finite-check README](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/verification/README.md), observed blob a7a0396f64551855a1f2c52b306ade01e7cc3902.
- [Upstream direct search](https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/verification/direct/direct.cpp), read in this session.
- [Formalization scope](https://github.com/openai/math/blob/main/lean/docs/385.md)
- [MIT verification](https://math.mit.edu/~drew/beal/). External verification is not a PAN replay of Lean.

## Replay

Run with Node.js 20+ from this directory:

    node verify.js > replay.json
    cmp results.json replay.json

No packages or network. Full replay uses a 16 MiB low-word presence array plus exact membership buckets, power sets and BigInt generation. The exact filed function was executed in the tool JS runtime before filing; Node CLI and repository CI not yet observed. No wall-clock benchmark claim. Earlier chat reported a C++ run (10.33 seconds); original C++ bytes/log unavailable here, so not archived as verified evidence. This JS implementation is a fresh executable reproduction.

## BEAL-001 — conditional finite search

Let S={1} union {b^e < N: b>=2,e>=4}; T=S union {b^3 < N: b>=1}. Enumerate each unordered pair with repetition x<=y in S, count x+y and y-x in T, and test gcd(x,y)=1 on hits. This intentionally matches the upstream definition, including 1. Any bounded solution having at least two exponent slots >=4 is captured by sum or difference depending on which slot holds the remaining power. Unbounded cases and cases with two or more exponent-three slots require additional arguments. Bounds are strict; positive differences are enforced by T membership (0 absent).

Exactness: generate BigInt powers; split each into low 24 bits and remaining high word. All high values and carries fit well within the exact integer range of JS Number for k<=57. A missing low word rules out membership; positive filters undergo exact high-word comparison in the same bucket. No floating approximations to powers, no probabilistic false positives. The sum/difference carry and borrow implement exact addition/subtraction. Pair gcd on BigInt only after membership.

| k (N=2^k) | S | T | pairs | sum hits | difference hits | primitive |
|---|---:|---:|---:|---:|---:|---:|
| 24 | 121 | 354 | 7381 | 22 | 26 | 0 |
| 36 | 775 | 4789 | 300700 | 46 | 59 | 0 |
| 57 | 23299 | 546773 | 271433350 | 167 | 258 | 0 |

Full boundary reproduces all five upstream observables (S,T,pairs,sums,differences) and zero coprime hits. Same-bench reproduction, not independent-bench audit. Does not establish the imported 2^57 height inequality or full Beal theorem.

## BEAL-002 — Eisenstein norm and A2 inside E8

Use doubled E8 coordinates: 112 roots with two signed entries +/-2, and 128 roots with all entries +/-1 and even number of negatives. Each has squared length 8 in this scaling. Ordered pairs dot=-4 generate the six distinct roots +/-a,+/-b,+/-(a+b); deduplicate by sorted root indices. Results: 240 roots, 13,440 ordered pairs, 1,120 six-root subsystems, every complement has 72 orthogonal roots (consistent with E6; no independent root-type classification here). There are 12 ordered simple pairs per subsystem. On every retained representative, verify 49 coefficient pairs u,v in [-3,3]: |u a+v b|^2=8(u^2-uv+v^2); 54,880 checks. The equality for all integer u,v follows directly by expanding the Gram form. With omega^2+omega+1=0 the Eisenstein norm is u^2-uv+v^2. The ordinary E8 normalization uses a/2,b/2, squared norm 2 per root. This is a lattice-plane correspondence, not a ring embedding in E8 (no intrinsic multiplication asserted), nor a direct sum decomposition of E8 or a Beal proof.

## BEAL-003 — local arithmetic gate

For coprime positive a,b, let Q=a^2-ab+b^2. Then v_3(Q)=1 if 3 divides a+b, and 0 otherwise. Proof: Q=(a+b)^2-3ab. If 3 divides a+b, coprimality implies 3 does not divide ab, so Q/3 is nonzero mod 3. Otherwise Q is nonzero mod 3. Also gcd(a+b,Q)=gcd(a+b,3ab)=gcd(a+b,3), by coprimality. Hence all shared rational prime support of the two factors is confined to 3. The Eisenstein prime pi=1-omega has norm 3; 3 is a unit times pi^2, so v_pi(a+omega b)=v_3(Q) (unique prime above 3), and v_pi(a+b)=2v_3(a+b). These statements use classical Eisenstein factorization, not E8 structure.

Exact finite corroboration for a,b in [1,256], ordered, gcd=1: 39,895 pairs; 9,958 ramified, 29,937 unramified, zero violations.

Local residue census: all ordered residue triples for moduli 9,27,7,13,19,31 and six ordered exponent signatures (3,3,3), (3,3,4), (3,4,4), (4,4,4), (3,5,7), (5,7,11). Each local primitive triple has at most one base divisible by the underlying prime; count separately all-unit and one-nonunit cases. 36 cells in results.json. Every cell has local primitive solutions; no global signature is excluded. Notably (3,3,3), (3,4,4), (4,4,4) have zero all-unit triples mod 9 and 27; (3,3,3) also zero mod 7 and 13. For (3,3,4) mod 9 there are 18 all-unit and 90 one-nonunit triples. Do not treat a unit-only obstruction as a primitive obstruction. Indeed (0,1,1) is a local primitive witness for every modulus and signature. No local-to-global inference.

## Claim ledger

| Claim | Grade |
|---|---|
| Published direct search counts | REPRODUCED on this bench |
| Exact power membership filter | Implemented; arithmetic proof above; independent adversarial tests open |
| E8 A2 count and complement-size histogram | COMPUTED |
| All-coefficient norm preservation | PROVED from Gram identity |
| Prime-3 norm valuation and gcd law | PROVED elementary, finite valuation corroboration |
| 36 residue census cells | COMPUTED, exploratory |
| Height bound / complete written or formal proof | NOT VERIFIED by PAN |
| Fold or Vera production implementation | NOT IMPLEMENTED |
| Novel theorem, cryptographic application, or attribution claim beyond this work | NOT CLAIMED |

Read NEXT.md for decision gates. Independent audit, CI and maintainer certification open.
