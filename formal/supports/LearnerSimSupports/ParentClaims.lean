import Mathlib.MeasureTheory.Measure.MeasureSpace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic

/-!
# Claims on a parent from evidence on its children

The rule being checked: after a child's Beta(α, β) belief takes an increment, the increment times the edge weight `w`
is added to the parent's Beta, as if it were direct evidence on the parent (weights multiply along a path). The
candidate: the parent's claim is the probability of an event defined on its children (conjunctive, compensatory),
with evidence counted once, at the observation. Witnesses are synthetic.

* **Successes on one child alone make the parent look mastered under the summing rule**: the parent's unmastered share
  `b0 / (a0 + b0 + w n)` falls below any `ε` (`sum_rule_share_vanishes`). A conjunctive parent can be no more
  probable than any required child, under any dependence (`conj_le_each`), so with a required child unobserved its
  probability stays at or below that child's.
* **One observation reaching the parent twice** (an item that bears on two children, or two paths) adds more than one
  observation's worth whenever the path weights sum past 1 (`shared_observation_overcounts`).
* **A compensatory parent keeps a variance floor**: with independent children, the variance of `∑ w i θ i` is at least
  `w j ^ 2` times child `j`'s variance (`compensatory_variance_floor`), so an unobserved child's prior variance stays in
  the parent's. Under the summing rule the parent's total pseudo-count grows without bound with evidence on any child
  (`sum_rule_total_unbounded`), and a Beta's variance is at most `1 / (4 (α + β + 1))` (from `four_mul_le_sq`).
-/

namespace ParentClaims

open MeasureTheory Finset

/-! ## The summing rule -/

