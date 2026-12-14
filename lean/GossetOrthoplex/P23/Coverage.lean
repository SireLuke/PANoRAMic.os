import GossetOrthoplex.P23.Geometry

namespace P23

def support (m : Nat) := (List.range 24).filter fun i => (golay m).testBit i

/-- The third, fifth or seventh point of an octad avoiding the center. -/
def covers (center j m : Nat) : Bool :=
  let o := support m
  m < 4096 && o.length == 8 && !o.contains center &&
    (o[2]? == some j || o[4]? == some j || o[6]? == some j)

/-- One message per coordinate from 3 through 22 in each cut.
The proof regenerates the support from the cyclic generator. -/
def witnesses : List (List Nat) :=
  [[10,20,34,2,4,2,4,6,12,2,4,8,16,32,64,128,256,512,1024,2048],
   [11,19,3,35,4,8,3,7,3,19,4,8,16,32,64,128,256,512,1024,2048],
   [41,17,1,6,1,8,16,6,1,6,7,8,16,32,64,128,256,512,1024,2048]]

def witness (c k : Nat) := (witnesses[c]?.getD [])[k]?.getD 0

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem octadCoverage (c j : Nat) (hc : c < 3) (lo : 3 ≤ j) (hi : j ≤ 22) :
    ∃ m, covers c j m = true := by
  have certificate : ((List.range 3).all fun a =>
    (List.range 20).all fun k => covers a (k+3) (witness a k)) = true := by decide +kernel
  have row := List.all_eq_true.mp certificate c (List.mem_range.mpr hc)
  have cell := List.all_eq_true.mp row (j-3) (List.mem_range.mpr (by omega))
  exact ⟨witness c (j-3), by simpa [Nat.sub_add_cancel lo] using cell⟩

end P23
