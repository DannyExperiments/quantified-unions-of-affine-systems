import Lean

set_option autoImplicit false

namespace QuantifiedAffine

/-- Fiber-wise identity independent of how the component predicates are encoded. -/
theorem universalFiber {ι : Type} (fiber : ι → Bool → Prop) :
    (∀ x, ∃ i, fiber i x) ↔
      (∃ i, fiber i false ∧ fiber i true) ∨
      (∃ i j, i ≠ j ∧ fiber i false ∧ ¬ fiber i true ∧
        fiber j true ∧ ¬ fiber j false) := by
  classical
  constructor
  · intro all
    obtain ⟨i, hi⟩ := all false
    obtain ⟨j, hj⟩ := all true
    by_cases hit : fiber i true
    · exact Or.inl ⟨i, hi, hit⟩
    by_cases hjf : fiber j false
    · exact Or.inl ⟨j, hjf, hj⟩
    exact Or.inr ⟨i, j, fun same => hit (same ▸ hj), hi, hit, hj, hjf⟩
  · intro cover x
    rcases cover with ⟨i, hzero, hone⟩ | ⟨i, j, _, hzero, _, hone, _⟩
    · cases x
      · exact ⟨i, hzero⟩
      · exact ⟨i, hone⟩
    · cases x
      · exact ⟨i, hzero⟩
      · exact ⟨j, hone⟩

/-- The number of free terms plus pairs of forced terms stays within three. -/
theorem widthThree (free forced : Nat) (bound : free + forced ≤ 3) :
    free + forced * (forced - 1) / 2 ≤ 3 := by
  have options : forced = 0 ∨ forced = 1 ∨ forced = 2 ∨ forced = 3 := by omega
  rcases options with h | h | h | h <;> subst forced <;> simp at * <;> omega

end QuantifiedAffine

#print axioms QuantifiedAffine.universalFiber
#print axioms QuantifiedAffine.widthThree
