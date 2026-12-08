import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic
import LearnerSimSupports.DomainMonotone

/-!
# The rival backlog: which observation can tell each unbuilt rival from its current form

A screen of the open `kind:rival` issues. As in `RivalPairs`, each result compares a current form with a rival at the
smallest model that carries the argument, and says either that they **tie** on a channel (no target on it can tell them
apart) or that they are **separated** by a named observation. The groups:

* **H, a per-unit parameter** (per learner, item, skill or task) whose mean is the current form's constant
  (`mixture_pair_gap`, `mixture_pair_separates`, `slopeVar_absorbed`, `condVar_heteroscedastic`): one observation per
  unit ties; two observations on the same unit separate.
* **C, self-concept with no contrast** (`crossPath_normal_eqs`, `noContrast_crossPath_nonneg`,
  `noContrast_ratio_nonneg`, `contrast_solves`): with own achievement, a symmetric general self-view and classical
  measurement error, the population cross path on the other domain is never negative; the current form's contrast
  gives a negative one.
* **A, common cause** (`partialCov_eq`, `partialCov_zero_iff`): the partial covariance given the common cause is the
  direct path times the residual variance.
* **R, trait against autoregression** (`trait_ar_two_wave_tie`, `trait_gap`, `trait_three_wave_separates`): two waves
  tie, three separate.
* **I1, the shape of a conditional law** (`additive_effect_le`, `asymptote_effect_ge`, `state_on_easy_items_separates`,
  `product_interaction`, `additive_no_interaction`, `known_error_floor`, `logisticOnly_separates`, `two_points_fit`,
  `three_points_no_line`, `one_scalar_readouts`, `two_states_decouple`, `lure_modal`, `lure_modal_band`,
  `halfMinMean_between`, `curriculumCeiling_zero`, `attachment_gain_pos`, `postError_shift_nonneg_iff`,
  `postError_either_sign`).
* **I2, a design variable the current form does not read** (`incumbent_ignores_design`).
* **M, spacing** (`m1f_separates`, `retention_strictMono_half`).
* **CO, carry-over** (`ceiling_sensitivity`): a change in the ceiling moves logistic growth only at second order in θ.

The witnesses are synthetic. Each result says which observation can separate a pair, not how large the separation is
at a real target's noise.
-/

namespace RivalBacklog

open Real Finset

/-! ## H. A per-unit parameter -/

/-- A two-point population of units: a share `w` with success chance `p₁`, the rest with `p₂`. One observation per
unit succeeds with chance `mixMean`; two observations on the same unit both succeed with chance `mixPair`. -/
def mixMean (w p₁ p₂ : ℝ) : ℝ := w * p₁ + (1 - w) * p₂

/-- Two observations on the same unit both succeed, under the per-unit rival. -/
def mixPair (w p₁ p₂ : ℝ) : ℝ := w * p₁ ^ 2 + (1 - w) * p₂ ^ 2

/-- The current form with the constant chance `mixMean` has the same one-observation law; its two-observation law is
`mixMean ^ 2`, and the gap is the variance of the per-unit chance. -/
theorem mixture_pair_gap (w p₁ p₂ : ℝ) :
    mixPair w p₁ p₂ - mixMean w p₁ p₂ ^ 2 = w * (1 - w) * (p₁ - p₂) ^ 2 := by
  unfold mixPair mixMean; ring

/-- **Two observations on a unit separate** a per-unit parameter from the constant whenever it varies. -/
theorem mixture_pair_separates {w p₁ p₂ : ℝ} (hw0 : 0 < w) (hw1 : w < 1) (hp : p₁ ≠ p₂) :
    mixMean w p₁ p₂ ^ 2 < mixPair w p₁ p₂ := by
  have hgap := mixture_pair_gap w p₁ p₂
  have hd : p₁ - p₂ ≠ 0 := sub_ne_zero.mpr hp
  have h1 : 0 < 1 - w := by linarith
  have : 0 < w * (1 - w) * (p₁ - p₂) ^ 2 := by positivity
  linarith

/-- Variance of `y = b_u x + e` with a per-unit slope of mean `b` and variance `v`, `Var x = Vx`, `Var e = s2`. -/
def slopeVar (b v Vx s2 : ℝ) : ℝ := (b ^ 2 + v) * Vx + s2