/-- **One child's successes drive the parent's unmastered share to 0**: from a prior `(a0, b0)`, `n` successes on one
child passed up with weight `w > 0` give the parent the share `b0 / (a0 + b0 + w n)`, which is below `ε` for large
`n`, stated without division: `b0 < ε (a0 + b0 + w n)`. -/
theorem sum_rule_share_vanishes {a0 b0 w ε : ℝ} (ha0 : 0 ≤ a0) (hb0 : 0 ≤ b0) (hw : 0 < w) (hε : 0 < ε) :
    ∃ n : ℕ, b0 < ε * (a0 + b0 + w * n) := by
  obtain ⟨n, hn⟩ := exists_nat_gt (b0 / (ε * w))
  refine ⟨n, ?_⟩
  have hεw : 0 < ε * w := mul_pos hε hw
  have key : b0 / (ε * w) * (ε * w) = b0 := by
    rw [div_mul_eq_mul_div, mul_div_assoc, div_self hεw.ne', mul_one]
  have h1 : b0 < (n : ℝ) * (ε * w) := by
    calc b0 = b0 / (ε * w) * (ε * w) := key.symm
      _ < (n : ℝ) * (ε * w) := mul_lt_mul_of_pos_right hn hεw
  nlinarith [mul_nonneg hε.le (add_nonneg ha0 hb0)]

/-- **The parent's total pseudo-count grows without bound** with evidence on any one child. -/
theorem sum_rule_total_unbounded {a0 b0 w : ℝ} (hw : 0 < w) (M : ℝ) : ∃ n : ℕ, M < a0 + b0 + w * n := by
  obtain ⟨n, hn⟩ := exists_nat_gt ((M - a0 - b0) / w)
  refine ⟨n, ?_⟩
  have key : (M - a0 - b0) / w * w = M - a0 - b0 := by
    rw [div_mul_eq_mul_div, mul_div_assoc, div_self hw.ne', mul_one]
  have h1 : M - a0 - b0 < (n : ℝ) * w := by
    calc M - a0 - b0 = (M - a0 - b0) / w * w := key.symm
      _ < (n : ℝ) * w := mul_lt_mul_of_pos_right hn hw
  nlinarith

/-- `4 α β ≤ (α + β)²`, which bounds a Beta's variance `α β / ((α + β)² (α + β + 1))` by `1 / (4 (α + β + 1))`. -/
theorem four_mul_le_sq (α β : ℝ) : 4 * α * β ≤ (α + β) ^ 2 := by
  nlinarith [sq_nonneg (α - β)]

/-- **One observation reaching the parent twice is over-counted** when the path weights sum past 1. -/
theorem shared_observation_overcounts {w1 w2 Δ : ℝ} (hΔ : 0 < Δ) (h : 1 < w1 + w2) : Δ < w1 * Δ + w2 * Δ := by
  nlinarith

/-! ## A derived parent -/

/-- **A conjunctive parent is no more probable than any required child**, under any dependence between children. -/
theorem conj_le_each {Ω ι : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (A : ι → Set Ω) (j : ι) :
    μ (⋂ i, A i) ≤ μ (A j) :=
  measure_mono (Set.iInter_subset A j)

/-- **A compensatory parent keeps each child's share of variance**: with independent children of variances `v i ≥ 0`,
the variance `∑ w i ^ 2 v i` of the weighted level is at least `w j ^ 2 v j`. -/
theorem compensatory_variance_floor {ι : Type*} [Fintype ι] (w v : ι → ℝ) (hv : ∀ i, 0 ≤ v i) (j : ι) :
    w j ^ 2 * v j ≤ ∑ i, w i ^ 2 * v i :=
  Finset.single_le_sum (fun i _ => mul_nonneg (sq_nonneg (w i)) (hv i)) (Finset.mem_univ j)

/-! The parent's own whole-task (integration) component and pair interactions. -/

/-- C5: a conjunctive parent that also requires an integration component `I` (measured only by whole tasks)
is at most `I`'s probability, whatever the children's evidence. -/
theorem integration_caps {Ω ι : Type*} [MeasurableSpace Ω] (μ : Measure Ω) (I : Set Ω) (A : ι → Set Ω) :
    μ (I ∩ ⋂ i, A i) ≤ μ I :=
  measure_mono Set.inter_subset_left

/-- C5: a compensatory parent keeps the integration component's share `w₀² v₀` of variance. -/
theorem integration_floor {ι : Type*} [Fintype ι] (w v : Option ι → ℝ) (hv : ∀ i, 0 ≤ v i) :
    w none ^ 2 * v none ≤ ∑ i, w i ^ 2 * v i :=
  compensatory_variance_floor w v hv none

/-- C6: a pair interaction term gives nothing while one child is at zero. -/
theorem pair_term_zero_alone {I x : ℝ} (hx : 0 ≤ x) : I * min x 0 = 0 := by
  rw [min_eq_right hx, mul_zero]

/-- C6: with a positive pair interaction, the joint gain exceeds the sum of the gains alone. -/
theorem pair_supermodular {w1 w2 I x y : ℝ} (hI : 0 < I) (hx : 0 < x) (hy : 0 < y) :
    (w1 * x + w2 * 0 + I * min x 0) + (w1 * 0 + w2 * y + I * min 0 y)
      < (w1 * x + w2 * y + I * min x y) + (w1 * 0 + w2 * 0 + I * min 0 0) := by
  rw [min_eq_right hx.le, min_eq_left hy.le, min_self]
  have := mul_pos hI (lt_min hx hy)
  linarith

/-- C6: no rule additive in the children (as the summing rule is) reproduces a positive pair interaction. -/
theorem additive_cannot_interact {w1 w2 I : ℝ} (hI : 0 < I) :
    ¬ ∃ a b c : ℝ, ∀ x y : ℝ, a * x + b * y + c = w1 * x + w2 * y + I * min x y := by
  rintro ⟨a, b, c, h⟩
  have h11 := h 1 1
  have h10 := h 1 0
  have h01 := h 0 1
  have h00 := h 0 0
  rw [min_self] at h11 h00
  rw [min_eq_right (zero_le_one : (0:ℝ) ≤ 1)] at h10
  rw [min_eq_left (zero_le_one : (0:ℝ) ≤ 1)] at h01
  linarith

end ParentClaims
