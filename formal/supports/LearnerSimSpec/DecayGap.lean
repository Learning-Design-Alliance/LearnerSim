import LearnerSimSpec.Memory
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# A constant log gap across delays means equal decay rates (memory and forgetting)

Two learners' recall is followed across several delays. Under a decay law of the exponential or the power family, the
gap between their log recall is the same at every delay **exactly when their decay rates are equal**; the gap is then
the difference of their starting levels. So a gap that stays constant from minutes to weeks shows a difference in
starting level, not in decay rate. Two distinct delays are enough: if the gap agrees at two of them, the rates are
equal, and with equal rates it agrees at all of them.

The general statements are on the two families (`expR`, `powR`), each with its starting level `a` and rate `k`. The
spec instances are on the 1.1.0 memory definitions (`Memory.lean`), with every constant a symbol:

- the labile term `G ret` (`_g9_m1_ret`: `ret = exp(-(cal - tev) / S)`, an exponential law with rate `1 / S`):
  `labile_gap_two_iff`, the gap is constant across delays since each learner's last event exactly when their
  stabilities `S` are equal;
- the durable excess over the floor after one `decay_to` step from the last practice (`compStep` with `t_prev = 0`:
  `(theta - floor) / (1 + t / half)`, a hyperbolic law with rate `1 / half`): `durable_gap_two_iff`, the gap is
  constant exactly when the half-lives are equal. Above the floor several calls are one (`Memory.decayTo_split`).

These are statements about each forgetting term, not about the answer chance, which reads theta through the
observation model (`Observation.lean`). Queued from the memory work (11 Dec 2026): a corrected error that leaves a
constant log gap in recall across delays says the corrected item starts lower, not that it decays faster.
-/

namespace LearnerSimSpec.DecayGap

open Real LearnerSimSpec.Memory

/-! ## An affine gap -/

/-- An affine gap `A - r d` takes one value at two distinct delays exactly when its slope `r` is zero. -/
theorem affine_two_iff (A r : ℝ) {d₁ d₂ : ℝ} (hne : d₁ ≠ d₂) : A - r * d₁ = A - r * d₂ ↔ r = 0 := by
  constructor
  · intro h
    have h' : r * (d₁ - d₂) = 0 := by linear_combination -h
    rcases mul_eq_zero.mp h' with h0 | h0
    · exact h0
    · exact absurd (sub_eq_zero.mp h0) hne
  · intro h
    rw [h]
    ring

/-! ## The exponential family -/

/-- Recall `a exp(-k t)`: starting level `a`, decay rate `k`, delay `t`. -/
noncomputable def expR (a k t : ℝ) : ℝ := a * exp (-(k * t))

theorem log_expR {a : ℝ} (ha : 0 < a) (k t : ℝ) : log (expR a k t) = log a - k * t := by
  unfold expR
  rw [log_mul ha.ne' (exp_pos _).ne', log_exp]
  ring

/-- The log gap of two exponential laws is affine in the delay, with slope the difference of the rates. -/
theorem expR_gap {a₁ a₂ : ℝ} (h₁ : 0 < a₁) (h₂ : 0 < a₂) (k₁ k₂ t : ℝ) :
    log (expR a₁ k₁ t) - log (expR a₂ k₂ t) = (log a₁ - log a₂) - (k₁ - k₂) * t := by
  rw [log_expR h₁, log_expR h₂]
  ring

/-- Exponential laws: the log gap agrees at two distinct delays exactly when the decay rates are equal. -/
theorem expR_gap_two_iff {a₁ a₂ : ℝ} (h₁ : 0 < a₁) (h₂ : 0 < a₂) (k₁ k₂ : ℝ) {t₁ t₂ : ℝ} (hne : t₁ ≠ t₂) :
    log (expR a₁ k₁ t₁) - log (expR a₂ k₂ t₁) = log (expR a₁ k₁ t₂) - log (expR a₂ k₂ t₂) ↔ k₁ = k₂ := by
  rw [expR_gap h₁ h₂, expR_gap h₁ h₂, affine_two_iff _ _ hne, sub_eq_zero]