/-- **One observation per unit ties**: the covariance `b Vx` does not depend on `v`, and the current form (`v = 0`)
matches the variance once its noise is `s2 + v Vx`. -/
theorem slopeVar_absorbed (b v Vx s2 : ℝ) : slopeVar b v Vx s2 = slopeVar b 0 Vx (s2 + v * Vx) := by
  unfold slopeVar; ring

/-- The conditional variance of `y` given `x`. -/
def condVar (v s2 x : ℝ) : ℝ := v * x ^ 2 + s2

/-- The current form's conditional variance is the same at every `x`. -/
theorem condVar_incumbent_const (s2 x₁ x₂ : ℝ) : condVar 0 s2 x₁ = condVar 0 s2 x₂ := by
  simp [condVar]

/-- **A per-unit slope shows in the spread of `y` across `x`**: with `v ≠ 0` it differs at any two `x` of different
size. -/
theorem condVar_heteroscedastic {v s2 x₁ x₂ : ℝ} (hv : v ≠ 0) (hx : x₁ ^ 2 ≠ x₂ ^ 2) :
    condVar v s2 x₁ ≠ condVar v s2 x₂ := by
  unfold condVar
  intro h
  have h' : v * (x₁ ^ 2 - x₂ ^ 2) = 0 := by linarith
  rcases mul_eq_zero.mp h' with h1 | h1
  · exact hv h1
  · exact hx (by linarith)

/-! ## C. Self-concept with no contrast -/

/-- The determinant of the observed achievements' covariance: standardised maths and verbal achievement correlated
`ρ`, measured with error variances `sm` and `sv`. -/
def det2 (ρ sm sv : ℝ) : ℝ := (1 + sm) * (1 + sv) - ρ ^ 2

/-- The population coefficient on the other domain (verbal) when self-concept `a M + g + u` (general self-view `g`
with covariance `c` with both achievements) is regressed on the two observed achievements. -/
noncomputable def crossPath (a c ρ sm sv : ℝ) : ℝ := (a * ρ * sm + c * (1 + sm - ρ)) / det2 ρ sm sv

/-- The coefficient on the matching domain (maths) in the same regression. -/
noncomputable def ownPath (a c ρ sm sv : ℝ) : ℝ := (a * (1 + sv - ρ ^ 2) + c * (1 + sv - ρ)) / det2 ρ sm sv

/-- The two coefficients solve the normal equations: covariances of self-concept with observed maths `a + c` and with
observed verbal `a ρ + c`. -/
theorem crossPath_normal_eqs {a c ρ sm sv : ℝ} (hdet : det2 ρ sm sv ≠ 0) :
    (1 + sm) * ownPath a c ρ sm sv + ρ * crossPath a c ρ sm sv = a + c ∧
      ρ * ownPath a c ρ sm sv + (1 + sv) * crossPath a c ρ sm sv = a * ρ + c := by
  unfold ownPath crossPath
  unfold det2 at hdet ⊢
  constructor
  · field_simp; ring
  · field_simp; ring

theorem det2_pos {ρ sm sv : ℝ} (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) (hsm : 0 ≤ sm) (hsv : 0 ≤ sv) : 0 < det2 ρ sm sv := by
  unfold det2; nlinarith [mul_nonneg hsm hsv]

/-- **No contrast, no negative cross path**: with `a, c ≥ 0`, `0 ≤ ρ < 1` and any classical measurement error, the
cross path is `≥ 0`. A suppression artefact (`c = 0`) or a general factor plus noise cannot produce the negative far
path that DC2_far and DC3_far_ratio ask for. -/
theorem noContrast_crossPath_nonneg {a c ρ sm sv : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hsm : 0 ≤ sm) (hsv : 0 ≤ sv) : 0 ≤ crossPath a c ρ sm sv := by
  unfold crossPath
  apply div_nonneg _ (det2_pos hρ0 hρ1 hsm hsv).le
  have h1 : 0 ≤ a * ρ * sm := mul_nonneg (mul_nonneg ha hρ0) hsm
  have h2 : 0 ≤ c * (1 + sm - ρ) := mul_nonneg hc (by linarith)
  linarith

/-- The far/matching ratio is `≥ 0` as well. -/
theorem noContrast_ratio_nonneg {a c ρ sm sv : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c) (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1)
    (hsm : 0 ≤ sm) (hsv : 0 ≤ sv) : 0 ≤ crossPath a c ρ sm sv / ownPath a c ρ sm sv := by
  apply div_nonneg (noContrast_crossPath_nonneg ha hc hρ0 hρ1 hsm hsv)
  unfold ownPath
  apply div_nonneg _ (det2_pos hρ0 hρ1 hsm hsv).le
  have hρ2 : ρ ^ 2 ≤ 1 := by nlinarith
  have h1 : 0 ≤ a * (1 + sv - ρ ^ 2) := mul_nonneg ha (by linarith)
  have h2 : 0 ≤ c * (1 + sv - ρ) := mul_nonneg hc (by linarith)
  linarith

