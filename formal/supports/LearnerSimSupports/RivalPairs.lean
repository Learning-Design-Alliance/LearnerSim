import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic

/-!
# Rival mechanisms: which observations tie them, and which separate them

Each result compares the current form of a mechanism with a rival and states one of three outcomes:
* **tied**: for every setting of one there is a setting of the other with the same observation on the named channel,
  so no target on that channel can tell them apart;
* **separated**: they differ on a named observation, the smallest one found;
* **nested**: one is the other at a stated setting.

The models are the smallest that carry each argument: second moments for correlations, one learner's state for
memory. Every witness is synthetic.

* A1, coupling (`influence_eq_commonCause`, `commonCause_as_influence`, `training_separates`,
  `sharedOpp_ties_total`, `within_class_separates`, `overlap_eq_commonCause`, `overlap_transfer_ties`,
  `probe_separates`, `conj_separates_at_zero`, `conjProd_local`): influence between two components ties with a common
  cause, shared opportunity and shared test content on the pair's variances and covariance; training one component and
  reading the other, variation within a class, and a component-pure probe separate them.
* A2, interference (`interference_ties_on_term`, `interference_less_summer_loss`): forgetting driven by new learning in
  the interval, calibrated to school-term gaps, gives strictly less loss over a summer of the same length.
* A3, test artefacts (`form_artefact_ties`, `same_form_separates`, `date_artefact_ties_same_form`,
  `second_occasion_separates`): a form artefact ties with real loss and the same form at both ends separates them; an
  artefact of the testing date also ties with loss on the same form, and only a later occasion separates it.
* A5, carry-over (`gainMean_shift`, `gainFixed_shift_strict`): a gain read against the cohort's own mean cannot carry a
  deficit the whole cohort shares; against a fixed reference it can.
* A2, the floor and the spacing rules (`noFloor_is_power_one`, `floor_effect_small`, `failure_separates_spacing`):
  with no floor the current form is the power law at `c = 1`; at `t / half ≤ ε` the floor moves theta by at most
  `F ε`; after a failure the success-weighted rule (v7h, `f < 1`) shortens the half-life and the gap-only rule (v7f)
  lengthens it.
* B, memory constants (`one_gap_tie`): at one gap the labile part and its stability enter only through the loss
  `G (1 − exp(−t / S))`: every stability is matched by some labile part; two gaps, one twice the other, separate them
  (`two_gaps_separate`), and so do two gaps in any whole-number ratio (`gaps_ratio_separate`).
-/

namespace RivalPairs

open Real Finset

/-! ## A1. Coupling between two components -/

/-- The second moments of a pair of scores, levels or year-over-year changes alike: two variances and the covariance. -/
structure Moments where
  v1 : ℝ
  v2 : ℝ
  c : ℝ

/-- Two moment triples are equal when their fields are. -/
theorem Moments.eq_of {x y : Moments} (h1 : x.v1 = y.v1) (h2 : x.v2 = y.v2) (h3 : x.c = y.c) : x = y := by
  obtain ⟨a1, a2, a3⟩ := x
  obtain ⟨b1, b2, b3⟩ := y
  simp only at h1 h2 h3
  subst h1 h2 h3
  rfl

/-- `C / V * V = C`, and `(C / V)² V + N / V = (C² + N) / V`, for `V ≠ 0`. -/
theorem div_mul_back {C V : ℝ} (hV : V ≠ 0) : C / V * V = C := by
  rw [div_mul_eq_mul_div, mul_div_assoc, div_self hV, mul_one]

theorem sq_div_mul_add {C N V : ℝ} (hV : V ≠ 0) : (C / V) ^ 2 * V + N / V = (C ^ 2 + N) / V := by
  rw [div_pow, div_mul_eq_mul_div, pow_two V, mul_div_mul_right _ _ hV, div_add_div_same]

/-- Influence: `X₂ = a X₁ + e₂`, with `Var X₁ = s1`, `Var e₂ = s2`, independent. -/
def influence (a s1 s2 : ℝ) : Moments := ⟨s1, a ^ 2 * s1 + s2, a * s1⟩

