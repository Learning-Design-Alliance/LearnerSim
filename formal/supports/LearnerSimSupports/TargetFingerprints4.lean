import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic

/-!
# Target fingerprints, fourth batch: the self-concept regressions and the value and goal rows

Continues `TargetFingerprints` and `TargetFingerprints2` (README §20-22). A fingerprint is a mechanism whose ablation
alone puts the statistic at its null whatever every other constant is; mechanisms that only change its size are named
beside it. Every constant stays symbolic, and each statistic is judged by its definition only.

* **Regression rows (BF, DC, RE, V8E5, V8E_C2, V8E_ach_to_value).** A population OLS coefficient is its direct path
  plus the regressors' share of every other path into the outcome (`ols_decomp`, `ols2_decomp`); the direct path alone
  survives only when every other path has zero covariance with every regressor (`ols_direct_iff`). Self-concept in
  `world.weekly_beliefs` tracks weekly practice accuracy, and the rows regress it on tests that measure achievement
  with error. That alone gives a partner-domain, far-domain or class-mean coefficient with no comparison term at all
  (`eiv_second`, `eiv_partner`, `eiv_classmean`, `eiv_matrix`), and a self-concept coefficient on later achievement with
  no path from self-concept to achievement (`re2_without_effect`).
* **Stability rows (RE4).** The covariance of two waves of self-concept has the carry-over and the achievement's own
  persistence as separate owners (`stab_two_owners`).