/-- Exponential laws: the log gap is the same at every delay exactly when the decay rates are equal. -/
theorem expR_gap_const_iff {a₁ a₂ : ℝ} (h₁ : 0 < a₁) (h₂ : 0 < a₂) (k₁ k₂ : ℝ) :
    (∀ t, 0 ≤ t → log (expR a₁ k₁ t) - log (expR a₂ k₂ t) = log (expR a₁ k₁ 0) - log (expR a₂ k₂ 0))
      ↔ k₁ = k₂ := by
  constructor
  · intro h
    exact (expR_gap_two_iff h₁ h₂ k₁ k₂ one_ne_zero).mp (h 1 zero_le_one)
  · intro h t _
    rw [expR_gap h₁ h₂, expR_gap h₁ h₂, h, sub_self, zero_mul, zero_mul]

/-- With equal rates the gap is the starting-level difference, `log (a₁ / a₂)`, at every delay. -/
theorem expR_gap_level {a₁ a₂ : ℝ} (h₁ : 0 < a₁) (h₂ : 0 < a₂) {k₁ k₂ : ℝ} (h : k₁ = k₂) (t : ℝ) :
    log (expR a₁ k₁ t) - log (expR a₂ k₂ t) = log (a₁ / a₂) := by
  rw [expR_gap h₁ h₂, h, sub_self, zero_mul, sub_zero, log_div h₁.ne' h₂.ne']

/-! ## The power family -/

/-- Recall `a (1 + t / h)^(-k)`: starting level `a`, decay rate `k`, time scale `h`, delay `t`. -/
noncomputable def powR (h a k t : ℝ) : ℝ := a * (1 + t / h) ^ (-k)

theorem one_add_div_pos {h t : ℝ} (hh : 0 < h) (ht : 0 ≤ t) : 0 < 1 + t / h := by
  have := div_nonneg ht hh.le
  linarith

theorem log_powR {h a : ℝ} (hh : 0 < h) (ha : 0 < a) (k : ℝ) {t : ℝ} (ht : 0 ≤ t) :
    log (powR h a k t) = log a - k * log (1 + t / h) := by
  have hb := one_add_div_pos hh ht
  unfold powR
  rw [log_mul ha.ne' (rpow_pos_of_pos hb _).ne', log_rpow hb]
  ring

