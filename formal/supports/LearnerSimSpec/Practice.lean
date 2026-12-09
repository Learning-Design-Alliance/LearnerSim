import Mathlib.Analysis.SpecialFunctions.Exp

/-!
# Spec of version 1.1.0: the practice gain (`model/world.py`, `attempt`)

`attempt`'s learning path for a short (one-component) item on the 1.1.0 release base: R188_RED 2 with R188_NOHALF 1,
so `_r188_no_halving()` is true and an assisted attempt's gain is **not** halved; R188_GAIN 0, R55_WE 0, SLOPE_HET 0,
KT_FAIL_CREDIT and REC_LEARN below 0 (a failure and a recognition-only success both keep FAIL_LEARN),
GUESS_NO_RETRIEVAL 1. With those settings the gain is

    gain = G_PRACTICE rate sigmoid(1.5 + tau) exp(-GAMMA_L overload) (1 - guess) gen retrieved

and theta moves by `gain max(0, 1 - theta / L)` (`g9_dg`), L read at the attempt's start. `Memory.practice` carries
what follows in the code (spacing, the G9 event, `_g9_add` of the same `dg`, familiarity).

The constants are symbols (`C`); the `1.5` is `C.tauOff`.

**The call structure.** `tau` is not computed here: `school_day` computes `effort` once per (day, domain) and passes
`tau - 0.05 slot` to each slot's attempt (`SchoolDay.lean`), so a change of helplessness or self-concept within a
sitting does not reach the gain of the next attempt in it. `overload` is the attempt's working-memory overload (with
R188_RED 2 it includes the known-steps load on an assisted attempt), computed in `p_of`.
-/

namespace LearnerSimSpec.Practice

open Real

/-- The symbolic constants of the gain (world.py names). -/
structure C where
  /-- G_PRACTICE -/
  GP : ℝ
  /-- the `1.5` in `sigmoid(1.5 + tau)` -/
  tauOff : ℝ
  /-- GAMMA_L -/
  GL : ℝ
  /-- RE_C -/
  REC : ℝ
  /-- FAIL_LEARN -/
  FL : ℝ
  /-- HINT_GEN -/
  hintGen : ℝ

/-- The logistic function. -/
noncomputable def sigmoid (x : ℝ) : ℝ := 1 / (1 + exp (-x))

/-- `effort_bonus = (1 + RE_C (1 - p)) / (1 + RE_C / 2)`: a recalled answer at a lower predicted chance gains more. -/
noncomputable def effortBonus (c : C) (p : ℝ) : ℝ := (1 + c.REC * (1 - p)) / (1 + c.REC / 2)

/-- `retrieved` on a short item: the effort bonus when the answer was recalled (`via_recall`), else FAIL_LEARN. -/
noncomputable def retrieved (c : C) (p : ℝ) (recalled : Bool) : ℝ := if recalled then effortBonus c p else c.FL

/-- `gen`: 0 for a copied answer (ANSWER_AI) and for a bottom-out hint, HINT_GEN for another hint, else 1. -/
noncomputable def gen (c : C) (answerAI hinted bottom : Bool) : ℝ :=
  if answerAI then 0 else if bottom then 0 else if hinted then c.hintGen else 1

/-- The attempt's gain (`gain`; on a short item `g = gain` on the release base, no halving). -/
noncomputable def gain (c : C) (rate tau overload genv retr : ℝ) (guess : Bool) : ℝ :=
  if guess then 0 else c.GP * rate * sigmoid (c.tauOff + tau) * exp (-(c.GL * overload)) * genv * retr

/-- Theta after the gain: `theta + g max(0, 1 - theta / L)`. -/
noncomputable def step (θ L g : ℝ) : ℝ := θ + g * max 0 (1 - θ / L)

/-! ## Bounds, signs and fixed points -/

theorem sigmoid_pos (x : ℝ) : 0 < sigmoid x := by
  unfold sigmoid; exact one_div_pos.2 (by have := exp_pos (-x); linarith)

theorem sigmoid_lt_one (x : ℝ) : sigmoid x < 1 := by
  unfold sigmoid
  rw [div_lt_one (by have := exp_pos (-x); linarith)]
  have := exp_pos (-x); linarith

theorem sigmoid_mono {x y : ℝ} (h : x ≤ y) : sigmoid x ≤ sigmoid y := by
  unfold sigmoid
  apply one_div_le_one_div_of_le (by have := exp_pos (-y); linarith)
  have : exp (-y) ≤ exp (-x) := exp_le_exp.2 (by linarith)
  linarith

/-- The gain is never negative when its constants and inputs are not. -/
theorem gain_nonneg (c : C) {rate tau overload genv retr : ℝ} (guess : Bool) (hGP : 0 ≤ c.GP) (hr : 0 ≤ rate)
    (hg : 0 ≤ genv) (hre : 0 ≤ retr) : 0 ≤ gain c rate tau overload genv retr guess := by
  unfold gain
  split_ifs
  · exact le_rfl
  · have := (sigmoid_pos (c.tauOff + tau)).le
    have := (exp_pos (-(c.GL * overload))).le
    positivity

