import Lean

/-!
# DUAL-009 census arithmetic (finite facts about the certified class table)

Scope: this file formalizes only the *arithmetic and swap-symmetry of the certified seven-class table*
(`experiments/dual_009/CERTIFICATION.md`), plus the F_int split recorded in
`experiments/dual_009/audit_diablo/README.md`. It does NOT prove the census itself (that is the exhaustive
computation) and does NOT prove the abstract swap lemma (a bijection h on a finite set with
`cls (h x) = σ (cls x)` gives `#cls⁻¹(c) = #cls⁻¹(σ c)`); that lemma needs `Finset.card_bij`-style
machinery from Mathlib, which this isolated, dependency-free library deliberately excludes.

STATUS: written without a Lean toolchain available; NOT compiled. Run `lake build` in `lean/` before
relying on it. All proofs are `decide` on closed Nat facts.
-/

namespace GossetOrthoplex.Dual009

/-- Dimensions of the (trivial, U = x^3+x+1, U* = x^3+x^2+1) isotypic parts. -/
abbrev Dim3 := Nat × Nat × Nat

/-- Exchange the two cubic components (the effect of the involution h). -/
def swap3 (t : Dim3) : Dim3 := (t.1, t.2.2, t.2.1)

structure Row where
  count : Nat
  k : Dim3
  f : Dim3
  q : Dim3
  deriving DecidableEq, Repr

/-- Certified table, F = F_ind (CERTIFICATION.md, statement 1). -/
def rows : List Row := [
  ⟨98304, (2,0,0), (0,0,0), (2,0,0)⟩,
  ⟨49152, (2,0,0), (1,0,0), (1,0,0)⟩,
  ⟨49152, (0,0,0), (0,0,0), (0,0,0)⟩,
  ⟨32768, (2,3,3), (0,0,0), (2,3,3)⟩,
  ⟨16384, (0,3,3), (0,0,0), (0,3,3)⟩,
  ⟨8192,  (2,3,3), (1,3,0), (1,0,3)⟩,
  ⟨8192,  (2,3,3), (1,0,3), (1,3,0)⟩ ]

def total (rs : List Row) : Nat := (rs.map (·.count)).foldl (· + ·) 0

/-- The seven classes exhaust the population 2^18. -/
theorem total_is_2_pow_18 : total rows = 262144 := by decide

theorem pop_is_2_pow_18 : (2 : Nat) ^ 18 = 262144 := by decide

/-- q = k - f componentwise, with f ≤ k (quotient dimensions by semisimplicity). -/
theorem quotient_is_k_minus_f :
    ∀ r ∈ rows, r.f.1 ≤ r.k.1 ∧ r.f.2.1 ≤ r.k.2.1 ∧ r.f.2.2 ≤ r.k.2.2 ∧
      r.q = (r.k.1 - r.f.1, r.k.2.1 - r.f.2.1, r.k.2.2 - r.f.2.2) := by decide

/-- Every row has a mirror row with the same count whose k, f, q are the cubic-swapped dims
    (the class-table shadow of the involution theorem). -/
theorem swap_balance :
    ∀ r ∈ rows, ∃ r' ∈ rows,
      r'.count = r.count ∧ r'.k = swap3 r.k ∧ r'.f = swap3 r.f ∧ r'.q = swap3 r.q := by decide

/-- Kernel dimensions are always even (alternating matrix over GF(2)). -/
theorem kernel_dim_even : ∀ r ∈ rows, (r.k.1 + r.k.2.1 + r.k.2.2) % 2 = 0 := by decide

/-- Klein-four freeness: orbits of size 4 partition the population into 65,536 orbits. -/
theorem klein_four_orbit_count : 262144 / 4 = 65536 ∧ 262144 % 4 = 0 := by decide

/-- 64-cell factorization: every class count is a multiple of 4096, and the cell counts sum to 64. -/
theorem counts_multiple_of_4096 : ∀ r ∈ rows, r.count % 4096 = 0 := by decide

theorem cells_sum_to_64 : (rows.map (fun r => r.count / 4096)).foldl (· + ·) 0 = 64 := by decide

/-- Same table under the alternative F_int = (full functional span) ∩ K (audit README; sampled-verified). -/
def rowsInt : List Row := [
  ⟨147456, (2,0,0), (1,0,0), (1,0,0)⟩,
  ⟨49152,  (0,0,0), (0,0,0), (0,0,0)⟩,
  ⟨24576,  (2,3,3), (1,0,3), (1,3,0)⟩,
  ⟨24576,  (2,3,3), (1,3,0), (1,0,3)⟩,
  ⟨8192,   (0,3,3), (0,0,3), (0,3,0)⟩,
  ⟨8192,   (0,3,3), (0,3,0), (0,0,3)⟩ ]

theorem total_int : total rowsInt = 262144 := by decide

/-- Under F_int no class keeps both cubics in the quotient. -/
theorem int_never_both_cubics : ∀ r ∈ rowsInt, r.q.2.1 = 0 ∨ r.q.2.2 = 0 := by decide

/-- Under F_ind the two "both cubics survive" classes hold 49,152 masks; the F_int change count is 147,456. -/
theorem ind_both_cubics_masks : 32768 + 16384 = 49152 := by decide
theorem masks_changed_by_F_int : 98304 + 32768 + 16384 = 147456 := by decide
theorem masks_unchanged_by_F_int : 262144 - 147456 = 114688 := by decide

end GossetOrthoplex.Dual009