/-- Distinct delays give distinct `log (1 + t / h)`. -/
theorem log_one_add_div_ne {h t₁ t₂ : ℝ} (hh : 0 < h) (ht₁ : 0 ≤ t₁) (ht₂ : 0 ≤ t₂) (hne : t₁ ≠ t₂) :
    log (1 + t₁ / h) ≠ log (1 + t₂ / h) := by
  intro he
  have e := log_injOn_pos (Set.mem_Ioi.mpr (one_add_div_pos hh ht₁)) (Set.mem_Ioi.mpr (one_add_div_pos hh ht₂)) he
  have e' : t₁ / h = t₂ / h := by linarith
  exact hne ((div_left_inj' hh.ne').mp e')

/-- Power laws on one time scale: the log gap agrees at two distinct delays exactly when the decay rates are equal. -/
theorem powR_gap_two_iff {h a₁ a₂ : ℝ} (hh : 0 < h) (h₁ : 0 < a₁) (h₂ : 0 < a₂) (k₁ k₂ : ℝ) {t₁ t₂ : ℝ}
    (ht₁ : 0 ≤ t₁) (ht₂ : 0 ≤ t₂) (hne : t₁ ≠ t₂) :
    log (powR h a₁ k₁ t₁) - log (powR h a₂ k₂ t₁) = log (powR h a₁ k₁ t₂) - log (powR h a₂ k₂ t₂) ↔ k₁ = k₂ := by
  rw [log_powR hh h₁ _ ht₁, log_powR hh h₂ _ ht₁, log_powR hh h₁ _ ht₂, log_powR hh h₂ _ ht₂]
  have e : ∀ x : ℝ, log a₁ - k₁ * x - (log a₂ - k₂ * x) = (log a₁ - log a₂) - (k₁ - k₂) * x := fun x => by ring
  rw [e, e, affine_two_iff _ _ (log_one_add_div_ne hh ht₁ ht₂ hne), sub_eq_zero]

/-- Power laws: with equal rates the gap is the starting-level difference at every delay. -/
theorem powR_gap_level {h a₁ a₂ : ℝ} (hh : 0 < h) (h₁ : 0 < a₁) (h₂ : 0 < a₂) {k₁ k₂ : ℝ} (hk : k₁ = k₂) {t : ℝ}
    (ht : 0 ≤ t) : log (powR h a₁ k₁ t) - log (powR h a₂ k₂ t) = log (a₁ / a₂) := by
  rw [log_powR hh h₁ _ ht, log_powR hh h₂ _ ht, hk, log_div h₁.ne' h₂.ne']
  ring

/-- Hyperbolic laws `E / (1 + t / h)` with rate `1 / h`: the log gap agrees at two distinct delays exactly when the
time scales (so the rates) are equal. -/
theorem hyp_gap_two_iff {E₁ E₂ h₁ h₂ t₁ t₂ : ℝ} (hE₁ : 0 < E₁) (hE₂ : 0 < E₂) (hh₁ : 0 < h₁) (hh₂ : 0 < h₂)
    (ht₁ : 0 ≤ t₁) (ht₂ : 0 ≤ t₂) (hne : t₁ ≠ t₂) :
    log (E₁ / (1 + t₁ / h₁)) - log (E₂ / (1 + t₁ / h₂)) = log (E₁ / (1 + t₂ / h₁)) - log (E₂ / (1 + t₂ / h₂))
      ↔ h₁ = h₂ := by
  have p11 := one_add_div_pos hh₁ ht₁
  have p21 := one_add_div_pos hh₂ ht₁
  have p12 := one_add_div_pos hh₁ ht₂
  have p22 := one_add_div_pos hh₂ ht₂
  rw [log_div hE₁.ne' p11.ne', log_div hE₂.ne' p21.ne', log_div hE₁.ne' p12.ne', log_div hE₂.ne' p22.ne']
  constructor
  · intro he
    have hl : log ((1 + t₁ / h₁) * (1 + t₂ / h₂)) = log ((1 + t₂ / h₁) * (1 + t₁ / h₂)) := by
      rw [log_mul p11.ne' p22.ne', log_mul p12.ne' p21.ne']
      linarith
    have hm := log_injOn_pos (Set.mem_Ioi.mpr (mul_pos p11 p22)) (Set.mem_Ioi.mpr (mul_pos p12 p21)) hl
    have h0 : (t₁ - t₂) * (1 / h₁ - 1 / h₂) = 0 := by linear_combination hm
    rcases mul_eq_zero.mp h0 with h0 | h0
    · exact absurd (sub_eq_zero.mp h0) hne
    · have h3 := sub_eq_zero.mp h0
      rwa [one_div, one_div, inv_inj] at h3
  · intro he
    rw [he]
    ring

/-! ## The spec instances (`Memory.lean`, spec of version 1.1.0) -/

/-- `_g9_m1_ret` a delay `d ≥ 0` after the last event, with the guard below the stability: `log ret = -d / S`. -/
theorem log_ret_at (c : C) (s : St) {d : ℝ} (hd : 0 ≤ d) (hS : c.eps ≤ s.S) :
    log (ret c s (s.tev + d)) = -(1 / s.S) * d := by
  have e1 : s.tev + d - s.tev = d := by ring
  unfold ret
  rw [e1, max_eq_left hd, max_eq_left hS, log_exp]
  ring

/-- The labile term `G ret`: its log is `log G - d / S`, the exponential law with level `G` and rate `1 / S`. -/
theorem log_labile (c : C) (s : St) {d : ℝ} (hd : 0 ≤ d) (hS : c.eps ≤ s.S) (hG : 0 < s.G) :
    log (s.G * ret c s (s.tev + d)) = log s.G - (1 / s.S) * d := by
  rw [log_mul hG.ne' (ret_pos c s _).ne', log_ret_at c s hd hS]
  ring

/-- **The labile term.** Two learners (or two components), each read a delay `d` after its last event: the gap in
log `G ret` agrees at two distinct delays exactly when their stabilities are equal, and is then `log (G₁ / G₂)`. -/
theorem labile_gap_two_iff (c : C) (s₁ s₂ : St) (hS₁ : c.eps ≤ s₁.S) (hS₂ : c.eps ≤ s₂.S)
    (hG₁ : 0 < s₁.G) (hG₂ : 0 < s₂.G) {d₁ d₂ : ℝ} (hd₁ : 0 ≤ d₁) (hd₂ : 0 ≤ d₂) (hne : d₁ ≠ d₂) :
    log (s₁.G * ret c s₁ (s₁.tev + d₁)) - log (s₂.G * ret c s₂ (s₂.tev + d₁))
        = log (s₁.G * ret c s₁ (s₁.tev + d₂)) - log (s₂.G * ret c s₂ (s₂.tev + d₂))
      ↔ s₁.S = s₂.S := by
  have e : ∀ d, 0 ≤ d → log (s₁.G * ret c s₁ (s₁.tev + d)) - log (s₂.G * ret c s₂ (s₂.tev + d))
      = (log s₁.G - log s₂.G) - (1 / s₁.S - 1 / s₂.S) * d := fun d hd => by
    rw [log_labile c s₁ hd hS₁ hG₁, log_labile c s₂ hd hS₂ hG₂]
    ring
  rw [e d₁ hd₁, e d₂ hd₂, affine_two_iff _ _ hne, sub_eq_zero, one_div, one_div, inv_inj]

/-- With equal stabilities the labile gap is the starting-level difference `log (G₁ / G₂)` at every delay. -/
theorem labile_gap_level (c : C) (s₁ s₂ : St) (hS₁ : c.eps ≤ s₁.S) (hS₂ : c.eps ≤ s₂.S) (hG₁ : 0 < s₁.G)
    (hG₂ : 0 < s₂.G) (hS : s₁.S = s₂.S) {d : ℝ} (hd : 0 ≤ d) :
    log (s₁.G * ret c s₁ (s₁.tev + d)) - log (s₂.G * ret c s₂ (s₂.tev + d)) = log (s₁.G / s₂.G) := by
  rw [log_labile c s₁ hd hS₁ hG₁, log_labile c s₂ hd hS₂ hG₂, hS, log_div hG₁.ne' hG₂.ne']
  ring

/-- `decay_to`'s component step from the last practice (`t_prev = 0`), above the floor: the excess over the floor is
`(theta - floor) / (1 + t / half)`. -/
theorem compStep_excess (c : C) (s : St) (hp : 0 ≤ s.lastPrac) (hf : floorOf c s < s.θ) (t : ℝ) :
    (compStep c s 0 t).θ - floorOf c s = (s.θ - floorOf c s) / (1 + t / s.half) := by
  unfold compStep
  split_ifs with h
  · show floorOf c s + (s.θ - floorOf c s) * factor 0 t s.half - floorOf c s = _
    unfold factor
    ring
  · exact absurd ⟨hp, hf⟩ h

/-- **The durable excess.** Two practised components above their floors, each a delay `t` after its last practice:
the gap in log excess over the floor agrees at two distinct delays exactly when their half-lives are equal. -/
theorem durable_gap_two_iff (c : C) (s₁ s₂ : St) (hp₁ : 0 ≤ s₁.lastPrac) (hp₂ : 0 ≤ s₂.lastPrac)
    (hf₁ : floorOf c s₁ < s₁.θ) (hf₂ : floorOf c s₂ < s₂.θ) (hh₁ : 0 < s₁.half) (hh₂ : 0 < s₂.half)
    {t₁ t₂ : ℝ} (ht₁ : 0 ≤ t₁) (ht₂ : 0 ≤ t₂) (hne : t₁ ≠ t₂) :
    log ((compStep c s₁ 0 t₁).θ - floorOf c s₁) - log ((compStep c s₂ 0 t₁).θ - floorOf c s₂)
        = log ((compStep c s₁ 0 t₂).θ - floorOf c s₁) - log ((compStep c s₂ 0 t₂).θ - floorOf c s₂)
      ↔ s₁.half = s₂.half := by
  rw [compStep_excess c s₁ hp₁ hf₁, compStep_excess c s₂ hp₂ hf₂, compStep_excess c s₁ hp₁ hf₁,
    compStep_excess c s₂ hp₂ hf₂]
  exact hyp_gap_two_iff (by linarith) (by linarith) hh₁ hh₂ ht₁ ht₂ hne

end LearnerSimSpec.DecayGap