/-- **More effort, more gain** (rate, gen and retrieved fixed and non-negative). -/
theorem gain_mono_tau (c : C) {rate o genv retr t t' : ℝ} (guess : Bool) (hGP : 0 ≤ c.GP) (hr : 0 ≤ rate)
    (hg : 0 ≤ genv) (hre : 0 ≤ retr) (h : t ≤ t') : gain c rate t o genv retr guess ≤ gain c rate t' o genv retr guess := by
  unfold gain
  split_ifs
  · exact le_rfl
  · have hs := sigmoid_mono (show c.tauOff + t ≤ c.tauOff + t' by linarith)
    have he := (exp_pos (-(c.GL * o))).le
    have h1 : 0 ≤ c.GP * rate := mul_nonneg hGP hr
    have h2 : 0 ≤ genv * retr := mul_nonneg hg hre
    have := mul_le_mul_of_nonneg_left hs h1
    have := mul_le_mul_of_nonneg_right this he
    have := mul_le_mul_of_nonneg_right this h2
    nlinarith

/-- **More overload, less gain** (GAMMA_L ≥ 0). -/
theorem gain_anti_overload (c : C) {rate tau genv retr o o' : ℝ} (guess : Bool) (hGP : 0 ≤ c.GP) (hr : 0 ≤ rate)
    (hg : 0 ≤ genv) (hre : 0 ≤ retr) (hGL : 0 ≤ c.GL) (h : o ≤ o') :
    gain c rate tau o' genv retr guess ≤ gain c rate tau o genv retr guess := by
  unfold gain
  split_ifs
  · exact le_rfl
  · have he : exp (-(c.GL * o')) ≤ exp (-(c.GL * o)) := exp_le_exp.2 (by nlinarith)
    have h1 : 0 ≤ c.GP * rate * sigmoid (c.tauOff + tau) := by
      have := (sigmoid_pos (c.tauOff + tau)).le; positivity
    have h2 : 0 ≤ genv * retr := mul_nonneg hg hre
    have := mul_le_mul_of_nonneg_left he h1
    have := mul_le_mul_of_nonneg_right this h2
    nlinarith

/-- **A recalled answer gains more the less it was expected** (RE_C ≥ 0): the effort bonus never rises with p. -/
theorem effortBonus_anti (c : C) {p p' : ℝ} (hR : 0 ≤ c.REC) (h : p ≤ p') : effortBonus c p' ≤ effortBonus c p := by
  unfold effortBonus
  apply div_le_div_of_nonneg_right _ (by linarith)
  nlinarith

/-- The effort bonus on `p ∈ [0, 1]` lies in `[1 / (1 + RE_C/2), (1 + RE_C) / (1 + RE_C/2)]`, so a recalled answer
gains more than a failure exactly when FAIL_LEARN is below the bonus. -/
theorem effortBonus_bounds (c : C) {p : ℝ} (hR : 0 ≤ c.REC) (h0 : 0 ≤ p) (h1 : p ≤ 1) :
    1 / (1 + c.REC / 2) ≤ effortBonus c p ∧ effortBonus c p ≤ (1 + c.REC) / (1 + c.REC / 2) := by
  unfold effortBonus
  have hd : 0 < 1 + c.REC / 2 := by linarith
  constructor
  · apply div_le_div_of_nonneg_right _ hd.le; nlinarith
  · apply div_le_div_of_nonneg_right _ hd.le; nlinarith

/-- The gain never lowers theta. -/
theorem step_ge (θ L g : ℝ) (hg : 0 ≤ g) : θ ≤ step θ L g := by
  unfold step; have := mul_nonneg hg (le_max_left 0 (1 - θ / L)); linarith

/-- **The ceiling.** From at or below the limit, a gain of at most L keeps theta at or below it. -/
theorem step_le_limit {θ L g : ℝ} (hL : 0 < L) (hθ : θ ≤ L) (hg : g ≤ L) : step θ L g ≤ L := by
  unfold step
  have hm : max 0 (1 - θ / L) = 1 - θ / L := max_eq_right (by rw [sub_nonneg, div_le_one hL]; exact hθ)
  rw [hm]
  have h1 : 0 ≤ 1 - θ / L := by rw [sub_nonneg, div_le_one hL]; exact hθ
  have : g * (1 - θ / L) ≤ L * (1 - θ / L) := mul_le_mul_of_nonneg_right hg h1
  have : L * (1 - θ / L) = L - θ := by field_simp
  linarith

/-- The distance to the limit shrinks by the factor `1 - g / L`. -/
theorem step_gap {θ L g : ℝ} (hL : 0 < L) (hθ : θ ≤ L) : L - step θ L g = (L - θ) * (1 - g / L) := by
  unfold step
  have hm : max 0 (1 - θ / L) = 1 - θ / L := max_eq_right (by rw [sub_nonneg, div_le_one hL]; exact hθ)
  rw [hm]; field_simp; ring

/-- **Fixed points**: at or above the limit the gain does nothing; below it, a positive gain raises theta. -/
theorem step_fixed {θ L g : ℝ} (hL : 0 < L) (hθ : L ≤ θ) : step θ L g = θ := by
  unfold step
  have : 1 - θ / L ≤ 0 := by rw [sub_nonpos, le_div_iff₀ hL]; linarith
  rw [max_eq_left this]; ring

theorem step_strict {θ L g : ℝ} (hL : 0 < L) (hθ : θ < L) (hg : 0 < g) : θ < step θ L g := by
  unfold step
  have h : 0 < 1 - θ / L := by rw [sub_pos, div_lt_one hL]; exact hθ
  rw [max_eq_right h.le]; nlinarith

/-- A larger gain gives a larger theta (below the limit). -/
theorem step_mono_g {θ L g g' : ℝ} (h : g ≤ g') : step θ L g ≤ step θ L g' := by
  unfold step; have := le_max_left 0 (1 - θ / L); nlinarith

end LearnerSimSpec.Practice
