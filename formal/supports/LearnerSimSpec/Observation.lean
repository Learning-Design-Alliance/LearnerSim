import LearnerSimSpec.Practice
import LearnerSimSupports.RivalsRound2

/-!
# Spec of version 1.2.0: the observation model (`model/world.py` `attempt`'s `p_of`, `known`, `respond`,
`ability`, `fires`; `model/response.py` `observed`)

The chance that an attempt on a short item is answered correctly, on the 1.1.0 release base (RESP_PERSIST off,
OBS_2PL off, R188_RED 2, ATT_ETA0_OBS 0, IL_D2 on, GAP_DROP 0, WD_SHORT 0, FRAG 0):

    load = (assisted ? max(0, n_un - 2) : n_un) + 0.3 n_auto,  over = max(0, load - capacity) + red
    eta  = (ability(level) - delta_item) - drop + mem + idio + ZETA tau + es - GAMMA_R over + 0.5 assist + boost
           + ATT_ETA0 + d2
    q    = notice respond(sigmoid(eta), known(theta / L)),   respond(q, kn) = kn (1 - SLIP) + (1 - kn) q
    p    = observed(q, mc, FAM_REC fam (1 - lure)) = mc ? c + (1 - c)(q + (1 - q) rec) : q

and the answer is correct when a uniform is below p and, on a trap item, the misconception's fragment does not answer
(`fires`, a stable threshold per learner: with FRAG 0 a firing fragment always answers, wrongly).

Every constant is a symbol (`C`), the `2`, `0.3` and `0.5` included. `es = V8E4_ES z_beta` (V8E4_ES is a symbol).
-/

namespace LearnerSimSpec.Observation

open Real

/-- The symbolic constants of the observation model. -/
structure C where
  /-- the `1.6` in `ability` -/
  a1 : ℝ
  /-- the `0.6` in `ability` -/
  a0 : ℝ
  /-- the guard `1e-3` in `ability` -/
  epsA : ℝ
  /-- USE_KNOWN -/
  useKnown : ℝ
  /-- KN_K -/
  knK : ℝ
  /-- `auto_at(ROLE_AUTO_KNOW)` -/
  knMid : ℝ
  /-- SLIP -/
  slip : ℝ
  /-- ZETA -/
  zeta : ℝ
  /-- GAMMA_R -/
  gammaR : ℝ
  /-- the `0.5` logit bonus of an assisted attempt -/
  assistBoost : ℝ
  /-- ATT_ETA0 -/
  attEta0 : ℝ
  /-- the multiple-choice chance (`response.chance`, or `response.GUESS` when set) -/
  chance : ℝ
  /-- MIS_K -/
  misK : ℝ
  /-- MIS_CORRECT -/
  misCorrect : ℝ
  /-- MIS_FLOOR -/
  misFloor : ℝ
  /-- SC_ERR -/
  scErr : ℝ
  /-- SC_MAX -/
  scMax : ℝ

/-- `ability(theta) = 1.6 log(max(theta, 1e-3) / 0.6)`. -/
noncomputable def ability (c : C) (θ : ℝ) : ℝ := c.a1 * log (max θ c.epsA / c.a0)

/-- `known(frac) = USE_KNOWN / (1 + exp(-KN_K (frac - auto_at(ROLE_AUTO_KNOW))))`. -/
noncomputable def known (c : C) (frac : ℝ) : ℝ := c.useKnown / (1 + exp (-(c.knK * (frac - c.knMid))))

/-- `respond(q, kn) = kn (1 - SLIP) + (1 - kn) q`. -/
def respond (c : C) (q kn : ℝ) : ℝ := kn * (1 - c.slip) + (1 - kn) * q

/-- `p_of`'s logit, its inputs named: `ie` the item term `ability(level) - delta_item`, `drop` GAP_DROP's (0 here),
`mem` the item memory, `idio` the learner-by-item noise, `tau` effort, `es` V8E4's term, `over` the overload,
`assist` 1 or 0, `boost` a hint's, `d2` IL_D2's commonality term. -/
def eta (c : C) (ie drop mem idio tau es over assist boost d2 : ℝ) : ℝ :=
  ie - drop + mem + idio + c.zeta * tau + es - c.gammaR * over + c.assistBoost * assist + boost + c.attEta0 + d2

