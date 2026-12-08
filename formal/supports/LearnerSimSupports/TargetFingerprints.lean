import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Matrix.Mul
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic

/-!
# Target fingerprints: which mechanisms can move a target's statistic at all

A target is a fingerprint for a mechanism when that mechanism's ablation alone moves its statistic. Each section takes
one target family from the issue list (targets whose `discriminating` field is not `yes`), models the code path its
statistic reads with every constant symbolic, and proves which mechanisms' terms can move it. The code line each
modelling assumption rests on is quoted in the docstring; `formal/supports/fingerprints_check.py` checks the assumptions
against the simulator's own functions. No band and no target value is used: only each statistic's definition.

* **Same-day repeats (TREP0, TREP1; item memory).** In the practice attempt's logit the only term indexed by learner
  and item that changes with the learner's history is the item-memory term `mem` (`memTerm`); with the item-memory
  constants at zero it is zero for every lag, age, stability and every other constant (`memTerm_ablated`,
  `repeat_logit_gap_ablated`). But the statistic conditions on the first meeting's outcome, and a static learner-by-item
  response term then selects: the success rate after a correct first meeting is at least the base rate, after an error
  at most, strictly whenever success probabilities differ across the learner's items (`after_correct_ge`,
  `after_correct_gt`, `after_error_le`). So the response residual (`IDIO_SD`) moves TREP1 and TREP0 with item memory
  off: several mechanisms move them, and as defined they cannot single out item memory. The pooled stratum, which does
  not condition on the first outcome, has no selection term (`pooled_no_selection`).
* **Effort against the pre-test (V8E_r_effort_pre).** The statistic is a correlation of a sum of terms owned by
  different mechanisms with the pre-test. A term with a covariance moves the numerator (`cov_sum_drop`); a term with
  none moves it by attenuation (`noise_attenuates`); the reliability readout scales it by `√rel` and moves nothing
  (`readout_scales`). So at least two mechanisms move it whenever any term covaries with the pre-test.
* **The learning-curve pair (identifiability).** A world with half the durable practice gain and a stronger item
  trace ties with the base world on every repeated-item curve point (`curve_pair_ties`), and a delayed answer on a new
  item separates them by `ρ n g / 2` (`curve_pair_separates`), through any strictly increasing link
  (`curve_pair_separates_prob`).
* **Two statements about representations, independent of data.** Second moments carry no direction: every influence
  `X₁ → X₂` is an influence `X₂ → X₁` on the pair's variances and covariance (`similarity_no_direction`), so any
  similarity read from them is the same both ways. Rotating a representation by an orthogonal matrix leaves its Gram
  matrix unchanged (`gram_rotation_invariant`), and every linear probe has a rotated probe with the same readout
  (`probe_rotation_equivalent`).
-/

namespace TargetFingerprints

open Real Finset

/-! ## 1. Same-day repeats (TREP0, TREP1): item memory -/

/-- Retrievability, `world.retrievability`: `(1 + F t / S) ^ (−C)` for `S > 0`, else 0
(`np.where(S > 0, (1 + FSRS_F * np.maximum(t, 0) / np.maximum(S, 1e-6)) ** -FSRS_C, 0.0)`). -/
noncomputable def retr (F C S t : ℝ) : ℝ := if 0 < S then (1 + F * max t 0 / S) ^ (-C) else 0

/-- The item-memory term of the attempt logit, `world.attempt`:
`mem = MEM_FAST * np.exp(-lag / MEM_FAST_DAYS) + MEM_DUR * R` (with `WD_SHORT` off, the release base). -/
noncomputable def memTerm (MF MFD MD F C S lag age : ℝ) : ℝ := MF * exp (-lag / MFD) + MD * retr F C S age

theorem retr_nonneg {F C S t : ℝ} (hF : 0 ≤ F) : 0 ≤ retr F C S t := by
  unfold retr
  split_ifs with hS
  · apply rpow_nonneg
    have : 0 ≤ F * max t 0 / S := div_nonneg (mul_nonneg hF (le_max_right _ _)) hS.le
    linarith
  · exact le_refl 0

