import LearnerSimSupports.MemoryM1

/-!
# Memory under M1 where the simulator runs: a long half-life, and the theta0 clip

`MemoryM1.joint_change_opposite_signs` needs a gap comparable to the half-life and theta after the labile fall above
both theta0 and the floor. In the release runs the half-life has grown through `space` (rule v7h) to many times the
long gaps, and at the forgetting corner the theta0 clip binds. This file covers those regions.

* R1 (`spaceHalf_*`): the half-life's growth, transcribed (`MemoryM1.spaceHalf`): a success multiplies it by a factor
  in `[1, 1 + SP_G2]`, a failure by SP_FAIL, and it never exceeds HALF_MAX.
* R2 (`joint_trade_small`): when `t / half ≤ ε` for both settings, a joint (floor, half) change moves theta after the
  gap by at most `ε` times the larger distance from theta (after the labile fall) to the floor.
* R3 (`decayTo_clip`, `clip_joint_invariant`): where the clip binds, theta after the gap is theta0, whatever the floor
  and the half-life: both drop out, and the premise of `one_loss_path` holds jointly (with equality) for any change of
  them.
* R4 (`decayTo_below_floor`): when the labile fall leaves theta at or below the floor (clip not binding), the component
  step does nothing: theta after the gap is `theta - G (1 - exp(-t / S))`, again independent of the floor and the
  half-life, and the labile part G is not shrunk by the factor.
-/

namespace MemoryReach

open Real MemoryM1

/-! ## R1. The half-life's growth -/

/-- `space` never leaves the half-life above HALF_MAX. -/
theorem spaceHalf_le_max (spG2 spFail hm half gap : ℝ) (ok : Bool) : spaceHalf spG2 spFail hm half gap ok ≤ hm :=
  min_le_left _ _

/-- The success factor `1 + SP_G2 (1 - R)`, with `R = 1 / (1 + gap / half)`, lies in `[1, 1 + SP_G2]` (SP_G2 ≥ 0,
gap ≥ 0, half > 0). -/
theorem success_factor_bounds {spG2 half gap : ℝ} (hg : 0 ≤ spG2) (hgap : 0 ≤ gap) (hh : 0 < half) :
    1 ≤ 1 + spG2 * (1 - 1 / (1 + gap / half)) ∧ 1 + spG2 * (1 - 1 / (1 + gap / half)) ≤ 1 + spG2 := by
  have hR1 := decay_factor_le_one hgap hh
  have hR0 := (decay_factor_pos hgap hh).le
  constructor <;> nlinarith

/-- **A success never shortens the half-life below HALF_MAX**: from `half ≤ HALF_MAX`, a successful new-day retrieval
leaves it at least `half`. -/
theorem spaceHalf_success_ge {spG2 spFail hm half gap : ℝ} (hg : 0 ≤ spG2) (hgap : 0 ≤ gap) (hh : 0 < half)
    (hmax : half ≤ hm) : half ≤ spaceHalf spG2 spFail hm half gap true := by
  unfold spaceHalf
  simp only [if_true]
  apply le_min hmax
  have := (success_factor_bounds hg hgap hh).1
  nlinarith

/-- **Growth is geometric at most**: a success multiplies the half-life by at most `1 + SP_G2`. -/
theorem spaceHalf_success_le {spG2 spFail hm half gap : ℝ} (hg : 0 ≤ spG2) (hgap : 0 ≤ gap) (hh : 0 < half) :
    spaceHalf spG2 spFail hm half gap true ≤ half * (1 + spG2) := by
  unfold spaceHalf
  simp only [if_true]
  exact (min_le_right _ _).trans (mul_le_mul_of_nonneg_left (success_factor_bounds hg hgap hh).2 hh.le)

/-- A failure multiplies the half-life by SP_FAIL (below HALF_MAX). -/
theorem spaceHalf_failure {spG2 spFail hm half gap : ℝ} (h : half * spFail ≤ hm) :
    spaceHalf spG2 spFail hm half gap false = half * spFail := by
  unfold spaceHalf; simp [min_eq_right h]

