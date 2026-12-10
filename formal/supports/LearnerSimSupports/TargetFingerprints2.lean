import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import LearnerSimSupports.TargetFingerprints
import Mathlib.Order.Monotone.Basic
import Mathlib.Tactic

/-!
# Target fingerprints, second batch

Continues `TargetFingerprints` (README §20) with the targets on the issue list that the fewest mechanisms could
plausibly touch. A fingerprint is read in its strongest sense here: the mechanism whose ablation alone puts the
statistic at its null, whatever every other constant is. Mechanisms that only change the statistic's size when it is
away from its null are named beside it.

* **Accuracy slope over one sitting (SM_slope; effort-state).** `world.test_score` draws every item's component,
  difficulty, effort noise and response noise independently for each position, so the positions are exchangeable but
  for `tau − STAMINA (pos − mean pos) / 10`. Expected success at a position is then one non-decreasing function `Φ` of
  that position's effort shift. With `STAMINA = 0` the expected slope is 0 for every value of every other constant
  (`stamina_slope_zero`); with `STAMINA > 0` it is never positive (`stamina_slope_nonpos`), and negative when `Φ` is
  strictly increasing (`stamina_slope_neg`). Effort reaches success twice: through `ZETA · tau` in the logit and through
  the disengaged-guess floor `tau < −1.8`; the floored response is still non-decreasing in effort (`floored_monotone`),
  so `STAMINA` moves the slope even at `ZETA = 0`, and only through `ZETA` when the floor never binds.
* **Gaming behaviours (S1_harvesters, G2_share_time; several).** A harvest answer's chance is a product of gates owned
  by two mechanisms (`gate_product_strict`, `harvest_two_owners`); the gaming share of time is moved by gaming time and
  by every other attempt's time (`share_strict`).
* **Long gaps (MF_longgap_drop, MF_longgap_vs_short; several).** The answer after a gap differs from the answer before
  it by the component's change (`decay_to`, memory-forgetting) and the item term's change (item-memory), which never
  rises across a gap with no review (`retr_antitone`, `memTerm_antitone`, `gap_change`), and by confusion with a
  neighbouring component once it is no longer cued (`confusion_lowers`).
* **Retrieval practice (P9_testing; item memory).** Both arms read only the fact engine; they differ only through the
  item-memory update rules (`arms_tie_of_same_update`).
-/

namespace TargetFingerprints2

open Finset

/-- The OLS slope's numerator over a sitting with centred positions `x` and expected success `Φ (−s x i)` at position
`i`, `s` the stamina decline per position unit. -/
def slopeNum {ι : Type*} [Fintype ι] (x : ι → ℝ) (Φ : ℝ → ℝ) (s : ℝ) : ℝ := ∑ i, x i * Φ (-s * x i)

/-- **No stamina decline, no slope**, whatever `Φ` is: every other constant enters `Φ` and leaves the positions
exchangeable. -/
theorem stamina_slope_zero {ι : Type*} [Fintype ι] (x : ι → ℝ) (hx : ∑ i, x i = 0) (Φ : ℝ → ℝ) :
    slopeNum x Φ 0 = 0 := by
  unfold slopeNum
  simp only [neg_zero, zero_mul]
  rw [← Finset.sum_mul, hx, zero_mul]

/-- Centring: the numerator equals the sum of `x i (Φ (−s x i) − Φ 0)`. -/
theorem slopeNum_centred {ι : Type*} [Fintype ι] (x : ι → ℝ) (hx : ∑ i, x i = 0) (Φ : ℝ → ℝ) (s : ℝ) :
    slopeNum x Φ s = ∑ i, x i * (Φ (-s * x i) - Φ 0) := by
  unfold slopeNum
  have : ∑ i, x i * (Φ (-s * x i) - Φ 0) = ∑ i, x i * Φ (-s * x i) - (∑ i, x i) * Φ 0 := by
    rw [Finset.sum_mul, ← Finset.sum_sub_distrib]; congr 1; ext i; ring
  rw [this, hx, zero_mul, sub_zero]

/-- Each centred term is non-positive when `Φ` is non-decreasing and `s ≥ 0`. -/
theorem term_nonpos {Φ : ℝ → ℝ} (hΦ : Monotone Φ) {s : ℝ} (hs : 0 ≤ s) (xi : ℝ) :
    xi * (Φ (-s * xi) - Φ 0) ≤ 0 := by
  rcases le_total 0 xi with h | h
  · have : Φ (-s * xi) ≤ Φ 0 := hΦ (by nlinarith)
    nlinarith
  · have : Φ 0 ≤ Φ (-s * xi) := hΦ (by nlinarith)
    nlinarith

