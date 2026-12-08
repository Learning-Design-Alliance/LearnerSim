import LearnerSimSupports.RivalPairs
import LearnerSimSupports.MemoryReach
import Mathlib.Analysis.Convex.SpecificFunctions.Basic

/-!
# Rival mechanisms, round 2: item noise, the minimum form, gaps with an item offset, the floor and the half, signs

Continues `RivalPairs`. Transcriptions name LearnerSim's functions; every witness is synthetic.

* A4, carried and fresh answer noise (`cheb_weighted`, `carried_raises_both_wrong`,
  `carried_lowers_second_right`, `carried_lowers_second_right_strict`, `respPersist_carries_more`). Two tests minutes
  apart share the carried part of their noise (`model/facts.py` v7p5: the accessibility `u` of `Facts.p_recall`,
  drifting as in `Facts.drift`; `model/world.py`: the static `w.idio`, or the drifting one of RESP_PERSIST,
  `drift_resp`) and draw the fresh part afresh (the logistic of `logistic_resp`, or of scale S_RET). Making a piece of
  the fresh noise carried, with each test's noise law unchanged, raises P(both wrong) and so lowers
  P(test 2 correct | test 1 wrong), whenever the two tests' error chances move the same way with that piece. The
  piece is a finite mixture here; for Gaussian noise at a fixed total, raising the correlation of the two tests'
  noise from `r` to `r'` is exactly such a move (a Gaussian piece of variance `(r' − r) σ²`), and the law of the pair
  depends on the noise only through that correlation. That Gaussian reduction is assumed, not proved here.
* A1, the minimum form (`conjMin_local_additive`, `conjMin_diag_not_additive`, `conjMin_population_separates`):
  off the diagonal the minimum is exactly additive near the point (all weight on the smaller prerequisite); on the
  diagonal no additive form matches it to first order; and no single pair of additive weights matches a population
  holding both orderings.
* B, two gaps at any ratio (`secant_rpow_strict`, `ratio_inj`, `gaps_real_separate`): G and S are separated by first
  answers at any two distinct gaps.
* B, MF's item offset (`offset_two_gaps_tie`, `offset_three_gaps_separate`, `sameDay_offset_separates`,
  `cone_with_offset`, `naive_reading_overstates`, `late_pair_reverses`, `cone_mean_with_late_pairs`): with an unknown
  additive offset two gaps tie; three gaps `t, 2t, 3t`, or a same-day pair and two gaps, separate G, S and the offset.
  The cone restated for MF's contrast, and for a mean over pairs some of which lie past the summer.
* B, FLOOR_FRAC and KC_HALF (`floor_visible`, `floor_half_one_gap_tie`, `floor_half_two_gaps_separate`,
  `cap_hides_half`): above the floor the floor moves theta after the gap strictly; one gap ties it with the half, two
  gaps separate them; a half at HALF_MAX hides where it started (KC_HALF).