/-- Common cause: `Xᵢ = bᵢ F + eᵢ`, with `Var F = w`, `Var eᵢ = uᵢ`, all independent. -/
def commonCause (b1 b2 w u1 u2 : ℝ) : Moments := ⟨b1 ^ 2 * w + u1, b2 ^ 2 * w + u2, b1 * b2 * w⟩

/-- **Every influence world is a common-cause world on second moments.** -/
theorem influence_eq_commonCause (a s1 s2 : ℝ) : influence a s1 s2 = commonCause 1 a s1 0 s2 := by
  unfold influence commonCause
  congr 1 <;> ring

/-- **Every common-cause world is an influence world on second moments**, with a non-negative residual variance
(`a = C / V₁`, `s2 = (V₁ V₂ − C²) / V₁`). -/
theorem commonCause_as_influence {b1 b2 w u1 u2 : ℝ} (hw : 0 ≤ w) (hu1 : 0 ≤ u1) (hu2 : 0 ≤ u2)
    (hV : 0 < b1 ^ 2 * w + u1) :
    0 ≤ ((b1 ^ 2 * w + u1) * (b2 ^ 2 * w + u2) - (b1 * b2 * w) ^ 2) / (b1 ^ 2 * w + u1) ∧
      influence (b1 * b2 * w / (b1 ^ 2 * w + u1)) (b1 ^ 2 * w + u1)
        (((b1 ^ 2 * w + u1) * (b2 ^ 2 * w + u2) - (b1 * b2 * w) ^ 2) / (b1 ^ 2 * w + u1)) =
        commonCause b1 b2 w u1 u2 := by
  have hne : b1 ^ 2 * w + u1 ≠ 0 := hV.ne'
  have hnum : (b1 ^ 2 * w + u1) * (b2 ^ 2 * w + u2) - (b1 * b2 * w) ^ 2 =
      b2 ^ 2 * w * u1 + u2 * (b1 ^ 2 * w) + u2 * u1 := by ring
  refine ⟨?_, ?_⟩
  · rw [hnum]
    apply div_nonneg _ hV.le
    exact add_nonneg (add_nonneg (mul_nonneg (mul_nonneg (sq_nonneg b2) hw) hu1)
      (mul_nonneg hu2 (mul_nonneg (sq_nonneg b1) hw))) (mul_nonneg hu2 hu1)
  · apply Moments.eq_of
    · rfl
    · show (b1 * b2 * w / (b1 ^ 2 * w + u1)) ^ 2 * (b1 ^ 2 * w + u1) +
          ((b1 ^ 2 * w + u1) * (b2 ^ 2 * w + u2) - (b1 * b2 * w) ^ 2) / (b1 ^ 2 * w + u1) = b2 ^ 2 * w + u2
      rw [sq_div_mul_add hne, div_eq_iff hne]
      ring
    · exact div_mul_back hne

