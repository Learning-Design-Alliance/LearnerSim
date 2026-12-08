import Mathlib.Tactic

/-!
# Cognitive dissonance, belonging, and rational updating

The candidate (dissonance, with a link to belonging) against its rival (Bayesian updating with uncertain source
reliability). Witnesses are synthetic.
-/

namespace DissonanceBelonging

/-- D1 (tie): a Bayesian who believes `H` with probability `p > 1/2`, and holds a source reliable with probability
`r` (a reliable source reports the truth; an unreliable one reports at random), trusts the source less after it
reports `¬H`. -/
theorem contradiction_lowers_reliability {p r : ℝ} (hr0 : 0 < r) (hr1 : r < 1) (hp : 1 / 2 < p) (hp1 : p ≤ 1) :
    r * (1 - p) / (r * (1 - p) + (1 - r) / 2) < r := by
  have h1r : 0 < 1 - r := by linarith
  have hnn : 0 ≤ r * (1 - p) := mul_nonneg hr0.le (by linarith [hp1])
  have hden : 0 < r * (1 - p) + (1 - r) / 2 := by linarith
  rw [div_lt_iff₀ hden]
  have key : 0 < r * (1 - r) * (p - 1 / 2) := mul_pos (mul_pos hr0 h1r) (by linarith)
  nlinarith [key]

/-- D2 (tie): on the same message, posterior odds `O * L` fall for a learner whose likelihood ratio is below 1 and
rise for one whose ratio is above 1 (polarisation). -/
theorem bayes_polarises {O LA LB : ℝ} (hO : 0 < O) (hA : LA < 1) (hB : 1 < LB) :
    O * LA < O ∧ O < O * LB := by
  constructor <;> nlinarith

/-- The rival's update in log-odds: the prior plus the evidence's log likelihood ratio. A variable `a` outside the
likelihood (affirmation, free choice, belonging security) does not enter. -/
def bayesUpdate (prior llr _a : ℝ) : ℝ := prior + llr

/-- The candidate's update: the evidence's weight discounted by `k * θ * (1 - a)`, where `θ` is the threat to the
self and `a ∈ [0, 1]` is affirmation, free choice withdrawn, or belonging security. -/
def dissonanceUpdate (prior llr k θ a : ℝ) : ℝ := prior + llr * (1 - k * θ * (1 - a))

