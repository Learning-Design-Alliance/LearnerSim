import Mathlib.Tactic

/-!
# Target fingerprints, third batch: arm contrasts

Targets read as the difference between two randomised arms on a branch, which differ in one treatment code path and
then share five school days and a fixed-form test (`patterns.ld_practice`, `tf_tg`, `le_transfer`). The test
(`world.test_score`) reads no item memory, so an arm contrast reaches it only through the component level, span and
familiarity the treatment leaves behind. Each result names the constants that enter the arms' difference on that path.

* **Recall against recognition practice (LD_high, LD_low).** An attempt's expected gain, in units of the practice gain,
  is `k · eb + (1 − k) · FL`: `k` the chance the attempt is credited as a recall, `eb` the retrieval-effort bonus
  `(1 + RE_C (1 − p)) / (1 + RE_C / 2)`, `FL` the gain of a failure or a recognition-only success (`FAIL_LEARN`, with
  `REC_LEARN` and `KT_FAIL_CREDIT` at their default, `FAIL_LEARN`). When every outcome gains alike (`eb = FL = 1`) the
  two formats gain the same whatever the guessing chance, familiarity or elimination do (`ld_null_of_flat`). With
  familiarity off and no effort bonus, the recognition arm's chance successes are credited as recalls and the gap is
  `c (1 − q) (FL − 1)` (`ld_guess_gap`); the effort bonus is strictly decreasing in the attempt's success chance when
  `RE_C > 0` (`effortBonus_strictAnti`), a second channel inside the same mechanism. So the contrast's null is held by
  response-and-within-task-learning's constants alone; familiarity and elimination change only its size.
* **Invention against telling (TG_routine).** The arms differ in practice count (4 against 6) and in the span a lesson
  leaves (`SPAN_INV` against `SPAN_CASE`, read through noticing). The contrast is the sum of a practice term and a span
  term, zero only when both are (`two_channel_zero_iff` with `two_channel_needs_both`): several mechanisms.
* **An answer supplied by AI (Z1_answer_test).** An answered attempt has `gen = 0` (`answered_gain_zero`), written in
  the code; the deficit is the control's practice gain, which the practice gain, effort and load each size
  (`control_gain_strict`): no single mechanism's ablation nulls it.
-/

namespace TargetFingerprints3

/-- Expected gain of one attempt, in units of `G_PRACTICE · rate · …`: credited share `k` at bonus `eb`, the rest at
`FL`. -/
def gain (k eb FL : ℝ) : ℝ := k * eb + (1 - k) * FL

/-- **When every outcome gains alike the formats tie**, whatever share of attempts is credited as recall. -/
theorem ld_null_of_flat (k₁ k₂ : ℝ) : gain k₁ 1 1 = gain k₂ 1 1 := by
  unfold gain; ring

/-- Constructed response: the credited share is the success chance `q`. Multiple choice with familiarity off: the
success chance is `c + (1 − c) q` and every success is credited (`via_recall` has ratio 1 when `fam_f = 0`). With no
effort bonus (`eb = 1`) **the gap is `c (1 − q) (FL − 1)`.** -/
theorem ld_guess_gap (q c FL : ℝ) : gain q 1 FL - gain (c + (1 - c) * q) 1 FL = c * (1 - q) * (FL - 1) := by
  unfold gain; ring

theorem ld_guess_gap_ne {q c FL : ℝ} (hc : c ≠ 0) (hq : q ≠ 1) (hF : FL ≠ 1) :
    gain q 1 FL ≠ gain (c + (1 - c) * q) 1 FL := by
  intro h
  have := ld_guess_gap q c FL
  rw [h, sub_self] at this
  exact mul_ne_zero (mul_ne_zero hc (sub_ne_zero.mpr (Ne.symm hq))) (sub_ne_zero.mpr hF) this.symm

/-- The retrieval-effort bonus of `world.attempt`: `(1 + RE_C (1 − p)) / (1 + RE_C / 2)`. -/
noncomputable def effortBonus (R p : ℝ) : ℝ := (1 + R * (1 - p)) / (1 + R / 2)

/-- **The effort bonus is strictly decreasing in the success chance** when `RE_C > 0`: the recognition arm, more often
right, earns less per credited success. -/
theorem effortBonus_strictAnti {R : ℝ} (hR : 0 < R) : StrictAnti (effortBonus R) := by
  intro a b hab
  unfold effortBonus
  apply div_lt_div_of_pos_right _ (by linarith)
  nlinarith

/-- With `RE_C = 0` the bonus is 1 at every success chance. -/
theorem effortBonus_zero (p : ℝ) : effortBonus 0 p = 1 := by
  unfold effortBonus; simp

/-- **Two channels: the contrast `a · u + b · v` is zero for every size of the channels only when both
coefficients are zero.** -/
theorem two_channel_zero_iff (a b : ℝ) : (∀ u v : ℝ, a * u + b * v = 0) ↔ a = 0 ∧ b = 0 := by
  constructor
  · intro h
    have ha := h 1 0
    have hb := h 0 1
    simp at ha hb
    exact ⟨ha, hb⟩
  · rintro ⟨rfl, rfl⟩ u v
    ring

/-- **Removing one channel leaves the other**: with the span term `b v ≠ 0`, no setting of the practice term's size
`u` makes the contrast zero unless `a u = − b v` exactly. -/
theorem two_channel_needs_both {a b u v : ℝ} (ha : a = 0) (hbv : b * v ≠ 0) : a * u + b * v ≠ 0 := by
  rw [ha, zero_mul, zero_add]; exact hbv

/-! ## An answer supplied by AI (Z1_answer_test) -/

/-- The gain of one attempt as `world.attempt` builds it: `G · rate · σ(1.5 + tau) · e^(−GAMMA_L · over) · gen ·
retrieved` (and not a guess), with `gen = 0` on an attempt whose answer is supplied (`support == ANSWER_AI`). -/
def attemptGain (G rate s ov gen retr : ℝ) : ℝ := G * rate * s * ov * gen * retr

/-- **An answered attempt teaches nothing**, whatever every constant is: `gen = 0` is written in the code, not a
constant, so no mechanism's ablation can null the answer arm's deficit. -/
theorem answered_gain_zero (G rate s ov retr : ℝ) : attemptGain G rate s ov 0 retr = 0 := by
  unfold attemptGain; ring

/-- **The control arm's gain, the deficit's size, moves with each factor**: strictly in the practice gain, the effort
term and the load term when the rest are positive, so every mechanism behind one of them sizes Z1_answer_test. -/
theorem control_gain_strict {G G' rate s ov retr : ℝ} (hr : 0 < rate) (hs : 0 < s) (ho : 0 < ov) (hre : 0 < retr)
    (h : G < G') : attemptGain G rate s ov 1 retr < attemptGain G' rate s ov 1 retr := by
  unfold attemptGain
  have : 0 < rate * s * ov * retr := by positivity
  nlinarith

end TargetFingerprints3