* **Value's achievement part (V8E_ach_to_value).** In the code the accuracy terms of self-concept's update cancel
  exactly between self-concept and its accuracy-only shadow (`shadow_diff`), so with `V8F_CA = 0` and `AB_BETA = 0`
  value reads no achievement. The coefficient is 0 only if, besides, the test is uncorrelated with both waves of
  value (`ach_coef_zero`); a path from value to achievement (practice effort's value weight `V8F_AV`) correlates the
  test with value's persistent part, which the start-of-year wave holds only in part, and `ols2_decomp` then gives a
  nonzero coefficient. So three constants each move it.
* **Within-person carry-over of value (V8E6_VS6_within_ar).** The statistic is a variance-weighted mean of its parts'
  own carry-overs (`phiHat_weighted`, `ar1_part_phi`), so each part's persistence and weight moves it (`phi_two`).
* **Goal correlations (G1_pap, G1R_pap, G3_pap, G4_wa).** The goal states' weekly update is odd in the goal draws
  (`papStep_odd`, `papIter_odd`), so when no code path reads a goal the sample correlation's expectation is 0
  (`scorr_neg_left`, `odd_mean_zero`, `goal_corr_mean_zero`).
* **Gaming prevalence (G2_heavy_ts).** The chance that one of eight windows is coded gaming is strictly increasing in
  the per-window chance and 0 exactly when it is 0 (`any_window_strict`, `any_window_zero`).
-/

namespace TargetFingerprints4

open Finset

/-! ## Regressions: the direct path plus the regressors' share of every other path -/

open Matrix in
/-- **A population OLS coefficient vector is the direct path plus the regressors' share of the rest.** With regressor
covariance `C` (invertible), an outcome whose covariance with the regressors is `C m + a d` (the direct path `m` through
the regressors themselves, and a path of size `a` through something whose covariance with the regressors is `d`) has
normal-equation solution `m + a C⁻¹ d`. -/
theorem ols_decomp {ι : Type*} [Fintype ι] [DecidableEq ι] (C : Matrix ι ι ℝ) (hC : IsUnit C.det)
    (b m d : ι → ℝ) (a : ℝ) (h : C *ᵥ b = C *ᵥ m + a • d) : b = m + a • (C⁻¹ *ᵥ d) := by
  have hb : b = C⁻¹ *ᵥ (C *ᵥ b) := by
    rw [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hC, Matrix.one_mulVec]
  rw [hb, h, Matrix.mulVec_add, Matrix.mulVec_smul, Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hC,
    Matrix.one_mulVec]

open Matrix in
/-- **The coefficients are the direct path alone exactly when the other path is uncorrelated with every regressor.** -/
theorem ols_direct_iff {ι : Type*} [Fintype ι] [DecidableEq ι] (C : Matrix ι ι ℝ) (hC : IsUnit C.det)
    (b m d : ι → ℝ) {a : ℝ} (ha : a ≠ 0) (h : C *ᵥ b = C *ᵥ m + a • d) : b = m ↔ d = 0 := by
  rw [ols_decomp C hC b m d a h]
  constructor
  · intro h1
    have h2 : a • (C⁻¹ *ᵥ d) = 0 := by
      have := congrArg (fun v => v - m) h1
      simpa using this
    have h3 : C⁻¹ *ᵥ d = 0 := (smul_eq_zero.mp h2).resolve_left ha
    have hd : d = C *ᵥ (C⁻¹ *ᵥ d) := by
      rw [Matrix.mulVec_mulVec, Matrix.mul_nonsing_inv _ hC, Matrix.one_mulVec]
    rw [hd, h3, Matrix.mulVec_zero]
  · rintro rfl
    simp

open Matrix in
/-- **Measurement error moves every coefficient the own test's precision row touches.** The outcome tracks `t`
at size `a` beside a direct path `m`; the own test (index `o`) is `t` plus error of variance `vu` uncorrelated with
`t` and the other regressors, so the regressors' covariance with `t` is `C e_o − vu e_o`. Then the coefficients are
`m + a e_o − a vu C⁻¹ e_o` (`e` below is `e_o`, the own test's indicator): a regressor `j ≠ o` gets `−a vu (C⁻¹)_{j o}`, nonzero whenever the test is noisy and `j` is
partially correlated with the own test. -/
theorem eiv_matrix {ι : Type*} [Fintype ι] [DecidableEq ι] (C : Matrix ι ι ℝ) (hC : IsUnit C.det)
    (b m e : ι → ℝ) (a vu : ℝ) (h : C *ᵥ b = C *ᵥ m + a • (C *ᵥ e - vu • e)) :
    b = m + a • e - (a * vu) • (C⁻¹ *ᵥ e) := by
  rw [ols_decomp C hC b m _ a h, Matrix.mulVec_sub, Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ hC,
    Matrix.one_mulVec, Matrix.mulVec_smul, smul_sub, smul_smul]
  abel

/-- Population OLS on two regressors: variances `v₁ v₂`, their covariance `k`, and their covariances `c₁ c₂` with the
outcome. -/
noncomputable def ols2 (v₁ v₂ k c₁ c₂ : ℝ) : ℝ × ℝ :=
  ((v₂ * c₁ - k * c₂) / (v₁ * v₂ - k ^ 2), (v₁ * c₂ - k * c₁) / (v₁ * v₂ - k ^ 2))

/-- **The two-regressor form of `ols_decomp`**, in closed form: direct path `(m₁, m₂)` and a path of size `a` whose
covariances with the regressors are `(d₁, d₂)`. -/
theorem ols2_decomp {v₁ v₂ k : ℝ} (hD : v₁ * v₂ - k ^ 2 ≠ 0) (m₁ m₂ a d₁ d₂ : ℝ) :
    ols2 v₁ v₂ k (m₁ * v₁ + m₂ * k + a * d₁) (m₁ * k + m₂ * v₂ + a * d₂) =
      (m₁ + a * (v₂ * d₁ - k * d₂) / (v₁ * v₂ - k ^ 2), m₂ + a * (v₁ * d₂ - k * d₁) / (v₁ * v₂ - k ^ 2)) := by
  unfold ols2
  ext
  · simp only; field_simp; ring
  · simp only; field_simp; ring

/-- **The second regressor's coefficient when the outcome tracks what the first regressor measures with error.** The
outcome is `a t` plus a part uncorrelated with both regressors; the first regressor is `t + u` (`var t = vt`,
`var u = vu`, `u ⟂ t`); the second has covariance `k` with `t` and `w` with `u`. Its coefficient is
`a (vu k − w vt) / D`, with no direct path at all. -/
theorem eiv_second (vt vu v₂ k w a : ℝ) :
    (ols2 (vt + vu) v₂ (k + w) (a * vt) (a * k)).2 =
      a * (vu * k - w * vt) / ((vt + vu) * v₂ - (k + w) ^ 2) := by
  unfold ols2; simp only; ring

/-- **A partner-domain or far-domain test gets a coefficient of the sign of its correlation with `t`** when the own
test is noisy (`w = 0`: the second test's error is not the own test's). -/
theorem eiv_partner {vt vu v₂ k a : ℝ} (ha : 0 < a) (hu : 0 < vu) (hk : 0 < k)
    (hD : 0 < (vt + vu) * v₂ - k ^ 2) : 0 < (ols2 (vt + vu) v₂ k (a * vt) (a * k)).2 := by
  have := eiv_second vt vu v₂ k 0 a
  simp only [add_zero, zero_mul, sub_zero] at this
  rw [this]
  positivity

/-- **The phantom contextual effect.** The second regressor is the class mean of the test over a class of `n`
(self included), so its covariance with the own error is `vu / n` and with `t` is `vt / n + B`, `B` the between-class
covariance of the class mean with the learner's own `t`. Its coefficient is `a vu B / D`: positive when classes differ
(`B > 0`) and the test is noisy, with no class comparison in the outcome at all. -/
theorem eiv_classmean (vt vu v₂ B n a : ℝ) (hn : n ≠ 0) :
    (ols2 (vt + vu) v₂ (vt / n + B + vu / n) (a * vt) (a * (vt / n + B))).2 =
      a * vu * B / ((vt + vu) * v₂ - (vt / n + B + vu / n) ^ 2) := by
  rw [eiv_second]
  congr 1
  field_simp
  ring

/-- **The coefficient vanishes exactly on a knife edge**: `vu k = w vt`. -/
theorem eiv_vanishes_iff {vt vu v₂ k w a : ℝ} (ha : a ≠ 0) (hD : (vt + vu) * v₂ - (k + w) ^ 2 ≠ 0) :
    (ols2 (vt + vu) v₂ (k + w) (a * vt) (a * k)).2 = 0 ↔ vu * k = w * vt := by
  rw [eiv_second, div_eq_zero_iff, mul_eq_zero, sub_eq_zero]
  constructor
  · rintro ((h | h) | h)
    · exact absurd h ha
    · exact h
    · exact absurd h hD
  · intro h; exact Or.inl (Or.inr h)

/-- **Self-concept predicts later achievement beyond the earlier test with no path from self-concept to achievement**
(RE2). Earlier test `t₁ + u` (`var t₁ = vt`, `var u = vu`), self-concept `s t₁ + e` (`var e = ve`, uncorrelated with the
test's error), later test `ρ t₁` plus a fresh part. The self-concept coefficient is `s ρ vt vu / D`. -/
theorem re2_without_effect (vt vu ve s ρ : ℝ) :
    (ols2 (vt + vu) (s ^ 2 * vt + ve) (s * vt) (ρ * vt) (s * ρ * vt)).2 =
      s * ρ * vt * vu / ((vt + vu) * (s ^ 2 * vt + ve) - (s * vt) ^ 2) := by
  unfold ols2; simp only; ring

/-- ... and it is positive whenever the test is noisy, self-concept tracks achievement and achievement persists. -/
theorem re2_without_effect_pos {vt vu ve s ρ : ℝ} (ht : 0 < vt) (hu : 0 < vu) (he : 0 ≤ ve) (hs : 0 < s)
    (hρ : 0 < ρ) : 0 < (ols2 (vt + vu) (s ^ 2 * vt + ve) (s * vt) (ρ * vt) (s * ρ * vt)).2 := by
  rw [re2_without_effect]
  have hD : 0 < (vt + vu) * (s ^ 2 * vt + ve) - (s * vt) ^ 2 := by nlinarith [mul_pos hu (mul_pos (pow_pos hs 2) ht)]
  positivity

/-- **Two waves of self-concept: carry-over and achievement's persistence are separate owners** (RE4_r, RE4_coef). With
`β₂ = p β₁ + q t₂ + (fresh)`, `var β₁ = v`, `cov(β₁, t₂) = κ`: the covariance is `p v + q κ`, strictly increasing in the
carry-over `p` and, while self-concept tracks accuracy (`q > 0`), in the achievement's persistence `κ`. -/
theorem stab_two_owners {p p' q v κ κ' : ℝ} (hv : 0 < v) (hq : 0 < q) :
    (p < p' → p * v + q * κ < p' * v + q * κ) ∧ (κ < κ' → p * v + q * κ < p * v + q * κ') := by
  constructor
  · intro h; nlinarith
  · intro h; nlinarith

/-- **DC4 from the six pair correlations** (`explore_selfconcept.stats`: the mean of the two near pairs, each counted
twice, minus the mean of the four far pairs), near pairs maths-science and verbal-history. -/
noncomputable def dc4 (rMS rVH rMV rMH rSV rSH : ℝ) : ℝ := (rMS + rVH) / 2 - (rMV + rMH + rSV + rSH) / 4

/-- **When nothing tells near pairs from far pairs, DC4 is 0**: equal pair correlations give 0, and DC4 moves with
any difference between a near pair and the far pairs. In the code only self-concept's update (`world.py:3757`,
`family()`) and its residual's broad group (`sc_group`, `V8E2_PSI`) read the pairing, besides two family-aligned parts
of the world outside self-concept: the coupling matrix's science-maths and history-verbal weights (`OMEGA_SCI_MATHS`,
`OMEGA_HIST_VERB`, scaled by `C_COUPLING`) and the broad aptitudes (`APT_S`, 0 in the release base). -/
theorem dc4_equal (r : ℝ) : dc4 r r r r r r = 0 := by unfold dc4; ring

theorem dc4_near_shift (r δ : ℝ) : dc4 (r + δ) r r r r r = δ / 2 := by unfold dc4; ring

/-! ## Value's achievement part (V8E_ach_to_value) -/

/-- **The accuracy terms cancel between self-concept and its accuracy-only shadow.** `world.weekly_beliefs`:
`beta += RHO_SELF (S (own + σ r) − beta) − S K` and `f_bach += RHO_SELF (S own − f_bach) − S K`, with
`K = k_far (other − own) − k_near (nb − own)`. Their difference `beta − f_bach` (value's non-achievement part `sv`)
moves by the residual `r` alone; only `attribute`'s `−AB_BETA` hits, which land on `beta` and not on `f_bach`, add to
it. -/
theorem shadow_diff (b f ρ S own σ r K : ℝ) :
    (b + (ρ * (S * (own + σ * r) - b) - S * K)) - (f + (ρ * (S * own - f) - S * K)) =
      (b - f) + ρ * (S * σ * r - (b - f)) := by ring

/-- **No covariance with either value wave, no coefficient**: when the test is uncorrelated with both waves of value,
its coefficient is 0. Value reading no achievement is not enough for this: a path from value to achievement makes
the test covary with value. -/
theorem ach_coef_zero (v₁ v₂ c₁ : ℝ) : (ols2 v₁ v₂ 0 c₁ 0).2 = 0 := by
  unfold ols2; simp

/-- **And a covariance with the later wave alone gives `c₂ / v₂`**, nonzero with it. -/
theorem ach_coef_single {v₁ v₂ c₁ c₂ : ℝ} (h₁ : v₁ ≠ 0) (h₂ : v₂ ≠ 0) : (ols2 v₁ v₂ 0 c₁ c₂).2 = c₂ / v₂ := by
  unfold ols2; simp only; field_simp; ring

/-! ## Within-person carry-over of value (V8E6_VS6_within_ar) -/

/-- The statistic from its parts: `1 + 2 (Σ lag-1 covariances of the differences) / (Σ their variances)`, the parts
uncorrelated with each other. -/
noncomputable def phiHat {ι : Type*} [Fintype ι] (num den : ι → ℝ) : ℝ := 1 + 2 * (∑ k, num k) / ∑ k, den k

/-- **It is the variance-weighted mean of the parts' own carry-overs** `1 + 2 num_k / den_k`. -/
theorem phiHat_weighted {ι : Type*} [Fintype ι] (num den : ι → ℝ) (hd : ∀ k, den k ≠ 0)
    (hs : ∑ k, den k ≠ 0) :
    phiHat num den = (∑ k, den k * (1 + 2 * num k / den k)) / ∑ k, den k := by
  unfold phiHat
  have : ∑ k, den k * (1 + 2 * num k / den k) = ∑ k, den k + 2 * ∑ k, num k := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    congr 1; ext k
    field_simp [hd k]
  rw [this]
  field_simp

/-- **An AR(1) part's own carry-over is its persistence**: with wave persistence `φ` and variance `s`, its differences
have variance `2 s (1 − φ)` and lag-1 covariance `−s (1 − φ)²`. -/
theorem ar1_part_phi {s φ : ℝ} (hs : s ≠ 0) (hφ : φ ≠ 1) :
    1 + 2 * (-(s * (1 - φ) ^ 2)) / (2 * s * (1 - φ)) = φ := by
  have : (1 - φ) ≠ 0 := sub_ne_zero.mpr (Ne.symm hφ)
  field_simp
  ring

/-- **Two AR(1) parts (`a = 1 − φ`)**: the statistic is the first part's persistence plus `s₂ a₂ (a₁ − a₂) / den`, so the
second part's weight `s₂` and persistence move it whenever the two persistences differ. -/
theorem phi_two (s₁ s₂ a₁ a₂ : ℝ) (hden : s₁ * a₁ + s₂ * a₂ ≠ 0) :
    1 + 2 * (-(s₁ * a₁ ^ 2) - s₂ * a₂ ^ 2) / (2 * s₁ * a₁ + 2 * s₂ * a₂) =
      (1 - a₁) + s₂ * a₂ * (a₁ - a₂) / (s₁ * a₁ + s₂ * a₂) := by
  have h2 : 2 * s₁ * a₁ + 2 * s₂ * a₂ ≠ 0 := by
    intro h; apply hden; linarith
  field_simp
  ring

/-! ## Goal correlations (G1_pap, G1R_pap, G3_pap, G4_wa) -/

/-- One weekly step of a goal's state in `world.weekly_beliefs`: `gs *= 1 − GOAL_DECAY`, then
`gs += pull (clim − (trait + gs))` (performance-approach toward the class's performance climate; work avoidance toward
the class mean of the total, with `pull = WA_SPREAD × peer_weight`). -/
def papStep (δ π c tr g : ℝ) : ℝ := (1 - δ) * g + π * (c - (tr + (1 - δ) * g))

/-- **The step is odd in the goal draws** (climate, trait, state) for any pull. -/
theorem papStep_odd (δ π c tr g : ℝ) : papStep δ π (-c) (-tr) (-g) = -papStep δ π c tr g := by
  unfold papStep; ring

/-- The state after `n` weeks from 0, with week `j`'s pull `π j` (set by identity, a function of the rest of the run). -/
def papIter (δ : ℝ) (π : ℕ → ℝ) (c tr : ℝ) : ℕ → ℝ
  | 0 => 0
  | n + 1 => papStep δ (π n) c tr (papIter δ π c tr n)

/-- **So the state, and the goal `trait + state`, are odd in the draws** whatever the pulls were. -/
theorem papIter_odd (δ : ℝ) (π : ℕ → ℝ) (c tr : ℝ) (n : ℕ) :
    papIter δ π (-c) (-tr) n = -papIter δ π c tr n := by
  induction n with
  | zero => simp [papIter]
  | succ n ih => simp only [papIter]; rw [ih, papStep_odd]

/-- Sample mean, covariance and correlation over a finite cohort. -/
noncomputable def smean {ι : Type*} [Fintype ι] (x : ι → ℝ) : ℝ := (∑ i, x i) / Fintype.card ι

noncomputable def scov {ι : Type*} [Fintype ι] (x y : ι → ℝ) : ℝ := ∑ i, (x i - smean x) * (y i - smean y)

noncomputable def scorr {ι : Type*} [Fintype ι] (x y : ι → ℝ) : ℝ := scov x y / Real.sqrt (scov x x * scov y y)

theorem smean_neg {ι : Type*} [Fintype ι] (x : ι → ℝ) : smean (fun i => -x i) = -smean x := by
  simp [smean, Finset.sum_neg_distrib, neg_div]

theorem scov_neg_left {ι : Type*} [Fintype ι] (x y : ι → ℝ) : scov (fun i => -x i) y = -scov x y := by
  simp only [scov, smean_neg]
  rw [← Finset.sum_neg_distrib]
  congr 1; ext i; ring

theorem scov_neg_neg {ι : Type*} [Fintype ι] (x : ι → ℝ) :
    scov (fun i => -x i) (fun i => -x i) = scov x x := by
  simp only [scov, smean_neg]
  congr 1; ext i; ring

/-- **Negating one variable negates the sample correlation exactly.** -/
theorem scorr_neg_left {ι : Type*} [Fintype ι] (x y : ι → ℝ) : scorr (fun i => -x i) y = -scorr x y := by
  unfold scorr
  rw [scov_neg_neg, scov_neg_left, neg_div]

/-- **An odd statistic of a symmetric draw has mean 0.** `σ` permutes a finite sample space, keeps the weights and
negates `f`. -/
theorem odd_mean_zero {Ω : Type*} [Fintype Ω] (p f : Ω → ℝ) (σ : Ω ≃ Ω) (hp : ∀ ω, p (σ ω) = p ω)
    (hf : ∀ ω, f (σ ω) = -f ω) : ∑ ω, p ω * f ω = 0 := by
  have h : ∑ ω, p ω * f ω = ∑ ω, p (σ ω) * f (σ ω) := (Equiv.sum_comp σ (fun ω => p ω * f ω)).symm
  simp only [hp, hf, mul_neg, Finset.sum_neg_distrib] at h
  linarith

/-- **When no code path reads a goal, a goal's correlation with any outcome has mean 0.** The draws `ω` hold the goal
draws and everything else; flipping the sign of every goal draw (`σ`) keeps their law (centred Gaussian traits and
climates), negates the goal vector (`papIter_odd`, and the same for work avoidance, whose update is linear), and leaves
the outcome `Y` (post-test, gaming rate, harvest rate) unchanged because nothing it is computed from reads a goal. -/
theorem goal_corr_mean_zero {Ω ι : Type*} [Fintype Ω] [Fintype ι] (p : Ω → ℝ) (G Y : Ω → ι → ℝ) (σ : Ω ≃ Ω)
    (hp : ∀ ω, p (σ ω) = p ω) (hG : ∀ ω, G (σ ω) = fun i => -G ω i) (hY : ∀ ω, Y (σ ω) = Y ω) :
    ∑ ω, p ω * scorr (G ω) (Y ω) = 0 :=
  odd_mean_zero p (fun ω => scorr (G ω) (Y ω)) σ hp fun ω => by
    simp only [hG, hY, scorr_neg_left]

/-! ## Gaming prevalence (G2_heavy_ts) -/

/-- **The chance that at least one of eight windows is coded gaming** rises strictly with the per-window chance. -/
theorem any_window_strict {g g' : ℝ} (h : g < g') (h1 : g' ≤ 1) :
    1 - (1 - g) ^ 8 < 1 - (1 - g') ^ 8 := by
  have : (1 - g') ^ 8 < (1 - g) ^ 8 := pow_lt_pow_left₀ (by linarith) (by linarith) (by norm_num)
  linarith

/-- **... and is 0 exactly when the per-window chance is 0.** -/
theorem any_window_zero {g : ℝ} (h0 : 0 ≤ g) (h1 : g ≤ 1) : 1 - (1 - g) ^ 8 = 0 ↔ g = 0 := by
  constructor
  · intro h
    by_contra hg
    have := any_window_strict (lt_of_le_of_ne h0 (Ne.symm hg)) h1
    norm_num at this
    linarith
  · rintro rfl; norm_num

end TargetFingerprints4