/-- After `n` successes from `h0`, each multiplying by at most `1 + SP_G2`, the half-life is at most
`h0 (1 + SP_G2)^n`; so reaching a half-life `H` takes at least `log(H / h0) / log(1 + SP_G2)` successes. -/
theorem half_after_successes (spG2 spFail hm : ℝ) (hg : 0 ≤ spG2) (gaps : ℕ → ℝ) (hgaps : ∀ n, 0 ≤ gaps n)
    (h0 : ℝ) (hh0 : 0 < h0) (hmax : h0 ≤ hm) :
    ∀ n : ℕ, let h := Nat.rec h0 (fun j h => spaceHalf spG2 spFail hm h (gaps j) true) n
      0 < h ∧ h ≤ hm ∧ h ≤ h0 * (1 + spG2) ^ n := by
  intro n
  induction n with
  | zero => simp [hh0, hmax]
  | succ n ih =>
    simp only at ih ⊢
    obtain ⟨hp, hm', hb⟩ := ih
    refine ⟨lt_of_lt_of_le hp (spaceHalf_success_ge hg (hgaps n) hp hm'), spaceHalf_le_max _ _ _ _ _ _, ?_⟩
    calc spaceHalf spG2 spFail hm _ (gaps n) true ≤ _ * (1 + spG2) := spaceHalf_success_le hg (hgaps n) hp
      _ ≤ h0 * (1 + spG2) ^ n * (1 + spG2) := mul_le_mul_of_nonneg_right hb (by linarith)
      _ = h0 * (1 + spG2) ^ (n + 1) := by ring

/-! ## R2. The joint (floor, half) trade when the gap is short against the half-life -/

/-- With `t / half ≤ ε`, theta after the gap is within `ε (θ₁ - F)` of `θ₁`, theta after the labile fall
(`θ₁ ≥ F`). -/
theorem after_near_labile {θ G F S h t ε : ℝ} (ht : 0 ≤ t) (hh : 0 < h) (hε : t / h ≤ ε)
    (habove : F ≤ θ - G * (1 - exp (-t / S))) :
    θ - G * (1 - exp (-t / S)) - ε * (θ - G * (1 - exp (-t / S)) - F) ≤ after θ G F S h t ∧
    after θ G F S h t ≤ θ - G * (1 - exp (-t / S)) := by
  unfold after
  set θ1 := θ - G * (1 - exp (-t / S))
  have hc1 := decay_factor_le_one ht hh
  have hx : 0 ≤ t / h := div_nonneg ht hh.le
  have hpos : 0 < 1 + t / h := by linarith
  -- 1 - 1/(1 + x) = x / (1 + x) ≤ x ≤ ε
  have h1c : 1 - 1 / (1 + t / h) ≤ ε := by
    have : 1 - 1 / (1 + t / h) = (t / h) / (1 + t / h) := by field_simp
    rw [this]
    exact (div_le_self hx (by linarith)).trans hε
  set c := 1 / (1 + t / h)
  have key : F + (θ1 - F) * c = θ1 - (θ1 - F) * (1 - c) := by ring
  have m := mul_le_mul_of_nonneg_left h1c (sub_nonneg.2 habove)
  have n := mul_nonneg (sub_nonneg.2 habove) (sub_nonneg.2 hc1)
  rw [key]
  constructor <;> linarith [mul_comm (θ1 - F) ε]

/-- **R2.** If `t / h ≤ ε` and `t / h' ≤ ε`, and theta after the labile fall is above both floors, a joint change of
(floor, half) from `(F, h)` to `(F', h')` moves theta after the gap by at most `ε (θ₁ - min F F')`. -/
theorem joint_trade_small {θ G F F' S h h' t ε : ℝ} (ht : 0 ≤ t) (hh : 0 < h) (hh' : 0 < h') (hε : t / h ≤ ε)
    (hε' : t / h' ≤ ε) (hF : F ≤ θ - G * (1 - exp (-t / S))) (hF' : F' ≤ θ - G * (1 - exp (-t / S))) :
    |after θ G F' S h' t - after θ G F S h t| ≤ ε * (θ - G * (1 - exp (-t / S)) - min F F') := by
  have a := after_near_labile ht hh hε hF
  have b := after_near_labile ht hh' hε' hF'
  have hε0 : 0 ≤ ε := (div_nonneg ht hh.le).trans hε
  have m1 : ε * (θ - G * (1 - exp (-t / S)) - F) ≤ ε * (θ - G * (1 - exp (-t / S)) - min F F') :=
    mul_le_mul_of_nonneg_left (by linarith [min_le_left F F']) hε0
  have m2 : ε * (θ - G * (1 - exp (-t / S)) - F') ≤ ε * (θ - G * (1 - exp (-t / S)) - min F F') :=
    mul_le_mul_of_nonneg_left (by linarith [min_le_right F F']) hε0
  rw [abs_le]
  constructor <;> linarith [a.1, a.2, b.1, b.2]

/-- The witness of `joint_change_opposite_signs` is outside this region: there `t / h` is 60/25 and 87/25. With
`t / h ≤ 1/10` and theta 1 after the labile fall, the same floor change from 0 to 1/4 moves theta after the gap by at
most 1/10. -/
theorem witness_outside_region : ¬ ((60 : ℝ) / 25 ≤ 1 / 10) ∧
    |after 1 0 (1/4) 1 870 87 - after 1 0 0 1 870 87| ≤ 1 / 10 * (1 - 0 * (1 - exp (-87 / 1)) - min 0 (1/4)) := by
  refine ⟨by norm_num, ?_⟩
  apply joint_trade_small (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  · norm_num
  · norm_num

/-! ## R3 and R4. When the labile fall ends at or below the floor -/

/-- If theta after the labile fall is at or below the floor, the component step does nothing: theta after the gap is
theta after the labile fall, whatever the floor fraction and the half-life. -/
theorem decayTo_below (FF : ℝ) (s : St) (cal dc lp : ℝ) (hG : 0 < s.G)
    (hbelow : (setRet s (min s.ret (m1Ret s cal))).θ ≤ floorOf FF s) :
    (decayTo FF s cal dc lp).θ = (setRet s (min s.ret (m1Ret s cal))).θ := by
  unfold decayTo
  simp only [hG, if_true]
  unfold compDecay
  rw [if_neg]
  rintro ⟨-, h⟩
  exact absurd hbelow (not_le.2 h)

/-- **R3: the clip.** From ret 1, after a gap of `t` days, when the labile fall would pass theta0
(`θ - G (1 - exp(-t/S)) < θ0 ≤ θ`), theta after the gap is theta0, whatever the floor and the half-life. -/
theorem decayTo_clip (FF : ℝ) (s : St) (t : ℝ) (ht : 0 ≤ t) (hG : 0 < s.G) (hret : s.ret = 1) (hS : 1e-9 ≤ s.S)
    (h0 : s.θ0 ≤ s.θ) (hclip : s.θ - s.G * (1 - exp (-t / s.S)) < s.θ0) :
    (decayTo FF s (s.tev + t) s.tev s.tev).θ = s.θ0 := by
  have hm : m1Ret s (s.tev + t) = exp (-t / s.S) := by
    unfold m1Ret
    rw [show s.tev + t - s.tev = t by ring, max_eq_left ht, max_eq_left hS]
  have he1 : exp (-t / s.S) ≤ 1 := by
    rw [exp_le_one_iff]; exact div_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
  have hd : s.G * (exp (-t / s.S) - 1) < 0 := by
    have : s.G * (1 - exp (-t / s.S)) > 0 := by linarith
    linarith
  have hθ1 : (setRet s (min s.ret (m1Ret s (s.tev + t)))).θ = s.θ0 := by
    rw [hm, hret, min_eq_right he1]
    unfold setRet
    simp only [hret, not_le.2 hd, if_false, min_eq_right h0]
    exact max_eq_right (by linarith)
  rw [decayTo_below FF s _ _ _ hG (by rw [hθ1]; exact le_max_left _ _), hθ1]

/-- **R3, jointly.** Where the clip binds, theta after the gap is the same for any floor fraction and any half-life,
so a joint change of them changes no readout of theta after the gap: the premise of `one_loss_path` holds with
equality. -/
theorem clip_joint_invariant (FF FF' : ℝ) (s : St) (half' t : ℝ) (ht : 0 ≤ t) (hG : 0 < s.G) (hret : s.ret = 1)
    (hS : 1e-9 ≤ s.S) (h0 : s.θ0 ≤ s.θ) (hclip : s.θ - s.G * (1 - exp (-t / s.S)) < s.θ0) :
    (decayTo FF' { s with half := half' } (s.tev + t) s.tev s.tev).θ = (decayTo FF s (s.tev + t) s.tev s.tev).θ := by
  rw [decayTo_clip FF s t ht hG hret hS h0 hclip, decayTo_clip FF' { s with half := half' } t ht hG hret hS h0 hclip]

/-- **R4: below the floor, above the clip.** From ret 1, when the labile fall leaves theta at or above theta0 but at
or below the floor, theta after the gap is `θ - G (1 - exp(-t/S))`: the floor and the half-life drop out, and only
S (G9_M1_S1, G9_M1_M) moves it. -/
theorem decayTo_below_floor (FF : ℝ) (s : St) (t : ℝ) (ht : 0 ≤ t) (hG : 0 < s.G) (hret : s.ret = 1)
    (hS : 1e-9 ≤ s.S) (hclip : s.θ0 ≤ s.θ - s.G * (1 - exp (-t / s.S)))
    (hbelow : s.θ - s.G * (1 - exp (-t / s.S)) ≤ floorOf FF s) :
    (decayTo FF s (s.tev + t) s.tev s.tev).θ = s.θ - s.G * (1 - exp (-t / s.S)) := by
  have hm : m1Ret s (s.tev + t) = exp (-t / s.S) := by
    unfold m1Ret
    rw [show s.tev + t - s.tev = t by ring, max_eq_left ht, max_eq_left hS]
  have he1 : exp (-t / s.S) ≤ 1 := by
    rw [exp_le_one_iff]; exact div_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
  have hθ1 : (setRet s (min s.ret (m1Ret s (s.tev + t)))).θ = s.θ - s.G * (1 - exp (-t / s.S)) := by
    rw [hm, hret, min_eq_right he1]
    unfold setRet
    simp only [hret]
    split_ifs with h0
    · have : s.G * (exp (-t / s.S) - 1) = 0 := by
        have : s.G * (exp (-t / s.S) - 1) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hG.le (by linarith)
        linarith
      rw [this, min_eq_left (le_max_right _ _)]
      linarith
    · rw [max_eq_left]
      · ring
      · have : min s.θ s.θ0 ≤ s.θ0 := min_le_right _ _
        linarith
  rw [decayTo_below FF s _ _ _ hG (by rw [hθ1]; exact hbelow), hθ1]

/-- Below the floor the labile part is not shrunk by the component factor: G is left as it was. -/
theorem decayTo_below_keeps_G (FF : ℝ) (s : St) (cal dc lp : ℝ) (hG : 0 < s.G)
    (hbelow : (setRet s (min s.ret (m1Ret s cal))).θ ≤ floorOf FF s) :
    (decayTo FF s cal dc lp).G = s.G := by
  unfold decayTo
  simp only [hG, if_true]
  unfold compDecay
  rw [if_neg]
  · rfl
  rintro ⟨-, h⟩
  exact absurd hbelow (not_le.2 h)

/-- **R4, jointly.** In that region a joint change of (floor fraction, half-life) leaves theta after the gap unchanged,
as long as the labile fall stays at or below both floors. -/
theorem below_floor_joint_invariant (FF FF' : ℝ) (s : St) (half' t : ℝ) (ht : 0 ≤ t) (hG : 0 < s.G)
    (hret : s.ret = 1) (hS : 1e-9 ≤ s.S) (hclip : s.θ0 ≤ s.θ - s.G * (1 - exp (-t / s.S)))
    (hb : s.θ - s.G * (1 - exp (-t / s.S)) ≤ floorOf FF s) (hb' : s.θ - s.G * (1 - exp (-t / s.S)) ≤ floorOf FF' s) :
    (decayTo FF' { s with half := half' } (s.tev + t) s.tev s.tev).θ = (decayTo FF s (s.tev + t) s.tev s.tev).θ := by
  rw [decayTo_below_floor FF s t ht hG hret hS hclip hb,
    decayTo_below_floor FF' { s with half := half' } t ht hG hret hS hclip hb']

/-! ## The two readouts read the labile loss over different intervals

Any G9 event sets ret back to 1 (`_g9_event` calls `_g9_set_ret(..., 1)`; a lesson is a G9 event of kind 2 through
`_g9_study`), which gives back the whole labile loss `G (1 - ret)` when the rise is not capped at the limit
(`event_restores`). So a first answer after a long gap with lessons in between reads the labile loss since the last
lesson, over `t_d` days, while the lesson-free summer reads it over all `t_s` days. -/

/-- **An event gives back the labile loss.** From `ret ≤ 1` with `G ≥ 0`, moving ret to 1 raises theta to the total
`θ + G (1 - ret)`, when that rise fits under the limit. -/
theorem event_restores (s : St) (hG : 0 ≤ s.G) (hr : s.ret ≤ 1) (hcap : s.G * (1 - s.ret) ≤ s.L - s.θ) :
    (setRet s 1).θ = total s := by
  unfold setRet total
  have hd : 0 ≤ s.G * (1 - s.ret) := mul_nonneg hG (by linarith)
  simp only [if_pos hd]
  rw [min_eq_left (hcap.trans (le_max_left _ _))]

/-- `1 - y^n ≤ n (1 - y)` for `y ∈ [0, 1]`. -/
theorem one_sub_pow_le (y : ℝ) (h0 : 0 ≤ y) (h1 : y ≤ 1) : ∀ n : ℕ, 1 - y ^ n ≤ n * (1 - y)
  | 0 => by simp
  | n + 1 => by
    have ih := one_sub_pow_le y h0 h1 n
    have hy : y ^ n ≤ 1 := pow_le_one₀ h0 h1
    have : y ^ n * (1 - y) ≤ 1 - y := by nlinarith [pow_nonneg h0 n]
    push_cast
    rw [pow_succ]
    nlinarith

/-- **The cone.** For any labile part `G ≥ 0` and stability `S > 0`, the labile loss over the lesson-free `t_s` days
is at least that over `t_d ≤ t_s` days and at most `n` times it, when `t_s ≤ n t_d`. -/
theorem labile_cone (G S td ts : ℝ) (n : ℕ) (hG : 0 ≤ G) (hS : 0 < S) (htd : 0 ≤ td) (hts : td ≤ ts)
    (hn : ts ≤ n * td) :
    G * (1 - exp (-td / S)) ≤ G * (1 - exp (-ts / S)) ∧ G * (1 - exp (-ts / S)) ≤ n * (G * (1 - exp (-td / S))) := by
  have e1 : exp (-ts / S) ≤ exp (-td / S) := by
    apply exp_le_exp.2; rw [neg_div, neg_div, neg_le_neg_iff]; exact div_le_div_of_nonneg_right hts hS.le
  have e2 : exp (-td / S) ^ n ≤ exp (-ts / S) := by
    rw [← exp_nat_mul]
    apply exp_le_exp.2
    rw [mul_div_assoc', mul_neg]
    exact div_le_div_of_nonneg_right (by linarith) hS.le
  have y0 : 0 ≤ exp (-td / S) := (exp_pos _).le
  have y1 : exp (-td / S) ≤ 1 := by
    rw [exp_le_one_iff]; exact div_nonpos_of_nonpos_of_nonneg (by linarith) hS.le
  have hb := one_sub_pow_le _ y0 y1 n
  constructor
  · exact mul_le_mul_of_nonneg_left (by linarith) hG
  · have : 1 - exp (-ts / S) ≤ n * (1 - exp (-td / S)) := by linarith
    nlinarith

/-- **One labile parameter cannot set both.** Whatever G and S are, the summer's labile loss `ℓ_s` and the
first-answer pair's `ℓ_d` (lessons between, so `t_d` is the time since the last lesson) satisfy `ℓ_d ≤ ℓ_s ≤ n ℓ_d`.
So targets that ask for a first-answer loss of at least `a` and a summer loss of at most `c < a`, or a first-answer
loss of at most `b` and a summer loss of at least `c' > n b`, are met by no (G, S). -/
theorem one_labile_cannot_set_both (td ts : ℝ) (n : ℕ) (htd : 0 ≤ td) (hts : td ≤ ts) (hn : ts ≤ n * td) :
    (∀ a c : ℝ, c < a → ¬ ∃ G S : ℝ, 0 ≤ G ∧ 0 < S ∧ a ≤ G * (1 - exp (-td / S)) ∧ G * (1 - exp (-ts / S)) ≤ c) ∧
    (∀ b c' : ℝ, n * b < c' →
      ¬ ∃ G S : ℝ, 0 ≤ G ∧ 0 < S ∧ G * (1 - exp (-td / S)) ≤ b ∧ c' ≤ G * (1 - exp (-ts / S))) := by
  constructor
  · rintro a c hca ⟨G, S, hG, hS, ha, hc⟩
    have := (labile_cone G S td ts n hG hS htd hts hn).1
    linarith
  · rintro b c' hbc ⟨G, S, hG, hS, hb, hc⟩
    have := (labile_cone G S td ts n hG hS htd hts hn).2
    have : (n : ℝ) * (G * (1 - exp (-td / S))) ≤ n * b := mul_le_mul_of_nonneg_left hb (Nat.cast_nonneg n)
    linarith

/-- **Synthetic witness.** With the last lesson 9 days before the second answer and a lesson-free 87-day summer
(`n = 10`), a first-answer labile loss at most 0.02 and a summer labile loss at least 0.3 (theta units, synthetic)
are met by no (G, S). -/
theorem labile_witness :
    ¬ ∃ G S : ℝ, 0 ≤ G ∧ 0 < S ∧ G * (1 - exp (-9 / S)) ≤ 0.02 ∧ 0.3 ≤ G * (1 - exp (-87 / S)) :=
  (one_labile_cannot_set_both 9 87 10 (by norm_num) (by norm_num) (by norm_num)).2 0.02 0.3 (by norm_num)

end MemoryReach
