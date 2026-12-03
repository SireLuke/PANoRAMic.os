/-!
CANARY - never merge. theorem closed with sorry (shows whether sorry is gated)
Purpose: observe what the lean-proof CI check does with this change (see issue #242).
-/
namespace GossetOrthoplex.Canary

theorem canary_sorry : (1 : Nat) = 2 := by sorry

end GossetOrthoplex.Canary
