/-!
CANARY - never merge. deliberately false theorem (expect lean-proof RED)
Purpose: observe what the lean-proof CI check does with this change (see issue #242).
-/
namespace GossetOrthoplex.Canary

theorem canary_error : (1 : Nat) = 2 := by decide

end GossetOrthoplex.Canary
