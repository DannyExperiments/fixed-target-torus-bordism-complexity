import Std
namespace RelativePairing
/-- An injective conclusion from an F₂-valued detecting bilinear pairing,
stated at the level of its zero-kernel test. The manifold duality and
relative degree yielding the two hypotheses remain in the paper. -/
theorem detects {A B C : Type} (pull : A → B) (zeroA : A) (zeroB : B)
    (pairing : A → C → Bool)
    (duality : ∀ a, a ≠ zeroA → ∃ c, pairing a c = true)
    (natural : ∀ a, pull a = zeroB → ∀ c, pairing a c = false)
    (a : A) (h : pull a = zeroB) : a = zeroA := by
  apply Classical.byContradiction
  intro ne
  obtain ⟨c,hc⟩ := duality a ne
  have hz := natural a h c
  rw [hc] at hz
  contradiction
#print axioms detects
end RelativePairing
