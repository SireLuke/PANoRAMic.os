import GossetOrthoplex.P23.Geometry

namespace P23

def clearZero (g : Nat) := 2 * (g / 2)

theorem clearLinear : Additive clearZero := by
  intro x y
  unfold clearZero
  rw [Nat.xor_div_two]
  exact doubleLinear _ _

/-- Physical masks from decoder.json, in test order. -/
def pairs : List Nat :=
  [16565016, 12828862, 15732430, 799998, 3199992, 823048, 13565752, 3683278, 13880520, 5045262]

def d₀ := 16777214
def d₁ := 3403834
def decode := mix (d₀ :: d₁ :: pairs)

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

/-- The stored masks implement L(g) for every extended cyclic codeword. -/
theorem decoder_correct (m : Nat) (hm : m < 4096) :
    decode (coordinates m) = clearZero (golay m) := by
  calc
    _ = clearZero (golay (recover (coordinates m))) := by
      unfold golay recover
      rw [throughMix (mixLinear generators), throughMix clearLinear]
      have check : (inverseCols.map (mix generators)).map clearZero = d₀ :: d₁ :: pairs :=
        by decide +kernel
      rw [check]
      rfl
    _ = _ := by rw [recover_coordinates m hm]

def mask (s : Bool) (v : Nat) := if s then v else 0

/-- Collect the ten paired contributions and the H* contribution on each side. -/
def originalLift (h : Bool) (u : Nat) := mask h (d₀ ^^^ d₁) ^^^ mix pairs u
def flippedLift (h : Bool) (v : Nat) := mask h d₀ ^^^ mix pairs v

private theorem regroup (a b c d : Nat) :
    (a ^^^ b) ^^^ (c ^^^ d) = (a ^^^ c) ^^^ (b ^^^ d) := by
  simp only [Nat.xor_assoc]
  rw [← Nat.xor_assoc b, Nat.xor_comm b c, Nat.xor_assoc]

private theorem splitDecode (t : Nat) :
    decode t = (mask (t.testBit 0) d₀ ^^^ mask (t.testBit 1) d₁) ^^^ mix pairs (t / 4) := by
  unfold decode mask
  rw [mix, mix, Nat.testBit_succ, Nat.div_div_eq_div_mul, Nat.xor_assoc]

/-- Only the trace and paired differences of a C row are needed. -/
theorem liftC (m u v : Nat) (hm : m < 4096) (slice : (golay m).testBit 0 = true)
    (star : u ^^^ v = coordinates m / 4) :
    let h := (golay m).testBit 1 ^^ (golay m).testBit 2
    originalLift h u ^^^ flippedLift (!h) v = clearZero (golay m) := by
  dsimp only [originalLift, flippedLift]
  rw [regroup, ← mixLinear pairs u v, star, ← decoder_correct m hm, splitDecode]
  have ht := physicalTests (golay m)
  unfold coordinates
  rw [ht.1, ht.2, slice]
  cases (golay m).testBit 1 ^^ (golay m).testBit 2 <;>
    simp [mask, Nat.xor_comm]

theorem liftB (u : Nat) : originalLift false u ^^^ flippedLift false u = 0 := by
  simp [originalLift, flippedLift, mask]

end P23
