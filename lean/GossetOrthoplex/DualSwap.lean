namespace GossetOrthoplex.DualSwap

/-- A class-swapping involution gives inverse maps between the two classes.
The DUAL application takes h to be the reversing Weyl symmetry on masks. -/
theorem paired_classes {Mask Label : Type} (h : Mask → Mask)
    (cls : Mask → Label) (swap : Label → Label) (c : Label)
    (undo : ∀ x, h (h x) = x)
    (labelLaw : ∀ x, cls (h x) = swap (cls x))
    (back : swap (swap c) = c) :
    ∃ (forward : {x // cls x = c} → {x // cls x = swap c})
      (reverse : {x // cls x = swap c} → {x // cls x = c}),
      (∀ x, reverse (forward x) = x) ∧ (∀ y, forward (reverse y) = y) := by
  let forward (x : {x // cls x = c}) : {x // cls x = swap c} :=
    ⟨h x.val, by rw [labelLaw, x.property]⟩
  let reverse (y : {x // cls x = swap c}) : {x // cls x = c} :=
    ⟨h y.val, by rw [labelLaw, y.property, back]⟩
  exact ⟨forward, reverse, fun x => Subtype.ext (undo x.val),
    fun y => Subtype.ext (undo y.val)⟩

end GossetOrthoplex.DualSwap