/-- **A stamina decline never makes the slope positive**, for any non-decreasing response to effort. -/
theorem stamina_slope_nonpos {ι : Type*} [Fintype ι] (x : ι → ℝ) (hx : ∑ i, x i = 0) {Φ : ℝ → ℝ}
    (hΦ : Monotone Φ) {s : ℝ} (hs : 0 ≤ s) : slopeNum x Φ s ≤ 0 := by
  rw [slopeNum_centred x hx]
  exact Finset.sum_nonpos fun i _ => term_nonpos hΦ hs (x i)

/-- **And makes it negative** when the response is strictly increasing in effort and the sitting has more than one
position (some `x i ≠ 0`). -/
theorem stamina_slope_neg {ι : Type*} [Fintype ι] [DecidableEq ι] (x : ι → ℝ) (hx : ∑ i, x i = 0) {Φ : ℝ → ℝ}
    (hΦ : StrictMono Φ) {s : ℝ} (hs : 0 < s) (hne : ∃ j, x j ≠ 0) : slopeNum x Φ s < 0 := by
  rw [slopeNum_centred x hx]
  obtain ⟨j, hj⟩ := hne
  have hj' : x j * (Φ (-s * x j) - Φ 0) < 0 := by
    rcases lt_or_gt_of_ne hj with h | h
    · have : Φ 0 < Φ (-s * x j) := hΦ (by nlinarith)
      nlinarith
    · have : Φ (-s * x j) < Φ 0 := hΦ (by nlinarith)
      nlinarith
  have hrest : ∑ i ∈ Finset.univ.erase j, x i * (Φ (-s * x i) - Φ 0) ≤ 0 :=
    Finset.sum_nonpos fun i _ => term_nonpos hΦ.monotone hs.le (x i)
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ j)]
  linarith

/-- **The disengaged-guess floor keeps the response non-decreasing in effort**: `test_score` replaces the success
chance by the floor (`RSP.floor`: chance on multiple choice, 0 on constructed response) where `tau < −1.8`. If the
unfloored response is non-decreasing and never below the floor, the floored one is non-decreasing, even when the
unfloored response does not depend on effort at all (`ZETA = 0`). -/
theorem floored_monotone {f : ℝ → ℝ} (hf : Monotone f) {fl c : ℝ} (hfl : ∀ t, fl ≤ f t) :
    Monotone fun t => if t < c then fl else f t := by
  intro a b hab
  simp only
  split_ifs with ha hb hb
  · exact le_refl _
  · exact hfl b
  · exact absurd (lt_of_le_of_lt hab hb) ha
  · exact hf hab

/-- **At `ZETA = 0` the floor alone makes the response strictly larger above the threshold than below it**, when the
unfloored response is above the floor: so `STAMINA` still moves the slope through the floor. -/
theorem floor_step {fl c v : ℝ} (hv : fl < v) {a b : ℝ} (ha : a < c) (hb : c ≤ b) :
    (if a < c then fl else v) < (if b < c then fl else v) := by
  rw [if_pos ha, if_neg (not_lt.mpr hb)]
  exact hv

/-! ## Gaming behaviours (S1_harvesters, G2_share_time) -/

/-- A chance built as a product of gates, as `world.attempt` builds a harvest answer: not gaming
(`help-seeking-gaming`), not careless (`goals-behaviour`), not asking for help (`free = self_help`,
`help-seeking-gaming`) and the harvest draw `σ(HARV_BASE + harv_disp + GOAL_SCALE · ...)` (`goals-behaviour`).
**It is strictly increasing in each gate** while the others are positive, so every mechanism owning a gate moves it. -/
theorem gate_product_strict {a a' b c d : ℝ} (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) (h : a < a') :
    a * b * c * d < a' * b * c * d := by
  have : 0 < b * c * d := by positivity
  nlinarith