/-- **With item memory ablated (`MEM_FAST = MEM_DUR = 0`, clean switch `no_item_memory`) the item term is zero**, for
every lag, age, stability and every value of the other constants. -/
theorem memTerm_ablated (MFD F C S lag age : ℝ) : memTerm 0 MFD 0 F C S lag age = 0 := by
  simp [memTerm]

/-- With non-negative item-memory constants the item term is non-negative, and positive whenever the fast trace is on:
a repeat is never harder than its unseen counterpart through this term. -/
theorem memTerm_nonneg {MF MFD MD F C S lag age : ℝ} (hMF : 0 ≤ MF) (hMD : 0 ≤ MD) (hF : 0 ≤ F) :
    0 ≤ memTerm MF MFD MD F C S lag age :=
  add_nonneg (mul_nonneg hMF (exp_pos _).le) (mul_nonneg hMD (retr_nonneg hF))

theorem memTerm_pos {MF MFD MD F C S lag age : ℝ} (hMF : 0 < MF) (hMD : 0 ≤ MD) (hF : 0 ≤ F) :
    0 < memTerm MF MFD MD F C S lag age :=
  add_pos_of_pos_of_nonneg (mul_pos hMF (exp_pos _)) (mul_nonneg hMD (retr_nonneg hF))

/-- The attempt logit, split as `world.attempt`'s `p_of` builds it: `common` is every term shared by all items of the
learner's component in that call (ability of the component level, effort `ZETA * tau`, the expectancy term, the
overload penalty, the D2 term, `ATT_ETA0`, assistance and hints); `stat` is the item's static part (its difficulty
and the learner's response residual `idio[idx, item]`, fixed within a day); `mem` is the item term above. -/
def logit (common stat mem : ℝ) : ℝ := common + stat + mem

/-- **The repeat's logit minus the same attempt's logit on an unseen item with the same static part is the difference
of item terms**, whatever the shared terms are. -/
theorem repeat_logit_gap (common stat m₁ m₀ : ℝ) : logit common stat m₁ - logit common stat m₀ = m₁ - m₀ := by
  unfold logit; ring

/-- **With item memory ablated the gap is zero** for every value of every other constant: no other mechanism has a
term indexed by learner and item that changes with the learner's history. -/
theorem repeat_logit_gap_ablated (common stat MFD F C S₁ S₀ lag₁ lag₀ age₁ age₀ : ℝ) :
    logit common stat (memTerm 0 MFD 0 F C S₁ lag₁ age₁) - logit common stat (memTerm 0 MFD 0 F C S₀ lag₀ age₀) = 0 := by
  rw [repeat_logit_gap, memTerm_ablated, memTerm_ablated, sub_self]

/-- `n Σ p² − (Σ p)²` is half the sum of squared differences over all ordered pairs. -/
theorem pair_identity {ι : Type*} [Fintype ι] (p : ι → ℝ) :
    ∑ i, ∑ j, (p i - p j) ^ 2 = 2 * ((Fintype.card ι : ℝ) * ∑ i, p i ^ 2 - (∑ i, p i) ^ 2) := by
  have h : ∀ i j, (p i - p j) ^ 2 = p i ^ 2 + p j ^ 2 - 2 * (p i * p j) := fun i j => by ring
  simp only [h, Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    ← Finset.mul_sum, ← Finset.sum_mul]
  ring

/-- **After a correct first meeting the repeat's success rate is at least the base rate.** With no item memory the
repeat of item `i` succeeds with the same probability `p i` as its first meeting, so `P(second | first correct) =
Σ p² / Σ p` and the base rate is `Σ p / n`; cleared of denominators: `(Σ p)² ≤ n Σ p²`. -/
theorem after_correct_ge {ι : Type*} [Fintype ι] (p : ι → ℝ) :
    (∑ i, p i) ^ 2 ≤ (Fintype.card ι : ℝ) * ∑ i, p i ^ 2 := by
  have h := pair_identity p
  have h0 : 0 ≤ ∑ i, ∑ j, (p i - p j) ^ 2 :=
    Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _
  linarith

