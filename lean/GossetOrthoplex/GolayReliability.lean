import Std

/-!
Reliability of the Step 4 systematic binary code. Words are packed in the low
24 bits. Acceptance is specified by radius three, independent of any search
or syndrome implementation. No property of SHA-256 or storage is assumed.
-/
namespace GolayReliability

/-- The rows in step3/golay_memory_address.py, most significant bit first. -/
def parityRows : List Nat := [
  0b110111000101, 0b101110001011, 0b011100010111, 0b111000101101,
  0b110001011011, 0b100010110111, 0b000101101111, 0b001011011101,
  0b010110111001, 0b101101110001, 0b011011100011, 0b111111111110 ]

def parity : List Nat → Nat → Nat
  | [], _ => 0
  | a :: tail, x => (if x.testBit 0 then a else 0) ^^^ parity tail (x / 2)

def encode (x : Nat) := (x <<< 12) ^^^ parity parityRows.reverse x

def weight : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, w => w % 2 + weight n (w / 2)

private theorem cancel (x y : Nat) : x ^^^ (x ^^^ y) = y := by
  rw [← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]

private theorem linear (rows : List Nat) (x y : Nat) :
    parity rows (x ^^^ y) = parity rows x ^^^ parity rows y := by
  induction rows generalizing x y with
  | nil => simp [parity]
  | cons a tail ih =>
    simp only [parity, Nat.testBit_xor, Nat.xor_div_two, ih]
    cases x.testBit 0 <;> cases y.testBit 0 <;>
      simp [Nat.zero_xor, Nat.xor_assoc, ← Nat.xor_assoc a a]
    · rw [← Nat.xor_assoc a, Nat.xor_comm a, Nat.xor_assoc]
    · rw [← Nat.xor_assoc a, Nat.xor_comm a, Nat.xor_assoc, cancel]

theorem encode_xor (x y : Nat) : encode (x ^^^ y) = encode x ^^^ encode y := by
  simp only [encode, linear, Nat.shiftLeft_xor_distrib, Nat.xor_assoc]
  rw [← Nat.xor_assoc (y <<< 12), Nat.xor_comm (y <<< 12), Nat.xor_assoc]

theorem triangle (n x y : Nat) : weight n (x ^^^ y) ≤ weight n x + weight n y := by
  induction n generalizing x y with
  | zero => simp [weight]
  | succ n ih =>
    rw [weight, weight, weight, Nat.xor_div_two]
    have h := ih (x / 2) (y / 2)
    have bit := Nat.testBit_xor x y 0
    simp only [Nat.testBit_zero] at bit
    by_cases hx : x % 2 = 1
    · omega
    by_cases hy : y % 2 = 1
    · omega
    have hz : (x ^^^ y) % 2 ≠ 1 := by
      intro h1
      rw [decide_eq_true h1, decide_eq_false hx, decide_eq_false hy] at bit
      contradiction
    omega

private def check (x : Nat) : Bool := x == 0 || decide (8 ≤ weight 24 (encode x))

-- Factor the finite check into 64 groups to bound reduction depth.
set_option maxHeartbeats 12000000 in
set_option maxRecDepth 4096 in
private theorem certificate :
    ((List.range 64).all fun i => (List.range 64).all fun j => check (64*i+j)) = true := by
  decide +kernel

theorem minimum (x : Nat) (hx : x < 4096) (hn : x ≠ 0) : 8 ≤ weight 24 (encode x) := by
  have row := List.all_eq_true.mp certificate (x / 64) (List.mem_range.mpr (by omega))
  have cell := List.all_eq_true.mp row (x % 64) (List.mem_range.mpr (by omega))
  rw [show 64 * (x / 64) + x % 64 = x by omega] at cell
  simpa [check, hn] using cell

theorem attained : weight 24 (encode 2) = 8 := by decide +kernel

theorem distance {a b : Fin 4096} (hab : a ≠ b) :
    8 ≤ weight 24 (encode a ^^^ encode b) := by
  rw [← encode_xor]
  apply minimum
  · exact Nat.xor_lt_two_pow (n := 12) a.isLt b.isLt
  · intro h
    have eq := cancel a.val b.val
    rw [h, Nat.xor_zero] at eq
    exact hab (Fin.ext eq)

/-- A checked decoder must return a candidate exactly when this holds. -/
def accepts (word : Nat) (a : Fin 4096) : Prop :=
  weight 24 (encode a ^^^ word) ≤ 3

private theorem near {a b : Fin 4096} {e : Nat} (he : weight 24 e ≤ 4)
    (hb : accepts (encode a ^^^ e) b) : b = a := by
  by_cases hne : b = a
  · exact hne
  have bound := triangle 24 (encode b ^^^ (encode a ^^^ e)) e
  rw [Nat.xor_assoc, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero] at bound
  have h := distance hne
  unfold accepts at hb
  omega

/-- Up to three errors, the set of candidates is the intended singleton. -/
theorem recover (a b : Fin 4096) (e : Nat) (he : weight 24 e ≤ 3) :
    accepts (encode a ^^^ e) b ↔ b = a := by
  refine ⟨near (by omega), ?_⟩
  rintro rfl
  simpa [accepts, cancel] using he

/-- Exactly four errors leave the decoder with no candidate. -/
theorem reject_four (a b : Fin 4096) (e : Nat) (he : weight 24 e = 4) :
    ¬ accepts (encode a ^^^ e) b := by
  intro hb
  have eq := near (by omega) hb
  rw [eq, accepts, cancel] at hb
  omega

/-- F and G can recover all six slices under a per-block budget.
The address has a separate error budget given by recover. -/
theorem recover_tag (a b : Fin 6 → Fin 4096) (e : Fin 6 → Nat)
    (he : ∀ i, weight 24 (e i) ≤ 3) :
    (∀ i, accepts (encode (a i) ^^^ e i) (b i)) ↔ b = a := by
  constructor
  · exact fun h => funext fun i => (recover _ _ _ (he i)).mp (h i)
  · rintro rfl i
    exact (recover _ _ _ (he i)).mpr rfl

theorem reject_tag (a b : Fin 6 → Fin 4096) (e : Fin 6 → Nat)
    (i : Fin 6) (he : weight 24 (e i) = 4) :
    ¬ (∀ j, accepts (encode (a j) ^^^ e j) (b j)) := by
  exact fun h => reject_four _ _ _ he (h i)

/-- Remove three set bits from encode 2. Starting at zero, these five
flips put the received word inside the radius-three ball of address 2. -/
theorem five_wrong :
    weight 24 9920 = 5 ∧ accepts (encode 0 ^^^ 9920) 2 ∧ ¬ accepts (encode 0 ^^^ 9920) 0 := by
  unfold accepts
  decide +kernel

end GolayReliability
