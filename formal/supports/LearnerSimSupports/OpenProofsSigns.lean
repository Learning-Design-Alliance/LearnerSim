import LearnerSimSupports.RivalsRound2

/-!
# Open proofs of 8 December: the sign through the answer, MF's offset in a pooled mean, and age windows

Continues `RivalsRound2`. Transcriptions name LearnerSim's functions; every witness is synthetic. Each result was
checked against the code itself (`formal/supports/tests/test_open_proofs_signs.py`).

* **C, the sign through the answer, exactly.** `answer`'s `p_of` reads theta twice: through `ability` in the
  logit (`1.6 log(θ / 0.6)`, times the item's slope under OBS_2PL) and through `known(θ / L)`. The derivative of the
  answer chance in theta is `kn' (1 − SLIP − q) + (1 − kn) q'` (`answer_hasDerivAt`), and `θ` times it is
  `(1 − kn) (c q (1 − q) − KN_K kn f (q − (1 − SLIP)))` with `f = θ / L` (`theta_mul_deriv`). So a rise in theta
  lowers the answer exactly where `c q (1 − q) < KN_K kn f (q − (1 − SLIP))` (`deriv_neg_iff`); both signs occur at
  the code's constants (`criterion_witnesses`). Whatever the region, a rise in theta can lower the answer by at most
  `(q − (1 − SLIP)) Δkn ≤ SLIP Δkn` (`respond_fall_le`). For a pooled statistic (MF, or the second answer after a
  gap), a column that moves each pair's theta by `ε m_j` changes the statistic at rate `Σ w_j m_j r_j'`
  (`pooled_hasDerivAt`): its sign is the sign of that weighted sum, not of each term.
* **B, MF's offset in a pooled mean.** MF's item offset is the difference of the two items' difficulty terms.
  `short_item` draws each practice item uniformly from the component's pool, from `w.rng`, whatever the learner's
  state (PRAC_SEL 0). Over the pool's pairs the offset sums to zero (`pool_offset_sum_zero`), so a pooled mean of
  contrasts in eta units reads the mean labile loss with no offset (`pooled_mean_offset_free`); a bounded offset
  widens the cone by its bound (`cone_with_bounded_offset`).
* **Ag, age windows.** A belief relaxed at rate `ρ` with a contrast loading `k_t` that changes with age
  (`weekly_beliefs`: `k_far = V8E2_A RHO_SELF`) leaves, at a read time `T`, the contrast with weight
  `Σ (1 − ρ)^(T − 1 − t) k_t` (`relax_closed_form`). With each learner's contrast steady, one constant loading matches
  any age path at one read time (`age_path_one_read_tie`); reading at two times separates a rising loading from every
  constant one (`age_path_two_reads_separate`). Puberty's autonomy gap (`weekly_adolescence`) is positive exactly past
  a learner's onset in an elementary class, where a school-change trigger gives none (`autonomy_gap_pos_iff`,
  `school_trigger_gap_zero`).
-/

namespace OpenProofsSigns

open Real Finset

open DomainMonotone in
/-- The derivative of the logistic. -/
theorem hasDerivAt_logistic (x : ℝ) : HasDerivAt logistic (logistic x * (1 - logistic x)) x := by
  have he : HasDerivAt (fun x => exp (-x)) (exp (-x) * (-1)) x := (hasDerivAt_neg x).exp
  have h1 : HasDerivAt (fun x => 1 + exp (-x)) (exp (-x) * (-1)) x := he.const_add 1
  have hpos : (1 + exp (-x)) ≠ 0 := by positivity
  have h2 := (hasDerivAt_const x (1 : ℝ)).div h1 hpos
  have hl : logistic = fun x => 1 / (1 + exp (-x)) := rfl
  rw [hl]
  convert h2 using 1
  field_simp
  ring

open DomainMonotone in
theorem logistic_lt_one (x : ℝ) : logistic x < 1 := by
  unfold logistic
  rw [div_lt_one (by positivity)]
  linarith [exp_pos (-x)]

open DomainMonotone in
theorem logistic_pos (x : ℝ) : 0 < logistic x := by
  unfold logistic; positivity

/-! ## C. The sign through the answer -/

open DomainMonotone in
/-- The known-state chance `known(θ / L)` (v7d): `logistic (KN_K (θ / L − auto_at))`, USE_KNOWN 1. -/
noncomputable def kn (K a0 L θ : ℝ) : ℝ := logistic (K * (θ / L - a0))

open DomainMonotone in
/-- The answer chance before the known-state mixture: `logistic_resp(eta)` with `eta = c log(θ / 0.6) + e`, where
`c = 1.6` (times the item's slope under OBS_2PL) and `e` holds every term of `p_of`'s eta that does not read theta. -/
noncomputable def qA (c e θ : ℝ) : ℝ := logistic (c * log (θ / 0.6) + e)

/-- `respond(q, kn)` at the learner's theta: the answer chance before notice and `RSP.observed`. -/
noncomputable def answerChance (s K a0 L c e θ : ℝ) : ℝ :=
  RivalsRound2.respond s (qA c e θ) (kn K a0 L θ)

open DomainMonotone in
/-- **The derivative of the answer chance in theta.** -/
theorem answer_hasDerivAt {s K a0 L c e θ : ℝ} (hθ : 0 < θ) (hL : L ≠ 0) :
    HasDerivAt (answerChance s K a0 L c e)
      (K / L * (kn K a0 L θ * (1 - kn K a0 L θ)) * (1 - s - qA c e θ) +
        (1 - kn K a0 L θ) * (c / θ * (qA c e θ * (1 - qA c e θ)))) θ := by
  -- the known state
  have hk_in : HasDerivAt (fun θ => K * (θ / L - a0)) (K * (1 / L)) θ := by
    have := ((hasDerivAt_id θ).div_const L).sub_const a0
    simpa using this.const_mul K
  have hk : HasDerivAt (fun θ => kn K a0 L θ) (kn K a0 L θ * (1 - kn K a0 L θ) * (K * (1 / L))) θ :=
    (hasDerivAt_logistic _).comp θ hk_in
  -- the logit
  have hlog : HasDerivAt (fun θ => log (θ / 0.6)) ((1 / 0.6) / (θ / 0.6)) θ := by
    have h06 : HasDerivAt (fun θ : ℝ => θ / 0.6) (1 / 0.6) θ := by simpa using (hasDerivAt_id θ).div_const 0.6
    exact h06.log (by positivity)
  have hq_in : HasDerivAt (fun θ => c * log (θ / 0.6) + e) (c * ((1 / 0.6) / (θ / 0.6))) θ :=
    (hlog.const_mul c).add_const e
  have hq : HasDerivAt (fun θ => qA c e θ) (qA c e θ * (1 - qA c e θ) * (c * ((1 / 0.6) / (θ / 0.6)))) θ :=
    (hasDerivAt_logistic _).comp θ hq_in
  have hr : HasDerivAt (fun θ => kn K a0 L θ * (1 - s) + (1 - kn K a0 L θ) * qA c e θ)
      (kn K a0 L θ * (1 - kn K a0 L θ) * (K * (1 / L)) * (1 - s) +
        ((-(kn K a0 L θ * (1 - kn K a0 L θ) * (K * (1 / L)))) * qA c e θ +
          (1 - kn K a0 L θ) * (qA c e θ * (1 - qA c e θ) * (c * ((1 / 0.6) / (θ / 0.6)))))) θ :=
    (hk.mul_const (1 - s)).add ((hk.const_sub 1).mul hq)
  have hfun : answerChance s K a0 L c e = fun θ => kn K a0 L θ * (1 - s) + (1 - kn K a0 L θ) * qA c e θ := by
    funext θ; unfold answerChance RivalsRound2.respond; rfl
  rw [hfun]
  convert hr using 1
  field_simp
  ring

/-- **Theta times the derivative**: `(1 − kn) (c q (1 − q) − KN_K kn f (q − (1 − SLIP)))`, `f = θ / L`. -/
theorem theta_mul_deriv {s K L c θ k q : ℝ} (hθ : 0 < θ) (hL : L ≠ 0) :
    θ * (K / L * (k * (1 - k)) * (1 - s - q) + (1 - k) * (c / θ * (q * (1 - q)))) =
      (1 - k) * (c * q * (1 - q) - K * k * (θ / L) * (q - (1 - s))) := by
  field_simp
  ring

/-- **The sign criterion**: with `kn < 1` (always, the known state is a logistic), a rise in theta lowers the answer
exactly where `c q (1 − q) < KN_K kn f (q − (1 − SLIP))`. -/
theorem deriv_neg_iff {s K L c θ k q : ℝ} (hθ : 0 < θ) (hL : L ≠ 0) (hk : k < 1) :
    K / L * (k * (1 - k)) * (1 - s - q) + (1 - k) * (c / θ * (q * (1 - q))) < 0 ↔
      c * q * (1 - q) < K * k * (θ / L) * (q - (1 - s)) := by
  have e := theta_mul_deriv (s := s) (K := K) (c := c) (k := k) (q := q) hθ hL
  have h1k : 0 < 1 - k := by linarith
  constructor
  · intro h
    have : θ * (K / L * (k * (1 - k)) * (1 - s - q) + (1 - k) * (c / θ * (q * (1 - q)))) < 0 :=
      mul_neg_of_pos_of_neg hθ h
    rw [e] at this
    have := (mul_neg_iff.mp this).resolve_right (by intro h'; linarith [h'.1])
    linarith [this.2]
  · intro h
    have h2 : (1 - k) * (c * q * (1 - q) - K * k * (θ / L) * (q - (1 - s))) < 0 :=
      mul_neg_of_pos_of_neg h1k (by linarith)
    rw [← e] at h2
    exact neg_of_mul_neg_right h2 hθ.le

/-- Below `1 − SLIP` the criterion never holds: the answer rises with theta (the region of `respond_mono`). -/
theorem deriv_pos_below_cap {s K c θ L k q : ℝ} (hc : 0 < c) (hK : 0 ≤ K) (hk0 : 0 ≤ k) (hθ : 0 < θ) (hL : 0 < L)
    (hq0 : 0 < q) (hq1 : q < 1) (hcap : q ≤ 1 - s) : K * k * (θ / L) * (q - (1 - s)) < c * q * (1 - q) := by
  have h1 : K * k * (θ / L) * (q - (1 - s)) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (mul_nonneg hK hk0) (div_pos hθ hL).le) (by linarith)
  have h2 : 0 < c * q * (1 - q) := mul_pos (mul_pos hc hq0) (by linarith)
  linarith

/-- **Both signs at the code's constants** (KN_K 12, auto_at .75, SLIP .05, c 1.6), synthetic states. At an answer
chance .99, known-state chance 1/2 and theta at the automation level (f = .75) a rise lowers the answer; at .9 it
raises it. -/
theorem criterion_witnesses :
    (1.6 : ℝ) * 0.99 * (1 - 0.99) < 12 * (1 / 2) * 0.75 * (0.99 - (1 - 0.05)) ∧
      12 * (1 / 2) * 0.75 * ((0.9 : ℝ) - (1 - 0.05)) < 1.6 * 0.9 * (1 - 0.9) := by
  constructor <;> norm_num

/-- **The largest fall a rise in theta can cause**: if the answer chance before the mixture does not fall and the
known state rises, the answer falls by at most `(q − (1 − SLIP)) Δkn`, so at most `SLIP Δkn`. -/
theorem respond_fall_le {s q q' k k' : ℝ} (hq : q ≤ q') (hk : k ≤ k') (hk1 : k' ≤ 1) (hq1 : q ≤ 1) :
    -(s * (k' - k)) ≤ RivalsRound2.respond s q' k' - RivalsRound2.respond s q k := by
  rw [RivalsRound2.respond_diff]
  nlinarith [mul_nonneg (sub_nonneg.2 hk) (by linarith : 0 ≤ 1 - q),
    mul_nonneg (by linarith : 0 ≤ 1 - k') (sub_nonneg.2 hq)]

/-- **A pooled statistic's rate of change.** If pair `j`'s answer chance has derivative `r' j` at `θ j` and a column
moves pair `j`'s theta by `ε m j`, the weighted mean changes at rate `Σ w_j m_j r'_j` at `ε = 0`: a proportional move
has `m_j = θ_j`, an additive one `m_j = 1`. -/
theorem pooled_hasDerivAt {P : Type*} (s : Finset P) (w m θ r' : P → ℝ) (r : P → ℝ → ℝ)
    (hr : ∀ j ∈ s, HasDerivAt (r j) (r' j) (θ j)) :
    HasDerivAt (fun ε => ∑ j ∈ s, w j * r j (θ j + ε * m j)) (∑ j ∈ s, w j * (m j * r' j)) 0 := by
  apply HasDerivAt.sum
  intro j hj
  have hin : HasDerivAt (fun ε : ℝ => θ j + ε * m j) (m j) 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).mul_const (m j)).const_add (θ j)
  have hc : HasDerivAt (fun ε => r j (θ j + ε * m j)) (r' j * m j) 0 := by
    have h0 : θ j + 0 * m j = θ j := by ring
    have := hr j hj
    rw [← h0] at this
    exact this.comp 0 hin
  have := hc.const_mul (w j)
  convert this using 1
  ring

/-! ## B. MF's offset in a pooled mean -/

/-- **Over a pool's pairs the difficulty offset sums to zero**: with both items drawn uniformly from the same pool
(`short_item`, PRAC_SEL 0), `Σ_i Σ_j (δ_i − δ_j) = 0`. -/
theorem pool_offset_sum_zero {N : ℕ} (δ : Fin N → ℝ) : ∑ i, ∑ j, (δ i - δ j) = 0 := by
  simp only [Finset.sum_sub_distrib]
  rw [Finset.sum_comm]
  ring

/-- **A pooled mean of contrasts reads the mean loss with no offset** when the weighted offsets sum to zero: each
contrast is `ω_j − a ℓ_j` (eta units); then `Σ w ℓ = −(Σ w MF) / a`. -/
theorem pooled_mean_offset_free {P : Type*} (s : Finset P) (w ω ℓ : P → ℝ) {a : ℝ} (ha : 0 < a)
    (h0 : ∑ j ∈ s, w j * ω j = 0) :
    ∑ j ∈ s, w j * ℓ j = -(∑ j ∈ s, w j * (ω j - a * ℓ j)) / a := by
  have e : ∑ j ∈ s, w j * (ω j - a * ℓ j) = ∑ j ∈ s, w j * ω j - a * ∑ j ∈ s, w j * ℓ j := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [e, h0]
  field_simp

/-- **A bounded offset widens the cone by its bound.** If `MF = ω − a ℓ_d` with `|ω| ≤ b`, the summer's labile loss
lies in `[(−b − MF) / a, n (b − MF) / a]`. -/
theorem cone_with_bounded_offset (G S td ts ω a MF b : ℝ) (n : ℕ) (hG : 0 ≤ G) (hS : 0 < S) (htd : 0 ≤ td)
    (hts : td ≤ ts) (hn : ts ≤ n * td) (ha : 0 < a) (hb : |ω| ≤ b)
    (hMF : MF = ω - a * (G * (1 - exp (-td / S)))) :
    (-b - MF) / a ≤ G * (1 - exp (-ts / S)) ∧ G * (1 - exp (-ts / S)) ≤ n * ((b - MF) / a) := by
  have c := RivalsRound2.cone_with_offset G S td ts ω a MF n hG hS htd hts hn ha hMF
  have hω := abs_le.mp hb
  have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  constructor
  · have : (-b - MF) / a ≤ (ω - MF) / a := div_le_div_of_nonneg_right (by linarith) ha.le
    linarith [c.1]
  · have : (ω - MF) / a ≤ (b - MF) / a := div_le_div_of_nonneg_right (by linarith) ha.le
    linarith [c.2, mul_le_mul_of_nonneg_left this hn0]

/-! ## Ag. Age windows -/

/-- A belief relaxed at rate `ρ` toward its input `x_t` and pushed by `−k_t c_t` each week (`weekly_beliefs`:
`beta += RHO_SELF (s target − beta) − s (k_far (other − own) − k_near (near − own))`). -/
def relax (ρ : ℝ) (β0 : ℝ) (x k c : ℕ → ℝ) : ℕ → ℝ
  | 0 => β0
  | t + 1 => (1 - ρ) * relax ρ β0 x k c t + ρ * x t - k t * c t

/-- **Closed form.** -/
theorem relax_closed_form (ρ β0 : ℝ) (x k c : ℕ → ℝ) (T : ℕ) :
    relax ρ β0 x k c T =
      (1 - ρ) ^ T * β0 + ∑ t ∈ range T, (1 - ρ) ^ (T - 1 - t) * (ρ * x t - k t * c t) := by
  induction T with
  | zero => simp [relax]
  | succ T ih =>
    rw [relax, ih, Finset.sum_range_succ, mul_add, Finset.mul_sum]
    have : ∀ t ∈ range T, (1 - ρ) * ((1 - ρ) ^ (T - 1 - t) * (ρ * x t - k t * c t)) =
        (1 - ρ) ^ (T + 1 - 1 - t) * (ρ * x t - k t * c t) := by
      intro t ht
      have htT : t < T := Finset.mem_range.mp ht
      have : T + 1 - 1 - t = (T - 1 - t) + 1 := by omega
      rw [this, pow_succ]; ring
    rw [Finset.sum_congr rfl this]
    have h0 : T + 1 - 1 - T = 0 := by omega
    rw [h0, pow_zero, pow_succ]
    ring

/-- **One read time ties**: with the learner's contrast steady (`c_t = c`), the constant loading
`k* = Σ (1 − ρ)^(T − 1 − t) k_t / Σ (1 − ρ)^(T − 1 − t)` gives the same belief at `T` as the age path `k_t`. -/
theorem age_path_one_read_tie (ρ β0 cc : ℝ) (x k : ℕ → ℝ) (T : ℕ)
    (hW : ∑ t ∈ range T, (1 - ρ) ^ (T - 1 - t) ≠ 0) :
    relax ρ β0 x (fun _ => (∑ t ∈ range T, (1 - ρ) ^ (T - 1 - t) * k t) / ∑ t ∈ range T, (1 - ρ) ^ (T - 1 - t))
        (fun _ => cc) T = relax ρ β0 x k (fun _ => cc) T := by
  rw [relax_closed_form, relax_closed_form]
  congr 1
  simp only [mul_sub, Finset.sum_sub_distrib]
  congr 1
  set W := ∑ t ∈ range T, (1 - ρ) ^ (T - 1 - t)
  set S := ∑ t ∈ range T, (1 - ρ) ^ (T - 1 - t) * k t
  have lhs : ∑ t ∈ range T, (1 - ρ) ^ (T - 1 - t) * (S / W * cc) = S / W * cc * W := by
    rw [← Finset.sum_mul]; ring
  have rhs : ∑ t ∈ range T, (1 - ρ) ^ (T - 1 - t) * (k t * cc) = S * cc := by
    rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun t _ => by ring
  rw [lhs, rhs]
  field_simp

/-- **Two read times separate a rising loading from every constant one.** Two weeks `0, 1`, no relaxation term
for the input (`x = 0`), `ρ` in `(0, 1)`, a steady non-zero contrast: a loading that rises (`k₀ < k₁`) and a constant
one cannot give the same belief after one week and after two. -/
theorem age_path_two_reads_separate {ρ β0 cc k0 k1 kc : ℝ} (hcc : cc ≠ 0) (hk : k0 < k1)
    (h1 : relax ρ β0 (fun _ => 0) (fun t => if t = 0 then k0 else k1) (fun _ => cc) 1 =
      relax ρ β0 (fun _ => 0) (fun _ => kc) (fun _ => cc) 1)
    (h2 : relax ρ β0 (fun _ => 0) (fun t => if t = 0 then k0 else k1) (fun _ => cc) 2 =
      relax ρ β0 (fun _ => 0) (fun _ => kc) (fun _ => cc) 2) : False := by
  have r1 : ∀ k : ℕ → ℝ, relax ρ β0 (fun _ => 0) k (fun _ => cc) 1 = (1 - ρ) * β0 + ρ * 0 - k 0 * cc :=
    fun k => rfl
  have r2 : ∀ k : ℕ → ℝ, relax ρ β0 (fun _ => 0) k (fun _ => cc) 2 =
      (1 - ρ) * relax ρ β0 (fun _ => 0) k (fun _ => cc) 1 + ρ * 0 - k 1 * cc := fun k => rfl
  rw [r2, r2, h1] at h2
  rw [r1, r1] at h1
  have a0 : (if (0 : ℕ) = 0 then k0 else k1) = k0 := if_pos rfl
  have a1 : (if (1 : ℕ) = 0 then k0 else k1) = k1 := if_neg Nat.one_ne_zero
  simp only [if_true] at h1
  simp only [a1] at h2
  have e0 : (k0 - kc) * cc = 0 := by linarith
  have e1 : (k1 - kc) * cc = 0 := by linarith
  have := (mul_eq_zero.mp e0).resolve_right hcc
  have := (mul_eq_zero.mp e1).resolve_right hcc
  linarith

/-- `weekly_adolescence`'s autonomy gap `max(0, AUT_NEED0 + AUT_P p − offer)` at AUT_NEED0 0, AUT_P 1. -/
noncomputable def autGap (p offer : ℝ) : ℝ := max 0 (p - offer)

open DomainMonotone in
/-- **Puberty's gap is positive exactly past onset in an elementary class**: with `p = logistic((age − onset) / w)`
(`puberty`) and the elementary offer AUT_ELEM = 1/2, the gap is positive iff `age > onset`. -/
theorem autonomy_gap_pos_iff {age onset wd : ℝ} (hw : 0 < wd) :
    0 < autGap (logistic ((age - onset) / wd)) (1 / 2) ↔ onset < age := by
  unfold autGap
  rw [lt_max_iff]
  simp only [lt_self_iff_false, false_or, sub_pos]
  have h0 : logistic 0 = 1 / 2 := by unfold logistic; norm_num
  constructor
  · intro h
    by_contra hle
    push_neg at hle
    have : (age - onset) / wd ≤ 0 := div_nonpos_of_nonpos_of_nonneg (by linarith) hw.le
    have := logistic_strictMono.monotone this
    linarith
  · intro h
    have : 0 < (age - onset) / wd := div_pos (by linarith) hw
    have := logistic_strictMono this
    linarith

/-- **A school-change trigger gives no gap before the move**: the rival's need is 0 in an elementary class (offer
1/2), so its gap is 0, at every age. -/
theorem school_trigger_gap_zero : autGap 0 (1 / 2) = 0 := by
  unfold autGap; norm_num

end OpenProofsSigns
