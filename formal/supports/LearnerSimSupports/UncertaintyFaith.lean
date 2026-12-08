import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic

/-!
# Uncertainty, ambiguity and faith: what separates them from the simpler forms

Witnesses are synthetic.

* **A protected value** (lexicographic: the protected good first, then the rest) is represented by no weighted sum with
  positive weights (`weighted_sum_trades_protected`): a large enough gain in the other good always buys a loss of the
  protected one under a weighted sum, never under the protected value (`protected_never_traded`). Where every option
  gives the protected good the same level, the two choose alike (`ties_when_protected_equal`).
* **Faith as a high-precision prior.** One update matches some constant learning rate (`one_observation_tie`); the
  prior's gain on the second observation is strictly smaller than on the first (`prior_gain_falls`), which a constant
  rate cannot show.
* **Trust by source.** With different trust in two sources, the same evidence moves the belief by different amounts
  (`source_trust_separates`).
* **Ambiguity.** The maxmin value of a task whose success chance lies in `[p − a, p + a]` is the value at the lower edge
  (`maxmin_value`), so it ties with a risk model holding that pessimistic belief; narrowing the band with its centre
  fixed raises the maxmin value (`narrowing_raises_maxmin`).
-/

namespace UncertaintyFaith

/-! ## Protected values -/

/-- `y` is below `x` in the lexicographic order: less of the protected good, or equal and less of the other. -/
def lexLT (y x : ℝ × ℝ) : Prop := y.1 < x.1 ∨ (y.1 = x.1 ∧ y.2 < x.2)

/-- **Never traded**: less of the protected good is worse whatever the other good. -/
theorem protected_never_traded {x y : ℝ × ℝ} (h : y.1 < x.1) : lexLT y x := Or.inl h

/-- **No weighted sum represents a protected value**: for any positive weights there are two options, the first with
more of the protected good, which the weighted sum ranks the other way. -/
theorem weighted_sum_trades_protected {w1 w2 : ℝ} (hw1 : 0 < w1) (hw2 : 0 < w2) :
    ∃ x y : ℝ × ℝ, lexLT y x ∧ w1 * x.1 + w2 * x.2 < w1 * y.1 + w2 * y.2 := by
  refine ⟨(1, 0), (0, 2 * w1 / w2), Or.inl (by norm_num), ?_⟩
  have e : w2 * (2 * w1 / w2) = 2 * w1 := by
    rw [mul_comm, div_mul_eq_mul_div, mul_div_assoc, div_self hw2.ne', mul_one]
  show w1 * 1 + w2 * 0 < w1 * 0 + w2 * (2 * w1 / w2)
  rw [e]
  linarith

/-- **Where the protected good is level, they choose alike.** -/
theorem ties_when_protected_equal {w1 w2 : ℝ} (hw2 : 0 < w2) {x y : ℝ × ℝ} (h : y.1 = x.1) :
    lexLT y x ↔ w1 * y.1 + w2 * y.2 < w1 * x.1 + w2 * x.2 := by
  unfold lexLT
  rw [h]
  constructor
  · rintro (h1 | ⟨_, h2⟩)
    · exact absurd h1 (lt_irrefl _)
    · have := mul_lt_mul_of_pos_left h2 hw2
      linarith
  · intro h3
    right
    refine ⟨rfl, ?_⟩
    exact lt_of_mul_lt_mul_left (by linarith : w2 * y.2 < w2 * x.2) hw2.le

/-! ## Faith as a high-precision prior, and trust by source -/

/-- **One observation ties with a constant rate**: some constant rate gives the same first update. -/
theorem one_observation_tie (τ0 τ : ℝ) :
    ∃ c : ℝ, ∀ μ x : ℝ, μ + c * (x - μ) = μ + τ / (τ0 + τ) * (x - μ) :=
  ⟨τ / (τ0 + τ), fun _ _ => rfl⟩

/-- **The prior's gain falls**: with prior precision `τ0` and observations of precision `τ`, the gain on the second
observation, `τ / (τ0 + 2 τ)`, is strictly below the first, `τ / (τ0 + τ)`. -/
theorem prior_gain_falls {τ0 τ : ℝ} (h0 : 0 < τ0) (h : 0 < τ) : τ / (τ0 + 2 * τ) < τ / (τ0 + τ) := by
  have ha : τ0 + τ ≠ 0 := by linarith
  have hb : τ0 + 2 * τ ≠ 0 := by linarith
  have e : τ / (τ0 + τ) - τ / (τ0 + 2 * τ) = τ * τ / ((τ0 + τ) * (τ0 + 2 * τ)) := by
    rw [div_sub_div _ _ ha hb]
    ring
  have hp : 0 < τ * τ / ((τ0 + τ) * (τ0 + 2 * τ)) :=
    div_pos (mul_pos h h) (mul_pos (by linarith) (by linarith))
  linarith

/-- **Trust by source separates**: with different trust `tA ≠ tB` in two sources, the same evidence `x ≠ μ` moves the
belief by different amounts. -/
theorem source_trust_separates {τ0 tA tB μ x : ℝ} (h0 : 0 < τ0) (hA : 0 < tA) (hB : 0 < tB) (hne : tA ≠ tB)
    (hx : x ≠ μ) : μ + tA / (τ0 + tA) * (x - μ) ≠ μ + tB / (τ0 + tB) * (x - μ) := by
  intro heq
  have hk : tA / (τ0 + tA) * (x - μ) = tB / (τ0 + tB) * (x - μ) := by linarith
  have hk' : tA / (τ0 + tA) = tB / (τ0 + tB) := mul_right_cancel₀ (sub_ne_zero.mpr hx) hk
  rw [div_eq_div_iff (by linarith) (by linarith)] at hk'
  have h2 : τ0 * (tA - tB) = 0 := by linear_combination hk'
  rcases mul_eq_zero.mp h2 with h3 | h3
  · exact absurd h3 h0.ne'
  · exact hne (sub_eq_zero.mp h3)

/-! ## Ambiguity -/

/-- **The maxmin value is the lower edge**: over success chances in `[p − a, p + a]`, the least value of a gain `G > 0`
is `G (p − a)`. -/
theorem maxmin_value {G p a : ℝ} (hG : 0 < G) (ha : 0 ≤ a) :
    IsLeast ((fun q => G * q) '' Set.Icc (p - a) (p + a)) (G * (p - a)) := by
  constructor
  · exact ⟨p - a, ⟨le_refl _, by linarith⟩, rfl⟩
  · rintro _ ⟨q, ⟨hq1, _⟩, rfl⟩
    exact mul_le_mul_of_nonneg_left hq1 hG.le

/-- **Narrowing the band raises the maxmin value**, with its centre fixed; a risk model that reads only the believed
chance does not move. -/
theorem narrowing_raises_maxmin {G p a a' : ℝ} (hG : 0 < G) (h : a' < a) : G * (p - a) < G * (p - a') :=
  mul_lt_mul_of_pos_left (by linarith) hG

end UncertaintyFaith
