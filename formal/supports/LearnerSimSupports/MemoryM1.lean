import LearnerSimSupports.DomainMonotone
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-!
# Memory under M1: one loss path, the gap drop, and the boundary conditions

A transcription of the memory rules of LearnerSim's `model/world.py` at version 1.1.0's simulator commit (`decisions/D0074-version-1-1-0.md`) (release base: G9 5, M1, with
G9_GFIX 1), for one learner and one component, and three results about them.

Transcribed (function names are the code's):
* `_g9_m1_ret`: `ret(cal) = exp(-max(cal - tev, 0) / max(S, 1e-9))` (`m1Ret`);
* `_g9_set_ret`: ret moves to `new` and theta by `G (new - ret)`; a rise is capped at the limit, a fall stops at
  `min(theta, theta0)` (`setRet`);
* `decay_to`'s one-store branch with G9_GFIX 1 (R30_LAB_DAYS 0, R30_FLOOR_GAIN 0, G9_DL 0, no memory rival): above the
  floor `max(theta0, FLOOR_FRAC peak)`, theta and G are multiplied towards the floor by
  `(1 + t_prev / half) / (1 + t_now / half)` (`compDecay`); `decay_to` runs `_g9_decay` first (`decayTo`);
* `_g9_cons_move` and `_g9_cons_fall` for G9_CONS 4, CHAINC (`consMove`, `consFall`);
* `_g9_m1_event`'s stability rule (`m1S`), `space`'s half-life rule (`spaceHalf`), R30_RET_HALF's
  (`r30Half`) and the half-life at a lesson, `KC_HALF exp(BETA_LAMBDA (A - ENC_MID))` (`lessonHalf`);
* GAP_DROP: `drop = GAP_STEP + GAP_DOSE max(0, log1p(max(cal - lp, 1)) - log1p(1/24))` on the first short answer of a
  day after an earlier day's practice, subtracted from that answer's eta (`gapDrop`).

The limit `w.limit()` is read as a number at each step (it moves with theta through the coupling, which none of
these rules changes).
-/

namespace MemoryM1

open Real

/-- One (learner, component): `w.theta`, `w.theta0`, `w.limit()`, `w.g9_G`, `w.g9_ret`, `w.g9_S`, `w.g9_tev`,
`w.peak`, `w.half`. -/
structure St where
  θ : ℝ
  θ0 : ℝ
  L : ℝ
  G : ℝ
  ret : ℝ
  S : ℝ
  tev : ℝ
  peak : ℝ
  half : ℝ

/-! ## The transcription -/

/-- `_g9_m1_ret`. -/
noncomputable def m1Ret (s : St) (cal : ℝ) : ℝ := exp (-(max (cal - s.tev) 0) / max s.S 1e-9)

/-- `_g9_set_ret` (G9_DL 0). -/
noncomputable def setRet (s : St) (new : ℝ) : St :=
  { s with
    θ := if 0 ≤ s.G * (new - s.ret) then s.θ + min (s.G * (new - s.ret)) (max (s.L - s.θ) 0)
         else max (s.θ + s.G * (new - s.ret)) (min s.θ s.θ0)
    ret := new }

/-- The component floor, `max(theta0, FLOOR_FRAC peak)`. -/
noncomputable def floorOf (FF : ℝ) (s : St) : ℝ := max s.θ0 (FF * s.peak)

/-- `decay_to`'s component step with G9_GFIX 1: `factor = (1 + t_prev / half) / (1 + t_now / half)`; above the floor,
theta moves towards the floor by the factor and G is multiplied by it. -/
noncomputable def compDecay (FF : ℝ) (s : St) (tPrev tNow : ℝ) (used : Prop) [Decidable used] : St :=
  if used ∧ floorOf FF s < s.θ then
    { s with G := s.G * ((1 + tPrev / s.half) / (1 + tNow / s.half)),
             θ := floorOf FF s + (s.θ - floorOf FF s) * ((1 + tPrev / s.half) / (1 + tNow / s.half)) }
  else s

/-- `decay_to(w, cal)` from `decay_cal`, G9_CONS 0: `_g9_decay` (on G > 0, ret falls to `min(ret, ret(cal))`), then the
component step with `t_prev = max(0, decay_cal - last_prac)`, `t_now = max(0, cal - last_prac)`. -/
noncomputable def decayTo (FF : ℝ) (s : St) (cal decayCal lastPrac : ℝ) : St :=
  let s1 := if 0 < s.G then setRet s (min s.ret (m1Ret s cal)) else s
  compDecay FF s1 (max 0 (decayCal - lastPrac)) (max 0 (cal - lastPrac)) (0 ≤ lastPrac)

/-- `_g9_cons_move`: move `T` (clipped to `[0, G]`) of latent labile strength into the durable part. -/
noncomputable def consMove (s : St) (T : ℝ) : St :=
  let T' := max 0 (min T s.G)
  { s with θ := s.θ + min (T' * (1 - s.ret)) (max (s.L - s.θ) 0), G := s.G - T' }

/-- `_g9_cons_fall`, G9_CONS 4 (CHAINC): `c = min(1, K S)`, `T = G (1 - exp(-c (ret - new)))`; the fall, then the move. -/
noncomputable def consFall (K : ℝ) (s : St) (new : ℝ) : St :=
  let T := s.G * (1 - exp (-(min 1 (K * s.S)) * max (s.ret - new) 0))
  consMove (setRet s new) T

/-- `_g9_m1_event`'s new stability: a first success `max(S, S1)`; a later success `S (1 + (m - 1)(1 - Rt) / (1 - e^-1))`;
a failure or study `S0 + T1 AS (1 - Rt)` with `S0 = S` once seen, else `T1`. -/
noncomputable def m1S (m S1 T1 AS : ℝ) (S Rt : ℝ) (seen succ firstSucc : Bool) : ℝ :=
  if firstSucc then max S S1
  else if succ then S * (1 + (m - 1) * (1 - Rt) / (1 - exp (-1)))
  else (if seen then S else T1) + T1 * AS * (1 - Rt)

/-- `space`, rule v7h (M1S 0, M1F 0): a new day's first retrieval multiplies the half-life by `1 + SP_G2 (1 - R)` on
a success and by `SP_FAIL` on a failure, capped at HALF_MAX. -/
noncomputable def spaceHalf (spG2 spFail halfMax half gap : ℝ) (ok : Bool) : ℝ :=
  min halfMax (half * (if ok then 1 + spG2 * (1 - 1 / (1 + gap / half)) else spFail))

/-- R30_RET_HALF: a recalled success multiplies the half-life by `1 + R30_RET_HALF (1 - p)`, capped at HALF_MAX. -/
noncomputable def r30Half (r30 halfMax half p : ℝ) : ℝ := min halfMax (half * (1 + r30 * (1 - p)))

/-- The half-life set at a lesson: `KC_HALF exp(BETA_LAMBDA (A - ENC_MID))`. -/
noncomputable def lessonHalf (kcHalf betaLambda A encMid : ℝ) : ℝ := kcHalf * exp (betaLambda * (A - encMid))

/-- GAP_DROP's drop on the first short answer of a day after an earlier day's practice (`back`), else 0. -/
noncomputable def gapDrop (step dose cal lp : ℝ) (back : Prop) [Decidable back] : ℝ :=
  if back then step + dose * max 0 (log (1 + max (cal - lp) 1) - log (1 + 1 / 24)) else 0

/-! ## 1. One loss path

After an event at `tev` (ret 1, the last practice), a gap of `t` days with no event, one `decay_to` call: away from
the theta0 clip and above the floor, theta after the gap is
`F + (theta - G (1 - exp(-t / S)) - F) / (1 + t / half)` (`decayTo_closed`). -/

/-- Theta after a gap of `t` days, in closed form. -/
noncomputable def after (θ G F S half t : ℝ) : ℝ := F + (θ - G * (1 - exp (-t / S)) - F) * (1 / (1 + t / half))

theorem decayTo_closed (FF : ℝ) (s : St) (t : ℝ) (ht : 0 ≤ t) (hG : 0 < s.G) (hret : s.ret = 1)
    (hS : 1e-9 ≤ s.S) (htev : 0 ≤ s.tev)
    (hclip : s.θ0 ≤ s.θ - s.G * (1 - exp (-t / s.S)))
    (habove : floorOf FF s < s.θ - s.G * (1 - exp (-t / s.S))) :
    (decayTo FF s (s.tev + t) s.tev s.tev).θ = after s.θ s.G (floorOf FF s) s.S s.half t := by
  have hm : m1Ret s (s.tev + t) = exp (-t / s.S) := by
    unfold m1Ret
    rw [show s.tev + t - s.tev = t by ring, max_eq_left ht, max_eq_left hS]
  have he1 : exp (-t / s.S) ≤ 1 := by
    rw [exp_le_one_iff]
    exact div_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith)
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
  unfold decayTo
  simp only [hG, if_true]
  set s1 := setRet s (min s.ret (m1Ret s (s.tev + t))) with hs1
  have hF : floorOf FF s1 = floorOf FF s := rfl
  have hh : s1.half = s.half := rfl
  unfold compDecay
  rw [if_pos ⟨htev, by rw [hF, hθ1]; exact habove⟩]
  simp only [hF, hh, hθ1]
  unfold after
  rw [show s.tev - s.tev = 0 by ring, show s.tev + t - s.tev = t by ring, max_eq_left le_rfl, max_eq_right ht]
  simp

theorem one_add_pos {t h : ℝ} (ht : 0 ≤ t) (hh : 0 < h) : 0 < 1 + t / h := by
  have := div_nonneg ht hh.le; linarith

theorem decay_factor_pos {t h : ℝ} (ht : 0 ≤ t) (hh : 0 < h) : 0 < 1 / (1 + t / h) :=
  one_div_pos.2 (one_add_pos ht hh)

theorem decay_factor_mono {t h h' : ℝ} (ht : 0 ≤ t) (hh : 0 < h) (hhh : h ≤ h') :
    1 / (1 + t / h) ≤ 1 / (1 + t / h') := by
  apply one_div_le_one_div_of_le (one_add_pos ht (lt_of_lt_of_le hh hhh))
  have : t / h' ≤ t / h := div_le_div_of_nonneg_left ht hh hhh
  linarith

theorem decay_factor_le_one {t h : ℝ} (ht : 0 ≤ t) (hh : 0 < h) : 1 / (1 + t / h) ≤ 1 := by
  rw [div_le_one (one_add_pos ht hh)]
  have : 0 ≤ t / h := div_nonneg ht hh.le
  linarith

/-- **More stability, more kept** (G9_M1_S1, G9_M1_M act through S), at every gap length. -/
theorem after_mono_S {θ G F half t S S' : ℝ} (ht : 0 ≤ t) (hG : 0 ≤ G) (hh : 0 < half) (hS : 0 < S)
    (hSS : S ≤ S') : after θ G F S half t ≤ after θ G F S' half t := by
  unfold after
  have he : exp (-t / S) ≤ exp (-t / S') := by
    apply exp_le_exp.2
    rw [neg_div, neg_div, neg_le_neg_iff]
    exact div_le_div_of_nonneg_left ht hS hSS
  have hc : 0 ≤ 1 / (1 + t / half) := (decay_factor_pos ht hh).le
  have : θ - G * (1 - exp (-t / S)) - F ≤ θ - G * (1 - exp (-t / S')) - F := by nlinarith
  nlinarith

/-- **A longer half-life, more kept** (KC_HALF, SP_FAIL, R30_RET_HALF act through it), at every gap length, while
theta after the labile fall is above the floor. -/
theorem after_mono_half {θ G F S t h h' : ℝ} (ht : 0 ≤ t) (hh : 0 < h) (hhh : h ≤ h')
    (habove : F ≤ θ - G * (1 - exp (-t / S))) : after θ G F S h t ≤ after θ G F S h' t := by
  unfold after
  have := decay_factor_mono ht hh hhh
  nlinarith

/-- **A higher floor, more kept** (FLOOR_FRAC acts through it), at every gap length. -/
theorem after_mono_floor {θ G S half t F F' : ℝ} (ht : 0 ≤ t) (hh : 0 < half) (hFF : F ≤ F') :
    after θ G F S half t ≤ after θ G F' S half t := by
  unfold after
  have h1 := decay_factor_le_one ht hh
  have h0 : 0 ≤ 1 / (1 + t / half) := (decay_factor_pos ht hh).le
  nlinarith

/-- FLOOR_FRAC raises the floor `max(theta0, FLOOR_FRAC peak)` when `peak ≥ 0`. -/
theorem floor_mono_FF {FF FF' : ℝ} (s : St) (hp : 0 ≤ s.peak) (h : FF ≤ FF') : floorOf FF s ≤ floorOf FF' s :=
  max_le_max le_rfl (mul_le_mul_of_nonneg_right h hp)

/-- G9_M1_S1 raises the stability set by a first success. -/
theorem m1S_mono_S1 {m S1 S1' T1 AS S Rt : ℝ} (seen succ first : Bool) (h : S1 ≤ S1') :
    m1S m S1 T1 AS S Rt seen succ first ≤ m1S m S1' T1 AS S Rt seen succ first := by
  unfold m1S; split_ifs <;> first | exact max_le_max le_rfl h | exact le_rfl

/-- G9_M1_M raises the stability set by a later success (S ≥ 0, Rt ≤ 1). -/
theorem m1S_mono_m {m m' S1 T1 AS S Rt : ℝ} (seen succ first : Bool) (hS : 0 ≤ S) (hR : Rt ≤ 1) (h : m ≤ m') :
    m1S m S1 T1 AS S Rt seen succ first ≤ m1S m' S1 T1 AS S Rt seen succ first := by
  have he : 0 < 1 - exp (-1 : ℝ) := by
    have : exp (-1 : ℝ) < exp 0 := exp_lt_exp.2 (by norm_num)
    rw [exp_zero] at this
    linarith
  have key : S * (1 + (m - 1) * (1 - Rt) / (1 - exp (-1))) ≤ S * (1 + (m' - 1) * (1 - Rt) / (1 - exp (-1))) := by
    apply mul_le_mul_of_nonneg_left _ hS
    have : (m - 1) * (1 - Rt) ≤ (m' - 1) * (1 - Rt) := mul_le_mul_of_nonneg_right (by linarith) (by linarith)
    have := div_le_div_of_nonneg_right this he.le
    linarith
  unfold m1S
  split_ifs <;> first | exact le_rfl | exact key

/-- SP_FAIL raises the half-life left by a failed new-day retrieval (half ≥ 0). -/
theorem spaceHalf_mono_spFail {spG2 f f' hm half gap : ℝ} (ok : Bool) (hh : 0 ≤ half) (h : f ≤ f') :
    spaceHalf spG2 f hm half gap ok ≤ spaceHalf spG2 f' hm half gap ok := by
  unfold spaceHalf
  apply min_le_min le_rfl
  cases ok
  · simp only [Bool.false_eq_true, if_false]; exact mul_le_mul_of_nonneg_left h hh
  · exact le_rfl

/-- R30_RET_HALF raises the half-life after a recalled success (half ≥ 0, p ≤ 1). -/
theorem r30Half_mono {r r' hm half p : ℝ} (hh : 0 ≤ half) (hp : p ≤ 1) (h : r ≤ r') :
    r30Half r hm half p ≤ r30Half r' hm half p := by
  unfold r30Half
  apply min_le_min le_rfl
  apply mul_le_mul_of_nonneg_left _ hh
  nlinarith

/-- KC_HALF lengthens the half-life set at a lesson. -/
theorem lessonHalf_mono_kc {kc kc' bl A encMid : ℝ} (h : kc ≤ kc') :
    lessonHalf kc bl A encMid ≤ lessonHalf kc' bl A encMid :=
  mul_le_mul_of_nonneg_right h (exp_pos _).le

/-- **BETA_LAMBDA's sign depends on the learner.** It lengthens the half-life of a learner with `A > ENC_MID` and
shortens it for one with `A < ENC_MID`. -/
theorem lessonHalf_betaLambda_sign {kc bl bl' A encMid : ℝ} (hk : 0 < kc) (h : bl < bl') :
    (encMid < A → lessonHalf kc bl A encMid < lessonHalf kc bl' A encMid) ∧
    (A < encMid → lessonHalf kc bl' A encMid < lessonHalf kc bl A encMid) := by
  unfold lessonHalf
  refine ⟨fun hA => ?_, fun hA => ?_⟩
  · exact mul_lt_mul_of_pos_left (exp_lt_exp.2 (by nlinarith)) hk
  · exact mul_lt_mul_of_pos_left (exp_lt_exp.2 (by nlinarith)) hk

/-- The CHAINC transfer kept in theta, `G (1 - exp(-c f)) (1 - new)`, rises with the consolidation share
`c = min(1, K S)`, hence with the rate K (S ≥ 0). -/
theorem consKept_mono_K {G S f new K K' : ℝ} (hG : 0 ≤ G) (hS : 0 ≤ S) (hf : 0 ≤ f) (hn : new ≤ 1) (h : K ≤ K') :
    G * (1 - exp (-(min 1 (K * S)) * f)) * (1 - new) ≤ G * (1 - exp (-(min 1 (K' * S)) * f)) * (1 - new) := by
  have hc : min 1 (K * S) ≤ min 1 (K' * S) := min_le_min le_rfl (mul_le_mul_of_nonneg_right h hS)
  have he : exp (-(min 1 (K' * S)) * f) ≤ exp (-(min 1 (K * S)) * f) := by
    apply exp_le_exp.2; nlinarith
  apply mul_le_mul_of_nonneg_right _ (by linarith)
  apply mul_le_mul_of_nonneg_left _ hG
  linarith

/-- **One loss path.** The long-gap drop and summer loss read theta after a gap through nondecreasing maps, the drop
as a weighted mean over long-gap events and summer loss as a constant less a weighted mean over learners. If a change
of parameters lowers theta after the gap (weakly) for every learner at every gap length the readouts use, the drop
deepens (weakly) and summer loss grows (weakly): the two move together. -/
theorem one_loss_path {ι J K : Type*} (θA θB : ι → ℝ → ℝ) (hAB : ∀ i t, θB i t ≤ θA i t)
    (sJ : Finset J) (w : J → ℝ) (hw : ∀ j ∈ sJ, 0 ≤ w j) (li : J → ι) (gap : J → ℝ) (φ : J → ℝ → ℝ)
    (hφ : ∀ j, Monotone (φ j)) (c₁ : ℝ)
    (sK : Finset K) (v : K → ℝ) (hv : ∀ k ∈ sK, 0 ≤ v k) (lk : K → ι) (summerGap : ℝ) (ψ : K → ℝ → ℝ)
    (hψ : ∀ k, Monotone (ψ k)) (c₂ : ℝ) :
    (∑ j ∈ sJ, w j * φ j (θB (li j) (gap j))) - c₁ ≤ (∑ j ∈ sJ, w j * φ j (θA (li j) (gap j))) - c₁ ∧
    c₂ - ∑ k ∈ sK, v k * ψ k (θA (lk k) summerGap) ≤ c₂ - ∑ k ∈ sK, v k * ψ k (θB (lk k) summerGap) := by
  constructor
  · have := Finset.sum_le_sum fun j hj => mul_le_mul_of_nonneg_left (hφ j (hAB (li j) (gap j))) (hw j hj)
    linarith
  · have := Finset.sum_le_sum fun k hk => mul_le_mul_of_nonneg_left (hψ k (hAB (lk k) summerGap)) (hv k hk)
    linarith

/-- **Not for joint changes across gap lengths.** With theta 1 after the labile fall, raising the floor from 0 to 1/4
(FLOOR_FRAC) while shortening the half-life from 60 to 25 days (KC_HALF) lowers theta after a 60-day gap (1/2 to 8/17)
and raises it after an 87-day gap (20/49 to 187/448), the summer break's calendar gap at SUMMER_AT 180 (day 179 to
day 180, `calendar`). The long-gap drop and summer loss can then move in opposite directions. -/
theorem joint_change_opposite_signs :
    after 1 0 (1/4) 1 25 60 < after 1 0 0 1 60 60 ∧ after 1 0 0 1 60 87 < after 1 0 (1/4) 1 25 87 := by
  unfold after
  constructor <;> norm_num

/-- The summer break's calendar gap: `calendar(180) - calendar(179) = 87` (SUMMER_DAYS 84, SUMMER_AT 180). -/
theorem summer_gap : (180 + 2 * (180 / 5) + 84) - (179 + 2 * (179 / 5)) = (87 : ℕ) := by norm_num

/-! ## 1b. GAP_DROP's separation

In `answer`, `drop` enters only eta (`item_eta_v(...) - drop + mem + ...`, in `p_of`), so only the
answer's probabilities `p0` and `p`. The state moves after the answer through what those probabilities decide: the
help request (`judged(w, idx, d, p0)`), the correctness `y = u_y < p_y`, which `space`, the G9 event (kind 1 on a
success) and the gains read, and, with R30_RET_HALF > 0, `p` itself. -/

/-- An answer: the state update `upd` reads the decisions `dec` makes from the answer's eta, which is `eta - drop`. -/
def answerStep {σ D : Type*} (upd : σ → D → σ) (dec : ℝ → D) (s : σ) (eta drop : ℝ) : σ := upd s (dec (eta - drop))

/-- **Separation, given the decisions.** If the decisions made from eta are the same with and without the drop
(the same help request, the same correctness, R30_RET_HALF 0), the state after the answer is the same, so any
readout of the state, P13's test form included, is the same. -/
theorem gapDrop_invariant_given_decisions {σ D ρ : Type*} (upd : σ → D → σ) (dec : ℝ → D) (s : σ) (eta drop : ℝ)
    (h : dec (eta - drop) = dec eta) (readout : σ → ρ) :
    readout (answerStep upd dec s eta drop) = readout (answerStep upd dec s eta 0) := by
  unfold answerStep; rw [sub_zero, h]

/-- The stability after a first answer: `S1` after a first success, `T1 (1 + AS)` after a failure (unseen trace,
`Rt = 0`). -/
theorem m1S_first_answer (m S1 T1 AS : ℝ) (hS1 : T1 ≤ S1) :
    m1S m S1 T1 AS T1 0 false true true = S1 ∧ m1S m S1 T1 AS T1 0 false false false = T1 * (1 + AS) := by
  unfold m1S; simp [max_eq_right hS1]; ring

/-- **Not invariant over a run.** A first answer that succeeds without the drop and fails with it leaves stability
`S1` against `T1 (1 + AS)` (`m1S_first_answer`); at the code's defaults G9_M1_S1 exceeds G9_T1 (1 + G9_R102_AS). Over
the summer's 87 days, with labile part `G > 0`, theta after the break is then strictly lower with the drop, and a
test-form score that rises with theta reads a larger summer loss: P13 depends on GAP_DROP through the answers it
changes. -/
theorem gapDrop_moves_summer (θ G F half T1 AS S1 : ℝ) (hG : 0 < G) (hh : 0 < half) (hT : 0 < T1 * (1 + AS))
    (hS : T1 * (1 + AS) < S1) :
    after θ G F (T1 * (1 + AS)) half 87 < after θ G F S1 half 87 := by
  unfold after
  have he : exp (-87 / (T1 * (1 + AS))) < exp (-87 / S1) := by
    apply exp_lt_exp.2
    rw [neg_div, neg_div, neg_lt_neg_iff]
    exact div_lt_div_of_pos_left (by norm_num) hT hS
  have hc : 0 < 1 / (1 + 87 / half) := decay_factor_pos (by norm_num) hh
  have key := mul_lt_mul_of_pos_left he hG
  have key2 : θ - G * (1 - exp (-87 / (T1 * (1 + AS)))) - F < θ - G * (1 - exp (-87 / S1)) - F := by linarith
  have := mul_lt_mul_of_pos_right key2 hc
  linarith

/-- With the outcome decided by `u < logistic(eta - drop)`: a draw `u` between the two probabilities is a success
without the drop and a failure with it. -/
theorem drop_flips_outcome (eta drop u : ℝ) (hu1 : DomainMonotone.logistic (eta - drop) ≤ u)
    (hu2 : u < DomainMonotone.logistic eta) :
    ¬ (u < DomainMonotone.logistic (eta - drop)) ∧ u < DomainMonotone.logistic eta :=
  ⟨not_lt.2 hu1, hu2⟩

/-! ## 2. Same law on first answers, different on the test form

Two worlds after a gap of `t` days. (a) Forgetting: theta falls by `Δ t`; the first answer has probability
`logistic(a (θ - Δ t) + b)`. (b) A warm-up decrement: theta is unchanged; the first answer of the day has
probability `logistic(a θ + b - d t)`. With `a > 0`: -/

/-- **First answers tie** exactly when `d t = a Δ t` at every gap observed. -/
theorem first_answers_tie (a b θ : ℝ) (Δ d : ℝ → ℝ) (t : ℝ) :
    DomainMonotone.logistic (a * (θ - Δ t) + b) = DomainMonotone.logistic (a * θ + b - d t) ↔ d t = a * Δ t := by
  constructor
  · intro h
    have := DomainMonotone.logistic_strictMono.injective h
    linarith
  · intro h; rw [h]; ring_nf

/-- **The test form separates them**: it reads theta, `θ - Δ t` in (a) and `θ` in (b); any strictly increasing
readout of theta differs when `Δ t ≠ 0`. -/
theorem test_form_separates (θ : ℝ) (Δ : ℝ → ℝ) (t : ℝ) (hΔ : Δ t ≠ 0) (score : ℝ → ℝ) (hs : StrictMono score) :
    score (θ - Δ t) ≠ score θ := by
  intro h
  exact hΔ (by have := hs.injective h; linarith)

/-- **Later answers in the session separate them**: the second answer after the gap has probability
`logistic(a (θ - Δ t) + b)` in (a) and `logistic(a θ + b)` in (b) (the drop is on the first answer of the day only;
learning from the first answer is the same map in both worlds and is left out). They differ when `a Δ t ≠ 0`. -/
theorem later_answers_separate (a b θ : ℝ) (Δ : ℝ → ℝ) (t : ℝ) (hΔ : a * Δ t ≠ 0) :
    DomainMonotone.logistic (a * (θ - Δ t) + b) ≠ DomainMonotone.logistic (a * θ + b) := by
  intro h
  have := DomainMonotone.logistic_strictMono.injective h
  exact hΔ (by linarith)

/-! ## 3. The boundary conditions -/

/-- **T1, restated.** A fall of ret never takes theta below `min(theta, theta0)`. -/
theorem setRet_fall_ge (s : St) (new : ℝ) : min s.θ s.θ0 ≤ (setRet s new).θ := by
  unfold setRet
  simp only
  split_ifs with h
  · have : 0 ≤ min (s.G * (new - s.ret)) (max (s.L - s.θ) 0) := le_min h (le_max_right _ _)
    linarith [min_le_left s.θ s.θ0]
  · exact le_max_right _ _

/-- **T1 near the floor: the counterexample.** theta0 0, peak 1, FLOOR_FRAC 1/2 (floor 1/2), theta at the floor
1/2, G 0.4, ret 1 falling to 1/2: `_g9_set_ret` takes theta to 0.3, below the floor (the component step does not
apply at or below the floor). -/
theorem setRet_below_floor :
    (setRet ⟨1/2, 0, 1, 0.4, 1, 1, 0, 1, 1⟩ (1/2)).θ = 0.3 ∧ (0.3 : ℝ) < floorOf (1/2) ⟨1/2, 0, 1, 0.4, 1, 1, 0, 1, 1⟩ := by
  unfold setRet floorOf
  norm_num

/-- **T1 with bounded slack.** Theta after a fall is at least the floor less the labile fall `G (ret - new)`, when it
started at or above the floor. -/
theorem setRet_floor_slack (s : St) (new F : ℝ) (hθ : F ≤ s.θ) (hfall : s.G * (new - s.ret) < 0) :
    F - s.G * (s.ret - new) ≤ (setRet s new).θ := by
  unfold setRet
  simp only [not_le.2 hfall, if_false]
  have : F - s.G * (s.ret - new) ≤ s.θ + s.G * (new - s.ret) := by nlinarith
  exact this.trans (le_max_left _ _)

/-- **The ceiling.** A rise of ret never takes theta above the limit when it starts at or below it, and nor does a
consolidation move. -/
theorem setRet_le_limit (s : St) (new : ℝ) (h : s.θ ≤ s.L) : (setRet s new).θ ≤ s.L := by
  unfold setRet
  simp only
  split_ifs with hd
  · have hm : max (s.L - s.θ) 0 = s.L - s.θ := max_eq_left (by linarith)
    have := min_le_right (s.G * (new - s.ret)) (max (s.L - s.θ) 0)
    rw [hm] at this ⊢
    linarith
  · have h1 : s.θ + s.G * (new - s.ret) ≤ s.L := by linarith [not_le.1 hd]
    exact max_le h1 ((min_le_left _ _).trans h)

theorem consMove_le_limit (s : St) (T : ℝ) (h : s.θ ≤ s.L) : (consMove s T).θ ≤ s.L := by
  unfold consMove
  simp only
  have hm : max (s.L - s.θ) 0 = s.L - s.θ := max_eq_left (by linarith)
  have := min_le_right (max 0 (min T s.G) * (1 - s.ret)) (max (s.L - s.θ) 0)
  rw [hm] at this ⊢
  linarith

/-- **T5 near the limit: the cap binds.** When a rise of ret is capped at the limit, theta reaches the limit and the
latent total `theta + G (1 - ret)` falls: a learner at the limit keeps less than the conserving rule would. With
limit 1, theta 0.9, G 0.4, ret 1/2 rising to 1, theta is capped at 1 and the total falls from 1.1 to 1. -/
theorem setRet_cap_binds :
    (setRet ⟨0.9, 0, 1, 0.4, 1/2, 1, 0, 1, 1⟩ 1).θ = 1 ∧
    (0.9 : ℝ) + 0.4 * (1 - 1/2) = 1.1 := by
  unfold setRet; norm_num

/-- The latent total, `theta + G (1 - ret)`: theta at full retrievability. -/
def total (s : St) : ℝ := s.θ + s.G * (1 - s.ret)

/-- **I1, restated: away from both clips the total is conserved.** A move of ret whose theta change is neither capped
at the limit nor stopped at `min(theta, theta0)` leaves `theta + G (1 - ret)` unchanged. -/
theorem total_conserved (s : St) (new : ℝ)
    (hcap : 0 ≤ s.G * (new - s.ret) → s.G * (new - s.ret) ≤ max (s.L - s.θ) 0)
    (hclip : s.G * (new - s.ret) < 0 → min s.θ s.θ0 ≤ s.θ + s.G * (new - s.ret)) :
    total (setRet s new) = total s := by
  unfold total setRet
  simp only
  split_ifs with hd
  · rw [min_eq_left (hcap hd)]; ring
  · rw [max_eq_left (hclip (not_le.1 hd))]; ring

/-- **I1 where the theta0 clip binds: the total rises, by exactly the clip.** On a fall stopped at `min(theta,
theta0)`, the total rises by `min(theta, theta0) - (theta + G (new - ret)) > 0`, which is at most the labile fall
`G (ret - new)`. -/
theorem total_rise_at_clip (s : St) (new : ℝ) (hfall : s.G * (new - s.ret) < 0)
    (hbind : s.θ + s.G * (new - s.ret) < min s.θ s.θ0) :
    total (setRet s new) - total s = min s.θ s.θ0 - (s.θ + s.G * (new - s.ret)) ∧
    0 < total (setRet s new) - total s ∧ total (setRet s new) - total s ≤ s.G * (s.ret - new) := by
  unfold total setRet
  simp only [not_le.2 hfall, if_false, max_eq_right hbind.le]
  refine ⟨by ring, by linarith, ?_⟩
  have := min_le_left s.θ s.θ0
  nlinarith

/-- The witness: theta0 0.5, theta 0.6, G 0.4, ret 1 falling to 0.5; the fall stops at 0.5, and the total rises
from 0.6 to 0.7. -/
theorem total_rise_witness :
    total (setRet ⟨0.6, 0.5, 1, 0.4, 1, 1, 0, 1, 1⟩ 0.5) = 0.7 ∧ total ⟨0.6, 0.5, 1, 0.4, 1, 1, 0, 1, 1⟩ = 0.6 := by
  unfold total setRet; norm_num

end MemoryM1
