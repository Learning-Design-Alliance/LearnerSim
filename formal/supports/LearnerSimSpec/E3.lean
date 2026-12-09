import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Fin

/-!
# Spec of version 1.1.0: E3's state update (`model/e3_core.py` `step`, `model/estimator.py` `run_filter`)

E3's filter on one answer to a one-component (short) item, as `run_filter` runs it with its defaults
(`adf=True`, the moment-matching step; `decay_read` False, the lazy decay; no gap term, `m.meta["gap"]` None; no
random-effect option; item modes, `item_var` None; grading off, `GRADE_LIK "off"`, every `GRADE_*` 0 or 1).

Per (learner, component) the filter stores evidence `(q, s)`: a precision and a precision-weighted value. For an
answer at time `t` on component `k`:

1. **The predictive** (read from the stored evidence, **not decayed to t**): with the one-factor prior
   `s_k = mu_k + W_k g + u_k`, `g ~ N(0, 1)`, `u_k ~ N(0, D_k)`, the factor's posterior is `N(mg, vg)`,
   `vg = 1 / (1 + sum_j W_j^2 q_j / (1 + D_j q_j))`, `mg = vg sum_j W_j (s_j - mu_j q_j) / (1 + D_j q_j)`; component
   `k`'s predictive mean is `mk = (1 - rho) (mu_k + W_k mg) + D_k s_k / (1 + D_k q_k)`, `rho = D_k q_k / (1 + D_k q_k)`,
   and its variance `v = ((1 - rho) W_k)^2 vg + D_k / (1 + D_k q_k)`.
2. **The step** (`e3_core.step`, moment matching): at the linear predictor `Sm = mk + beta x` the probit-integrated
   4PL `P = c + (d - c) sigmoid(a (Sm - b) / kappa)`, `kappa = sqrt(1 + pi a^2 v / 8)`, gives a score `g_o` and an
   observed information `J_o`, clipped to `[1e-12, 0.95 / v]`; the site is precision `J = J_o / (1 - v J_o)` at value
   `Sm + g_o / J_o` (`g = g_o J / J_o`).
3. **The update** (lazy): the stored evidence is first decayed by the forgetting law's factor `r` for the time since
   the component's last update, then the site is added: `q' = r q + J`, `s' = r s + J mk + g`.

So the predictive of an answer reads the evidence as it was left by the component's previous answer: the time since
then reaches this answer's prediction only through the gap term (off here), and reaches the evidence only after this
answer (`predictive_ignores_gap`).

The constants are symbols: the clips `1e-9` (on P), `1e-12` (on J_o and v), the `0.95` cap.
-/

namespace LearnerSimSpec.E3

open Real

/-- The symbolic constants of the step. -/
structure C where
  /-- the clip `1e-9` on P -/
  epsP : ℝ
  /-- the floor `1e-12` on J_o -/
  epsJ : ℝ
  /-- the floor `1e-12` on v -/
  epsV : ℝ
  /-- the `0.95` in `J_o ≤ 0.95 / v` -/
  cap : ℝ

noncomputable def sigmoid (x : ℝ) : ℝ := 1 / (1 + exp (-x))

/-- `kappa = sqrt(1 + pi a^2 max(v, 0) / 8)`. -/
noncomputable def kappa (a v : ℝ) : ℝ := sqrt (1 + π * a * a * max v 0 / 8)

noncomputable def Lg (a b Sm v : ℝ) : ℝ := sigmoid (a * (Sm - b) / kappa a v)

/-- `P`, clipped to `[1e-9, 1 - 1e-9]`. -/
noncomputable def P (k : C) (a b c d Sm v : ℝ) : ℝ := max k.epsP (min (1 - k.epsP) (c + (d - c) * Lg a b Sm v))

noncomputable def dPdS (a b c d Sm v : ℝ) : ℝ := (d - c) * Lg a b Sm v * (1 - Lg a b Sm v) * (a / kappa a v)

