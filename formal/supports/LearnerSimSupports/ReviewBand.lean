import Mathlib.Order.Monotone.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
# 2. The reader's review band (backs P3)

The exact claim decision is `τ ≤ survival xStar`, where `xStar` is the true crossing of the domain
curve with the score cut. A reader computes a crossing `xHat` with `|xHat - xStar| ≤ δ` and evaluates
`survival xHat`. If `survival` is `L`-Lipschitz, the computed mass is within `L * δ` of the true mass:

* the computed decision `τ ≤ survival xHat` equals the exact one whenever the true mass is outside
  `[τ - L δ, τ + L δ]` (`computed_decision_eq_exact`);
* the three-way reader below (issue / refuse / review, decided on the computed mass with a band of
  half-width `L δ`) never issues a false claim and never refuses a true one (`read_sound`), and it says
  "review" only if the true mass is within `2 L δ` of `τ` (`review_only_near_cut`).

The strict monotonicity of the domain curve (which makes `xStar` unique) and of the survival function
(which makes the posterior-mass rule a lower-quantile rule, `ClaimQuantile` in the base project) are not
needed for these inequalities, so they are not hypotheses here.
-/

namespace ReviewBand

/-- The computed mass is within `L * δ` of the true mass. -/
theorem computed_mass_close (survival : ℝ → ℝ) (L δ xHat xStar : ℝ)
    (hLip : ∀ x y, |survival x - survival y| ≤ L * |x - y|) (hL : 0 ≤ L)
    (hδ : |xHat - xStar| ≤ δ) :
    |survival xHat - survival xStar| ≤ L * δ :=
  (hLip xHat xStar).trans (mul_le_mul_of_nonneg_left hδ hL)

/-- **Outside the band, the computed decision is the exact decision.** -/
theorem computed_decision_eq_exact (survival : ℝ → ℝ) (L δ τ xHat xStar : ℝ)
    (hLip : ∀ x y, |survival x - survival y| ≤ L * |x - y|) (hL : 0 ≤ L)
    (hδ : |xHat - xStar| ≤ δ)
    (hout : survival xStar < τ - L * δ ∨ τ + L * δ < survival xStar) :
    (τ ≤ survival xHat ↔ τ ≤ survival xStar) := by
  have h := abs_le.1 (computed_mass_close survival L δ xHat xStar hLip hL hδ)
  rcases hout with h1 | h1
  · constructor <;> intro h2 <;> linarith [h.1, h.2]
  · constructor <;> intro h2 <;> linarith [h.1, h.2]

/-- The reader's three outcomes. -/
inductive Verdict
  | issue
  | refuse
  | review
  deriving DecidableEq

/-- The three-way reader: issue when the computed mass clears `τ + band`, refuse when it is below
`τ - band`, review otherwise. -/
noncomputable def read (τ band computedMass : ℝ) : Verdict :=
  if τ + band ≤ computedMass then .issue
  else if computedMass < τ - band then .refuse
  else .review

/-- **Soundness.** With `band = L * δ`, an issued claim is true and a refused claim is false
(by the exact rule `τ ≤ survival xStar`). -/
theorem read_sound (survival : ℝ → ℝ) (L δ τ xHat xStar : ℝ)
    (hLip : ∀ x y, |survival x - survival y| ≤ L * |x - y|) (hL : 0 ≤ L)
    (hδ : |xHat - xStar| ≤ δ) :
    (read τ (L * δ) (survival xHat) = .issue → τ ≤ survival xStar) ∧
    (read τ (L * δ) (survival xHat) = .refuse → survival xStar < τ) := by
  have h := abs_le.1 (computed_mass_close survival L δ xHat xStar hLip hL hδ)
  unfold read
  constructor
  · intro hr
    split_ifs at hr with h1
    linarith [h.1]
  · intro hr
    split_ifs at hr with h1 h2
    linarith [h.2]

/-- **The band is narrow.** The reader says "review" only if the true mass is within `2 L δ` of `τ`;
outside `[τ - 2 L δ, τ + 2 L δ]` it always issues or refuses (correctly, by `read_sound`). -/
theorem review_only_near_cut (survival : ℝ → ℝ) (L δ τ xHat xStar : ℝ)
    (hLip : ∀ x y, |survival x - survival y| ≤ L * |x - y|) (hL : 0 ≤ L)
    (hδ : |xHat - xStar| ≤ δ)
    (hr : read τ (L * δ) (survival xHat) = .review) :
    τ - 2 * (L * δ) ≤ survival xStar ∧ survival xStar ≤ τ + 2 * (L * δ) := by
  have h := abs_le.1 (computed_mass_close survival L δ xHat xStar hLip hL hδ)
  unfold read at hr
  split_ifs at hr with h1 h2
  constructor <;> linarith [h.1, h.2]

end ReviewBand
