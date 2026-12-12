import GossetOrthoplex.P23.Filtration

namespace P23

/-- Binary column combination, least significant coefficient first. -/
def mix : List Nat → Nat → Nat
  | [], _ => 0
  | a :: tail, x => (if x.testBit 0 then a else 0) ^^^ mix tail (x / 2)

theorem mixLinear (cols : List Nat) : Additive (mix cols) := by
  intro x y
  induction cols generalizing x y with
  | nil => simp [mix]
  | cons a tail ih =>
    simp only [mix, Nat.testBit_xor, Nat.xor_div_two, ih]
    cases x.testBit 0 <;> cases y.testBit 0 <;>
      simp [Nat.zero_xor, Nat.xor_assoc, ← Nat.xor_assoc a a]
    · rw [← Nat.xor_assoc a, Nat.xor_comm a, Nat.xor_assoc]
    · rw [← Nat.xor_assoc a, Nat.xor_comm a, Nat.xor_assoc, cancel]

theorem throughMix {f : Nat → Nat} (h : Additive f) (cols : List Nat) (x : Nat) :
    f (mix cols x) = mix (cols.map f) x := by
  have hz : f 0 = 0 := by simpa using h 0 0
  induction cols generalizing x with
  | nil => exact hz
  | cons a tail ih =>
    simp only [mix, List.map, h _ _, ih]
    split <;> simp [hz]

def units : Nat → List Nat
  | 0 => []
  | n+1 => 1 :: (units n).map (2 * ·)

theorem doubleLinear : Additive (2 * ·) := by
  intro x y
  apply Nat.eq_of_testBit_eq
  intro i
  cases i with
  | zero => simp [Nat.testBit_xor, Nat.testBit_zero]
  | succ i => simp [Nat.testBit_succ, Nat.xor_div_two]

theorem reconstruct (n x : Nat) (bound : x < 2^n) : mix (units n) x = x := by
  induction n generalizing x with
  | zero => simp [units, mix]; omega
  | succ n ih =>
    rw [Nat.pow_succ] at bound
    rw [units, mix, ← throughMix doubleLinear, ih _ (by omega)]
    apply Nat.eq_of_testBit_eq
    intro i
    cases i with
    | zero =>
      rw [Nat.testBit_xor]
      split <;> simp_all [Nat.testBit_zero]
    | succ i =>
      rw [Nat.testBit_succ, Nat.testBit_succ, Nat.xor_div_two]
      split <;> simp

/-- The Q7 polynomial has support 0,1,5,6,7,9,11. Each shifted generator
has odd weight, so adding bit 23 to each column implements parity extension. -/
def generators := (List.range 12).map fun i => (2787 <<< i) ^^^ (1 <<< 23)
def golay := mix generators

/-- Columns of the physical sign tests g₀, g₁+g₂, g₄+g₅, …, g₂₂+g₂₃.
Coordinate 3 is unused. -/
def tests : List Nat := [1, 2, 2, 0] ++
  (List.range 10).flatMap fun i => [2^(i+2), 2^(i+2)]

def encode := mix tests
def coordinates (m : Nat) := encode (golay m)

/-- Inverse columns in message coordinates, checked in both directions below. -/
def inverseCols : List Nat :=
  [3189, 2006, 3080, 2602, 3578, 490, 1960, 504, 3048, 1786, 2232, 3002]
def recover := mix inverseCols

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

theorem recover_coordinates (m : Nat) (hm : m < 4096) : recover (coordinates m) = m := by
  unfold coordinates golay encode recover
  rw [throughMix (mixLinear tests), throughMix (mixLinear inverseCols)]
  have check : (generators.map encode).map recover = units 12 := by decide +kernel
  unfold recover encode at check
  rw [check]
  exact reconstruct 12 m hm

theorem coordinates_recover (t : Nat) (ht : t < 4096) : coordinates (recover t) = t := by
  unfold coordinates golay encode recover
  rw [throughMix (mixLinear generators), throughMix (mixLinear tests)]
  have check : (inverseCols.map golay).map encode = units 12 := by decide +kernel
  unfold golay encode at check
  rw [check]
  exact reconstruct 12 t ht

theorem mixBound {cols : List Nat} {n : Nat} (h : ∀ c ∈ cols, c < 2^n) (x : Nat) :
    mix cols x < 2^n := by
  induction cols generalizing x with
  | nil => exact Nat.two_pow_pos n
  | cons a tail ih =>
    rw [mix]
    apply Nat.xor_lt_two_pow
    · split
      · exact h a (by simp)
      · exact Nat.two_pow_pos n
    · exact ih (fun c hc => h c (List.mem_cons_of_mem _ hc)) _

theorem coordinatesBound (m : Nat) : coordinates m < 4096 :=
  mixBound (n := 12) (cols := tests) (by decide +kernel) (golay m)

theorem recoverBound (t : Nat) : recover t < 4096 :=
  mixBound (n := 12) (cols := inverseCols) (by decide +kernel) t

private theorem zeroBit (cols : List Nat) (i : Nat)
    (h : ∀ c ∈ cols, c.testBit i = false) (x : Nat) : (mix cols x).testBit i = false := by
  induction cols generalizing x with
  | nil => simp [mix]
  | cons a tail ih =>
    have ha := h a (by simp)
    have ht := ih (fun c hc => h c (List.mem_cons_of_mem _ hc)) (x / 2)
    rw [mix, Nat.testBit_xor, ht]
    split <;> simp [ha]

theorem physicalTests (g : Nat) :
    (encode g).testBit 0 = g.testBit 0 ∧
    (encode g).testBit 1 = (g.testBit 1 ^^ g.testBit 2) := by
  let rest := (List.range 10).flatMap fun i => [2^(i+2), 2^(i+2)]
  have hz := zeroBit rest 0 (by decide +kernel)
  have ho := zeroBit rest 1 (by decide +kernel)
  change ((mix (1 :: 2 :: 2 :: 0 :: rest) g).testBit 0 = _) ∧
    ((mix (1 :: 2 :: 2 :: 0 :: rest) g).testBit 1 = _)
  rw [show g.testBit 2 = (g / 2 / 2).testBit 0 by rw [Nat.testBit_succ, Nat.testBit_succ],
      show g.testBit 1 = (g / 2).testBit 0 by rw [Nat.testBit_succ]]
  simp only [mix, Nat.testBit_xor, hz, ho, ite_self, Nat.zero_xor]
  cases g.testBit 0 <;> cases (g / 2).testBit 0 <;> cases (g / 2 / 2).testBit 0 <;> decide

end P23
