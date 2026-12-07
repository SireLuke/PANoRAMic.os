# ATSSC / DUAL-CTRL-003 — Independent audit (Diablo seat)

Date: 2026-12-06. Audited: PR #268 head `45d6294` (`CTRL003_ORBIT_CRITERION.md`, `orbit_count.py`, `MAGMA_REPRODUCTION_EXPANDED.md`).
Update 2026-12-06 (later): #268 has since been merged to main; main's `experiments/atssc/orbit_count.py` is byte-identical to the audited head, so every result below applies to main. The input-contract tightening discussed with Val (rejecting booleans, uniform ValueError) is still not in main as of 2026-12-07 (booleans are still accepted); documented limitation, not a correctness defect.
Status: **AUDIT RESULT ONLY. NOT CERTIFIED. Lucas retains certification authority.** #268 and #266 are both merged to main (2026-12-07 state); this PR adds only the audit report, script and output. No novelty or external endorsement claimed. Cosmo's provenance audit has since landed (ATSSC-CLOSURE-001, #279) as a separate seat's report; it does not replace this certification step.

Reproduce: `python3 -I experiments/atssc/audit_ctrl003.py experiments/atssc/orbit_count.py <independent_a3_audit.py>` (the second file is the CTRL-002 audit script, now on main as `experiments/atssc/independent_a3_audit.py` via #266; part 3 of the audit needs it) (stdlib only, ~5 s). The counter is imported unmodified; every reference number comes from explicit enumeration of transversals. Audit script SHA-256: `de2c8508a3270ee49de8b4d9d36ceb28e9a289d77db9a57a81267c7825202d28`.

## Verdict

Theorem: correct as stated. Counter: correct on everything tested. One cosmetic input-handling inconsistency; no wrong answer found. No counterexample.

## 1. Theorem and proof

Statement (X finite, j a free involution, H acting by permutations commuting with j): an H-invariant transversal exists iff no h, x satisfy h(x) = j(x); then there are 2^k, k = number of H-orbits on X/j; otherwise none.

Checked and sound. Three steps the proof compresses, written out:
- Obstruction: orbit O satisfies O = j(O) iff some x in O has j(x) in O iff h(x) = j(x) for some h. An invariant T containing x contains all of O, hence j(x), so T is not a transversal. If T avoids O it misses the pair {x, j(x)}, again not a transversal. Both directions agree.
- Parity: if no orbit equals its partner, j acts on the set of H-orbits without fixed points, so the number of orbits is even and equals 2k, where k is also the number of H-orbits on X/j.
- Uniqueness: an invariant transversal is a union of orbits taking exactly one of {O, j(O)} for each partner pair, so the choices are independent and there are 2^k.

Hypotheses: "H commutes with j" is needed, not decoration. Without it j does not map orbits to orbits and H does not act on X/j. Example: X = {0,1,2,3}, j = (01)(23), H = <(0 2)> has no h with h(x) = j(x), yet its point-orbits {0,2},{1},{3} number 3 (odd), so "2^k" has no meaning. The code rejects such inputs. H may be infinite as long as its action on X is finite.

## 2. Counter (`count_invariant`)

Logic is correct: traversal using only forward generator images is a full orbit search because a permutation of a finite set has its inverse among its powers; validation checks the right commutation, g[j(i)] = j(g[i]); the parity argument above guarantees `k//2` is exact when admissible.

Evidence:
- PR's own `self_test()`: PASS.
- 9,300 random abstract actions (up to 6 pairs, 0-3 generators, labels randomly scrambled): 0 mismatches against brute force; 4,409 admissible, counts 1,2,4,8,16,32,64 all observed.
- All 98 subgroups of B3 (the full centralizer of j on 6 points): 0 mismatches.
- A3: for all 98 subgroups of Aut(A3) from the CTRL-002 census, three generator sets each (all elements, a greedy minimal set, a random generating set) agree with brute force and with my CTRL-002 table: trivial 64; the 3 sigma-type subgroups 16 each; the 4 C3 subgroups 4 each; all other 90 subgroups 0.
- Result does not depend on the generating set chosen.

## 3. Controls

Positive: A3 trivial 64, Nebe 16 (PR); the random and B3 batteries above.
Negative: Weyl transposition 0; j itself as generator 0; non-commuting generator rejected.
Empty: X empty gives 1, also with an empty-permutation generator; a nonempty generator on empty X is rejected.
Malformed: wrong length, duplicate entries, out of range, negative indices, odd n, fixed point in j, j not an involution, non-commuting generator all raise ValueError. **Nothing invalid ever returned a number.**

Minor findings (cosmetic, no wrong output):
1. Wrong types (None, float entries, a flat permutation instead of a list of permutations) raise TypeError, not the ValueError the self-test and docs imply.
2. Boolean entries are accepted silently (`[True, False]` is read as `[1, 0]`).
3. `self_test()` is thin for a certified criterion; suggest adding the random brute-force comparison.

## 4. Comparison with the 98-subgroup census

Exact agreement (section 2). The census and the counter use different code paths and models (honest root vectors versus a bare partner/generator list), so this is a real cross-check, not a rerun.

## 5. Expanded MAGMA receipt

Internally consistent. Row-vector convention with U G U^T = G is the right isometry test. In simple-root coordinates U swaps coordinates 1 and 3, mapping the six listed representatives to themselves as a set and fixing exactly (1,1,1) and (0,1,0), matching the reported 2; order 48 matches. Scope is as stated: it concerns one transversal and one involution, not the census. `T eq S` is meaningful only because `ShortestVectors` returns one vector per +- pair, which the first receipt's six-vector listing supports. Not independently executed here (no MAGMA).

## 6. Limitations before D4

1. The theorem is generic, so D4 needs no new theory, only enumeration. But the interpretation does not transfer: in D4, -1 lies in W, so -w0 = identity and the A3 construction "Nebe witness = -w0" gives nothing. Any D4 witness must be defined independently. Any subgroup containing -1 is inadmissible.
2. Smoke test of the counter on D4 (Aut computed, order 1152, contains -1; **not a D4 census, no claim made**): of the cyclic subgroups, involutions split 12 admissible (512 = 2^9 invariant transversals each) versus 127 inadmissible; order-3 elements give 16 (48 elements) or 64 (32 elements); order-6 admissible ones give 8 (96 elements); all of orders 4, 8, 12 give 0. Brute-force cross-check on 100 random subgroups: 0 mismatches.
3. The theorem counts invariant transversals only. It does not give stabilizers (which subgroups fix a given T), orbit sizes under Aut, or classes up to conjugacy; the D4 census needs Burnside or orbit enumeration separately, as CTRL-002 did.
4. It says nothing about geometric structure of a transversal (for example closure under addition); invariance is pure combinatorics. Keep GF(2)/E8 kernel observables separate, as the ledger already states.
5. The counter checks commutation with j, not membership in Aut(Phi). Statements about automorphisms need a separate check.
6. Admissible subgroup lattice for D4 is much larger than A3's 98; enumerating all subgroups needs engineering, but the counter itself is cheap (all 1152 cyclic counts ran in seconds).

## Attribution

Independent audit and scripts: Diablo (Claude) bench. Theorem, counter, receipts: Val and maintainer. Certification: Lucas.