/-- `q = notice respond(sigmoid(eta), kn)`. -/
noncomputable def q (c : C) (notice e kn : ℝ) : ℝ := notice * respond c (Practice.sigmoid e) kn

/-- `response.observed(q, mc, rec)`: on multiple choice `c + (1 - c)(q + (1 - q) rec)`, else `q`. -/
def observed (c : C) (qv : ℝ) (mc : Bool) (rec : ℝ) : ℝ :=
  if mc then c.chance + (1 - c.chance) * (qv + (1 - qv) * rec) else qv

/-- `fires`: the fragment answers a trap item when `sigmoid(MIS_K (mis - frac sc)) > u`, `u` the learner's stable
readout threshold (`w.readout_u`). -/
noncomputable def fires (c : C) (mis frac sc u : ℝ) : Prop := u < Practice.sigmoid (c.misK * (mis - frac * sc))

/-- The chance that the attempt is correct: 0 when the fragment fires (FRAG 0), else `p`. -/
noncomputable def correctChance (c : C) (p mis frac sc u : ℝ) : ℝ :=
  @ite _ (fires c mis frac sc u) (Classical.propDecidable _) 0 p

/-! ## Bounds and signs -/

theorem respond_mem {c : C} {qv kn : ℝ} (hs0 : 0 ≤ c.slip) (hs1 : c.slip ≤ 1) (hq0 : 0 ≤ qv) (hq1 : qv ≤ 1)
    (hk0 : 0 ≤ kn) (hk1 : kn ≤ 1) : 0 ≤ respond c qv kn ∧ respond c qv kn ≤ 1 := by
  unfold respond; constructor <;> nlinarith

/-- `q ∈ [0, 1]` when notice, the known chance and SLIP are. -/
theorem q_mem {c : C} {notice e kn : ℝ} (hs0 : 0 ≤ c.slip) (hs1 : c.slip ≤ 1) (hn0 : 0 ≤ notice) (hn1 : notice ≤ 1)
    (hk0 : 0 ≤ kn) (hk1 : kn ≤ 1) : 0 ≤ q c notice e kn ∧ q c notice e kn ≤ 1 := by
  unfold q
  obtain ⟨h0, h1⟩ := respond_mem hs0 hs1 (Practice.sigmoid_pos e).le (Practice.sigmoid_lt_one e).le hk0 hk1
  constructor <;> nlinarith

/-- **The answer chance is a probability**, and on multiple choice it is at least the chance level. -/
theorem observed_mem {c : C} {qv rec : ℝ} (mc : Bool) (hc0 : 0 ≤ c.chance) (hc1 : c.chance ≤ 1) (hq0 : 0 ≤ qv)
    (hq1 : qv ≤ 1) (hr0 : 0 ≤ rec) (hr1 : rec ≤ 1) :
    0 ≤ observed c qv mc rec ∧ observed c qv mc rec ≤ 1 ∧ (mc = true → c.chance ≤ observed c qv mc rec) := by
  unfold observed
  have hin : 0 ≤ qv + (1 - qv) * rec ∧ qv + (1 - qv) * rec ≤ 1 := by constructor <;> nlinarith
  cases mc
  · simp only [Bool.false_eq_true, if_false]; exact ⟨hq0, hq1, fun h => absurd h (by simp)⟩
  · simp only [if_true]
    refine ⟨by nlinarith, by nlinarith, fun _ => by nlinarith⟩

/-- `observed` never falls as production rises (rec ≤ 1, chance ≤ 1). -/
theorem observed_mono {c : C} {qv qv' rec : ℝ} (mc : Bool) (hc1 : c.chance ≤ 1) (hr1 : rec ≤ 1) (h : qv ≤ qv') :
    observed c qv mc rec ≤ observed c qv' mc rec := by
  unfold observed
  cases mc
  · simpa using h
  · simp only [if_true]
    have : qv + (1 - qv) * rec ≤ qv' + (1 - qv') * rec := by nlinarith
    nlinarith

