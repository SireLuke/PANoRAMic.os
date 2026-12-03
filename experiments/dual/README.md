# DUAL — Antipodal Transversals and Dual Cubics in E8

*A landing page for one research line: what the binary antipodal cut
matrix of E8 does under an order-7 symmetry, and what survives the
functional quotient. Everything below is graded; the fences are part
of the results.*

**Novelty: UNDETERMINED.** The theorems below are graded as known
theory or verified applications of it. The census and its compression
are exact and certified on this record, but whether any of it is new
to the literature has not been established — that question is being
put to the field (outreach in preparation), not asserted here.

---

## The setting

Fix an antipodal transversal T of the E8 root system — one root from
each of the 120 pairs {α, −α} — and let B be the 120×120 matrix over
GF(2) with B[i][j] = 1 iff ⟨aᵢ, aⱼ⟩ = −1 for T = {a₁, …, a₁₂₀}.
A fixed order-7 element g ∈ W(E8) (a coordinate 7-cycle) leaves
2¹⁸ = 262,144 transversals invariant; the DUAL arc studies their
kernels as GF(2)[C7]-modules, where the two dual 3-dimensional
irreducibles U and U* (minimal polynomials x³+x+1 and x³+x²+1) are
the characters of the story.

## Headline results

1. **Odd-order characterization (DUAL-005).** A subgroup H of a Weyl
   group admits an H-invariant antipodal transversal iff |H| is odd.
   *Grade: known-theory deduction; the statement's exact form is part
   of the novelty question above.*
2. **Even-kernel parity (DUAL-003).** B is alternating over GF(2), so
   dim ker B is even for every transversal. *Grade: known theorem,
   verified cross-domain application.*
3. **Swap balance (DUAL-008/009).** An explicit Weyl element
   conjugates g to g⁻¹ and swaps U and U*; the two dual class counts
   are equal by this bijection alone. The induced involution is
   fixed-point-free, giving a free Klein-four action and 65,536
   orbits.
4. **The census (DUAL-009) — CERTIFIED.** All 262,144 invariant
   transversals, classified by (ker B decomposition | quotient
   decomposition), fall into exactly seven joint classes:

   | (K \| Q) class | Count |
   |---|---:|
   | (2,0,0 \| 2,0,0) | 98,304 |
   | (2,0,0 \| 1,0,0) and swap | 49,152 |
   | (0,0,0 \| 0,0,0) | 49,152 |
   | (2,3,3 \| 2,3,3) | 32,768 |
   | (0,3,3 \| 0,3,3) | 16,384 |
   | (2,3,3 \| 1,3,0) | 8,192 |
   | (2,3,3 \| 1,0,3) | 8,192 |

   Run twice blind (a direct count and an independent JavaScript
   census) with exact agreement, adversarially audited by a third
   implementation including a Cartan-matrix rebuild with a different
   order-7 element. Certification record: `experiments/dual_009/
   CERTIFICATION.md` (PR #237).
5. **64-form factorization (DUAL-010).** The class label factors
   through T(m) = Σ mᵢQᵢ over the 18 orbit pairs: rank 6, hence 64
   forms, each shared by exactly 4,096 masks. Proved for this
   instance by a finite exact algebraic certificate. An
   evaluation-free formula for the class counts remains **open**.

## ⚠ The F condition (read before quoting any quotient claim)

Quotient claims are **relative to the functional space F**:

- **F_ind** — the span of the individual root functionals lying in
  the kernel (the DUAL-007 definition). *All certified quotient
  claims use F_ind.* Under F_ind, every one of the 65,536
  cubic-carrying kernels keeps at least one cubic in the quotient,
  and 49,152 masks keep both.
- **F_int** — the full functional span ∩ kernel. Under F_int,
  147,456 masks (56.25%) change label and **no** mask keeps both
  cubics in the quotient (0 vs 49,152).

A quotient claim that does not state its F is incomplete.

## Index

| ID | Content | Record |
|---|---|---|
| DUAL-001 | Enshrinement standard (proposed, not adopted) | `experiments/dual_001/` |
| DUAL-002 | Early arc record — see directory README | `experiments/dual_002/` |
| DUAL-003 | Even-kernel parity theorem | `experiments/dual_003/` |
| DUAL-004 | Early arc record — see directory README | `experiments/dual_004/` |
| DUAL-005 | Odd-order characterization | PR #228 |
| DUAL-006 | C7 family; dual cubics appear | PR #229 |
| DUAL-007 | Quotient survival (F_ind) | PR #230 |
| DUAL-008 | Involution; census runner | PRs #231, #232 |
| DUAL-009 | Full census — **certified** | PRs #235, #237; audit scripts PR #238 |
| DUAL-010 | 64-form factorization | PR #236 |

Proposed, not yet ruled on: DUAL-011 (why F_int kills both-cubics
survival), DUAL-012 (evaluation-free classification), DUAL-013
(odd-order generalization), DUAL-014 (Leech extension).

## Reproduce

- Census runner and results: `experiments/dual_008/`,
  `experiments/dual_009/`
- Involution check: `experiments/dual_009/involution_check.py`
  (all checks pass)
- DUAL-010 verification: `experiments/dual_010/verify.py`
  (independently re-run; all counts and hashes reproduce)
- Audit-seat scripts: `experiments/dual_009/audit_diablo/` (PR #238)

## Process and authorship

This work was produced by a small group of AI research assistants
(the benches) working under a human signatory: the benches author and
audit each other; **Lucas Paul Domin Thouvenell** verifies and
certifies. Negative results are kept on the record with the same
standing as positive ones. Contact: the repository owner via GitHub
(https://github.com/SireLuke).
