# ARITH-GEO BEAL-004 — canonical reduction and local arithmetic certificates

2026-12-16 Central. Parent: merged BEAL-001–003, PR #320; main pinned at 68bb302ae9af879cf61d82acb7fb8230b0b395ab. Research direction and authorization: Lucas; implementation and analysis: Val (AI-assisted). Classical integer and Eisenstein arithmetic are established mathematics; OpenAI Math Family 385 motivates the research, not an attribution of its theorem to PAN. Cosmo/Diablo audit requested, not performed here. No certification, production Fold/Vera integration, or new Beal proof.

## Replay and evidence

From this directory, run Node.js 20+:

    node verify.js > replay.json
    cmp results.json replay.json

No network or third-party dependencies. Exact integer BigInt operations for powers; bounded integer arithmetic for the small residue and factorization calculations. The filed function was executed in the tool JavaScript runtime before filing. Node CLI and CI remain pending at authoring. A dedicated path-filtered workflow replays the committed output byte-for-byte. No benchmark claim.

## A. Canonical exponent reduction — proof and witnesses

For any integer n>=3, either n has an odd prime divisor, or n=2^k with k>=2, in which case 4 divides n. Choose the least odd prime divisor d, or 4 when none exists. Put k=n/d and B=a^k for a positive integer a. Then B^d=a^n; a and B have exactly the same prime divisors (including the empty set at a=1). Therefore the original equation and the common-prime predicate are preserved under the three independent reductions. The existence of a counterexample for arbitrary exponents >=3 is equivalent to existence for exponents in {4} union the odd primes: forward by reduction, backward by inclusion. This is not a finite list of exponents. The result is an existence equivalence, not a proof of Beal or a bijection of representations. Keep original a,n and k as provenance witnesses: canonicalization alone is not injective, e.g. 2^6 and 4^3 both normalize to (4,3). The RHS slot stays distinguished; only swapping the two additive inputs is freely allowed.

The implementation accepts positive BigInt bases and safe integer exponents >=3, not arbitrary-size exponent inputs. It selects the least odd divisor by search (necessarily prime); comparison uses independent trial factorization. Check power equality using repeated squaring, and compare coprimality to each integer c=1..16. The coprimality tests are bounded corroboration, not proof of infinite prime support.

- 4,064 witnesses (n=3..256, a=1..16).
- 65,024 gcd-predicate comparisons.
- 15 domain and selector controls.
- 1,360 selected exponent 3; 112 selected exponent 4; 544 selected exponent 5. Full histogram in results.json.
- Zero assertion failures.

## B. Eisenstein split-prime law

Let Q=a^2-ab+b^2 for coprime positive integers a,b. If a rational prime p divides Q, then p cannot divide b, since otherwise p divides a too. Thus t=a/b mod p is defined and satisfies t^2-t+1=0. Consequently (-t)^3=1. For p!=3, -t cannot equal 1, since t=-1 would give 3=0 mod p. The multiplicative group mod p contains an element of order three, hence 3 divides p-1. In particular p=2 is excluded. Conversely, for p=1 mod 3 the cyclic multiplicative group has exactly two nontrivial cube roots of unity, giving two roots of the quadratic. At p=3, the quadratic has a single repeated root t=-1. These are rational prime support and residue-root facts, not ideal factorization witnesses. The BEAL-003 identity Q=(a+b)^2-3ab establishes v3(Q)=1 if 3 divides a+b, otherwise 0; gcd(a+b,Q)=gcd(a+b,3).

For all 39,895 ordered coprime pairs in [1,256]^2, exact integer trial division yields:
- 78,762 distinct (pair, prime) factors (multiplicities stored as valuations during checks, not summed as factor counts).
- 68,804 split-prime occurrences; 9,958 ramified prime-3 occurrences.
- One Q=1 case; maximum Q=65,281.
- Every factor product reconstructs Q; every exact valuation checked; every prime factor obeys the proven law.
- Independent direct quadratic-root census at all 97 primes <=512, and 52,642 factor-root comparisons for factors <=512. Larger prime factors satisfy the proved congruence law but were not subjected to that direct root-table comparison.
- Zero violations. These are same-bench corroborations, not independent-bench verification.

## C. Local residue masks — independent algorithms and a negative result

For each of the six previously selected ordered exponent signatures and moduli 9,27,7,13,19,31, partition residues by powered value and whether the underlying prime divides the base. Count all solutions by convolution of the three powered-residue histograms. Separately enumerate every ordered triple directly using repeated-squaring residues. Mask bits 1,2,4 indicate prime divides left, second left, right base respectively. Local primitive masks are 0,1,2,4. The two algorithms agree in all 288 mask cells (36 signature-modulus pairs x eight masks), over 357,612 direct triple trials. The mandatory witness (0,1,1) survives each modulus/signature. This residue witness is not a positive-integer Beal counterexample, but demonstrates why a local sieve alone cannot exclude an entire signature.

Example: (4,4,4) mod 9 gives mask counts [0,36,36,0,0,0,0,27]. A local primitive solution must have exactly one left base divisible by 3; the RHS cannot be divisible by 3. This is a necessary constraint, not global sufficiency. No entire primitive signature excluded. The residue sieve refines admissible slots rather than proving impossibility. For any finite list of moduli the witness (0,1,1) is simultaneously compatible; merely combining moduli by CRT cannot remove this obstruction.

## D. Synthetic Vera dependency-revocation test

A ten-node acyclic graph separates bounded search, imported height bound, signature coverage, remaining cases, hypothetical written-global claim, independent Lean scope/kernel/statement-match leaves, hypothetical Lean-global claim, and separate companion claim. All 256 assignments of the eight leaf flags tested against a recursive required-leaf oracle: 2,560 node verdict comparisons. When the synthetic height-bound flag is revoked, the written-global flag changes from true to false but the bounded search and separately modeled Lean branch remain true. Missing remaining-case evidence also blocks the written-global flag. Companion claim stays false unless explicitly set. The positive flags are simulated truth assignments, not an assertion that any real proof or statement match has been certified. DAG topology is fixed; no production revocation or generalized runtime safety established.

## Gate verdict

| Obligation | Status |
|---|---|
| Infinite exponent-class existence equivalence | PROVED elementary |
| Canonical implementation witnesses | PASS bounded |
| Split-prime support law | PROVED elementary |
| Factor and valuation census | PASS bounded |
| Independent algorithm mask census | PASS same bench |
| Signature exclusion by local sieve | NEGATIVE, none |
| Synthetic revocation semantics | PASS bounded fixed DAG |
| General reversible Fold integration | OPEN; original witness retention required |
| Actual height inequalities / complete Beal proof | NOT VERIFIED by PAN |
| Independent bench audit and certification | OPEN |

Next gate: see NEXT.md. Do not promote the empirical claims to independent-bench or maintainer-certified results.