* C, signs through the answer (`respond_mono`, `respond_strict`, `known_rise_lowers_answer`,
  `respond_witness_falls`, `answer_follows_theta`, `drop_lowers_answer`, `mf_change_offset_free`): `respond` (the
  known-state mixture of `answer`'s `p_of`) is increasing in theta wherever the answer chance before it is at most
  `1 − SLIP`; above that a rise in the known state lowers the answer, so the sign of a memory column on MF and on the
  second answer depends on the learner and item there. GAP_DROP's sign on the first answer is fixed.
-/

namespace RivalsRound2

open Real Finset RivalPairs

/-- `a / c < b / c` for `0 < c`. -/
theorem div_lt_div_pos {a b c : ℝ} (hc : 0 < c) (h : a < b) : a / c < b / c := by
  rw [div_lt_iff₀ hc, div_mul_cancel₀ b hc.ne']
  exact h

/-! ## A4. Carried and fresh answer noise -/

section Noise

variable {ι : Type*} [Fintype ι]

/-- **Chebyshev's sum inequality, weighted.** For probability weights `w` and two functions ordered the same way,
`(Σ w h₁)(Σ w h₂) ≤ Σ w h₁ h₂`. -/
theorem cheb_weighted (w h1 h2 : ι → ℝ) (hw : ∀ e, 0 ≤ w e) (hw1 : ∑ e, w e = 1)
    (hmono : ∀ e e', 0 ≤ (h1 e - h1 e') * (h2 e - h2 e')) :
    (∑ e, w e * h1 e) * (∑ e, w e * h2 e) ≤ ∑ e, w e * (h1 e * h2 e) := by
  have hpos : 0 ≤ ∑ e, ∑ e', w e * w e' * ((h1 e - h1 e') * (h2 e - h2 e')) :=
    sum_nonneg fun e _ => sum_nonneg fun e' _ => mul_nonneg (mul_nonneg (hw e) (hw e')) (hmono e e')
  have k1 : (∑ e, w e * (h1 e * h2 e)) * (∑ e', w e') = ∑ e, ∑ e', w e * (h1 e * h2 e) * w e' :=
    Finset.sum_mul_sum _ _ _ _
  have k2 : (∑ e, w e) * (∑ e', w e' * (h1 e' * h2 e')) = ∑ e, ∑ e', w e * (w e' * (h1 e' * h2 e')) :=
    Finset.sum_mul_sum _ _ _ _
  have k3 : (∑ e, w e * h1 e) * (∑ e', w e' * h2 e') = ∑ e, ∑ e', w e * h1 e * (w e' * h2 e') :=
    Finset.sum_mul_sum _ _ _ _
  have k4 : (∑ e, w e * h2 e) * (∑ e', w e' * h1 e') = ∑ e, ∑ e', w e * h2 e * (w e' * h1 e') :=
    Finset.sum_mul_sum _ _ _ _
  have pt : ∀ e e', w e * w e' * ((h1 e - h1 e') * (h2 e - h2 e')) =
      w e * (h1 e * h2 e) * w e' + w e * (w e' * (h1 e' * h2 e')) - w e * h1 e * (w e' * h2 e') -
        w e * h2 e * (w e' * h1 e') := by
    intro e e'; ring
  simp only [pt, Finset.sum_add_distrib, Finset.sum_sub_distrib] at hpos
  rw [← k1, ← k2, ← k3, ← k4, hw1] at hpos
  linarith [mul_comm (∑ e, w e * h1 e) (∑ e, w e * h2 e)]

/-- **Making a piece of the noise carried raises P(both wrong).** Given everything else carried (`z`, weight `v z`),
let `h1 z e`, `h2 z e` be test 1's and test 2's chance of an error when the moved piece takes value `e` (weight
`w e`). Carried, the piece is the same at both tests: P(both wrong) is `Σ v Σ w h1 h2`. Fresh, it is drawn afresh:
`Σ v (Σ w h1)(Σ w h2)`. Each test's error chance is the same in both. When the two error chances move the same way
with the piece, the carried form gives at least as many double errors. -/
theorem carried_raises_both_wrong {κ : Type*} [Fintype κ] (v : κ → ℝ) (hv : ∀ z, 0 ≤ v z) (w : ι → ℝ)
    (hw : ∀ e, 0 ≤ w e) (hw1 : ∑ e, w e = 1) (h1 h2 : κ → ι → ℝ)
    (hmono : ∀ z e e', 0 ≤ (h1 z e - h1 z e') * (h2 z e - h2 z e')) :
    ∑ z, v z * ((∑ e, w e * h1 z e) * (∑ e, w e * h2 z e)) ≤ ∑ z, v z * ∑ e, w e * (h1 z e * h2 z e) :=
  sum_le_sum fun z _ => mul_le_mul_of_nonneg_left (cheb_weighted w (h1 z) (h2 z) hw hw1 (hmono z)) (hv z)

/-- **So P(test 2 correct | test 1 wrong) is lower when the piece is carried.** With `W > 0` the chance test 1 is
wrong (the same in both forms), the conditional is `(W − P(both wrong)) / W`. -/
theorem carried_lowers_second_right {κ : Type*} [Fintype κ] (v : κ → ℝ) (hv : ∀ z, 0 ≤ v z) (w : ι → ℝ)
    (hw : ∀ e, 0 ≤ w e) (hw1 : ∑ e, w e = 1) (h1 h2 : κ → ι → ℝ)
    (hmono : ∀ z e e', 0 ≤ (h1 z e - h1 z e') * (h2 z e - h2 z e'))
    (hW : 0 < ∑ z, v z * ∑ e, w e * h1 z e) :
    ((∑ z, v z * ∑ e, w e * h1 z e) - ∑ z, v z * ∑ e, w e * (h1 z e * h2 z e)) / (∑ z, v z * ∑ e, w e * h1 z e) ≤
      ((∑ z, v z * ∑ e, w e * h1 z e) - ∑ z, v z * ((∑ e, w e * h1 z e) * (∑ e, w e * h2 z e))) /
        (∑ z, v z * ∑ e, w e * h1 z e) :=
  div_le_div_of_nonneg_right (sub_le_sub_left (carried_raises_both_wrong v hv w hw hw1 h1 h2 hmono) _) hW.le

/-- **Strictly**, at one carried state, when the piece moves both error chances (two values with positive weight at
which both differ in the same direction). -/
theorem carried_lowers_second_right_strict (w h1 h2 : ι → ℝ) (hw : ∀ e, 0 ≤ w e) (hw1 : ∑ e, w e = 1)
    (hmono : ∀ e e', 0 ≤ (h1 e - h1 e') * (h2 e - h2 e')) {a b : ι} (ha : 0 < w a) (hb : 0 < w b)
    (hab : 0 < (h1 a - h1 b) * (h2 a - h2 b)) (hW : 0 < ∑ e, w e * h1 e) :
    ((∑ e, w e * h1 e) - ∑ e, w e * (h1 e * h2 e)) / (∑ e, w e * h1 e) <
      ((∑ e, w e * h1 e) - (∑ e, w e * h1 e) * (∑ e, w e * h2 e)) / (∑ e, w e * h1 e) := by
  have hpos : 0 < ∑ e, ∑ e', w e * w e' * ((h1 e - h1 e') * (h2 e - h2 e')) := by
    apply Finset.sum_pos' (fun e _ => sum_nonneg fun e' _ => mul_nonneg (mul_nonneg (hw e) (hw e')) (hmono e e'))
    refine ⟨a, Finset.mem_univ _, ?_⟩
    apply Finset.sum_pos' (fun e' _ => mul_nonneg (mul_nonneg (hw a) (hw e')) (hmono a e'))
    exact ⟨b, Finset.mem_univ _, mul_pos (mul_pos ha hb) hab⟩
  have k1 : (∑ e, w e * (h1 e * h2 e)) * (∑ e', w e') = ∑ e, ∑ e', w e * (h1 e * h2 e) * w e' :=
    Finset.sum_mul_sum _ _ _ _
  have k2 : (∑ e, w e) * (∑ e', w e' * (h1 e' * h2 e')) = ∑ e, ∑ e', w e * (w e' * (h1 e' * h2 e')) :=
    Finset.sum_mul_sum _ _ _ _
  have k3 : (∑ e, w e * h1 e) * (∑ e', w e' * h2 e') = ∑ e, ∑ e', w e * h1 e * (w e' * h2 e') :=
    Finset.sum_mul_sum _ _ _ _
  have k4 : (∑ e, w e * h2 e) * (∑ e', w e' * h1 e') = ∑ e, ∑ e', w e * h2 e * (w e' * h1 e') :=
    Finset.sum_mul_sum _ _ _ _
  have pt : ∀ e e', w e * w e' * ((h1 e - h1 e') * (h2 e - h2 e')) =
      w e * (h1 e * h2 e) * w e' + w e * (w e' * (h1 e' * h2 e')) - w e * h1 e * (w e' * h2 e') -
        w e * h2 e * (w e' * h1 e') := by
    intro e e'; ring
  simp only [pt, Finset.sum_add_distrib, Finset.sum_sub_distrib] at hpos
  rw [← k1, ← k2, ← k3, ← k4, hw1] at hpos
  apply div_lt_div_pos hW
  linarith [mul_comm (∑ e, w e * h1 e) (∑ e, w e * h2 e)]

end Noise

/-- At the code's defaults the RESP_PERSIST form carries far more of the noise between two tests minutes apart than
the static form: its carried variance is `IDIO_SD² + (π² / 3)(1 − S_RESP²)` (`resp_sd`, drift `exp(−1 / RESP_TAU)` a
day, so about all of it over minutes), against `IDIO_SD²` (IDIO_SD .35, S_RESP .3); the totals are equal. -/
theorem respPersist_carries_more : (0.35 : ℝ) ^ 2 < 0.35 ^ 2 + π ^ 2 / 3 * (1 - 0.3 ^ 2) := by
  have h1 : (0 : ℝ) < 1 - 0.3 ^ 2 := by norm_num
  have h2 : 0 < π ^ 2 / 3 := by positivity
  linarith [mul_pos h2 h1]

/-! ## A1. The minimum form against additive gains -/

/-- **Off the diagonal the minimum form is exactly additive near the point**, with weight `k` on the smaller
prerequisite and 0 on the other. -/
theorem conjMin_local_additive {k p1 p2 d1 d2 : ℝ} (hp : p1 < p2) (h1 : |d1| ≤ (p2 - p1) / 2)
    (h2 : |d2| ≤ (p2 - p1) / 2) :
    conjMin k (p1 + d1) (p2 + d2) = conjMin k p1 p2 + additive k 0 d1 d2 := by
  unfold conjMin additive
  have a1 := abs_le.mp h1
  have a2 := abs_le.mp h2
  rw [min_eq_left (show p1 + d1 ≤ p2 + d2 by linarith [a1.2, a2.1]), min_eq_left hp.le]
  ring

/-- The error of the additive form with weights `w1`, `w2` against the minimum form near the diagonal point `(p, p)`. -/
def minErr (k w1 w2 p d1 d2 : ℝ) : ℝ := conjMin k (p + d1) (p + d2) - conjMin k p p - additive w1 w2 d1 d2

theorem tri3 (a b c : ℝ) : |c - a - b| ≤ |a| + |b| + |c| :=
  abs_le.mpr ⟨by linarith [neg_abs_le c, le_abs_self a, le_abs_self b],
    by linarith [le_abs_self c, neg_le_abs a, neg_le_abs b]⟩

/-- **On the diagonal no additive form matches the minimum to first order**: for any weights, one of the three steps
`(ε, 0)`, `(0, ε)`, `(ε, ε)` leaves an error of at least `|k| ε / 3`. -/
theorem conjMin_diag_not_additive (k p w1 w2 : ℝ) {ε : ℝ} (hε : 0 < ε) :
    |k| * ε ≤ |minErr k w1 w2 p ε 0| + |minErr k w1 w2 p 0 ε| + |minErr k w1 w2 p ε ε| := by
  have e1 : minErr k w1 w2 p ε 0 = -(w1 * ε) := by
    unfold minErr conjMin additive
    rw [add_zero, min_eq_right (by linarith : p ≤ p + ε), min_self]
    ring
  have e2 : minErr k w1 w2 p 0 ε = -(w2 * ε) := by
    unfold minErr conjMin additive
    rw [add_zero, min_eq_left (by linarith : p ≤ p + ε), min_self]
    ring
  have e3 : minErr k w1 w2 p ε ε = k * ε - (w1 + w2) * ε := by
    unfold minErr conjMin additive
    rw [min_self, min_self]
    ring
  rw [e1, e2, e3]
  have hk : |k| * ε = |k * ε| := by rw [abs_mul, abs_of_pos hε]
  rw [hk]
  have h := tri3 (-(w1 * ε)) (-(w2 * ε)) (k * ε - (w1 + w2) * ε)
  have h' : k * ε - (w1 + w2) * ε - -(w1 * ε) - -(w2 * ε) = k * ε := by ring
  rw [h'] at h
  exact h

/-- **No single pair of additive weights matches a population holding both orderings.** In a learner whose first
prerequisite binds (`p1 ≤ p2`), raising the second gives nothing, so its weight is 0; in one whose second binds
(`q2 + ε ≤ q1`), raising it gives `k ε`. One weight cannot be both unless `k = 0`. -/
theorem conjMin_population_separates {k w1 w2 p1 p2 q1 q2 ε : ℝ} (hε : 0 < ε) (hp : p1 ≤ p2) (hq : q2 + ε ≤ q1)
    (hA : conjMin k p1 (p2 + ε) - conjMin k p1 p2 = additive w1 w2 0 ε)
    (hB : conjMin k q1 (q2 + ε) - conjMin k q1 q2 = additive w1 w2 0 ε) : k = 0 := by
  unfold conjMin additive at hA hB
  rw [min_eq_left (by linarith : p1 ≤ p2 + ε), min_eq_left hp] at hA
  rw [min_eq_right hq, min_eq_right (by linarith : q2 ≤ q1)] at hB
  have h2 : k * ε = 0 := by linear_combination hB - hA
  exact (mul_eq_zero.mp h2).resolve_right hε.ne'

/-! ## B. Two gaps at any ratio -/

/-- Cross-multiplying a strict inequality of fractions with positive denominators. -/
theorem cross_lt {a b c d : ℝ} (hb : 0 < b) (hd : 0 < d) (h : a / b < c / d) : a * d < c * b := by
  have h' := (lt_div_iff₀ hd).mp h
  rw [div_mul_eq_mul_div, div_lt_iff₀ hb] at h'
  exact h'

/-- **The secant of `x ↦ x ^ c` to 1 rises** on `[0, 1)` for `c > 1`: `(1 − z^c) / (1 − z)` is strictly increasing. -/
theorem secant_rpow_strict {c z z' : ℝ} (hc : 1 < c) (hz : 0 ≤ z) (hzz : z < z') (hz' : z' < 1) :
    (1 - z ^ c) / (1 - z) < (1 - z' ^ c) / (1 - z') := by
  have h := (strictConvexOn_rpow hc).secant_strict_mono (a := 1) (x := z) (y := z')
    (Set.mem_Ici.mpr zero_le_one) (Set.mem_Ici.mpr hz) (Set.mem_Ici.mpr (hz.trans hzz.le))
    (hzz.trans hz').ne hz'.ne hzz
  simp only [Real.one_rpow] at h
  have e : ∀ u v : ℝ, (1 - u) / (1 - v) = (u - 1) / (v - 1) := fun u v => by
    rw [← neg_sub u 1, ← neg_sub v 1, neg_div_neg_eq]
  rw [e, e]
  exact h

/-- The loss ratio fixes `z`: if `(1 − z^c)(1 − z') = (1 − z'^c)(1 − z)` on `[0, 1)`, then `z = z'`. -/
theorem ratio_inj {c z z' : ℝ} (hc : 1 < c) (hz0 : 0 ≤ z) (hz1 : z < 1) (hz0' : 0 ≤ z') (hz1' : z' < 1)
    (h : (1 - z ^ c) * (1 - z') = (1 - z' ^ c) * (1 - z)) : z = z' := by
  rcases lt_trichotomy z z' with hlt | heq | hgt
  · have := cross_lt (sub_pos.mpr hz1) (sub_pos.mpr hz1') (secant_rpow_strict hc hz0 hlt hz1')
    linarith
  · exact heq
  · have := cross_lt (sub_pos.mpr hz1') (sub_pos.mpr hz1) (secant_rpow_strict hc hz0' hgt hz1)
    linarith

theorem exp_neg_div_lt_one {t s : ℝ} (ht : 0 < t) (hs : 0 < s) : exp (-(t / s)) < 1 := by
  have h0 : -(t / s) < 0 := by
    have : 0 < t / s := div_pos ht hs
    linarith
  have := Real.exp_lt_exp.mpr h0
  rwa [Real.exp_zero] at this

/-- **Any two distinct gaps separate the labile part from its stability**: if `(G, S)` and `(G', S')` give the same
loss at `t1` and at `t2 > t1 > 0`, with `G ≠ 0`, then `S = S'` and `G = G'`. With `z = exp(−t1 / S)` and
`c = t2 / t1`, the loss ratio is `(1 − z^c) / (1 − z)`, strictly increasing in `z` (`secant_rpow_strict`). -/
theorem gaps_real_separate {G S G' S' t1 t2 : ℝ} (ht1 : 0 < t1) (h12 : t1 < t2) (hS : 0 < S) (hS' : 0 < S')
    (hG : G ≠ 0) (h1 : labileLoss G S t1 = labileLoss G' S' t1) (h2 : labileLoss G S t2 = labileLoss G' S' t2) :
    S = S' ∧ G = G' := by
  have hc : 1 < t2 / t1 := (one_lt_div ht1).mpr h12
  have ep : ∀ s : ℝ, exp (-(t2 / s)) = exp (-(t1 / s)) ^ (t2 / t1) := by
    intro s
    rw [← Real.exp_mul]
    congr 1
    have : t1 / s * (t2 / t1) = t2 / s := by
      rw [div_mul_div_comm, mul_comm t1 t2, mul_div_mul_right _ _ ht1.ne']
    rw [neg_mul, this]
  have hz1 := exp_neg_div_lt_one ht1 hS
  have hz1' := exp_neg_div_lt_one ht1 hS'
  unfold labileLoss at h1 h2
  rw [ep S, ep S'] at h2
  have hGz : G * (1 - exp (-(t1 / S))) ≠ 0 := mul_ne_zero hG (sub_pos.mpr hz1).ne'
  have hG' : G' ≠ 0 := by
    intro h
    rw [h, zero_mul] at h1
    exact hGz h1
  have key : G * G' * ((1 - exp (-(t1 / S)) ^ (t2 / t1)) * (1 - exp (-(t1 / S'))) -
      (1 - exp (-(t1 / S')) ^ (t2 / t1)) * (1 - exp (-(t1 / S)))) = 0 := by
    linear_combination (G' * (1 - exp (-(t1 / S')))) * h2 - (G' * (1 - exp (-(t1 / S')) ^ (t2 / t1))) * h1
  have hprod : (1 - exp (-(t1 / S)) ^ (t2 / t1)) * (1 - exp (-(t1 / S'))) =
      (1 - exp (-(t1 / S')) ^ (t2 / t1)) * (1 - exp (-(t1 / S))) := by
    have := (mul_eq_zero.mp key).resolve_left (mul_ne_zero hG hG')
    linarith
  have huv := ratio_inj hc (exp_pos _).le hz1 (exp_pos _).le hz1' hprod
  have hdiv : t1 / S = t1 / S' := neg_inj.mp (Real.exp_injective huv)
  have hSS : S = S' := by
    rw [div_eq_div_iff hS.ne' hS'.ne'] at hdiv
    exact (mul_left_cancel₀ ht1.ne' hdiv).symm
  refine ⟨hSS, ?_⟩
  rw [← huv] at h1
  exact mul_right_cancel₀ (sub_pos.mpr hz1).ne' h1

/-! ## B. MF's item offset

A first-answer contrast read in eta units is `ω − ℓ(t)`: the labile loss `ℓ(t) = G (1 − exp(−t / S))` (scaled by the
answer's slope) and an additive item offset `ω`, the next item's difficulty (`item_eta_v`'s `delta_item` term). -/

/-- **With an unknown offset, two gaps tie**: for every stability `S' > 0` there are a labile part and an offset
matching `(G, S, ω)` at both gaps. -/
theorem offset_two_gaps_tie (G S ω : ℝ) {S' t1 t2 : ℝ} (hS' : 0 < S') (h12 : t1 < t2) :
    ∃ G' ω' : ℝ, ω' - labileLoss G' S' t1 = ω - labileLoss G S t1 ∧
      ω' - labileLoss G' S' t2 = ω - labileLoss G S t2 := by
  have hlt : exp (-(t2 / S')) < exp (-(t1 / S')) := exp_lt_exp.mpr (neg_lt_neg (div_lt_div_pos hS' h12))
  have hne : exp (-(t1 / S')) - exp (-(t2 / S')) ≠ 0 := (sub_pos.mpr hlt).ne'
  refine ⟨G * (exp (-(t1 / S)) - exp (-(t2 / S))) / (exp (-(t1 / S')) - exp (-(t2 / S'))),
    ω - G * (1 - exp (-(t1 / S))) +
      G * (exp (-(t1 / S)) - exp (-(t2 / S))) / (exp (-(t1 / S')) - exp (-(t2 / S'))) * (1 - exp (-(t1 / S'))),
    ?_, ?_⟩
  · unfold labileLoss; ring
  · unfold labileLoss
    have hG' : G * (exp (-(t1 / S)) - exp (-(t2 / S))) / (exp (-(t1 / S')) - exp (-(t2 / S'))) *
        (exp (-(t1 / S')) - exp (-(t2 / S'))) = G * (exp (-(t1 / S)) - exp (-(t2 / S))) :=
      div_mul_cancel₀ _ hne
    linear_combination -hG'

theorem exp_mul_nat (t s : ℝ) (n : ℕ) : exp (-((n : ℝ) * t / s)) = exp (-(t / s)) ^ n := by
  rw [← Real.exp_nat_mul]
  congr 1
  ring

/-- **Three gaps `t, 2t, 3t` separate the labile part, its stability and the offset.** With `u = exp(−t / S)`, the
two steps of the contrast are `G u (1 − u)` and `G u² (1 − u)`: their ratio is `u`. -/
theorem offset_three_gaps_separate {G S ω G' S' ω' t : ℝ} (ht : 0 < t) (hS : 0 < S) (hS' : 0 < S') (hG : G ≠ 0)
    (h1 : ω - labileLoss G S t = ω' - labileLoss G' S' t)
    (h2 : ω - labileLoss G S ((2 : ℕ) * t) = ω' - labileLoss G' S' ((2 : ℕ) * t))
    (h3 : ω - labileLoss G S ((3 : ℕ) * t) = ω' - labileLoss G' S' ((3 : ℕ) * t)) :
    S = S' ∧ G = G' ∧ ω = ω' := by
  have hz1 := exp_neg_div_lt_one ht hS
  have hz0 := exp_pos (-(t / S))
  unfold labileLoss at h1 h2 h3
  rw [exp_mul_nat t S 2, exp_mul_nat t S' 2] at h2
  rw [exp_mul_nat t S 3, exp_mul_nat t S' 3] at h3
  have key : G * exp (-(t / S)) * (1 - exp (-(t / S))) * (exp (-(t / S)) - exp (-(t / S'))) = 0 := by
    linear_combination (h2 - h3) - exp (-(t / S')) * (h1 - h2)
  have hne : G * exp (-(t / S)) * (1 - exp (-(t / S))) ≠ 0 :=
    mul_ne_zero (mul_ne_zero hG hz0.ne') (sub_pos.mpr hz1).ne'
  have huv : exp (-(t / S)) = exp (-(t / S')) := sub_eq_zero.mp ((mul_eq_zero.mp key).resolve_left hne)
  have hdiv : t / S = t / S' := neg_inj.mp (Real.exp_injective huv)
  have hSS : S = S' := by
    rw [div_eq_div_iff hS.ne' hS'.ne'] at hdiv
    exact (mul_left_cancel₀ ht.ne' hdiv).symm
  rw [← huv] at h1 h2
  have hstep : (G - G') * (exp (-(t / S)) * (1 - exp (-(t / S)))) = 0 := by
    linear_combination h1 - h2
  have hGG : G = G' := sub_eq_zero.mp ((mul_eq_zero.mp hstep).resolve_right (mul_pos hz0 (sub_pos.mpr hz1)).ne')
  refine ⟨hSS, hGG, ?_⟩
  rw [hGG] at h1
  linarith

/-- **A same-day pair reads the offset** (no labile loss at gap 0), and with it two gaps at any ratio separate the
rest. -/
theorem sameDay_offset_separates {G S ω G' S' ω' t1 t2 : ℝ} (ht1 : 0 < t1) (h12 : t1 < t2) (hS : 0 < S)
    (hS' : 0 < S') (hG : G ≠ 0) (h0 : ω - labileLoss G S 0 = ω' - labileLoss G' S' 0)
    (h1 : ω - labileLoss G S t1 = ω' - labileLoss G' S' t1)
    (h2 : ω - labileLoss G S t2 = ω' - labileLoss G' S' t2) :
    ω = ω' ∧ S = S' ∧ G = G' := by
  have hω : ω = ω' := by
    unfold labileLoss at h0
    simpa using h0
  rw [hω] at h1 h2
  have r := gaps_real_separate (G' := G') ht1 h12 hS hS' hG (by linarith) (by linarith)
  exact ⟨hω, r⟩

/-- **The cone, restated for MF.** If a pair's first-answer contrast is `MF = ω − a ℓ_d` (eta units, slope `a > 0`),
the pair's labile loss is `(ω − MF) / a`, and the summer's labile loss lies in `[(ω − MF) / a, n (ω − MF) / a]`. -/
theorem cone_with_offset (G S td ts ω a MF : ℝ) (n : ℕ) (hG : 0 ≤ G) (hS : 0 < S) (htd : 0 ≤ td) (hts : td ≤ ts)
    (hn : ts ≤ n * td) (ha : 0 < a) (hMF : MF = ω - a * (G * (1 - exp (-td / S)))) :
    (ω - MF) / a ≤ G * (1 - exp (-ts / S)) ∧ G * (1 - exp (-ts / S)) ≤ n * ((ω - MF) / a) := by
  have hl : (ω - MF) / a = G * (1 - exp (-td / S)) := by
    rw [hMF, sub_sub_cancel, mul_div_cancel_left₀ _ ha.ne']
  rw [hl]
  exact MemoryReach.labile_cone G S td ts n hG hS htd hts hn

/-- **Reading MF without its offset overstates the pair's loss.** With `ω < 0`, `−MF / a` exceeds `(ω − MF) / a` by
`−ω / a`, and the cone's upper end `n (−MF / a)` exceeds the true one by `n (−ω) / a`. -/
theorem naive_reading_overstates {ω a MF : ℝ} (n : ℝ) (ha : 0 < a) (hω : ω < 0) :
    (ω - MF) / a < -MF / a ∧ n * (-MF / a) - n * ((ω - MF) / a) = n * (-ω / a) := by
  refine ⟨div_lt_div_pos ha (by linarith), ?_⟩
  ring

/-- **A pair past the summer's length reverses the cone**: with `t_d ≥ t_s`, the summer loses at most what the pair
did. -/
theorem late_pair_reverses {G S td ts : ℝ} (hG : 0 ≤ G) (hS : 0 < S) (hts : ts ≤ td) :
    G * (1 - exp (-ts / S)) ≤ G * (1 - exp (-td / S)) := by
  apply mul_le_mul_of_nonneg_left _ hG
  have : exp (-td / S) ≤ exp (-ts / S) := by
    apply exp_le_exp.2
    rw [neg_div, neg_div, neg_le_neg_iff]
    exact div_le_div_of_nonneg_right hts hS.le
  linarith

/-- **The cone for a mean over pairs, some past the summer.** Pairs `I` inside the cone (`t_d ≤ t_s ≤ n t_d`) and
pairs `J` with any non-negative `t_d`, weighted. The weighted pair loss is at most `(Σ_I w) ℓ_s + (Σ_J w) G`, and
`(Σ_I w) ℓ_s` is at most `n` times the weighted pair loss. So with a share `β = Σ_J w` past the summer (weights
summing to 1), `ℓ_s ≥ (m − β G) / (1 − β)` and `ℓ_s ≤ n m / (1 − β)`, for the mean pair loss `m`. -/
theorem cone_mean_with_late_pairs {I J : Type*} [Fintype I] [Fintype J] (G S ts : ℝ) (n : ℕ) (hG : 0 ≤ G)
    (hS : 0 < S) (wI : I → ℝ) (wJ : J → ℝ) (hwI : ∀ i, 0 ≤ wI i) (hwJ : ∀ j, 0 ≤ wJ j) (tdI : I → ℝ) (tdJ : J → ℝ)
    (hI0 : ∀ i, 0 ≤ tdI i) (hIs : ∀ i, tdI i ≤ ts) (hIn : ∀ i, ts ≤ n * tdI i) (hJ0 : ∀ j, 0 ≤ tdJ j) :
    (∑ i, wI i * (G * (1 - exp (-tdI i / S)))) + (∑ j, wJ j * (G * (1 - exp (-tdJ j / S)))) ≤
        (∑ i, wI i) * (G * (1 - exp (-ts / S))) + (∑ j, wJ j) * G ∧
      (∑ i, wI i) * (G * (1 - exp (-ts / S))) ≤
        n * ((∑ i, wI i * (G * (1 - exp (-tdI i / S)))) + (∑ j, wJ j * (G * (1 - exp (-tdJ j / S))))) := by
  have cone := fun i => MemoryReach.labile_cone G S (tdI i) ts n hG hS (hI0 i) (hIs i) (hIn i)
  have hJle : ∀ j, G * (1 - exp (-tdJ j / S)) ≤ G := by
    intro j
    have := (exp_pos (-tdJ j / S)).le
    nlinarith [mul_nonneg hG this]
  have hJ0' : ∀ j, 0 ≤ G * (1 - exp (-tdJ j / S)) := by
    intro j
    apply mul_nonneg hG
    have : exp (-tdJ j / S) ≤ 1 := by
      rw [exp_le_one_iff]; exact div_nonpos_of_nonpos_of_nonneg (by linarith [hJ0 j]) hS.le
    linarith
  constructor
  · have a : ∑ i, wI i * (G * (1 - exp (-tdI i / S))) ≤ ∑ i, wI i * (G * (1 - exp (-ts / S))) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cone i).1 (hwI i)
    have b : ∑ j, wJ j * (G * (1 - exp (-tdJ j / S))) ≤ ∑ j, wJ j * G :=
      sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hJle j) (hwJ j)
    have e1 : ∑ i, wI i * (G * (1 - exp (-ts / S))) = (∑ i, wI i) * (G * (1 - exp (-ts / S))) :=
      (Finset.sum_mul _ _ _).symm
    have e3 : ∑ j, wJ j * G = (∑ j, wJ j) * G := (Finset.sum_mul _ _ _).symm
    linarith
  · have a : ∑ i, wI i * (G * (1 - exp (-ts / S))) ≤ ∑ i, wI i * (n * (G * (1 - exp (-tdI i / S)))) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (cone i).2 (hwI i)
    have b : 0 ≤ ∑ j, wJ j * (G * (1 - exp (-tdJ j / S))) :=
      sum_nonneg fun j _ => mul_nonneg (hwJ j) (hJ0' j)
    have e1 : ∑ i, wI i * (G * (1 - exp (-ts / S))) = (∑ i, wI i) * (G * (1 - exp (-ts / S))) :=
      (Finset.sum_mul _ _ _).symm
    have e2 : ∑ i, wI i * (n * (G * (1 - exp (-tdI i / S)))) = n * ∑ i, wI i * (G * (1 - exp (-tdI i / S))) := by
      rw [Finset.mul_sum]
      exact sum_congr rfl fun i _ => by ring
    have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    rw [e1, e2] at a
    rw [mul_add]
    linarith [mul_nonneg hn0 b]

/-! ## B. FLOOR_FRAC and KC_HALF

Theta after a gap of `t` days above the floor (`MemoryM1.after`, from `decay_to`'s component step): with the labile
part spent (G = 0), `F + (θ − F) / (1 + t / h)`. -/

theorem after_zero_eq {θ F S h t : ℝ} (hh : 0 < h) (ht : 0 ≤ t) :
    MemoryM1.after θ 0 F S h t = θ - (θ - F) * t / (h + t) := by
  unfold MemoryM1.after
  have h1 : h + t ≠ 0 := by linarith
  have h2 : h ≠ 0 := hh.ne'
  field_simp
  ring

/-- **Above the floor the floor is visible in law**: a higher floor gives strictly more theta after any gap
`t > 0`, at any labile part. -/
theorem floor_visible {θ G S h t F F' : ℝ} (ht : 0 < t) (hh : 0 < h) (hFF : F < F') :
    MemoryM1.after θ G F S h t < MemoryM1.after θ G F' S h t := by
  unfold MemoryM1.after
  have hpos : 0 < 1 + t / h := by
    have := div_pos ht hh
    linarith
  have hc1 : 1 / (1 + t / h) < 1 := by
    rw [div_lt_one hpos]
    have : 0 < t / h := div_pos ht hh
    linarith
  nlinarith [mul_pos (sub_pos.2 hFF) (sub_pos.2 hc1)]

/-- **At one gap the floor and the half tie**: for any half `h' > 0` there is a floor giving the same theta after
the gap (`F' = θ − (θ − F)(h' + t) / (h + t)`). -/
theorem floor_half_one_gap_tie (θ F S : ℝ) {h h' t : ℝ} (hh : 0 < h) (hh' : 0 < h') (ht : 0 ≤ t) :
    MemoryM1.after θ 0 (θ - (θ - F) * (h' + t) / (h + t)) S h' t = MemoryM1.after θ 0 F S h t := by
  rw [after_zero_eq hh' ht, after_zero_eq hh ht]
  have h1 : h + t ≠ 0 := by linarith
  have h2 : h' + t ≠ 0 := by linarith
  field_simp
  ring

/-- **Two gaps separate the floor from the half** (labile part spent, theta above the floor): equal theta after
gaps `t1 < t2` forces `F = F'` and `h = h'`. -/
theorem floor_half_two_gaps_separate {θ F F' S h h' t1 t2 : ℝ} (ht1 : 0 < t1) (h12 : t1 < t2) (hh : 0 < h)
    (hh' : 0 < h') (hF : F < θ) (e1 : MemoryM1.after θ 0 F S h t1 = MemoryM1.after θ 0 F' S h' t1)
    (e2 : MemoryM1.after θ 0 F S h t2 = MemoryM1.after θ 0 F' S h' t2) : F = F' ∧ h = h' := by
  have ht2 : 0 < t2 := ht1.trans h12
  rw [after_zero_eq hh ht1.le, after_zero_eq hh' ht1.le] at e1
  rw [after_zero_eq hh ht2.le, after_zero_eq hh' ht2.le] at e2
  have f1 : (θ - F) * t1 / (h + t1) = (θ - F') * t1 / (h' + t1) := by linarith
  have f2 : (θ - F) * t2 / (h + t2) = (θ - F') * t2 / (h' + t2) := by linarith
  rw [div_eq_div_iff (add_pos hh ht1).ne' (add_pos hh' ht1).ne'] at f1
  rw [div_eq_div_iff (add_pos hh ht2).ne' (add_pos hh' ht2).ne'] at f2
  have g1 : t1 * ((θ - F) * (h' + t1) - (θ - F') * (h + t1)) = 0 := by linear_combination f1
  have g2 : t2 * ((θ - F) * (h' + t2) - (θ - F') * (h + t2)) = 0 := by linear_combination f2
  have k1 := (mul_eq_zero.mp g1).resolve_left ht1.ne'
  have k2 := (mul_eq_zero.mp g2).resolve_left ht2.ne'
  have hFF : (F' - F) * (t1 - t2) = 0 := by linear_combination k1 - k2
  have hF' : F = F' := by
    have := (mul_eq_zero.mp hFF).resolve_right (sub_neg.mpr h12).ne
    linarith
  refine ⟨hF', ?_⟩
  rw [← hF'] at k1
  have : (θ - F) * (h' - h) = 0 := by linear_combination k1
  have := (mul_eq_zero.mp this).resolve_left (sub_pos.mpr hF).ne'
  linarith

/-- **A half at HALF_MAX hides where it started** (`space`'s cap): any two halves whose step reaches the cap leave
the same half, so KC_HALF, which sets the half at a lesson, is invisible once the cap binds. -/
theorem cap_hides_half {spG2 spFail hm h h' gap gap' : ℝ} (ok : Bool)
    (hc : hm ≤ h * (if ok then 1 + spG2 * (1 - 1 / (1 + gap / h)) else spFail))
    (hc' : hm ≤ h' * (if ok then 1 + spG2 * (1 - 1 / (1 + gap' / h')) else spFail)) :
    MemoryM1.spaceHalf spG2 spFail hm h gap ok = MemoryM1.spaceHalf spG2 spFail hm h' gap' ok := by
  unfold MemoryM1.spaceHalf
  rw [min_eq_left hc, min_eq_left hc']

/-! ## C. Signs through the answer

`answer`'s `p_of`: `q = notice * respond(logistic_resp(eta), known(theta / L))`, with `respond(q, kn) =
kn (1 − SLIP) + (1 − kn) q`, and `RSP.observed` increasing in `q`. -/

/-- `respond`, the known-state mixture. -/
def respond (slip q kn : ℝ) : ℝ := kn * (1 - slip) + (1 - kn) * q

theorem respond_diff (slip q q' kn kn' : ℝ) :
    respond slip q' kn' - respond slip q kn = (kn' - kn) * (1 - slip - q) + (1 - kn') * (q' - q) := by
  unfold respond; ring

/-- **Where the answer chance is at most `1 − SLIP`, `respond` rises with theta**: it is increasing in both the
answer chance and the known-state chance. -/
theorem respond_mono {slip q q' kn kn' : ℝ} (hq : q ≤ q') (hk : kn ≤ kn') (hk1 : kn' ≤ 1) (hcap : q ≤ 1 - slip) :
    respond slip q kn ≤ respond slip q' kn' := by
  have := respond_diff slip q q' kn kn'
  nlinarith [mul_nonneg (sub_nonneg.2 hk) (by linarith : 0 ≤ 1 - slip - q),
    mul_nonneg (by linarith : 0 ≤ 1 - kn') (sub_nonneg.2 hq)]

/-- Strictly, when the answer chance rises and the learner is not surely in the known state. -/
theorem respond_strict {slip q q' kn kn' : ℝ} (hq : q < q') (hk : kn ≤ kn') (hk1 : kn' < 1) (hcap : q ≤ 1 - slip) :
    respond slip q kn < respond slip q' kn' := by
  have := respond_diff slip q q' kn kn'
  nlinarith [mul_nonneg (sub_nonneg.2 hk) (by linarith : 0 ≤ 1 - slip - q),
    mul_pos (by linarith : 0 < 1 - kn') (sub_pos.2 hq)]

/-- **Above `1 − SLIP` a rise in the known state lowers the answer**: at a fixed answer chance `q > 1 − SLIP`, a
higher known-state chance gives a strictly lower `respond`. -/
theorem known_rise_lowers_answer {slip q kn kn' : ℝ} (hcap : 1 - slip < q) (hk : kn < kn') :
    respond slip q kn' < respond slip q kn := by
  have := respond_diff slip q q kn kn'
  nlinarith [mul_pos (sub_pos.2 hk) (by linarith : 0 < q - (1 - slip))]

/-- **Synthetic witness at the code's SLIP (.05).** Theta rises: the answer chance before the mixture goes from .99
to .991 and the known-state chance from 0 to 1/2; the answer falls from .99 to .9705. -/
theorem respond_witness_falls : respond 0.05 0.991 (1 / 2) < respond 0.05 0.99 0 := by
  unfold respond; norm_num

/-- **The sign carries from theta to the answer** where the answer chance stays at most `1 − SLIP`: with the answer
chance `qf` and the known-state chance `kf` nondecreasing in theta and `kf ≤ 1`, a column that lowers theta after the
gap lowers the answer. -/
theorem answer_follows_theta {slip : ℝ} {qf kf : ℝ → ℝ} (hq : Monotone qf) (hk : Monotone kf) (hk1 : ∀ x, kf x ≤ 1)
    {θ θ' : ℝ} (hθ : θ ≤ θ') (hcap : qf θ ≤ 1 - slip) :
    respond slip (qf θ) (kf θ) ≤ respond slip (qf θ') (kf θ') :=
  respond_mono (hq hθ) (hk hθ) (hk1 θ') hcap

/-- **GAP_DROP's sign on the first answer is fixed**: the drop enters eta only, not the known state, so a larger drop
(GAP_DROP on, a larger GAP_STEP or GAP_DOSE) lowers the answer whatever the known state. -/
theorem drop_lowers_answer {slip eta d d' kn : ℝ} (hd : d ≤ d') (hk1 : kn ≤ 1) :
    respond slip (DomainMonotone.logistic (eta - d')) kn ≤ respond slip (DomainMonotone.logistic (eta - d)) kn := by
  have hl : DomainMonotone.logistic (eta - d') ≤ DomainMonotone.logistic (eta - d) :=
    DomainMonotone.logistic_strictMono.monotone (by linarith)
  have := respond_diff slip (DomainMonotone.logistic (eta - d')) (DomainMonotone.logistic (eta - d)) kn kn
  nlinarith [mul_nonneg (by linarith : 0 ≤ 1 - kn) (sub_nonneg.2 hl)]

/-- **MF's offset drops out of a column's change.** MF is a weighted mean over pairs of the answer after the gap less
the reference answer; a column acting after the gap changes only the first, so the change in MF is the weighted
change in the answer after the gap, whatever the reference (and the item offset in it). -/
theorem mf_change_offset_free {P : Type*} (s : Finset P) (w after after' ref : P → ℝ) :
    (∑ j ∈ s, w j * (after' j - ref j)) - (∑ j ∈ s, w j * (after j - ref j)) =
      ∑ j ∈ s, w j * (after' j - after j) := by
  rw [← Finset.sum_sub_distrib]
  exact sum_congr rfl fun j _ => by ring

end RivalsRound2