/-- The change in component 2's mean when training raises component 1 by `δ`: `a δ` under influence, 0 under a
common cause (the training moves component 1's own term, not the shared factor). -/
def influenceResponse (a δ : ℝ) : ℝ := a * δ

/-- **Training one component and reading the other separates them.** The influence world matched to a common-cause
world with a non-zero covariance responds to training; the common-cause world does not. -/
theorem training_separates {b1 b2 w u1 : ℝ} {δ : ℝ} (hC : b1 * b2 * w ≠ 0) (hV : 0 < b1 ^ 2 * w + u1)
    (hδ : δ ≠ 0) : influenceResponse (b1 * b2 * w / (b1 ^ 2 * w + u1)) δ ≠ 0 :=
  mul_ne_zero (div_ne_zero hC hV.ne') hδ

/-- Shared opportunity: `X₁ = O + e₁`, `X₂ = c₂ O + e₂`, with the class-level input `O` (variance `p`) and
within-class terms `e₁` (variance `q`), `e₂` (variance `u2`). Its covariance within a class is 0. -/
def sharedOpp (c2 p q u2 : ℝ) : Moments := ⟨p + q, c2 ^ 2 * p + u2, c2 * p⟩

/-- **Shared opportunity ties with influence on the pair's moments**, provided the residual is large enough to absorb
the within-class share: `s2 ≥ a² (p + q) q / p`. -/
theorem sharedOpp_ties_total {a p q s2 : ℝ} (hp : 0 < p) (hs : a ^ 2 * (p + q) * q / p ≤ s2) :
    0 ≤ s2 - a ^ 2 * (p + q) * q / p ∧
      sharedOpp (a * (p + q) / p) p q (s2 - a ^ 2 * (p + q) * q / p) = influence a (p + q) s2 := by
  refine ⟨by linarith, ?_⟩
  have hne : p ≠ 0 := hp.ne'
  apply Moments.eq_of
  · rfl
  · show (a * (p + q) / p) ^ 2 * p + (s2 - a ^ 2 * (p + q) * q / p) = a ^ 2 * (p + q) + s2
    have h1 : (a * (p + q) / p) ^ 2 * p = (a * (p + q)) ^ 2 / p := by
      rw [div_pow, div_mul_eq_mul_div, pow_two p, mul_div_mul_right _ _ hne]
    have h2 : (a * (p + q)) ^ 2 / p - a ^ 2 * (p + q) * q / p = a ^ 2 * (p + q) := by
      rw [div_sub_div_same, div_eq_iff hne]
      ring
    linarith [h1, h2]
  · exact div_mul_back hne

/-- **Variation within a class separates them**: within a class, influence gives covariance `a q`, shared opportunity
gives 0. -/
theorem within_class_separates {a q : ℝ} (ha : a ≠ 0) (hq : q ≠ 0) : a * q ≠ 0 := mul_ne_zero ha hq

/-- Measurement overlap: observed scores `Yᵢ = Xᵢ + mᵢ M`, with independent latent components (variances `x1`, `x2`)
and a shared test term `M` (variance `μ`). On the observed scores it is a common cause. -/
def overlap (m1 m2 μ x1 x2 : ℝ) : Moments := ⟨m1 ^ 2 * μ + x1, m2 ^ 2 * μ + x2, m1 * m2 * μ⟩

theorem overlap_eq_commonCause (m1 m2 μ x1 x2 : ℝ) : overlap m1 m2 μ x1 x2 = commonCause m1 m2 μ x1 x2 := rfl

/-- **Apparent transfer ties too**: training that moves the shared test term by `ν` raises the other score by `m₂ ν`,
the influence world's `a δ` when `ν = a δ / m₂`. -/
theorem overlap_transfer_ties {a δ m2 : ℝ} (hm : m2 ≠ 0) : m2 * (a * δ / m2) = influenceResponse a δ := by
  unfold influenceResponse
  rw [mul_comm, div_mul_back hm]

/-- **A component-pure probe separates them**: the covariance of score 1 with a probe of component 2 alone is
`a s1` under influence and 0 under measurement overlap. -/
theorem probe_separates {a s1 : ℝ} (ha : a ≠ 0) (hs : s1 ≠ 0) : a * s1 ≠ 0 := mul_ne_zero ha hs

/-- A dependant's gain from two prerequisites at levels `p1`, `p2` (theta over the limit): additive, or conjunctive
(the minimum, or the product). -/
def additive (w1 w2 p1 p2 : ℝ) : ℝ := w1 * p1 + w2 * p2

def conjMin (k p1 p2 : ℝ) : ℝ := k * min p1 p2

def conjProd (k p1 p2 : ℝ) : ℝ := k * (p1 * p2)

/-- **A prerequisite at zero separates conjunctive from additive**: both conjunctive forms give no gain, the additive
form gives `w₂ p₂ > 0`. -/
theorem conj_separates_at_zero {k w1 w2 p2 : ℝ} (hw : 0 < w2) (hp : 0 < p2) :
    conjMin k 0 p2 = 0 ∧ conjProd k 0 p2 = 0 ∧ 0 < additive w1 w2 0 p2 := by
  refine ⟨?_, ?_, ?_⟩
  · simp [conjMin, min_eq_left hp.le]
  · simp [conjProd]
  · simp only [additive, mul_zero, zero_add]; exact mul_pos hw hp

/-- **Away from zero the product form is additive to first order**: around `(p1, p2)` it is an additive gain with
weights `k p2`, `k p1`, plus `k d1 d2`, which is second order. -/
theorem conjProd_local (k p1 p2 d1 d2 : ℝ) :
    conjProd k (p1 + d1) (p2 + d2) = conjProd k p1 p2 + additive (k * p2) (k * p1) d1 d2 + k * d1 * d2 := by
  unfold conjProd additive; ring

/-! ## A2. Forgetting by time, or by interference -/

/-- **Calibrated on school-term gaps, interference ties with time.** Loss is `f(κ t)` by time and `f(ι λ t)` by
interference, where `λ` is the rate of new learning in the interval. With `ι λ_term = κ` the two agree on every term
gap. -/
theorem interference_ties_on_term (f : ℝ → ℝ) {κ ι rt : ℝ} (hcal : ι * rt = κ) (t : ℝ) :
    f (ι * rt * t) = f (κ * t) := by rw [hcal]

/-- **Over a summer, interference gives strictly less loss** than time when new learning is slower there
(`λ_summer < λ_term`), for any strictly increasing loss map. -/
theorem interference_less_summer_loss {f : ℝ → ℝ} (hf : StrictMono f) {κ ι rt rs t : ℝ} (hcal : ι * rt = κ)
    (hι : 0 < ι) (hr : rs < rt) (ht : 0 < t) : f (ι * rs * t) < f (κ * t) := by
  apply hf
  rw [← hcal]
  exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left hr hι) ht

/-! ## A3. Summer loss, or a test artefact -/

/-- The observed change between a spring and a fall test: the change in the state, the difference of the two forms'
offsets, and the difference of the two occasions' offsets. -/
def observedChange (dθ φs φf ωs ωf : ℝ) : ℝ := dθ + (φf - φs) + (ωf - ωs)

/-- A form artefact (the fall form reads `L` lower) ties with a real loss `L` on the usual design. -/
theorem form_artefact_ties (L φs : ℝ) : observedChange 0 φs (φs - L) 0 0 = observedChange (-L) φs φs 0 0 := by
  unfold observedChange; ring

/-- **The same form at both ends separates a form artefact from real loss.** -/
theorem same_form_separates {L : ℝ} (hL : L ≠ 0) (φ : ℝ) :
    observedChange 0 φ φ 0 0 = 0 ∧ observedChange (-L) φ φ 0 0 ≠ 0 := by
  unfold observedChange
  exact ⟨by ring, by simpa using hL⟩

/-- An artefact of the testing occasion (the first fall sitting reads `L` lower) ties with real loss even on the same
form. -/
theorem date_artefact_ties_same_form (L φ : ℝ) :
    observedChange 0 φ φ 0 (-L) = observedChange (-L) φ φ 0 0 := by
  unfold observedChange; ring

/-- **A later occasion separates it**: once the occasion offset has passed, the artefact world reads no change and the
loss world still reads `−L`. -/
theorem second_occasion_separates {L : ℝ} (hL : L ≠ 0) (φ : ℝ) :
    observedChange 0 φ φ 0 0 ≠ observedChange (-L) φ φ 0 0 := by
  intro h
  apply hL
  simp only [observedChange] at h
  linarith

/-! ## A5. Carry-over: a gain read against the cohort's mean, or against a fixed reference -/

/-- Learner `i`'s gain when it scales with prior knowledge `x i` read against the cohort's own mean. -/
noncomputable def gainMean {n : ℕ} (h : ℝ → ℝ) (x : Fin n → ℝ) (i : Fin n) : ℝ :=
  h (x i - (∑ j, x j) / n)

/-- Learner `i`'s gain when prior knowledge is read against a fixed reference `r`. -/
def gainFixed {n : ℕ} (h : ℝ → ℝ) (r : ℝ) (x : Fin n → ℝ) (i : Fin n) : ℝ := h (x i - r)

/-- **Against the cohort's mean, a deficit the whole cohort shares changes no learner's gain.** -/
theorem gainMean_shift {n : ℕ} (hn : 0 < n) (h : ℝ → ℝ) (x : Fin n → ℝ) (c : ℝ) (i : Fin n) :
    gainMean h (fun j => x j + c) i = gainMean h x i := by
  simp only [gainMean]
  have hn' : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn.ne'
  have key : (∑ j, (x j + c)) / (n : ℝ) = (∑ j, x j) / n + c := by
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, add_div,
      mul_div_right_comm, div_self hn', one_mul]
  have e : x i + c - ((∑ j, x j) / n + c) = x i - (∑ j, x j) / n := by ring
  rw [key, e]

/-- **Against a fixed reference, a shared deficit lowers every learner's gain** (for a strictly increasing scaling). -/
theorem gainFixed_shift_strict {n : ℕ} {h : ℝ → ℝ} (hh : StrictMono h) (r : ℝ) (x : Fin n → ℝ) {c : ℝ} (hc : c < 0)
    (i : Fin n) : gainFixed h r (fun j => x j + c) i < gainFixed h r x i := by
  simp only [gainFixed]
  apply hh
  linarith

/-! ## B. What one gap shows of the labile store -/

/-- The labile loss over `t` days since the last event: `G (1 − exp(−t / S))`. -/
noncomputable def labileLoss (G S t : ℝ) : ℝ := G * (1 - exp (-(t / S)))

/-- **At one gap the labile part and its stability are not separately visible**: for any stability `S' > 0` there is a
labile part giving the same loss as `(G, S)`. -/
theorem one_gap_tie (G S : ℝ) {S' t : ℝ} (ht : 0 < t) (hS' : 0 < S') :
    labileLoss (G * (1 - exp (-(t / S))) / (1 - exp (-(t / S')))) S' t = labileLoss G S t := by
  unfold labileLoss
  have hlt : exp (-(t / S')) < 1 := by
    have h0 : -(t / S') < 0 := by
      have : 0 < t / S' := div_pos ht hS'
      linarith
    have := Real.exp_lt_exp.mpr h0
    rwa [Real.exp_zero] at this
  have hne : 1 - exp (-(t / S')) ≠ 0 := (sub_pos.mpr hlt).ne'
  exact div_mul_back hne

/-- **Two gaps, one twice the other, show G and S apart**: if `(G, S)` and `(G', S')` give the same labile loss at
`t` and at `2 t` (with `G ≠ 0`), then `S = S'` and `G = G'`. With `u = exp(−t / S)`, the ratio of the two losses is
`1 + u`, which fixes `u` and so `S`. -/
theorem two_gaps_separate {G S G' S' t : ℝ} (ht : 0 < t) (hS : 0 < S) (hS' : 0 < S') (hG : G ≠ 0)
    (h1 : labileLoss G S t = labileLoss G' S' t) (h2 : labileLoss G S (2 * t) = labileLoss G' S' (2 * t)) :
    S = S' ∧ G = G' := by
  have e2 : ∀ s : ℝ, exp (-(2 * t / s)) = exp (-(t / s)) ^ 2 := by
    intro s
    have : -(2 * t / s) = -(t / s) + -(t / s) := by ring
    rw [this, Real.exp_add, sq]
  have hlt : exp (-(t / S)) < 1 := by
    have h0 : -(t / S) < 0 := by
      have : 0 < t / S := div_pos ht hS
      linarith
    have := Real.exp_lt_exp.mpr h0
    rwa [Real.exp_zero] at this
  unfold labileLoss at h1 h2
  rw [e2 S, e2 S'] at h2
  have key : G * (1 - exp (-(t / S))) * (exp (-(t / S)) - exp (-(t / S'))) = 0 := by
    linear_combination h2 - (1 + exp (-(t / S'))) * h1
  have hne : G * (1 - exp (-(t / S))) ≠ 0 := mul_ne_zero hG (sub_pos.mpr hlt).ne'
  have huv : exp (-(t / S)) = exp (-(t / S')) := by
    rcases mul_eq_zero.mp key with h | h
    · exact absurd h hne
    · exact sub_eq_zero.mp h
  have hdiv : t / S = t / S' := neg_inj.mp (Real.exp_injective huv)
  have hSS : S = S' := by
    rw [div_eq_div_iff hS.ne' hS'.ne'] at hdiv
    exact (mul_left_cancel₀ ht.ne' hdiv).symm
  refine ⟨hSS, ?_⟩
  rw [← huv] at h1
  exact mul_right_cancel₀ (sub_pos.mpr hlt).ne' h1

/-- The geometric sum `1 + x + ⋯ + x^(n-1)`, the ratio of the losses at gaps `n t` and `t` when `x = exp(−t / S)`. -/
def geomSum (n : ℕ) (x : ℝ) : ℝ := ∑ i ∈ Finset.range n, x ^ i

theorem one_sub_pow_eq (n : ℕ) (x : ℝ) : 1 - x ^ n = (1 - x) * geomSum n x := by
  unfold geomSum
  linear_combination geom_sum_mul x n

/-- With two or more terms the geometric sum is strictly increasing on `[0, ∞)`. -/
theorem geomSum_strict {n : ℕ} (hn : 2 ≤ n) {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) :
    geomSum n a < geomSum n b := by
  unfold geomSum
  apply Finset.sum_lt_sum
  · intro i _
    gcongr
  · exact ⟨1, Finset.mem_range.mpr (by omega), by simpa using hab⟩

/-- **Two gaps in any whole-number ratio separate the labile part from its stability**: if `(G, S)` and `(G', S')`
give the same loss at `t` and at `n t` (`n ≥ 2`), with `G ≠ 0`, then `S = S'` and `G = G'`. The ratio of the two
losses is the geometric sum `1 + x + ⋯ + x^(n-1)` in `x = exp(−t / S)`, which is strictly increasing in `S`. -/
theorem gaps_ratio_separate {G S G' S' t : ℝ} {n : ℕ} (hn : 2 ≤ n) (ht : 0 < t) (hS : 0 < S) (hS' : 0 < S')
    (hG : G ≠ 0) (h1 : labileLoss G S t = labileLoss G' S' t)
    (h2 : labileLoss G S ((n : ℝ) * t) = labileLoss G' S' ((n : ℝ) * t)) :
    S = S' ∧ G = G' := by
  have en : ∀ s : ℝ, exp (-((n : ℝ) * t / s)) = exp (-(t / s)) ^ n := by
    intro s
    rw [← Real.exp_nat_mul]
    congr 1
    ring
  have hlt : exp (-(t / S)) < 1 := by
    have h0 : -(t / S) < 0 := by
      have : 0 < t / S := div_pos ht hS
      linarith
    have := Real.exp_lt_exp.mpr h0
    rwa [Real.exp_zero] at this
  unfold labileLoss at h1 h2
  rw [en S, en S', one_sub_pow_eq n (exp (-(t / S))), one_sub_pow_eq n (exp (-(t / S')))] at h2
  have key : G * (1 - exp (-(t / S))) * (geomSum n (exp (-(t / S))) - geomSum n (exp (-(t / S')))) = 0 := by
    linear_combination h2 - geomSum n (exp (-(t / S'))) * h1
  have hne : G * (1 - exp (-(t / S))) ≠ 0 := mul_ne_zero hG (sub_pos.mpr hlt).ne'
  have hg : geomSum n (exp (-(t / S))) = geomSum n (exp (-(t / S'))) := by
    rcases mul_eq_zero.mp key with h | h
    · exact absurd h hne
    · exact sub_eq_zero.mp h
  have huv : exp (-(t / S)) = exp (-(t / S')) := by
    rcases lt_trichotomy (exp (-(t / S))) (exp (-(t / S'))) with h | h | h
    · exact absurd hg (geomSum_strict hn (exp_pos _).le h).ne
    · exact h
    · exact absurd hg (geomSum_strict hn (exp_pos _).le h).ne'
  have hdiv : t / S = t / S' := neg_inj.mp (Real.exp_injective huv)
  have hSS : S = S' := by
    rw [div_eq_div_iff hS.ne' hS'.ne'] at hdiv
    exact (mul_left_cancel₀ ht.ne' hdiv).symm
  refine ⟨hSS, ?_⟩
  rw [← huv] at h1
  exact mul_right_cancel₀ (sub_pos.mpr hlt).ne' h1

/-! ## A2 (continued). The floor, and the power law with no floor -/

/-- Theta after a gap of `x` half-lives (`x = t / half`) under the current form, above a floor `F`. -/
noncomputable def withFloor (F θ x : ℝ) : ℝ := F + (θ - F) / (1 + x)

/-- The power law `θ (1 + x)^(-c)` with no floor. -/
noncomputable def powerNoFloor (c θ x : ℝ) : ℝ := θ * (1 + x) ^ (-c)

/-- **Nested**: with no floor, the current form is the power law at `c = 1`. -/
theorem noFloor_is_power_one (θ x : ℝ) : withFloor 0 θ x = powerNoFloor 1 θ x := by
  unfold withFloor powerNoFloor
  rw [Real.rpow_neg_one, zero_add, sub_zero, div_eq_mul_inv]

/-- **Where the gap is short next to the half-life, the floor is nearly invisible**: the floor adds
`F x / (1 + x) ≤ F x` to theta after the gap, so at `x ≤ ε` it moves theta by at most `F ε`. -/
theorem floor_effect_small {F θ x ε : ℝ} (hF : 0 ≤ F) (hx : 0 ≤ x) (hε : x ≤ ε) :
    0 ≤ withFloor F θ x - withFloor 0 θ x ∧ withFloor F θ x - withFloor 0 θ x ≤ F * ε := by
  unfold withFloor
  have hpos : 0 < 1 + x := by linarith
  have hy : F / (1 + x) * (1 + x) = F := div_mul_back hpos.ne'
  have hy0 : 0 ≤ F / (1 + x) := div_nonneg hF hpos.le
  have hyF : F / (1 + x) ≤ F := by nlinarith [mul_nonneg hy0 hx]
  rw [sub_div]
  simp only [zero_add, sub_zero]
  constructor
  · nlinarith [mul_nonneg hy0 hx]
  · nlinarith [mul_le_mul_of_nonneg_right hyF hx, mul_le_mul_of_nonneg_left hε hF]

/-! ## A2 (continued). Two spacing rules -/

/-- Rule v7h: a success multiplies the half-life by `1 + g2 (1 − R)` with `R = 1 / (1 + gap / half)`; a failure
multiplies it by `f`. -/
noncomputable def spaceV7h (g2 f half gap : ℝ) (ok : Bool) : ℝ :=
  if ok then half * (1 + g2 * (1 - 1 / (1 + gap / half))) else half * f

/-- Rule v7f: every retrieval multiplies the half-life by `1 + g (1 − exp(−gap / T))`, whatever its outcome. -/
noncomputable def spaceV7f (g T half gap : ℝ) : ℝ := half * (1 + g * (1 - exp (-(gap / T))))

/-- **A failure separates the two rules by direction**: with `f < 1`, v7h shortens the half-life after a failure,
while v7f lengthens it (`g > 0`, `gap > 0`). -/
theorem failure_separates_spacing {g2 f g T half gap : ℝ} (hf : f < 1) (hg : 0 < g) (hT : 0 < T) (hh : 0 < half)
    (hgap : 0 < gap) : spaceV7h g2 f half gap false < half ∧ half < spaceV7f g T half gap := by
  have hlt : exp (-(gap / T)) < 1 := by
    have h0 : -(gap / T) < 0 := by
      have : 0 < gap / T := div_pos hgap hT
      linarith
    have := Real.exp_lt_exp.mpr h0
    rwa [Real.exp_zero] at this
  constructor
  · show half * f < half
    nlinarith
  · unfold spaceV7f
    have : 0 < g * (1 - exp (-(gap / T))) := mul_pos hg (by linarith)
    nlinarith

end RivalPairs
