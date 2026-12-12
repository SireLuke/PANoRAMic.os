import GossetOrthoplex.P23.Selector

namespace P23

/-- XOR of k copies, used for the fixed-cut slot multiplicities. -/
def copies (k : Nat) (b : Bool) := k.testBit 0 && b

/-- At the omitted slot 1, direct terms pair off. The 56 octads avoiding
1 cancel. Each of the other 21 contributes the leaf bit. -/
def leafCorrection (direct outside t : Bool) :=
  (direct ^^ direct) ^^ copies 56 outside ^^ copies 21 t

theorem leafSum (d a t : Bool) : leafCorrection d a t = t := by
  cases d <;> cases a <;> cases t <;> decide

/-- The 22 leaves are the eleven complete pairs starting at vertex 2.
Each tuple holds the direct term and outside term for both leaves and
their shared t. -/
def zeroCorrection : List (Bool × Bool × Bool × Bool × Bool) → Bool
  | [] => false
  | (d, a, e, b, t) :: rest =>
      leafCorrection d a t ^^ leafCorrection e b t ^^ zeroCorrection rest

theorem centerZero (pairs : List (Bool × Bool × Bool × Bool × Bool)) :
    zeroCorrection pairs = false := by
  induction pairs with
  | nil => rfl
  | cons tuple rest ih =>
    obtain ⟨d, a, e, b, t⟩ := tuple
    simp [zeroCorrection, leafSum, ih]

theorem zeroSelector (s₁ : Bool) : (true ^^ s₁) = false ↔ s₁ = true := by
  cases s₁ <;> decide

end P23
