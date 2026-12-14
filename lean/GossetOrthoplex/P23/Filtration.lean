import Std

/-! Binary operators act on packed masks. The geometric obligations are explicit:
the graded square is identity and the endpoint coupling kills the low extension. -/
namespace P23

def Additive (f : Nat → Nat) : Prop := ∀ x y, f (x ^^^ y) = f x ^^^ f y

theorem cancel (x y : Nat) : x ^^^ (x ^^^ y) = y := by
  rw [← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]

theorem xorZero (x y : Nat) : x ^^^ y = 0 ↔ x = y := by
  constructor
  · intro h
    have e := cancel x y
    rwa [h, Nat.xor_zero] at e
  · rintro rfl
    exact Nat.xor_self _

def step (e : Nat → Nat) : Nat → Nat := fun x => e (e x)

def power (e : Nat → Nat) : Nat → Nat → Nat
  | 0, x => x
  | n+1, x => e (power e n x)

theorem powerAdd (e : Nat → Nat) (n m x : Nat) :
    power e (n+m) x = power e m (power e n x) := by
  induction m with
  | zero => rfl
  | succ m ih => exact congrArg e ih

/-- With F 0 = {0}, Q10's F_d is indexed here by d+2.
Truncated subtraction lets a descent pass the bottom level. -/
def Descends (F : Nat → Nat → Prop) (f : Nat → Nat) (k : Nat) : Prop :=
  ∀ i x, F i x → F (i-k) (f x ^^^ x)

theorem doubleDescent {F : Nat → Nat → Prop} {e : Nat → Nat} {k : Nat}
    (h : Additive e) (lower : Descends F e k) : Descends F (step e) (k+k) := by
  intro i x hx
  have hh := lower (i-k) _ (lower i x hx)
  rw [h, Nat.xor_assoc, cancel, Nat.sub_sub] at hh
  exact hh

theorem additiveStep {e : Nat → Nat} (h : Additive e) : Additive (step e) :=
  fun x y => by simp only [step, h _ _]

structure Filtered (e : Nat → Nat) (F : Nat → Nat → Prop) : Prop where
  linear : Additive e
  bottom : ∀ x, F 0 x → x = 0
  graded : Descends F (step e) 1

/-- On one graded piece J sums and broadcasts the 24 slots. H broadcasts
the same contribution in every slot, so JH and JJ vanish in characteristic two. -/
def gradedMap (J H : Nat → Nat) (v : Nat × Nat) :=
  (v.1, H v.1 ^^^ (v.2 ^^^ J v.2))

theorem gradedSquare (J H : Nat → Nat) (linear : Additive J)
    (jj : ∀ x, J (J x) = 0) (jh : ∀ x, J (H x) = 0) (v : Nat × Nat) :
    gradedMap J H (gradedMap J H v) = v := by
  simp only [gradedMap, linear _ _, jh, jj, Nat.zero_xor, Nat.xor_zero]
  rw [← Nat.xor_assoc (H v.1), cancel,
      Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]

/-- Interface to a degree calculation on actual sign cubes. The action is
required only at the current level, and matching top coefficients lower degree. -/
theorem fromGrades {e : Nat → Nat} {F : Nat → Nat → Prop}
    (linear : Additive e) (bottom : ∀ x, F 0 x → x = 0)
    (stable : ∀ i x, F i x → F i (e x))
    (top : Nat → Nat → Nat × Nat)
    (lower : ∀ i x y, F i x → F i y → top i x = top i y → F (i-1) (x ^^^ y))
    (J H : Nat → Nat → Nat)
    (action : ∀ i x, F i x → top i (e x) = gradedMap (J i) (H i) (top i x))
    (linJ : ∀ i, Additive (J i)) (jj : ∀ i x, J i (J i x) = 0)
    (jh : ∀ i x, J i (H i x) = 0) : Filtered e F := by
  refine ⟨linear, bottom, ?_⟩
  intro i x hx
  have he := stable i x hx
  apply lower i _ _ (stable i _ he) hx
  rw [action _ _ he, action _ _ hx]
  exact gradedSquare _ _ (linJ i) (jj i) (jh i) _

variable {e : Nat → Nat} {F : Nat → Nat → Prop}

theorem lowInverse (h : Filtered e F) {x : Nat} (hx : F 4 x) : power e 8 x = x := by
  have a := additiveStep h.linear
  have d := doubleDescent a h.graded
  have d' := doubleDescent (additiveStep a) d
  exact (xorZero _ _).mp (h.bottom _ (d' 4 x hx))

theorem globalInverse (h : Filtered e F) {x : Nat} (hx : F 12 x) : power e 32 x = x := by
  have a := additiveStep h.linear
  have b := additiveStep a
  have c := additiveStep b
  have d := doubleDescent a h.graded
  have d' := doubleDescent b d
  have d'' := doubleDescent c d'
  have d''' := doubleDescent (additiveStep c) d''
  exact (xorZero _ _).mp (h.bottom _ (d''' 12 x hx))

/-- A x + D y = 0 and Dᵀ x + E y = 0, with T = E^7 Dᵀ.
Only the two BC inputs in the argument need level witnesses. -/
theorem kernelGraph (h : Filtered e F) (A D Dt : Nat → Nat) (x y : Nat)
    (hy : F 12 y) (low : F 4 (Dt x)) (kill : D (power e 7 (Dt x)) = 0) :
    (A x ^^^ D y = 0 ∧ Dt x ^^^ e y = 0) ↔
    (A x = 0 ∧ y = power e 7 (Dt x)) := by
  have right : e (power e 7 (Dt x)) = Dt x := lowInverse h low
  constructor
  · rintro ⟨top, bot⟩
    have same := ((xorZero _ _).mp bot).symm.trans right.symm
    have eq : y = power e 7 (Dt x) := by
      calc
        y = power e 32 y := (globalInverse h hy).symm
        _ = power e 31 (e y) := powerAdd e 1 31 y
        _ = power e 31 (Dt x) := by rw [same, right]
        _ = power e 7 (Dt x) := by
          have fix := lowInverse h low
          rw [powerAdd e 8 23, fix, powerAdd e 8 15, fix, powerAdd e 8 7, fix]
    rw [eq, kill, Nat.xor_zero] at top
    exact ⟨top, eq⟩
  · rintro ⟨top, rfl⟩
    simp [top, kill, right]

end P23