noncomputable def d2P (a b c d Sm v : ℝ) : ℝ :=
  (d - c) * Lg a b Sm v * (1 - Lg a b Sm v) * ((1 - Lg a b Sm v) - Lg a b Sm v) * (a / kappa a v) * (a / kappa a v)

/-- The score `g_o = (y - P) / (P (1 - P)) dP/dS`. -/
noncomputable def gO (k : C) (a b c d Sm v y : ℝ) : ℝ :=
  (y - P k a b c d Sm v) / (P k a b c d Sm v * (1 - P k a b c d Sm v)) * dPdS a b c d Sm v

/-- The observed information before the clip. -/
noncomputable def JoRaw (k : C) (a b c d Sm v y : ℝ) : ℝ :=
  dPdS a b c d Sm v * dPdS a b c d Sm v * (y / P k a b c d Sm v ^ 2 + (1 - y) / (1 - P k a b c d Sm v) ^ 2)
    - d2P a b c d Sm v * (y / P k a b c d Sm v - (1 - y) / (1 - P k a b c d Sm v))

/-- `vv = max(v, 1e-12)`. -/
noncomputable def vv (k : C) (v : ℝ) : ℝ := max v k.epsV

/-- `J_o`, clipped to `[1e-12, 0.95 / vv]`. -/
noncomputable def Jo (k : C) (a b c d Sm v y : ℝ) : ℝ := max k.epsJ (min (k.cap / vv k v) (JoRaw k a b c d Sm v y))

/-- `e3_core.step`'s site precision `J = J_o / (1 - vv J_o)`. -/
noncomputable def J (k : C) (a b c d Sm v y : ℝ) : ℝ := Jo k a b c d Sm v y / (1 - vv k v * Jo k a b c d Sm v y)

/-- `e3_core.step`'s `g = g_o J / J_o`. -/
noncomputable def g (k : C) (a b c d Sm v y : ℝ) : ℝ := gO k a b c d Sm v y * J k a b c d Sm v y / Jo k a b c d Sm v y

/-- `run_filter`'s per-component predictive mean and variance, given the factor's posterior `(mg, vg)` and the
component's stored evidence `(q, s)` (one factor). -/
noncomputable def mk (mu W D mg q s : ℝ) : ℝ := (1 - D * q / (1 + D * q)) * (mu + W * mg) + D * s / (1 + D * q)

noncomputable def vk (W D vg q : ℝ) : ℝ := ((1 - D * q / (1 + D * q)) * W) ^ 2 * vg + D / (1 + D * q)

/-- The factor's posterior precision `1 + sum_j W_j^2 q_j / (1 + D_j q_j)` and `vg` its inverse. -/
noncomputable def vg {K : ℕ} (W D q : Fin K → ℝ) : ℝ := 1 / (1 + ∑ j, q j / (1 + D j * q j) * W j * W j)

/-- `run_filter`'s lazy update of component k's evidence: decay by `r`, then add the site. -/
def update (q s r Jv gv m : ℝ) : ℝ × ℝ := (q * r + Jv, s * r + (Jv * m + gv))