/-- **S1_harvesters is moved by two mechanisms.** The harvest chance on an attempt, with the gaming gate `1 − g` and
the harvest gate `h`, changes when either changes: lowering gaming (a `help-seeking-gaming` constant) and raising the
harvest logit (a `goals-behaviour` constant) each raise it. -/
theorem harvest_two_owners {g g' h h' c f : ℝ} (hc : 0 < c) (hf : 0 < f) (hg : 0 < 1 - g) (hh : 0 < h)
    (hgg : g' < g) (hhh : h < h') :
    (1 - g) * c * f * h < (1 - g') * c * f * h ∧ (1 - g) * c * f * h < (1 - g) * c * f * h' := by
  constructor
  · exact gate_product_strict hc hf hh (by linarith)
  · have : 0 < (1 - g) * c * f := by positivity
    nlinarith

/-- A share of time `a / (a + b)`: gaming time `a` (gaming attempts, `rt ~ U(2, 6)`) over all time. -/
noncomputable def share (a b : ℝ) : ℝ := a / (a + b)

/-- **G2_share_time is moved by gaming time and by every other attempt's time**: strictly increasing in the
gaming time, strictly decreasing in the rest, so whatever moves the response times of ordinary attempts moves it as
much as gaming does. -/
theorem share_strict {a a' b b' : ℝ} (ha : 0 < a) (hb : 0 < b) :
    (a < a' → share a b < share a' b) ∧ (b < b' → share a b' < share a b) := by
  unfold share
  constructor
  · intro h
    rw [div_lt_div_iff₀ (by linarith) (by linarith)]
    nlinarith
  · intro h
    rw [div_lt_div_iff₀ (by linarith) (by linarith)]
    nlinarith

/-! ## Long gaps (MF_longgap_drop, MF_longgap_vs_short) -/

open TargetFingerprints in
/-- **Retrievability never rises with age** (`world.retrievability`, `F ≥ 0`, `C ≥ 0`). -/
theorem retr_antitone {F C S t₁ t₂ : ℝ} (hF : 0 ≤ F) (hC : 0 ≤ C) (ht : t₁ ≤ t₂) :
    retr F C S t₂ ≤ retr F C S t₁ := by
  unfold retr
  split_ifs with hS
  · have h1 : 0 < 1 + F * max t₁ 0 / S := by
      have : 0 ≤ F * max t₁ 0 / S := div_nonneg (mul_nonneg hF (le_max_right _ _)) hS.le
      linarith
    apply Real.rpow_le_rpow_of_exponent_nonpos h1 _ (by linarith)
    have : F * max t₁ 0 ≤ F * max t₂ 0 := mul_le_mul_of_nonneg_left (max_le_max ht le_rfl) hF
    have := div_le_div_of_nonneg_right this hS.le
    linarith
  · exact le_rfl

open TargetFingerprints in
/-- **The item term never rises across a gap with no review in it**: with non-negative item-memory constants, a later
lag and age give an item term no larger. So an answer after a long gap has lost whatever item trace the answer before
it had, whatever the component's forgetting does. -/
theorem memTerm_antitone {MF MFD MD F C S l₁ l₂ a₁ a₂ : ℝ} (hMF : 0 ≤ MF) (hMFD : 0 < MFD) (hMD : 0 ≤ MD)
    (hF : 0 ≤ F) (hC : 0 ≤ C) (hl : l₁ ≤ l₂) (ha : a₁ ≤ a₂) :
    memTerm MF MFD MD F C S l₂ a₂ ≤ memTerm MF MFD MD F C S l₁ a₁ := by
  unfold memTerm
  have e : Real.exp (-l₂ / MFD) ≤ Real.exp (-l₁ / MFD) :=
    Real.exp_le_exp.mpr (div_le_div_of_nonneg_right (by linarith) hMFD.le)
  have r := retr_antitone (S := S) hF hC ha
  nlinarith [mul_le_mul_of_nonneg_left e hMF, mul_le_mul_of_nonneg_left r hMD]

/-- **The change across a gap has two owners.** The logit after the gap minus the logit before it, for one learner on
one component, is the component's change (its level kept at share `ρ` by `decay_to`, owner memory-forgetting, plus
whatever learning came between) plus the item term's change (owner item-memory) plus the change in shared terms. With
no forgetting (`ρ = 1`) and no learning between, the item term's change is still there. -/
theorem gap_change (ρ θ dθ m₁ m₂ c₁ c₂ : ℝ) :
    ((ρ * θ + dθ) + m₂ + c₂) - (θ + m₁ + c₁) = (ρ - 1) * θ + dθ + (m₂ - m₁) + (c₂ - c₁) := by ring

/-- **Confusion with a neighbouring component lowers success.** An item whose component is not the one taught now is
uncued (`cued = ~is_short | (k_short % PER_DOMAIN == q_now)` in `world.attempt`), so with chance `c` it is answered as
a neighbour's and scored at the floor. The success chance `(1 − c) p + c fl` is at most `p`, and strictly below it when
`c > 0` and `fl < p`: an answer after a long gap, on a component no longer current, loses through the discrimination
mechanism (`SIM_MAX`) as well as through forgetting and item memory. -/
theorem confusion_lowers {p fl c : ℝ} (hc : 0 < c) (hfl : fl < p) : (1 - c) * p + c * fl < p := by
  nlinarith

/-! ## Retrieval practice against restudy (P9_testing) -/

/-- **The two arms tie when retrieval and restudy update stability alike.** In `patterns.p9_testing` each fact's
stability goes through three rounds of an update, retrieval (`fact_update_stability` with an outcome) in one arm and
restudy (`study=True`) in the other, and the final recall reads only stability and the clock, shared by both arms. If
the two updates are the same function, the arms end with the same stability, so every difference between them comes
from how the item-memory updates differ: no other mechanism's constant enters an update. -/
theorem arms_tie_of_same_update {S : Type*} (u_ret u_study : S → S) (h : u_ret = u_study) (s₀ : S) (k : ℕ) :
    u_ret^[k] s₀ = u_study^[k] s₀ := by
  rw [h]

end TargetFingerprints2
