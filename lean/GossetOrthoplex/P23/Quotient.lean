import GossetOrthoplex.P23.Filtration

namespace P23

/-- Equality of label images on D amounts to differing by zero or q.
The assumptions separate the geometric kernel calculation from the quotient step. -/
def SameCoset (q x y : Nat) : Prop := x ^^^ y = 0 ∨ x ^^^ y = q

theorem quotientFibres (label : Nat → Nat) (linear : Additive label)
    (D : Nat → Prop) (closed : ∀ x y, D x → D y → D (x ^^^ y)) (q : Nat)
    (ker : ∀ x, D x → (label x = 0 ↔ x = 0 ∨ x = q))
    (x y : Nat) (hx : D x) (hy : D y) :
    label x = label y ↔ SameCoset q x y := by
  rw [← xorZero, ← linear, ker _ (closed x y hx hy)]
  rfl

/-- The center-2 B projection drops the first two t-pairs. On the original
B span bit 0 already vanishes, leaving exactly bit 1 as a possible defect. -/
theorem bProjection (x y : Nat) (hx : x % 2 = 0) (hy : y % 2 = 0) :
    x / 4 = y / 4 ↔ SameCoset 2 x y := by
  have h : (x ^^^ y) % 2 = 0 := by
    have f : (x ^^^ y) % 2 ≠ 1 := by
      simp [← Nat.testBit_zero, Nat.testBit_xor, Nat.testBit_zero x, Nat.testBit_zero y, hx, hy]
    omega
  have div : (x ^^^ y) / 4 = (x / 4 ^^^ y / 4) := by
    change ((x ^^^ y) / (2*2)) = (x / (2*2) ^^^ y / (2*2))
    simp only [← Nat.div_div_eq_div_mul, Nat.xor_div_two]
  rw [← xorZero, ← div]
  unfold SameCoset
  omega

end P23