/-- One filter step for an answer on component `k` with decay factor `r` (time since the component's last update):
the prediction `(m, v)` and the new evidence. The prediction is computed from `(q, s)` before `r` is applied. -/
noncomputable def filterStep {K : ℕ} (k : C) (mu W D : Fin K → ℝ) (q s : Fin K → ℝ) (j : Fin K)
    (a b c d beta x y r : ℝ) : (ℝ × ℝ) × (ℝ × ℝ) :=
  let vgv := vg W D q
  let mg := vgv * ∑ i, W i * (s i - mu i * q i) / (1 + D i * q i)
  let m := mk (mu j) (W j) (D j) mg (q j) (s j)
  let v := vk (W j) (D j) vgv (q j)
  ((m, v), update (q j) (s j) r (J k a b c d (m + beta * x) v y) (g k a b c d (m + beta * x) v y) m)

/-! ## Invariants of the step -/

theorem sigmoid_pos (x : ℝ) : 0 < sigmoid x := by
  unfold sigmoid; exact one_div_pos.2 (by have := exp_pos (-x); linarith)

theorem sigmoid_lt_one (x : ℝ) : sigmoid x < 1 := by
  unfold sigmoid; rw [div_lt_one (by have := exp_pos (-x); linarith)]; have := exp_pos (-x); linarith

theorem kappa_pos (a v : ℝ) : 0 < kappa a v := by
  unfold kappa; apply sqrt_pos.2
  have : 0 ≤ π * a * a * max v 0 / 8 := by
    have := le_max_right v 0
    have : 0 ≤ π * a * a := by nlinarith [pi_pos, mul_self_nonneg a]
    positivity
  linarith

/-- `J_o` lies in `[1e-12, 0.95 / vv]`. -/
theorem Jo_bounds (k : C) (a b c d Sm v y : ℝ) (hJ : k.epsJ ≤ k.cap / vv k v) :
    k.epsJ ≤ Jo k a b c d Sm v y ∧ Jo k a b c d Sm v y ≤ k.cap / vv k v := by
  unfold Jo
  exact ⟨le_max_left _ _, max_le hJ (min_le_left _ _)⟩

/-- **The site precision is positive**, whatever the answer, when the clips are (`0 < 1e-12 ≤ 0.95 / v`, `0.95 < 1`). -/
theorem J_pos (k : C) (a b c d Sm v y : ℝ) (he : 0 < k.epsJ) (hv : 0 < k.epsV) (hc : k.cap < 1)
    (hJ : k.epsJ ≤ k.cap / vv k v) : 0 < J k a b c d Sm v y := by
  obtain ⟨h0, h1⟩ := Jo_bounds k a b c d Sm v y hJ
  have hvv : 0 < vv k v := lt_of_lt_of_le hv (le_max_right _ _)
  have : vv k v * Jo k a b c d Sm v y ≤ k.cap := by
    have := mul_le_mul_of_nonneg_left h1 hvv.le
    rwa [mul_div_cancel₀ _ hvv.ne'] at this
  unfold J
  exact div_pos (lt_of_lt_of_le he h0) (by linarith)

/-- **The moment-matched posterior variance**: the predictive `N(Sm, v)` combined with the site's precision `J` has
variance `v - v^2 J_o`, which lies in `[(1 - 0.95) v, v)`: one answer shrinks the variance, by at most the cap. -/
theorem post_var (k : C) (a b c d Sm v y : ℝ) (he : 0 < k.epsJ) (hc : k.cap < 1) (hv : k.epsV ≤ v) (hv0 : 0 < v)
    (hJ : k.epsJ ≤ k.cap / vv k v) :
    1 / (1 / v + J k a b c d Sm v y) = v - v ^ 2 * Jo k a b c d Sm v y ∧
    (1 - k.cap) * v ≤ v - v ^ 2 * Jo k a b c d Sm v y ∧ v - v ^ 2 * Jo k a b c d Sm v y < v := by
  have hvv : vv k v = v := max_eq_left hv
  obtain ⟨h0, h1⟩ := Jo_bounds k a b c d Sm v y hJ
  rw [hvv] at h1
  set x := Jo k a b c d Sm v y
  have hx0 : 0 < x := lt_of_lt_of_le he h0
  have hvx : v * x ≤ k.cap := by
    have := mul_le_mul_of_nonneg_left h1 hv0.le; rwa [mul_div_cancel₀ _ hv0.ne'] at this
  have hd : 0 < 1 - v * x := by linarith
  refine ⟨?_, ?_, ?_⟩
  · unfold J; rw [hvv]
    field_simp
    ring
  · nlinarith
  · have : 0 < v ^ 2 * x := by positivity
    linarith

/-- **The moment-matched posterior mean** is `Sm + v g_o`: the site's value `Sm + g / J` weighted by `J` against the
predictive's `1 / v`. -/
theorem post_mean (k : C) (a b c d Sm v y : ℝ) (he : 0 < k.epsJ) (hc : k.cap < 1) (hv : k.epsV ≤ v) (hv0 : 0 < v)
    (hJ : k.epsJ ≤ k.cap / vv k v) :
    (Sm / v + J k a b c d Sm v y * (Sm + g k a b c d Sm v y / J k a b c d Sm v y)) /
      (1 / v + J k a b c d Sm v y) = Sm + v * gO k a b c d Sm v y := by
  have hvv : vv k v = v := max_eq_left hv
  obtain ⟨h0, h1⟩ := Jo_bounds k a b c d Sm v y hJ
  rw [hvv] at h1
  have hx0 : 0 < Jo k a b c d Sm v y := lt_of_lt_of_le he h0
  have hvx : v * Jo k a b c d Sm v y ≤ k.cap := by
    have := mul_le_mul_of_nonneg_left h1 hv0.le; rwa [mul_div_cancel₀ _ hv0.ne'] at this
  have hd : 0 < 1 - v * Jo k a b c d Sm v y := by linarith
  unfold g J
  rw [hvv]
  set x := Jo k a b c d Sm v y
  set go := gO k a b c d Sm v y
  have hJ0 : 0 < x / (1 - v * x) := div_pos hx0 hd
  field_simp
  ring

/-- **A correct answer never lowers the evidence's value, a wrong one never raises it**: the score has the sign of
`y - P` (discrimination `a ≥ 0`, upper asymptote `d ≥ c`, the P clip inside `(0, 1/2)`), and `g = g_o J / J_o` keeps
it since `J / J_o > 0`. -/
theorem g_sign (k : C) (a b c d Sm v : ℝ) (ha : 0 ≤ a) (hcd : c ≤ d) (hp0 : 0 < k.epsP) (hp1 : k.epsP < 1 / 2)
    (he : 0 < k.epsJ) (hv : 0 < k.epsV) (hc : k.cap < 1) (hJ : k.epsJ ≤ k.cap / vv k v) :
    0 ≤ g k a b c d Sm v 1 ∧ g k a b c d Sm v 0 ≤ 0 := by
  have hP0 : k.epsP ≤ P k a b c d Sm v := le_max_left _ _
  have hP1 : P k a b c d Sm v ≤ 1 - k.epsP := max_le (by linarith) (min_le_left _ _)
  have hPP : 0 < P k a b c d Sm v * (1 - P k a b c d Sm v) := mul_pos (by linarith) (by linarith)
  have hL0 := sigmoid_pos (a * (Sm - b) / kappa a v)
  have hL1 := sigmoid_lt_one (a * (Sm - b) / kappa a v)
  have hdP : 0 ≤ dPdS a b c d Sm v := by
    unfold dPdS Lg
    have : 0 ≤ a / kappa a v := div_nonneg ha (kappa_pos a v).le
    have : 0 ≤ (d - c) * sigmoid (a * (Sm - b) / kappa a v) * (1 - sigmoid (a * (Sm - b) / kappa a v)) := by
      have := mul_pos hL0 (by linarith : 0 < 1 - sigmoid (a * (Sm - b) / kappa a v))
      have h2 : 0 ≤ d - c := by linarith
      nlinarith
    positivity
  have hratio : ∀ y, 0 < J k a b c d Sm v y / Jo k a b c d Sm v y := fun y =>
    div_pos (J_pos k a b c d Sm v y he hv hc hJ) (lt_of_lt_of_le he (Jo_bounds k a b c d Sm v y hJ).1)
  constructor
  · have : 0 ≤ gO k a b c d Sm v 1 := by
      unfold gO; apply mul_nonneg (div_nonneg (by linarith) hPP.le) hdP
    unfold g; rw [mul_div_assoc]; exact mul_nonneg this (hratio 1).le
  · have : gO k a b c d Sm v 0 ≤ 0 := by
      unfold gO
      apply mul_nonpos_of_nonpos_of_nonneg (div_nonpos_of_nonpos_of_nonneg (by linarith) hPP.le) hdP
    unfold g; rw [mul_div_assoc]; exact mul_nonpos_of_nonpos_of_nonneg this (hratio 0).le

/-! ## Invariants of the predictive and the update -/

/-- The predictive mean is a precision-weighted mean: the prior's mean `mu + W mg` with weight `1 - rho` and the
evidence's value `s / q` with weight `rho = D q / (1 + D q)`. -/
theorem mk_weighted (mu W D mg q s : ℝ) (hD : 0 < D) (hq : 0 < q) :
    mk mu W D mg q s = (1 - D * q / (1 + D * q)) * (mu + W * mg) + D * q / (1 + D * q) * (s / q) := by
  unfold mk
  have : 0 < 1 + D * q := by nlinarith
  field_simp
  ring

theorem rho_mem (D q : ℝ) (hD : 0 ≤ D) (hq : 0 ≤ q) : 0 ≤ D * q / (1 + D * q) ∧ D * q / (1 + D * q) < 1 := by
  have h : 0 < 1 + D * q := by nlinarith
  exact ⟨div_nonneg (mul_nonneg hD hq) h.le, by rw [div_lt_one h]; linarith⟩

/-- **The predictive variance is positive**, and more evidence on the component lowers its residual part. -/
theorem vk_pos (W D vgv q : ℝ) (hD : 0 < D) (hq : 0 ≤ q) (hvg : 0 ≤ vgv) : 0 < vk W D vgv q := by
  unfold vk
  have : 0 < D / (1 + D * q) := div_pos hD (by nlinarith)
  have := mul_nonneg (sq_nonneg ((1 - D * q / (1 + D * q)) * W)) hvg
  linarith

theorem resid_anti (D q q' : ℝ) (hD : 0 ≤ D) (hq : 0 ≤ q) (h : q ≤ q') : D / (1 + D * q') ≤ D / (1 + D * q) :=
  div_le_div_of_nonneg_left hD (by nlinarith) (by nlinarith)

/-- The factor's variance lies in `(0, 1]` (its prior variance is 1). -/
theorem vg_mem {K : ℕ} (W D q : Fin K → ℝ) (hD : ∀ j, 0 ≤ D j) (hq : ∀ j, 0 ≤ q j) :
    0 < vg W D q ∧ vg W D q ≤ 1 := by
  have hs : 0 ≤ ∑ j, q j / (1 + D j * q j) * W j * W j := by
    apply Finset.sum_nonneg; intro j _
    have : 0 ≤ q j / (1 + D j * q j) := div_nonneg (hq j) (by nlinarith [hD j, hq j])
    have := mul_self_nonneg (W j)
    nlinarith
  unfold vg
  exact ⟨one_div_pos.2 (by linarith), by rw [div_le_one (by linarith)]; linarith⟩

/-- **The update never loses precision beyond the decay**: `q' = r q + J ≥ r q`, positive when `J > 0`. -/
theorem update_prec (q s r Jv gv m : ℝ) (hq : 0 ≤ q) (hr : 0 ≤ r) (hJ : 0 < Jv) :
    q * r ≤ (update q s r Jv gv m).1 ∧ 0 < (update q s r Jv gv m).1 := by
  unfold update
  have := mul_nonneg hq hr
  exact ⟨by show q * r ≤ q * r + Jv; linarith, by show 0 < q * r + Jv; linarith⟩

/-- **The lazy read: an answer's prediction ignores the time since the component's last answer.** The decay factor
`r` (the forgetting law's discount for that time) changes the stored evidence after the answer, never the answer's own
predictive mean and variance. With `decay_read` the evidence would be decayed first; with the gap term the predictor
would be offset; both are off in the defaults this file specifies. -/
theorem predictive_ignores_gap {K : ℕ} (k : C) (mu W D q s : Fin K → ℝ) (j : Fin K) (a b c d beta x y r r' : ℝ) :
    (filterStep k mu W D q s j a b c d beta x y r).1 = (filterStep k mu W D q s j a b c d beta x y r').1 := rfl

/-! ## Decaying before the read (studies/models/e3-decay-read in Learning-engineering-research)

With one component the predictive is the Gaussian posterior of the component state under its prior `N(mu, S)`,
`S = W^2 + D`, given evidence `(q, s)`: mean `mu + S (s - mu q) / (1 + S q)` (`mk_one`). Decaying the evidence by
`r` in `[0, 1]` before the read (`decay_read`) replaces `(q, s)` by `(r q, r s)`; when the evidence's value is at or
above the prior mean (`mu q <= s`) the decayed mean is never above the lazy one (`predictive_mean_decay_le`), and at
zero gap (`r = 1`) the two agree (`predictive_mean_decay_one`). -/

/-- The one-component predictive mean, closed form. -/
noncomputable def pmean (mu S q s : ℝ) : ℝ := mu + S * (s - mu * q) / (1 + S * q)

/-- `run_filter`'s predictive mean for one component (`vg` and `mg` at `K = 1`) is the closed form. -/
theorem mk_one (mu W D q s : ℝ) (hD : 0 ≤ D) (hq : 0 ≤ q) :
    mk mu W D ((1 / (1 + q / (1 + D * q) * W * W)) * (W * (s - mu * q) / (1 + D * q))) q s =
      pmean mu (W ^ 2 + D) q s := by
  have h1 : 0 < 1 + D * q := by nlinarith
  have h2 : 0 < 1 + q / (1 + D * q) * W * W := by
    have : 0 ≤ q / (1 + D * q) * W * W := by
      have := div_nonneg hq h1.le
      have := mul_self_nonneg W
      nlinarith
    linarith
  have h3 : 0 < 1 + (W ^ 2 + D) * q := by nlinarith [sq_nonneg W]
  have e1 : 1 + q / (1 + D * q) * W * W = (1 + D * q + q * W * W) / (1 + D * q) := by
    field_simp
  have h4 : 0 < 1 + D * q + q * W * W := by nlinarith [mul_nonneg hq (mul_self_nonneg W)]
  rw [e1]
  unfold mk pmean
  have e2 : 1 + (W ^ 2 + D) * q = 1 + D * q + q * W * W := by ring
  rw [e2]
  field_simp
  ring

theorem predictive_mean_decay_one (mu S q s : ℝ) : pmean mu S (1 * q) (1 * s) = pmean mu S q s := by
  simp

/-- **The decayed forecast's mean is never above the lazy one when the evidence sits at or above the prior mean.** -/
theorem predictive_mean_decay_le (mu S q s r : ℝ) (hS : 0 < S) (hq : 0 ≤ q) (hr0 : 0 ≤ r) (hr1 : r ≤ 1)
    (he : mu * q ≤ s) : pmean mu S (r * q) (r * s) ≤ pmean mu S q s := by
  unfold pmean
  have hA : 0 < 1 + S * (r * q) := by have := mul_nonneg hr0 hq; nlinarith
  have hB : 0 < 1 + S * q := by nlinarith
  have e0 : 0 ≤ s - mu * q := by linarith
  have key : S * (r * s - mu * (r * q)) * (1 + S * q) ≤ S * (s - mu * q) * (1 + S * (r * q)) := by
    have h := mul_nonneg hS.le e0
    have : S * (r * s - mu * (r * q)) * (1 + S * q) - S * (s - mu * q) * (1 + S * (r * q))
        = (S * (s - mu * q)) * (r - 1) := by ring
    nlinarith
  have := (div_le_div_iff₀ hA hB).2 key
  linarith

end LearnerSimSpec.E3
