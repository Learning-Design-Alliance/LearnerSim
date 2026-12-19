import LearnerSimSupports.ClaimCertificates

/-! Projection contracts for KTL's typed maps. All statements are conditional
on the declared maps/values; none asserts empirical validity. -/
namespace ClaimProjection

variable {X Y Z C : Type*}

def FiberConstant (f : X → Y) (c : X → C) : Prop :=
  ∀ x y, f x = f y → c x = c y

theorem factor_iff [Nonempty C] (f : X → Y) (c : X → C) :
    FiberConstant f c ↔ ∃ k : Y → C, ∀ x, k (f x) = c x := by
  classical
  constructor
  · intro h
    let k : Y → C := fun b =>
      if hb : ∃ x, f x = b then c (Classical.choose hb)
      else Classical.choice ‹Nonempty C›
    refine ⟨k, ?_⟩
    intro x
    have hx : ∃ y, f y = f x := ⟨x, rfl⟩
    change (if hb : ∃ y, f y = f x then c (Classical.choose hb)
      else Classical.choice ‹Nonempty C›) = c x
    rw [dif_pos hx]
    exact h _ _ (Classical.choose_spec hx)
  · rintro ⟨k, hk⟩ x y hxy
    rw [← hk x, ← hk y, hxy]

theorem composite_preserves_only_if_first (f : X → Y) (g : Y → Z) (c : X → C)
    (h : FiberConstant (g ∘ f) c) : FiberConstant f c := by
  intro x y hxy
  exact h x y (congrArg g hxy)

theorem compose_exact (f : X → Y) (g : Y → Z)
    (c : X → C) (d : Y → C) (e : Z → C)
    (h₁ : ∀ x, c x = d (f x)) (h₂ : ∀ y, d y = e (g y)) :
    ∀ x, c x = e ((g ∘ f) x) := by
  intro x
  exact (h₁ x).trans (h₂ (f x))

def FiberBound (f : X → Y) (c : X → ℝ) (δ : ℝ) : Prop :=
  ∀ x y, f x = f y → |c x - c y| ≤ δ

theorem fiber_bound_monotone (f : X → Y) (g : Y → Z) (c : X → ℝ) (δ : ℝ)
    (h : FiberBound (g ∘ f) c δ) : FiberBound f c δ := by
  intro x y hxy
  exact h x y (congrArg g hxy)

theorem compose_approx (f : X → Y) (g : Y → Z)
    (c : X → ℝ) (d : Y → ℝ) (e : Z → ℝ) (δ ε : ℝ)
    (h₁ : ∀ x, |c x - d (f x)| ≤ δ)
    (h₂ : ∀ y, |d y - e (g y)| ≤ ε) :
    ∀ x, |c x - e ((g ∘ f) x)| ≤ δ + ε := by
  intro x
  calc
    |c x - e ((g ∘ f) x)| ≤ |c x - d (f x)| + |d (f x) - e (g (f x))| :=
      abs_sub_le _ _ _
    _ ≤ δ + ε := add_le_add (h₁ x) (h₂ (f x))

theorem commute_comp (f : X → Y) (g : Y → Z)
    (a : X → X) (b : Y → Y) (d : Z → Z)
    (h₁ : ∀ x, f (a x) = b (f x)) (h₂ : ∀ y, g (b y) = d (g y)) :
    ∀ x, (g ∘ f) (a x) = d ((g ∘ f) x) := by
  intro x
  exact (congrArg g (h₁ x)).trans (h₂ (f x))

end ClaimProjection
