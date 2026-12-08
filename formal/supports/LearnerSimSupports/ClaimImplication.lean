import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-!
# 5. Implication between claims

(a) If every component meets the cut, the positive-weighted mean meets it; not conversely.
(b) Raising the issuing threshold never adds claims.
(c) If retention does not increase between practice events, a claim true at horizon `h` is true at every
earlier horizon `h' ≤ h` with no practice event in `(h', h]`; not conversely.
-/

namespace ClaimImplication

open Finset

/-! ## (a) Components and the weighted mean -/

/-- **(a)** Every component at or above the cut puts the positive-weighted mean at or above it. -/
theorem mean_meets_cut {ι : Type*} (s : Finset ι) (hs : s.Nonempty) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) (cut : ℝ) (hx : ∀ i ∈ s, cut ≤ x i) :
    cut ≤ (∑ i ∈ s, w i * x i) / ∑ i ∈ s, w i := by
  have hpos : 0 < ∑ i ∈ s, w i := Finset.sum_pos hw hs
  rw [le_div_iff₀ hpos, Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => by
    rw [mul_comm]; exact mul_le_mul_of_nonneg_left (hx i hi) (hw i hi).le

/-- **(a), converse fails.** Equal weights on components 1 and 0 give mean 1/2, meeting a cut of 1/2,
while the second component is below it. -/
theorem mean_meets_cut_converse_fails :
    let w : Fin 2 → ℝ := fun _ => 1
    let x : Fin 2 → ℝ := ![1, 0]
    (1/2 : ℝ) ≤ (∑ i, w i * x i) / ∑ i, w i ∧ x 1 < 1/2 := by
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons]
  norm_num

/-! ## (b) The issuing threshold -/

/-- The learners a claim is issued to at threshold `τ`: those whose mass is at least `τ`. -/
noncomputable def issued {Ω : Type*} (s : Finset Ω) (mass : Ω → ℝ) (τ : ℝ) : Finset Ω :=
  s.filter fun ω => τ ≤ mass ω

/-- **(b)** Raising the issuing threshold never adds claims. -/
theorem raise_threshold_subset {Ω : Type*} (s : Finset Ω) (mass : Ω → ℝ) {τ τ' : ℝ}
    (h : τ ≤ τ') : issued s mass τ' ⊆ issued s mass τ := by
  intro ω hω
  simp only [issued, Finset.mem_filter] at hω ⊢
  exact ⟨hω.1, h.trans hω.2⟩

/-! ## (c) Retention between practice events -/

/-- Retention does not increase over any interval `(s, t]` that holds no practice event. -/
def NonincreasingBetweenPractice (retention : ℝ → ℝ) (practice : Set ℝ) : Prop :=
  ∀ s t, s ≤ t → (∀ p ∈ practice, ¬ (s < p ∧ p ≤ t)) → retention t ≤ retention s

/-- **(c)** A claim true at horizon `h` is true at every earlier horizon `h'` with no practice event
in `(h', h]`. -/
theorem claim_true_earlier (retention : ℝ → ℝ) (practice : Set ℝ)
    (hR : NonincreasingBetweenPractice retention practice) (cut h' h : ℝ) (hle : h' ≤ h)
    (hnone : ∀ p ∈ practice, ¬ (h' < p ∧ p ≤ h)) (hclaim : cut ≤ retention h) :
    cut ≤ retention h' :=
  hclaim.trans (hR h' h hle hnone)

/-- **(c), converse fails.** With retention `t ↦ 1 - t`, no practice and a cut of `3/4`, the claim is
true at horizon 0 and false at horizon 1. -/
theorem claim_true_earlier_converse_fails :
    NonincreasingBetweenPractice (fun t => 1 - t) ∅ ∧
    (3/4 : ℝ) ≤ 1 - 0 ∧ ¬ ((3/4 : ℝ) ≤ 1 - 1) := by
  refine ⟨fun s t hst _ => by simp only; linarith, by norm_num, by norm_num⟩

end ClaimImplication