/-- **Strictly, whenever two of the learner's items differ in success probability** (`IDIO_SD > 0` makes them differ). -/
theorem after_correct_gt {ι : Type*} [Fintype ι] (p : ι → ℝ) (h : ∃ a b, p a ≠ p b) :
    (∑ i, p i) ^ 2 < (Fintype.card ι : ℝ) * ∑ i, p i ^ 2 := by
  obtain ⟨a, b, hab⟩ := h
  have hid := pair_identity p
  have hpos : 0 < ∑ i, ∑ j, (p i - p j) ^ 2 := by
    have hrow : ∀ i, 0 ≤ ∑ j, (p i - p j) ^ 2 := fun i => Finset.sum_nonneg fun j _ => sq_nonneg _
    have hab' : 0 < (p a - p b) ^ 2 := by
      have : p a - p b ≠ 0 := sub_ne_zero.mpr hab
      positivity
    have hrowa : 0 < ∑ j, (p a - p j) ^ 2 :=
      lt_of_lt_of_le hab' (Finset.single_le_sum (fun j _ => sq_nonneg (p a - p j)) (Finset.mem_univ b))
    exact lt_of_lt_of_le hrowa (Finset.single_le_sum (fun i _ => hrow i) (Finset.mem_univ a))
  linarith

/-- **After an error the repeat's success rate is at most the base rate**: `P(second | first wrong) = Σ p(1 − p) /
Σ (1 − p) ≤ Σ p / n`, cleared of denominators. -/
theorem after_error_le {ι : Type*} [Fintype ι] (p : ι → ℝ) :
    (Fintype.card ι : ℝ) * ∑ i, p i * (1 - p i) ≤ (∑ i, p i) * ∑ i, (1 - p i) := by
  have h := after_correct_ge p
  have e1 : ∑ i, p i * (1 - p i) = ∑ i, p i - ∑ i, p i ^ 2 := by
    rw [← Finset.sum_sub_distrib]; congr 1; ext i; ring
  have e2 : ∑ i, (1 - p i) = (Fintype.card ι : ℝ) - ∑ i, p i := by
    rw [Finset.sum_sub_distrib]; simp
  rw [e1, e2]
  nlinarith [h]

/-- **The pooled stratum has no selection term.** With no item memory and a repeat drawn without regard to the first
outcome (`short_item`, a random redraw with replacement), the repeat's success rate `Σ (1/n) p i` is the base rate. -/
theorem pooled_no_selection {ι : Type*} [Fintype ι] (p : ι → ℝ) :
    ∑ i, (1 / (Fintype.card ι : ℝ)) * p i = (∑ i, p i) / (Fintype.card ι : ℝ) := by
  rw [← Finset.mul_sum]; ring

/-! ## 2. A correlation of a sum of mechanisms' terms (V8E_r_effort_pre) -/

/-- A Pearson correlation from its covariance and two variances. -/
noncomputable def corr (C VX VY : ℝ) : ℝ := C / sqrt (VX * VY)

/-- **A term with a covariance moves the numerator.** Effort is a sum of terms (`world.effort`:
`mot + 0.4 * pi + incentive + state + engage + goals + identity − helpless + daily noise`); removing a term with
coefficient `c` and covariance `κ ≠ 0` with the pre-test changes the covariance by `c κ`. -/
theorem cov_sum_drop {c κ rest : ℝ} (hc : c ≠ 0) (hκ : κ ≠ 0) : rest + c * κ ≠ rest := by
  intro h
  have : c * κ = 0 := by linarith
  exact mul_ne_zero hc hκ this

/-- **A term with no covariance moves the correlation by attenuation**: adding variance `VZ > 0` uncorrelated with both
the other terms and the pre-test strictly lowers `|r|` when `C ≠ 0`. The day state and the daily noise (`DAILY_SD`, a
`w.rng.normal` draw in each `effort` call) are such terms; the engagement episode is not (it covaries with the
pre-test in a run), so `no_state` moves both the covariance and the variance. -/
theorem noise_attenuates {C VX VY VZ : ℝ} (hC : C ≠ 0) (hX : 0 < VX) (hY : 0 < VY) (hZ : 0 < VZ) :
    |corr C (VX + VZ) VY| < |corr C VX VY| := by
  unfold corr
  rw [abs_div, abs_div, abs_of_pos (sqrt_pos.mpr (by positivity)), abs_of_pos (sqrt_pos.mpr (by positivity))]
  apply div_lt_div_of_pos_left (abs_pos.mpr hC) (sqrt_pos.mpr (by positivity))
  apply sqrt_lt_sqrt (by positivity)
  nlinarith

/-- **The reliability readout only scales the correlation.** `patterns.readout(x, rel)` adds noise of variance
`Var(x) (1 − rel) / rel`, so the readout's variance is `Var(x) / rel` and its correlation is `√rel` times the latent
one: it cannot change which mechanisms move the statistic. -/
theorem readout_scales {C VX VY rel : ℝ} (hX : 0 < VX) (hY : 0 < VY) (hr : 0 < rel) :
    corr C (VX / rel) VY = sqrt rel * corr C VX VY := by
  unfold corr
  have h1 : VX / rel * VY = VX * VY / rel := by ring
  have hs : 0 < sqrt rel := sqrt_pos.mpr hr
  have hxy : 0 < sqrt (VX * VY) := sqrt_pos.mpr (mul_pos hX hY)
  rw [h1, sqrt_div' _ hr.le]
  field_simp
  ring

/-! ## 3. The learning-curve pair: half the durable gain and a stronger item trace -/

/-- Repeated-item logit after `n` practices of the same item: component gain `g` per practice and item trace `h` per
repeat, both durable at immediate test. -/
def repeatCurve (θ₀ g h n : ℝ) : ℝ := θ₀ + n * g + n * h

/-- A delayed answer on a new item of the component: only the component's gain carries to it, kept at share `ρ` over
the delay; the item trace belongs to the practised item. -/
def newItemDelayed (θ₀ g ρ n : ℝ) : ℝ := θ₀ + ρ * (n * g)

/-- **Tie: half the durable gain and an item trace stronger by `g / 2` give the same repeated-item curve**, at every
number of practices. -/
theorem curve_pair_ties (θ₀ g h n : ℝ) : repeatCurve θ₀ (g / 2) (h + g / 2) n = repeatCurve θ₀ g h n := by
  unfold repeatCurve; ring

/-- **Separation: a delayed answer on a new item separates them** by `ρ n g / 2`. -/
theorem curve_pair_separates (θ₀ g ρ n : ℝ) :
    newItemDelayed θ₀ g ρ n - newItemDelayed θ₀ (g / 2) ρ n = ρ * n * g / 2 := by
  unfold newItemDelayed; ring

theorem curve_pair_separates_ne {θ₀ g ρ n : ℝ} (hg : g ≠ 0) (hρ : ρ ≠ 0) (hn : n ≠ 0) :
    newItemDelayed θ₀ g ρ n ≠ newItemDelayed θ₀ (g / 2) ρ n := by
  intro h
  have := curve_pair_separates θ₀ g ρ n
  rw [h, sub_self] at this
  have : ρ * n * g = 0 := by linarith
  exact mul_ne_zero (mul_ne_zero hρ hn) hg this

/-- **Through any strictly increasing link** (the logistic response, the observed-format map) the tie stays a tie and
the separation stays a separation on the probability scale. -/
theorem curve_pair_separates_prob {σ : ℝ → ℝ} (hσ : StrictMono σ) {θ₀ g ρ n : ℝ} (hg : g ≠ 0) (hρ : ρ ≠ 0)
    (hn : n ≠ 0) (h : ℝ) :
    σ (repeatCurve θ₀ (g / 2) (h + g / 2) n) = σ (repeatCurve θ₀ g h n) ∧
      σ (newItemDelayed θ₀ g ρ n) ≠ σ (newItemDelayed θ₀ (g / 2) ρ n) :=
  ⟨by rw [curve_pair_ties], fun e => curve_pair_separates_ne hg hρ hn (hσ.injective e)⟩

/-! ## 4. Representations: similarity carries no direction; rotation invariance -/

/-- Second moments of a pair: two variances and the covariance. -/
structure Moments where
  v1 : ℝ
  v2 : ℝ
  c : ℝ

theorem Moments.eq_of {x y : Moments} (h1 : x.v1 = y.v1) (h2 : x.v2 = y.v2) (h3 : x.c = y.c) : x = y := by
  obtain ⟨a1, a2, a3⟩ := x
  obtain ⟨b1, b2, b3⟩ := y
  simp only at h1 h2 h3
  subst h1 h2 h3
  rfl

/-- Influence `X₁ → X₂`: `X₂ = a X₁ + e₂`, `Var X₁ = s1`, `Var e₂ = s2`. -/
def forward (a s1 s2 : ℝ) : Moments := ⟨s1, a ^ 2 * s1 + s2, a * s1⟩

/-- Influence `X₂ → X₁`: `X₁ = b X₂ + e₁`, `Var X₂ = t2`, `Var e₁ = t1`. -/
def backward (b t1 t2 : ℝ) : Moments := ⟨b ^ 2 * t2 + t1, t2, b * t2⟩

/-- **Similarity carries no direction.** Every forward influence world with a non-degenerate effect variable is a
backward influence world on the pair's second moments, with a non-negative residual variance
(`b = a s1 / V₂`, `t1 = s1 s2 / V₂`, `V₂ = a² s1 + s2`). Any similarity computed from second moments (a correlation, a
cosine of centred vectors, a symmetric co-occurrence score) is therefore the same for `X₁ → X₂` and `X₂ → X₁`. -/
theorem similarity_no_direction {a s1 s2 : ℝ} (hs1 : 0 ≤ s1) (hs2 : 0 ≤ s2) (hV : 0 < a ^ 2 * s1 + s2) :
    0 ≤ s1 * s2 / (a ^ 2 * s1 + s2) ∧
      backward (a * s1 / (a ^ 2 * s1 + s2)) (s1 * s2 / (a ^ 2 * s1 + s2)) (a ^ 2 * s1 + s2) = forward a s1 s2 := by
  have hne : a ^ 2 * s1 + s2 ≠ 0 := hV.ne'
  refine ⟨div_nonneg (mul_nonneg hs1 hs2) hV.le, ?_⟩
  apply Moments.eq_of
  · show (a * s1 / (a ^ 2 * s1 + s2)) ^ 2 * (a ^ 2 * s1 + s2) + s1 * s2 / (a ^ 2 * s1 + s2) = s1
    field_simp
    ring
  · rfl
  · show a * s1 / (a ^ 2 * s1 + s2) * (a ^ 2 * s1 + s2) = a * s1
    field_simp

/-- A symmetric similarity read from second moments gives the same value both ways. -/
theorem symmetric_similarity_no_direction (sim : Moments → ℝ) {a s1 s2 : ℝ} (hs1 : 0 ≤ s1) (hs2 : 0 ≤ s2)
    (hV : 0 < a ^ 2 * s1 + s2) :
    sim (backward (a * s1 / (a ^ 2 * s1 + s2)) (s1 * s2 / (a ^ 2 * s1 + s2)) (a ^ 2 * s1 + s2)) =
      sim (forward a s1 s2) := by
  rw [(similarity_no_direction hs1 hs2 hV).2]

open Matrix in
/-- **Rotation invariance of the Gram matrix**: for an orthogonal `Q` (`Q Qᵀ = 1`), the representations `H` and `H Q`
have the same Gram matrix, so every inner product, norm, distance and cosine between rows is the same. -/
theorem gram_rotation_invariant {n d : Type*} [Fintype n] [Fintype d] [DecidableEq d]
    (H : Matrix n d ℝ) (Q : Matrix d d ℝ) (hQ : Q * Qᵀ = 1) : (H * Q) * (H * Q)ᵀ = H * Hᵀ := by
  rw [transpose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Q, hQ, Matrix.one_mul]

open Matrix in
/-- **Every linear probe has a rotated twin with the same readout**: the probe `w` on `H` and the probe `Qᵀ w` on
`H Q` give the same scores on every row, when `Q Qᵀ = 1`. A probe's accuracy cannot tell a representation from its
rotation. -/
theorem probe_rotation_equivalent {n d : Type*} [Fintype n] [Fintype d] [DecidableEq d]
    (H : Matrix n d ℝ) (Q : Matrix d d ℝ) (hQ : Q * Qᵀ = 1) (w : d → ℝ) :
    (H * Q) *ᵥ (Qᵀ *ᵥ w) = H *ᵥ w := by
  rw [mulVec_mulVec, Matrix.mul_assoc, hQ, Matrix.mul_one]

end TargetFingerprints
