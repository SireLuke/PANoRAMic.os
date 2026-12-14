import GossetOrthoplex.P23.Geometry

namespace P23

/-- Hyperplanes in the bijective test coordinates. -/
def forward (t : Nat) : Prop := t.testBit 0 = t.testBit 1
def reverseImage (t : Nat) : Prop := t.testBit 1 = false

theorem forwardPhysical (m : Nat) : forward (coordinates m) ↔
    (golay m).testBit 0 = ((golay m).testBit 1 ^^ (golay m).testBit 2) := by
  unfold forward coordinates
  rw [(physicalTests _).1, (physicalTests _).2]

theorem reversePhysical (m : Nat) : reverseImage (coordinates m) ↔
    (golay m).testBit 1 = (golay m).testBit 2 := by
  unfold reverseImage coordinates
  rw [(physicalTests _).2]
  cases (golay m).testBit 1 <;> cases (golay m).testBit 2 <;> decide

/-- Explicit inverse indexing proves the exact count without enumerating a table. -/
def Counts (p : Nat → Prop) (n : Nat) (listAt index : Nat → Nat) : Prop :=
  (∀ i, i < n → listAt i < 4096 ∧ p (listAt i) ∧ index (listAt i) = i) ∧
  (∀ t, t < 4096 → p t → index t < n ∧ listAt (index t) = t)

theorem forwardCount :
    Counts forward (2^11) (fun i => 4 * (i / 2) + 3 * (i % 2)) (· / 2) := by
  unfold Counts forward
  simp only [Nat.testBit_succ, Nat.testBit_zero, decide_eq_decide]
  constructor <;> intros <;> refine ⟨?_, ?_⟩ <;> try omega
  all_goals constructor <;> omega

theorem reverseCount :
    Counts reverseImage (2^11) (fun i => 4 * (i / 2) + i % 2)
      (fun t => 2 * (t / 4) + t % 2) := by
  unfold Counts reverseImage
  simp only [Nat.testBit_succ, Nat.testBit_zero, decide_eq_false_iff_not]
  constructor <;> intros <;> refine ⟨?_, ?_⟩ <;> try omega
  all_goals constructor <;> omega

theorem intersectionCount :
    Counts (fun t => forward t ∧ reverseImage t) (2^10) (4 * ·) (· / 4) := by
  unfold Counts forward reverseImage
  simp only [Nat.testBit_succ, Nat.testBit_zero, decide_eq_decide, decide_eq_false_iff_not]
  constructor
  · intro i hi
    exact ⟨by omega, ⟨by omega, by omega⟩, by omega⟩
  · intro t ht h
    exact ⟨by omega, by omega⟩

theorem fullSum (t : Nat) (ht : t < 4096) :
    ∃ a b, a < 4096 ∧ b < 4096 ∧ forward a ∧ reverseImage b ∧ a ^^^ b = t := by
  by_cases h : t.testBit 1 = true
  · refine ⟨3, 3 ^^^ t, by decide, Nat.xor_lt_two_pow (n := 12) (by decide) ht,
      by unfold forward; decide, ?_, cancel _ _⟩
    unfold reverseImage
    rw [Nat.testBit_xor, h]
    decide
  · exact ⟨0, t, by decide, ht, by unfold forward; decide, by simpa [reverseImage] using h, Nat.zero_xor _⟩

end P23
