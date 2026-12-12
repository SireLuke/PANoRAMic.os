import GossetOrthoplex.P23.Filtration

namespace P23

/-- All XORs of subsets of the listed signatures. -/
def spans : List Nat → Nat → Prop
  | [], x => x = 0
  | a :: as, x => spans as x ∨ spans as (x ^^^ a)

def LinearBit (f : Nat → Bool) := ∀ a b, f (a ^^^ b) = (f a ^^ f b)
def Kills (f : Nat → Bool) (rows : List Nat) := ∀ a ∈ rows, f a = false

theorem spanKilled {f : Nat → Bool} (hf : LinearBit f) (rows : List Nat) (x : Nat)
    (kill : Kills f rows) (hx : spans rows x) : f x = false := by
  induction rows generalizing x with
  | nil =>
    have hz := hf 0 0
    rw [show x = 0 from hx]
    simpa using hz
  | cons a tail ih =>
    have rest : Kills f tail := fun b hb => kill b (List.mem_cons_of_mem _ hb)
    rcases hx with hx | hx
    · exact ih x rest hx
    · simpa [hf x a, kill a (by simp)] using ih (x ^^^ a) rest hx

/-- Inductively separate x and x+a from the tail. If both witnesses
detect a, their sum kills a and still detects x. -/
theorem separator (rows : List Nat) (x : Nat) (hx : ¬spans rows x) :
    ∃ f, LinearBit f ∧ Kills f rows ∧ f x = true := by
  induction rows generalizing x with
  | nil =>
    have bit : ∃ i, x.testBit i = true := by
      apply Classical.byContradiction
      intro h
      apply hx
      apply Nat.eq_of_testBit_eq
      intro i
      simp [show x.testBit i = false from Bool.eq_false_iff.mpr (fun hi => h ⟨i, hi⟩)]
    obtain ⟨i, hi⟩ := bit
    exact ⟨(·.testBit i), fun _ _ => Nat.testBit_xor .., by simp [Kills], hi⟩
  | cons a tail ih =>
    obtain ⟨f, hf, kf, fx⟩ := ih x (fun h => hx (Or.inl h))
    obtain ⟨g, hg, kg, gx⟩ := ih (x ^^^ a) (fun h => hx (Or.inr h))
    cases fa : f a with
    | false => exact ⟨f, hf, by simpa [Kills, fa] using kf, fx⟩
    | true =>
      cases ga : g a with
      | false =>
        rw [hg, ga, Bool.xor_false] at gx
        exact ⟨g, hg, by simpa [Kills, ga] using kg, gx⟩
      | true =>
        refine ⟨fun y => f y ^^ g y, ?_, ?_, ?_⟩
        · intro b c
          simp only [hf b c, hg b c]
          cases f b <;> cases f c <;> cases g b <;> cases g c <;> decide
        · intro b hb
          rcases List.mem_cons.mp hb with rfl | hb
          · simp [fa, ga]
          · simp [kf b hb, kg b hb]
        · rw [hg, ga] at gx
          simp_all

/-- A unique nonzero restriction on C turns span membership into one bit. -/
theorem selector (rows : List Nat) (c : ι → Nat) (trace : ι → Bool)
    (realized : ∃ f, LinearBit f ∧ Kills f rows ∧ ∀ i, f (c i) = trace i)
    (unique : ∀ f, LinearBit f → Kills f rows →
      (∀ i, f (c i) = false) ∨ (∀ i, f (c i) = trace i)) (i : ι) :
    spans rows (c i) ↔ trace i = false := by
  constructor
  · obtain ⟨f, hf, k, h⟩ := realized
    rw [← h i]
    exact spanKilled hf rows _ k
  · intro ht
    apply Classical.byContradiction
    intro hn
    obtain ⟨f, hf, k, hx⟩ := separator rows _ hn
    rcases unique f hf k with h | h <;> simp [h i, ht] at hx

theorem positiveSelector (s₁ s₂ : Bool) :
    (true ^^ s₁ ^^ s₂) = false ↔ s₁ ≠ s₂ := by
  cases s₁ <;> cases s₂ <;> decide

end P23
