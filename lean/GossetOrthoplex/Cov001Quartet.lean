namespace GossetOrthoplex.Cov001

/-- The full star switches membership; the isolated word switches neighbor parity. -/
def passes (member parity star isolated : Bool) : Prop :=
  Bool.xor member star = false ∧ Bool.xor parity isolated = false

theorem passes_iff (member parity star isolated : Bool) :
    passes member parity star isolated ↔ star = member ∧ isolated = parity := by
  unfold passes
  cases member <;> cases parity <;> cases star <;> cases isolated <;> decide

/-- Any quartet with the two switch laws has exactly one surviving word. -/
theorem quartet_survivor {Word : Type} (word : Bool → Bool → Word)
    (survives : Word → Prop) (member parity : Bool)
    (law : ∀ s i, survives (word s i) ↔ passes member parity s i) :
    ∃ w, survives w ∧ (∃ s i, w = word s i) ∧
      ∀ s i, survives (word s i) → word s i = w := by
  refine ⟨word member parity, ?_, ⟨member, parity, rfl⟩, ?_⟩
  · exact (law _ _).2 ((passes_iff _ _ _ _).2 ⟨rfl, rfl⟩)
  · intro s i h
    obtain ⟨hs, hi⟩ := (passes_iff _ _ _ _).1 ((law _ _).1 h)
    rw [hs, hi]

end GossetOrthoplex.Cov001