/-- D3 (separation, first half): the rival's update does not depend on `a`. -/
theorem bayes_ignores_outside (prior llr a a' : ℝ) :
    bayesUpdate prior llr a = bayesUpdate prior llr a' := rfl

/-- D3 and B2 (separation, second half): with positive evidence weight, threat and discount, raising `a` raises the
candidate's update strictly. -/
theorem dissonance_rises_with_outside {prior llr k θ a a' : ℝ} (hl : 0 < llr) (hk : 0 < k) (hθ : 0 < θ)
    (haa : a < a') : dissonanceUpdate prior llr k θ a < dissonanceUpdate prior llr k θ a' := by
  unfold dissonanceUpdate
  have : 0 < llr * (k * θ) * (a' - a) := mul_pos (mul_pos hl (mul_pos hk hθ)) (by linarith)
  nlinarith [this]

/-- B1 (first half): with the threat `θ = w * m` growing with belonging `w` to the belief's community (`m` the
belief's strength as a marker), the candidate's update falls as belonging rises. -/
theorem update_falls_with_belonging {prior llr k m w w' a : ℝ} (hl : 0 < llr) (hk : 0 < k) (hm : 0 < m)
    (ha : a < 1) (hww : w < w') :
    dissonanceUpdate prior llr k (w' * m) a < dissonanceUpdate prior llr k (w * m) a := by
  unfold dissonanceUpdate
  have : 0 < llr * (k * m * (1 - a)) * (w' - w) :=
    mul_pos (mul_pos hl (mul_pos (mul_pos hk hm) (by linarith))) (by linarith)
  nlinarith [this]

/-- B1 (second half, the tie): any positive discounted evidence weight `u` equals the rival's weight `llr / τ` for
some prior precision `τ > 0`, so the fall with belonging is matched by a stronger prior. -/
theorem discount_is_a_precision {llr u : ℝ} (hl : 0 < llr) (hu : 0 < u) : ∃ τ : ℝ, 0 < τ ∧ llr / τ = u :=
  ⟨llr / u, div_pos hl hu, by
    have hl' : llr ≠ 0 := hl.ne'
    have hu' : u ≠ 0 := hu.ne'
    field_simp⟩

/-- B3: the cost identity behind the least-cost split between revising a belief (cost `c1 x²`) and loosening
belonging (cost `c2 (d - x)²`). -/
theorem split_identity (c1 c2 d x : ℝ) :
    (c1 + c2) * (c1 * x ^ 2 + c2 * (d - x) ^ 2) - c1 * c2 * d ^ 2 = ((c1 + c2) * x - c2 * d) ^ 2 := by
  ring

/-- B3: no split costs less than `c1 c2 d² / (c1 + c2)`, which the belief change `x = d c2 / (c1 + c2)` attains. -/
theorem split_least_cost {c1 c2 d : ℝ} (h : 0 < c1 + c2) (x : ℝ) :
    c1 * c2 * d ^ 2 / (c1 + c2) ≤ c1 * x ^ 2 + c2 * (d - x) ^ 2 := by
  rw [div_le_iff₀ h]
  nlinarith [split_identity c1 c2 d x, sq_nonneg ((c1 + c2) * x - c2 * d)]

theorem split_attained {c1 c2 d : ℝ} (h : 0 < c1 + c2) :
    c1 * (d * c2 / (c1 + c2)) ^ 2 + c2 * (d - d * c2 / (c1 + c2)) ^ 2 = c1 * c2 * d ^ 2 / (c1 + c2) := by
  have hne : c1 + c2 ≠ 0 := h.ne'
  field_simp
  ring

/-- B3: the share of the conflict resolved by revising the belief rises with the cost of giving up belonging. -/
theorem belief_share_rises {c1 c2 c2' : ℝ} (h1 : 0 < c1) (h2 : 0 < c2) (h22 : c2 < c2') :
    c2 / (c1 + c2) < c2' / (c1 + c2') := by
  have ha : c1 + c2 ≠ 0 := by linarith
  have hb : c1 + c2' ≠ 0 := by linarith
  rw [← sub_pos, div_sub_div _ _ hb ha]
  apply div_pos
  · nlinarith
  · exact mul_pos (by linarith) (by linarith)

/-! Synthesis: a new cognition that resolves the conflict at a fixed construction cost `F`. -/

/-- S1: synthesis costs less than the least-cost compromise exactly when the conflict passes a threshold. -/
theorem synthesis_threshold {c1 c2 d F : ℝ} (h1 : 0 < c1) (h2 : 0 < c2) :
    F < c1 * c2 * d ^ 2 / (c1 + c2) ↔ F * (c1 + c2) / (c1 * c2) < d ^ 2 := by
  have hs : 0 < c1 + c2 := by linarith
  have hp : 0 < c1 * c2 := mul_pos h1 h2
  rw [lt_div_iff₀ hs, div_lt_iff₀ hp]
  have e : c1 * c2 * d ^ 2 = d ^ 2 * (c1 * c2) := by ring
  constructor <;> intro h <;> linarith

/-- S2: the compromise coefficient rises with the cost of giving up belonging. -/
theorem compromise_rises_in_c2 {c1 c2 c2' : ℝ} (h1 : 0 < c1) (h2 : 0 < c2) (h22 : c2 < c2') :
    c1 * c2 / (c1 + c2) < c1 * c2' / (c1 + c2') := by
  have ha : c1 + c2 ≠ 0 := by linarith
  have hb : c1 + c2' ≠ 0 := by linarith
  rw [← sub_pos, div_sub_div _ _ hb ha]
  apply div_pos
  · nlinarith [mul_pos (mul_pos h1 h1) (sub_pos.2 h22)]
  · exact mul_pos (by linarith) (by linarith)

/-- S2: and with the cost of revising the belief. -/
theorem compromise_rises_in_c1 {c1 c1' c2 : ℝ} (h1 : 0 < c1) (h2 : 0 < c2) (h11 : c1 < c1') :
    c1 * c2 / (c1 + c2) < c1' * c2 / (c1' + c2) := by
  have ha : c1 + c2 ≠ 0 := by linarith
  have hb : c1' + c2 ≠ 0 := by linarith
  rw [← sub_pos, div_sub_div _ _ hb ha]
  apply div_pos
  · nlinarith [mul_pos (mul_pos h2 h2) (sub_pos.2 h11)]
  · exact mul_pos (by linarith) (by linarith)

end DissonanceBelonging