/-- **The current form's contrast gives a negative cross path**: self-concept `a M − A V` measured without error has
coefficients `(a, −A)`, which solve the normal equations. -/
theorem contrast_solves (a A ρ : ℝ) :
    1 * a + ρ * (-A) = a - A * ρ ∧ ρ * a + 1 * (-A) = a * ρ - A := by
  constructor <;> ring

/-! ## A. Common cause -/

/-- Linear model with `Var V = 1`: `G = α V + e_G` (`Var e_G = s`), `B = β V + c G + e_B`. -/
def covGB (α β c s : ℝ) : ℝ := α * (β + c * α) + c * s

def covBV (α β c : ℝ) : ℝ := β + c * α

/-- The covariance of `G` and `B` given `V`. -/
def partialCov (α β c s : ℝ) : ℝ := covGB α β c s - α * covBV α β c

/-- **The partial covariance is the direct path times the residual variance.** -/
theorem partialCov_eq (α β c s : ℝ) : partialCov α β c s = c * s := by
  unfold partialCov covGB covBV; ring

/-- It vanishes exactly when there is no direct path: a common-cause rival (`c = 0`) gives zero, the current form
does not. The same algebra covers a lagged path with the earlier value held (#337) and a within-unit slope (#346). -/
theorem partialCov_zero_iff {α β c s : ℝ} (hs : 0 < s) : partialCov α β c s = 0 ↔ c = 0 := by
  rw [partialCov_eq]
  constructor
  · intro h
    rcases mul_eq_zero.mp h with h1 | h1
    · exact h1
    · linarith
  · intro h; rw [h]; ring

/-! ## R. A stable trait against an autoregressive state -/

/-- Stationary standardised score `X_t = T + S_t`, trait share `τ`, state an AR(1) with lag-1 correlation `φ`. -/
def r12 (τ φ : ℝ) : ℝ := τ + (1 - τ) * φ

def r13 (τ φ : ℝ) : ℝ := τ + (1 - τ) * φ ^ 2

/-- **Two waves tie**: every trait-plus-state lag-1 correlation is a pure AR(1)'s. -/
theorem trait_ar_two_wave_tie (τ φ : ℝ) : r12 0 (r12 τ φ) = r12 τ φ := by
  unfold r12; ring

/-- The pure AR(1) has `r₁₃ = r₁₂ r₂₃`. -/
theorem ar_three_wave (φ : ℝ) : r13 0 φ = r12 0 φ ^ 2 := by
  unfold r13 r12; ring

theorem trait_gap (τ φ : ℝ) : r13 τ φ - r12 τ φ ^ 2 = τ * (1 - τ) * (1 - φ) ^ 2 := by
  unfold r13 r12; ring

/-- **Three waves separate**: with a trait (`0 < τ < 1`) and a state that is not permanent (`φ ≠ 1`),
`r₁₃ > r₁₂ r₂₃`. -/
theorem trait_three_wave_separates {τ φ : ℝ} (h0 : 0 < τ) (h1 : τ < 1) (hφ : φ ≠ 1) : r12 τ φ ^ 2 < r13 τ φ := by
  have hg := trait_gap τ φ
  have hd : 1 - φ ≠ 0 := sub_ne_zero.mpr (Ne.symm hφ)
  have h1' : 0 < 1 - τ := by linarith
  have : 0 < τ * (1 - τ) * (1 - φ) ^ 2 := by positivity
  linarith

/-! ## I1. The shape of a conditional law -/

open DomainMonotone in
theorem one_sub_logistic_le (η : ℝ) : 1 - logistic η ≤ exp (-η) := by
  unfold logistic
  have he : 0 < exp (-η) := exp_pos _
  have h : 1 - 1 / (1 + exp (-η)) = exp (-η) / (1 + exp (-η)) := by field_simp
  rw [h]
  exact div_le_self he.le (by linarith)

open DomainMonotone in
theorem logistic_le_one (η : ℝ) : logistic η ≤ 1 := by
  unfold logistic
  rw [div_le_one (by positivity)]
  linarith [exp_pos (-η)]

open DomainMonotone in
/-- **An additive logit term's effect vanishes on easy items**: a state shift `δ` (any sign) moves accuracy by at most
`exp (−η)` at logit `η`. -/
theorem additive_effect_le (η δ : ℝ) : logistic (η + δ) - logistic η ≤ exp (-η) := by
  linarith [logistic_le_one (η + δ), one_sub_logistic_le η]

open DomainMonotone in
/-- **A state in the asymptote does not**: lowering the ceiling `d` by `Δ` costs `Δ σ(η) ≥ Δ / 2` on any item with
`η ≥ 0`. -/
theorem asymptote_effect_ge {Δ η : ℝ} (hΔ : 0 < Δ) (hη : 0 ≤ η) : Δ / 2 ≤ Δ * logistic η := by
  have hhalf : 1 / 2 ≤ logistic η := by
    unfold logistic
    have : exp (-η) ≤ 1 := by
      rw [← exp_zero]; exact exp_le_exp.mpr (by linarith)
    rw [div_le_div_iff₀ (by norm_num) (by positivity)]
    linarith
  nlinarith

open DomainMonotone in
/-- **#295 and #298, separated on easy items**: for any ceiling drop `Δ > 0` there is a level beyond which the
asymptote form's day-state effect exceeds every additive shift's. -/
theorem state_on_easy_items_separates {Δ : ℝ} (hΔ : 0 < Δ) :
    ∃ η₀, ∀ η ≥ η₀, ∀ δ : ℝ, logistic (η + δ) - logistic η < Δ * logistic η := by
  refine ⟨|log (Δ / 2)| + 1, fun η hη δ => ?_⟩
  have hη0 : 0 ≤ η := by linarith [abs_nonneg (log (Δ / 2))]
  have hlt : exp (-η) < Δ / 2 := by
    have : -η < log (Δ / 2) := by
      have := neg_abs_le (log (Δ / 2)); linarith
    calc exp (-η) < exp (log (Δ / 2)) := exp_lt_exp.mpr this
      _ = Δ / 2 := exp_log (by linarith)
  linarith [additive_effect_le η δ, asymptote_effect_ge hΔ hη0]

/-- **#334: a product has an interaction, a sum has none.** The site-by-intervention contrast of
`affordance × sigmoid(appraisal)` is the product of the two differences. -/
theorem product_interaction (A₀ A₁ S₀ S₁ : ℝ) :
    A₁ * S₁ - A₁ * S₀ - A₀ * S₁ + A₀ * S₀ = (A₁ - A₀) * (S₁ - S₀) := by ring

theorem product_interaction_pos {A₀ A₁ S₀ S₁ : ℝ} (hA : A₀ < A₁) (hS : S₀ < S₁) :
    0 < A₁ * S₁ - A₁ * S₀ - A₀ * S₁ + A₀ * S₀ := by
  rw [product_interaction]; exact mul_pos (sub_pos.mpr hA) (sub_pos.mpr hS)

theorem additive_no_interaction (f g : ℝ → ℝ) (A₀ A₁ S₀ S₁ : ℝ) :
    (f A₁ + g S₁) - (f A₁ + g S₀) - (f A₀ + g S₁) + (f A₀ + g S₀) = 0 := by ring

/-- The current form's error: `respond(q, kn) = kn (1 − SLIP) + (1 − kn) q` answered wrong. -/
def respondErr (kn slip q : ℝ) : ℝ := 1 - (kn * (1 - slip) + (1 - kn) * q)

/-- **#322: the known state floors the error at `kn · SLIP`.** -/
theorem known_error_floor {kn slip q : ℝ} (hkn1 : kn ≤ 1) (hq : q ≤ 1) : kn * slip ≤ respondErr kn slip q := by
  unfold respondErr; nlinarith

open DomainMonotone in
/-- **A logistic response with no known state separates** on high-level answers: its error falls below any floor
`k₀ · SLIP` the known state keeps. -/
theorem logisticOnly_separates {k₀ slip : ℝ} (hk : 0 < k₀) (hs : 0 < slip) :
    ∃ η₀, ∀ η ≥ η₀, ∀ kn q, k₀ ≤ kn → kn ≤ 1 → q ≤ 1 → 1 - logistic η < respondErr kn slip q := by
  have hpos : 0 < k₀ * slip := mul_pos hk hs
  refine ⟨|log (k₀ * slip)| + 1, fun η hη kn q hkn hkn1 hq => ?_⟩
  have hlt : exp (-η) < k₀ * slip := by
    have : -η < log (k₀ * slip) := by
      have := neg_abs_le (log (k₀ * slip)); linarith
    calc exp (-η) < exp (log (k₀ * slip)) := exp_lt_exp.mpr this
      _ = k₀ * slip := exp_log hpos
  have hf := known_error_floor (slip := slip) hkn1 hq
  have : k₀ * slip ≤ kn * slip := mul_le_mul_of_nonneg_right hkn hs.le
  linarith [one_sub_logistic_le η]

/-- **#325: one strength through two logistic links ties on any two points** of the (CR, MC) logit plane. -/
theorem two_points_fit {x₁ x₂ y₁ y₂ : ℝ} (hx : x₁ ≠ x₂) : ∃ α β : ℝ, y₁ = α + β * x₁ ∧ y₂ = α + β * x₂ := by
  have hd : x₂ - x₁ ≠ 0 := sub_ne_zero.mpr (Ne.symm hx)
  refine ⟨y₁ - (y₂ - y₁) / (x₂ - x₁) * x₁, (y₂ - y₁) / (x₂ - x₁), ?_, ?_⟩
  · ring
  · field_simp; ring

/-- A third point can leave the line, so a manipulation that moves recognition without recall separates it. -/
theorem three_points_no_line : ¬ ∃ α β : ℝ, (0 : ℝ) = α + β * 0 ∧ (1 : ℝ) = α + β * 1 ∧ (0 : ℝ) = α + β * 2 := by
  rintro ⟨α, β, h0, h1, h2⟩
  linarith

/-- **#296: two readouts of one scalar move together**: if the rapid-guess share is strictly monotone in the state,
two occasions with the same rapid-guess share have the same slow-tail share. -/
theorem one_scalar_readouts (f g : ℝ → ℝ) (hf : StrictMono f) {t₁ t₂ : ℝ} (h : f t₁ = f t₂) : g t₁ = g t₂ := by
  rw [hf.injective h]

/-- Two states (effort, attention) decouple them: same rapid-guess readout, different slow-tail readout. -/
theorem two_states_decouple :
    ∃ s₁ s₂ : ℝ × ℝ, (fun s : ℝ × ℝ => s.1) s₁ = (fun s : ℝ × ℝ => s.1) s₂ ∧
      (fun s : ℝ × ℝ => s.2) s₁ ≠ (fun s : ℝ × ℝ => s.2) s₂ :=
  ⟨(0, 0), (0, 1), rfl, by norm_num⟩

/-- `response.lure_pick` with four options, one keyed and one lure: the lure's share of wrong answers. -/
noncomputable def lure (f : ℝ) : ℝ := 1 / 3 + 2 / 3 * f

/-- Each of the two other wrong options' share. -/
noncomputable def other (f : ℝ) : ℝ := (1 - lure f) / 2

/-- **#326: the lure is never below another wrong option**, for a learner at any level `f ≥ 0`. -/
theorem lure_modal {f : ℝ} (hf : 0 ≤ f) : other f ≤ lure f := by
  unfold other lure; linarith

/-- The same holds for any band of learners: no mixture makes a non-target option the strict mode. -/
theorem lure_modal_band {ι : Type*} (s : Finset ι) (wt f : ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ wt i)
    (hf : ∀ i ∈ s, 0 ≤ f i) : ∑ i ∈ s, wt i * other (f i) ≤ ∑ i ∈ s, wt i * lure (f i) :=
  Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (lure_modal (hf i hi)) (hw i hi)

/-- **#303: the current form's level `.5 min + .5 mean` differs from both `min` and `mean`** whenever the components
differ. -/
theorem halfMinMean_between {a b : ℝ} (h : a ≠ b) :
    min a b < 1 / 2 * min a b + 1 / 2 * ((a + b) / 2) ∧ 1 / 2 * min a b + 1 / 2 * ((a + b) / 2) < (a + b) / 2 := by
  have hm : min a b < (a + b) / 2 := by
    rcases le_total a b with hab | hab
    · rw [min_eq_left hab]; have := lt_of_le_of_ne hab h; linarith
    · rw [min_eq_right hab]; have := lt_of_le_of_ne hab (Ne.symm h); linarith
  constructor <;> linarith

/-- **#315: the curriculum-ceiling gain is zero at or above the target `T`.** -/
theorem curriculumCeiling_zero {G r θ T : ℝ} (hT : 0 < T) (hθ : T ≤ θ) : G * r * max 0 (1 - θ / T) = 0 := by
  have : 1 ≤ θ / T := by rw [le_div_iff₀ hT]; linarith
  rw [max_eq_left (by linarith)]; ring

/-- The current form's attachment factor `1 − θ / L` keeps a positive gain below the limit `L`. -/
theorem attachment_gain_pos {G r θ L : ℝ} (hGr : 0 < G * r) (hL : 0 < L) (hθ : θ < L) : 0 < G * r * (1 - θ / L) := by
  have : θ / L < 1 := by rw [div_lt_one hL]; exact hθ
  exact mul_pos hGr (by linarith)

/-- The change in a later day's answer logit after an error, against after a success, in the current form: an ability
attribution (chance `pa`) adds helplessness `HT`, an effort attribution (`pe`) removes `ET`, each worth `k` on the
logit, and a failed attempt keeps a share `fl` of the gain `g`. Within a sitting the next answer does not read the
attribution, since school-day practice fixes effort for the day; there only the `−g (1 − fl)` term acts, so the change
is `≤ 0` and its sign separates the rival post-error-adjustment (#332). -/
def postErrorShift (pa pe HT ET k g fl : ℝ) : ℝ := -(k * (pa * HT - pe * ET)) - g * (1 - fl)

/-- **Across days, the current form's post-error change is not signed**: it is `≥ 0` exactly when the effort
attributions' relief outweighs the ability attributions' helplessness and the smaller gain. -/
theorem postError_shift_nonneg_iff (pa pe HT ET k g fl : ℝ) :
    0 ≤ postErrorShift pa pe HT ET k g fl ↔ k * pa * HT + g * (1 - fl) ≤ k * pe * ET := by
  unfold postErrorShift
  constructor <;> intro h <;> nlinarith

theorem postError_either_sign :
    0 < postErrorShift 0 1 1 1 1 0 (1 / 2) ∧ postErrorShift 1 0 1 1 1 0 (1 / 2) < 0 := by
  unfold postErrorShift; constructor <;> norm_num

/-! ## I2. A design variable the current form does not read -/

/-- **At equal values of its own inputs, the current form's readout is equal**, whatever the rival's design variable
(relational arity, presentation, surface format, framing, steps, recombination, processing type, template). -/
theorem incumbent_ignores_design {α β : Type*} (F : α → ℝ) (x : α) (z₁ z₂ : β) :
    (fun p : α × β => F p.1) (x, z₁) = (fun p : α × β => F p.1) (x, z₂) := rfl

/-! ## M. Spacing -/

/-- **#312: M1F against v7h after a failure followed by the answer**: v7h multiplies the half-life by `f < 1`, M1F by
`1 + x` with `x ≥ 0`. -/
theorem m1f_separates {half f x : ℝ} (hf : f < 1) (hh : 0 < half) (hx : 0 ≤ x) : half * f < half * (1 + x) := by
  nlinarith

/-- Retention after a gap `t`, `1 / (1 + t / h)`. -/
noncomputable def retention (h t : ℝ) : ℝ := 1 / (1 + t / h)

/-- Retention at any later gap is strictly increasing in the half-life, so the two half-lives give different later
answers. -/
theorem retention_strictMono_half {h₁ h₂ t : ℝ} (ht : 0 < t) (h1 : 0 < h₁) (h12 : h₁ < h₂) :
    retention h₁ t < retention h₂ t := by
  unfold retention
  have : t / h₂ < t / h₁ := div_lt_div_of_pos_left ht h1 h12
  have h2 : 0 < h₂ := by linarith
  have hpos : 0 < 1 + t / h₂ := by have := div_pos ht h2; linarith
  apply one_div_lt_one_div_of_lt hpos
  linarith

/-! ## CO. Carry-over -/

/-- **#344: a change in the ceiling moves logistic growth only at second order**: the gains `r θ (1 − θ / L)` at
two ceilings differ by `r θ² (1 / L₂ − 1 / L₁)`, which vanishes as `θ → 0` (new content). -/
theorem ceiling_sensitivity (r θ L₁ L₂ : ℝ) (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0) :
    r * θ * (1 - θ / L₁) - r * θ * (1 - θ / L₂) = r * θ ^ 2 * (1 / L₂ - 1 / L₁) := by
  field_simp; ring

end RivalBacklog