/-- **The answer chance rises with the logit**, at fixed notice, known chance and recognition. -/
theorem p_mono_eta {c : C} {notice kn rec e e' : ℝ} (mc : Bool) (hn : 0 ≤ notice) (hk1 : kn ≤ 1) (hc1 : c.chance ≤ 1)
    (hr1 : rec ≤ 1) (h : e ≤ e') : observed c (q c notice e kn) mc rec ≤ observed c (q c notice e' kn) mc rec := by
  apply observed_mono mc hc1 hr1
  unfold q respond
  have hs := Practice.sigmoid_mono h
  have : (1 - kn) * Practice.sigmoid e ≤ (1 - kn) * Practice.sigmoid e' := mul_le_mul_of_nonneg_left hs (by linarith)
  nlinarith

/-- The logit rises with effort (ZETA ≥ 0) and falls with overload (GAMMA_R ≥ 0). -/
theorem eta_signs (c : C) (ie drop mem idio es assist boost d2 : ℝ) {tau tau' over over' : ℝ} (hz : 0 ≤ c.zeta)
    (hg : 0 ≤ c.gammaR) (ht : tau ≤ tau') (ho : over ≤ over') :
    eta c ie drop mem idio tau es over' assist boost d2 ≤ eta c ie drop mem idio tau' es over assist boost d2 := by
  unfold eta; nlinarith

/-- `ability` is non-decreasing in theta (1.6 ≥ 0, 0.6 > 0, guard > 0). -/
theorem ability_mono (c : C) {θ θ' : ℝ} (ha1 : 0 ≤ c.a1) (ha0 : 0 < c.a0) (he : 0 < c.epsA) (h : θ ≤ θ') :
    ability c θ ≤ ability c θ' := by
  unfold ability
  apply mul_le_mul_of_nonneg_left _ ha1
  apply log_le_log (div_pos (lt_of_lt_of_le he (le_max_right _ _)) ha0)
  exact div_le_div_of_nonneg_right (max_le_max h le_rfl) ha0.le

/-- `known` is non-decreasing in the share of the limit (USE_KNOWN ≥ 0, KN_K ≥ 0) and lies in `[0, USE_KNOWN]`. -/
theorem known_mono (c : C) {f f' : ℝ} (hu : 0 ≤ c.useKnown) (hk : 0 ≤ c.knK) (h : f ≤ f') :
    known c f ≤ known c f' := by
  unfold known
  apply div_le_div_of_nonneg_left hu (by have := exp_pos (-(c.knK * (f' - c.knMid))); linarith)
  have : exp (-(c.knK * (f' - c.knMid))) ≤ exp (-(c.knK * (f - c.knMid))) := exp_le_exp.2 (by nlinarith)
  linarith

/-- Restated `RivalsRound2.respond_mono` against the spec's `respond`: the answer rises with theta wherever the
production chance is at most `1 - SLIP`. -/
theorem respond_eq_R2 (c : C) (qv kn : ℝ) : respond c qv kn = RivalsRound2.respond c.slip qv kn := rfl

theorem respond_mono (c : C) {qv qv' kn kn' : ℝ} (hq : qv ≤ qv') (hk : kn ≤ kn') (hk1 : kn' ≤ 1)
    (hcap : qv ≤ 1 - c.slip) : respond c qv kn ≤ respond c qv' kn' :=
  RivalsRound2.respond_mono hq hk hk1 hcap

/-- Restated `RivalsRound2.known_rise_lowers_answer`: above `1 - SLIP` a rise in the known chance lowers the answer. -/
theorem known_rise_lowers_answer (c : C) {qv kn kn' : ℝ} (hcap : 1 - c.slip < qv) (hk : kn < kn') :
    respond c qv kn' < respond c qv kn :=
  RivalsRound2.known_rise_lowers_answer hcap hk

/-! ## Misconception correction (`correct_error`) and the next trap answer -/

/-- `correct_error`'s new priority in the error's framing: `max(MIS_FLOOR pk, mis (1 - min(1, MIS_CORRECT frac
hyper)))`, `hyper = 0.5 + conf`. (`mis_set` then clips to `[0, 1]` and moves the other framing by SPILL of the
change.) -/
noncomputable def misAfter (c : C) (mis frac hyper pk : ℝ) : ℝ :=
  max (c.misFloor * pk) (mis * (1 - min 1 (c.misCorrect * frac * hyper)))

/-- `correct_error`'s schema cue: `min(SC_MAX, sc + SC_ERR hyper (SC_MAX - sc))`, for a cue at or below SC_MAX (`hs` in
the theorems below), the only case at the defaults. The code leaves a cue above SC_MAX where it is (`cue_after`), which
this definition does not cover. -/
noncomputable def scAfter (c : C) (sc hyper : ℝ) : ℝ := min c.scMax (sc + c.scErr * hyper * (c.scMax - sc))

theorem misAfter_le (c : C) {mis frac hyper pk : ℝ} (hm : 0 ≤ mis) (hfl : c.misFloor * pk ≤ mis)
    (hx : 0 ≤ c.misCorrect * frac * hyper) : misAfter c mis frac hyper pk ≤ mis := by
  unfold misAfter
  apply max_le hfl
  have : 0 ≤ min 1 (c.misCorrect * frac * hyper) := le_min zero_le_one hx
  nlinarith

theorem scAfter_ge (c : C) {sc hyper : ℝ} (hs : sc ≤ c.scMax) (hx : 0 ≤ c.scErr * hyper) : sc ≤ scAfter c sc hyper := by
  unfold scAfter
  apply le_min hs
  have : 0 ≤ c.scErr * hyper * (c.scMax - sc) := mul_nonneg hx (by linarith)
  linarith

/-- **A correction never switches a fragment on**: if the fragment answers after a correction (at the same share of
the limit), it answered before. -/
theorem fires_after_imp (c : C) {mis frac sc u hyper pk : ℝ} (hK : 0 ≤ c.misK) (hm : 0 ≤ mis)
    (hfl : c.misFloor * pk ≤ mis) (hx : 0 ≤ c.misCorrect * frac * hyper) (hf : 0 ≤ frac) (hs : sc ≤ c.scMax)
    (hy : 0 ≤ c.scErr * hyper) :
    fires c (misAfter c mis frac hyper pk) frac (scAfter c sc hyper) u → fires c mis frac sc u := by
  unfold fires
  intro h
  apply lt_of_lt_of_le h
  apply Practice.sigmoid_mono
  apply mul_le_mul_of_nonneg_left _ hK
  have h1 := misAfter_le c hm hfl hx
  have h2 := mul_le_mul_of_nonneg_left (scAfter_ge c hs hy) hf
  linarith

/-- **A correction can switch a fragment off.** When the correction strictly lowers the readout chance (MIS_K > 0, a
positive correction, the floor below the new priority), some learners' thresholds lie between the two chances: their
fragment answered before the correction and does not after. -/
theorem fires_switched_off (c : C) {mis frac sc hyper pk : ℝ} (hK : 0 < c.misK)
    (hlt : misAfter c mis frac hyper pk - frac * scAfter c sc hyper < mis - frac * sc) :
    ∃ u, fires c mis frac sc u ∧ ¬ fires c (misAfter c mis frac hyper pk) frac (scAfter c sc hyper) u := by
  refine ⟨Practice.sigmoid (c.misK * (misAfter c mis frac hyper pk - frac * scAfter c sc hyper)), ?_, ?_⟩
  · unfold fires Practice.sigmoid
    apply one_div_lt_one_div_of_lt (by have := exp_pos (-(c.misK * (mis - frac * sc))); linarith)
    have : exp (-(c.misK * (mis - frac * sc))) <
        exp (-(c.misK * (misAfter c mis frac hyper pk - frac * scAfter c sc hyper))) :=
      exp_lt_exp.2 (by nlinarith)
    linarith
  · unfold fires; exact lt_irrefl _

end LearnerSimSpec.Observation
