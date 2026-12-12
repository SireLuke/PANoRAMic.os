import GossetOrthoplex.P23.Filtration

namespace P23

inductive Frame where
  | original | c0 | c1 | c2
  deriving DecidableEq

/-- The fixed first sign f and variable second sign b are negativity bits. -/
def edge (ri ti rj tj f b : Bool) := ri ^^ (f && ti) ^^ rj ^^ (!b && tj)

def incidence (r t s : Bool) := r ^^ (!s && t)

/-- Removing the orthogonal sibling from the opposite-incidence sum. -/
theorem sibling (ri ti rj tj f b x : Bool) :
    (incidence ri ti (!f) ^^ incidence rj tj (!b) ^^ x) = false ↔
    x = edge ri ti rj tj f (!b) := by
  cases ri <;> cases ti <;> cases rj <;> cases tj <;> cases f <;> cases b <;>
    cases x <;> decide

theorem pairSum (ri ti rj tj f : Bool) :
    (edge ri ti rj tj f false ^^ edge ri ti rj tj f true) = tj := by
  cases ri <;> cases ti <;> cases rj <;> cases tj <;> cases f <;> decide

/-- The original Q10 text used b instead of !b. For rᵢ=tᵢ=rⱼ=f=b=0,
tⱼ=1 the stored incidence rule selects the nonzero entry. -/
theorem signRegression :
    edge false false false true false false ≠ (false && true) := by decide

/-- Matching the opposite sign on a B input restores the sⱼ coefficient. -/
theorem oppositeSign (ri ti rj tj f s : Bool) :
    edge ri ti rj tj f (!s) = (ri ^^ (f && ti) ^^ rj ^^ (s && tj)) := by
  simp [edge]

/-- At adjacent vertices 2k, 2k+1, tail is the XOR strictly after the pair.
The two total-incidence equations are equivalent to pairing and a zero tail. -/
theorem totalPair (a b tail : Bool) :
    (a = (b ^^ tail) ∧ false = tail) ↔ (a = b ∧ tail = false) := by
  cases a <;> cases b <;> cases tail <;> decide

/-- Negative incidence at one pair. The incoming prefix determines the even
entry. The odd entry is free, and the outgoing prefix is its shifted value. -/
theorem negativePair (p even odd he ho next : Bool) :
    (even = (p ^^ he) ∧ false = (p ^^ even ^^ ho) ∧ next = (p ^^ even ^^ odd)) ↔
    (he = ho ∧ (even ^^ he) = p ∧ next = (odd ^^ ho)) := by
  cases p <;> cases even <;> cases odd <;> cases he <;> cases ho <;> cases next <;> decide

/-- Neighbor sums for a star with one omitted endpoint. The total of the
paired t-values is zero, so at the hub only hub and omitted values remain. -/
def starSum (hub omitted : Nat) (t : Nat → Bool) (i : Nat) :=
  if i = omitted then false else if i = hub then t hub ^^ t omitted else t hub

def correction (f : Frame) (t : Nat → Bool) : Nat → Bool :=
  match f with
  | .original => fun _ => false
  | .c0 => starSum 0 1 t
  | .c1 => starSum 1 0 t
  | .c2 => starSum 2 0 t

def Paired (t : Nat → Bool) := ∀ k, k < 12 → t (2*k) = t (2*k+1)

theorem starConstraint (f : Frame) (t : Nat → Bool) (ht : Paired t) :
    Paired (correction f t) ↔ (f = .c2 → t 0 = false ∧ t 2 = false) := by
  have eq : t 0 = t 1 := ht 0 (by decide)
  cases f with
  | original => simp [Paired, correction]
  | c0 | c1 =>
    refine ⟨by simp, fun _ k _ => ?_⟩
    cases k with
    | zero => simp [correction, starSum, eq]
    | succ k => simp [correction, starSum, show 2*(k+1) ≠ 0 by omega, show 2*(k+1) ≠ 1 by omega,
        show 2*(k+1)+1 ≠ 1 by omega]
  | c2 =>
    constructor
    · intro h _
      have a : false = t 2 := h 0 (by decide)
      have b : (t 2 ^^ t 0) = t 2 := h 1 (by decide)
      rw [← a, Bool.false_xor] at b
      exact ⟨b, a.symm⟩
    · intro h k _
      obtain ⟨a,b⟩ := h rfl
      simp [correction, starSum, a, b]

/-- A packed parameter consists of twelve t pairs in the low bits and
twelve independent odd shifted incidences in the high bits. -/
def Allowed (f : Frame) (p : Nat) : Prop :=
  p < 2^24 ∧ Paired (correction f (fun i => p.testBit (i / 2)))

def padding : Frame → Nat
  | .c2 => 4
  | _ => 1

def parameterBits : Frame → Nat
  | .c2 => 22
  | _ => 24

theorem parameterCount (f : Frame) (p : Nat) :
    Allowed f p ↔ ∃ i, i < 2^(parameterBits f) ∧ p = padding f * i := by
  have ht : Paired (fun i => p.testBit (i / 2)) := by
    intro k _
    exact congrArg (Nat.testBit p) (by omega)
  unfold Allowed
  rw [starConstraint _ _ ht]
  cases f <;> simp [padding, parameterBits, Nat.testBit_succ, Nat.testBit_zero] <;>
    constructor
  all_goals first | omega | (intro h; exact ⟨p / 4, by omega, by omega⟩)

theorem parameterUnique (f : Frame) (i j : Nat) :
    padding f * i = padding f * j → i = j := by
  cases f <;> simp [padding] <;> omega

def flipped (f : Frame) (i j : Nat) : Bool :=
  match f with
  | .original => false
  | .c0 => i == 0 && j != 1
  | .c1 => i == 1
  | .c2 => i == 2 || (i == 1 && j == 2)

/-- Evaluate a packed physical parameter on an A edge, in the original
representative order (the second sign changes when the edge is flipped). -/
def evaluateEdge (f : Frame) (p i j : Nat) (negative : Bool) : Bool :=
  let t := fun k => p.testBit (k / 2)
  let v := fun k => if k = 0 then false else p.testBit (12 + (k-1) / 2)
  let r := fun k => v k ^^ correction f t k
  let a := flipped f i j
  edge (r i) (t i) (r j) (t j) a (negative ^^ a)

end P23
