import Lean

namespace GossetOrthoplex

/-!
Exact checks for the two-semicircle unit-disk partition, in core Lean only.

`Rat` is not available in the dependency-free `lean/` package, so occupancy is
carried in integer percent `p` (n = p/100) and every area fraction is scaled so
the arithmetic stays in `Int`:

* delta = 2n - 1                      ->  deltaPct p = 2p - 100      (percent)
* W = 1/2 - (1-delta)^2/8 + (1+delta)^2/8
*   = (40000 - (100-d)^2 + (100+d)^2) / 80000   with d = deltaPct p
So W = p/100  iff  whiteScaled p = 800 * p.
-/

/-- Signed occupancy contrast delta = 2N - 1, in percent (n = p/100). -/
def deltaPct (p : Int) : Int := 2 * p - 100

/-- White area fraction of the unit disk, scaled by 80000. -/
def whiteScaled (p : Int) : Int :=
  40000 - (100 - deltaPct p) * (100 - deltaPct p)
        + (100 + deltaPct p) * (100 + deltaPct p)

/-- Black area is the complement: 80000 minus the scaled white area. -/
def blackScaled (p : Int) : Int := 80000 - whiteScaled p

/-- General identity: the white fraction equals the occupancy for every n. -/
theorem white_scaled_eq (p : Int) : whiteScaled p = 800 * p := by
  unfold whiteScaled deltaPct
  have h : ∀ d : Int, (100 + d) * (100 + d) - (100 - d) * (100 - d) = 400 * d := by
    intro d
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
    omega
  have := h (2 * p - 100)
  omega

theorem black_scaled_eq (p : Int) : blackScaled p = 800 * (100 - p) := by
  unfold blackScaled
  rw [white_scaled_eq]
  omega

/-- The five displayed white occupancy states are exact area fractions. -/
theorem white_area_at_95_percent : whiteScaled 95 = 800 * 95 := by decide
theorem white_area_at_75_percent : whiteScaled 75 = 800 * 75 := by decide
theorem white_area_at_50_percent : whiteScaled 50 = 800 * 50 := by decide
theorem white_area_at_25_percent : whiteScaled 25 = 800 * 25 := by decide
theorem white_area_at_5_percent  : whiteScaled 5  = 800 * 5  := by decide

/-- The black complementary fractions are exact at the same five states. -/
theorem black_area_at_95_percent : blackScaled 95 = 800 * 5  := by decide
theorem black_area_at_75_percent : blackScaled 75 = 800 * 25 := by decide
theorem black_area_at_50_percent : blackScaled 50 = 800 * 50 := by decide
theorem black_area_at_25_percent : blackScaled 25 = 800 * 75 := by decide
theorem black_area_at_5_percent  : blackScaled 5  = 800 * 95 := by decide

end GossetOrthoplex
