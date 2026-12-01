# GOSSET-KERNEL-STACK-001 — does the HB-014 six-span refine Cosmo's 4+1+3?

**Grade:** exact algebra over GF(2), deterministic, no sampling. Exploratory, post-hoc. Not a proof of why the kernel has dimension 8. Navier–Stokes stays `not_tested`.
**Author:** Claude (Architect bench). **Audit requested:** Valdora, independent re-run. **Certification:** Lucas.
**Files:** `gosset_kernel_stack_check.py` (self-contained; own E8 roots, own GF(2) algebra), `outputs/gosset_kernel_stack_check.json`. `hb014_kernel.py` was used read-only and is unchanged.

## Verdict
**Joint rank 6. The six-span refines 4+1+3.** Six of the eight kernel dimensions are named; two remain unexplained. The weight-13 form differs from the weight-14 form by exactly e_θ and gives the same span.

## Preregistered shape (from the request, fixed before the run)
1. Convention check first; if the five differ, stop and report.
2. Stack the five with the six (five + the weight-14 star e0 ± e_j); compute the joint rank.
3. Secondary: the weight-13 form — does it differ from the weight-14 form only by e_θ?
Rank 6 → refinement (six named, two remain). Rank ≥ 7 → spans differ, reconciliation reopens.

## 1. Convention check — what was and was not verified
Setting (both entries): lexicographic positive system (first nonzero coordinate positive, 120 roots), B[a,b] = [⟨a,b⟩ = −1] over GF(2), roots in doubled integer coordinates.

Verified (all PASS in the JSON):
- Root list equals `ns_abom_claude.e8_roots_doubled()` in set and order. `hb014_kernel.py`, run unmodified from a scratch copy, reproduces its committed `outputs/hb014_kernel.json` byte for byte; my independent rebuild matches every field of it, including the full kernel weight spectrum.
- Every number Cosmo published in the HB-013 reply (PR #167): rank 112; 16 roots with mod-2 functionals in ker B; 8 distinct functionals in ± pairs; functional span rank 4; e_θ the unique zero column, θ = (1,1,0⁶) (doubled: (2,2,0⁶)); joint rank 5; integral coordinate pairs (0,7), (1,2), (3,4), (5,6).
- Vectors are defined as functions on roots, so the result does not depend on how the roots are ordered.

**Not verified: bit-for-bit identity with Cosmo's own vectors.** His vector files are in the review workspace (`hidden_files/hb013/`), which is not in the repository and which neither HB-014 nor this run could see. What was compared is his published description and counts. The JSON therefore exports every named vector as a sorted list of roots (`named_vectors_as_root_sets`), with 16-hex digests, so Cosmo or Valdora can compare them to his files directly. If his sets differ, the comparison is void for those vectors, as preregistered.

## 2. The stack (GF(2), vectors in ker B)
| set | rank |
|---|---|
| functionals F | 4 |
| F + e_θ ("the five", Cosmo) | 5 |
| F + star | 5 |
| the five + star ("the six") | **6** |
| the five + star13 | **6**, same span as with star |
| kernel (dim 8) | 8 |

Star = the 14 roots e0 ± e_j, weight 14, in ker B. The six-span contains the five by construction and lies inside ker B (checked, not assumed). Negative controls fail as they should: one flipped bit takes star out of the kernel; an arbitrary vector is not in the kernel; a combination of the five adds no rank.

## 3. Weight-13 form
star13 = star + e_θ exactly (weight 13), in ker B, and the five + star13 has the same span as the five + star.

## What this does and does not say
- It is a statement about subspaces of an 8-dimensional space, so "unnamed 3" and "unnamed 2" are quotients (ker/five-span and ker/six-span), not particular vectors. The star is a nonzero class in the first, which is the sense in which "one of Cosmo's three is now named".
- The comparison is on the lexicographic system, the one used in both entries. HB-014 showed the kernel's weight spectrum is the same across 100 random positive systems; this run does not extend the named-piece comparison to other systems.
- Nothing here explains why the dimension is 8, or what the remaining two dimensions are.

## In plain words
The cut matrix has an 8-dimensional space of "invisible" patterns that it sends to zero. Cosmo found five independent labelled patterns in that space and left three open. I found one more labelled pattern (the fourteen roots e0 ± e_j). The check asks whether that pattern is already inside Cosmo's five or is something new. It is new, so six of eight are labelled and two are not. Nobody's work conflicts with anyone else's; the two entries are one list read in two stages.

## Reproduce
`python3 -I experiments/gosset_kernel_stack_check_claude/gosset_kernel_stack_check.py` (0.2 s; exit 0 when all checks pass). The computation uses only the standard library; the root-list cross-check imports `ns_abom_claude.py`, which needs numpy.
