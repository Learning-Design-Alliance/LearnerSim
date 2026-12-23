import LearnerSimSupports.MemoryM1
import LearnerSimSupports.MemoryReach
import Mathlib.Data.Complex.ExponentialBounds

/-!
# Spec of version 1.2.0: memory and forgetting (`model/world.py`)

Each definition below specifies one function of `model/world.py` on the 1.1.0 release base (`model/release_base.py`:
G9 5 (M1), G9_GFIX 1; and at world.py's defaults G9_TT 0, G9_DL 0, G9_CONS 0, DUR_FORM 0, R30_LAB_DAYS 0,
R30_FLOOR_GAIN 0, MEM_FLOOR 0, MEM_INTF 0, NO_DECAY 0, SUMMER_USE 0, TWO_STORE off, SPACE_RULE v7h, M1S 0, M1F 0),
for one (learner, component). `formal/supports/LearnerSimSpec/SPEC.json` names, for each definition, the file, the
function and the SHA-256 of the function's source; `tools/check_spec_drift.py` fails when one changes and its spec is
neither updated nor marked unchanged with a reason. `checks/test_spec_properties.py` tests the same invariants on the
Python, through the real code path.

Every constant is a symbol (the structure `C`): no constant value appears in a definition, so none can enter it. The
numerical guards of the code (`1e-9` in `_g9_m1_ret`, `1e-6` in `_g9_add`) are symbols too.

**The call structure.** `decay_to(w, cal)` is called by `school_day` once per school day, at the day's calendar time,
before the lessons and the practice, and by readouts (tests) at their own times. It is a no-op when `cal` is not past
`w.decay_cal` (one number per world). Within a day every attempt has the same `cal`, so a component's practice
gap (`cal - last_prac`) is 0 after its first attempt of the day. The limit `w.limit()` moves with theta through the
coupling; every function here reads it as a number (`St.L`), as the code reads it once per call.
-/

namespace LearnerSimSpec.Memory

open Real

/-- The symbolic constants of the memory rules (world.py names). -/
structure C where
  /-- FLOOR_FRAC -/
  FF : ℝ
  /-- the guard `1e-9` in `_g9_m1_ret` and `_g9_m1_event` -/
  eps : ℝ
  /-- G9_T1 -/
  T1 : ℝ
  /-- G9_M1_S1 -/
  S1 : ℝ
  /-- G9_M1_M -/
  m : ℝ
  /-- G9_R102_AS -/
  AS : ℝ
  /-- SP_G2 -/
  spG2 : ℝ
  /-- SP_FAIL -/
  spFail : ℝ
  /-- HALF_MAX -/
  halfMax : ℝ
  /-- FAM_HALF_X -/
  famX : ℝ
  /-- ROLE_FLOOR_FAM -/
  roleFloorFam : ℝ
  /-- FAM_G -/
  famG : ℝ
  /-- the guard `1e-6` in `_g9_add` -/
  epsAdd : ℝ

/-- One (learner, component): `w.theta`, `w.theta0`, `w.limit()`, `w.g9_G`, `w.g9_ret`, `w.g9_S`, `w.g9_tev`, `w.peak`,
`w.half`, `w.last_prac` (negative: never practised), `w.fam`, `w.fam_peak`, `w.g9_seen`, `w.g9_succ`. -/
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
  lastPrac : ℝ
  fam : ℝ
  famPeak : ℝ
  seen : Bool
  succ : Bool

/-! ## The definitions -/

/-- `_g9_m1_ret`: `exp(-max(cal - tev, 0) / max(S, 1e-9))`. -/
noncomputable def ret (c : C) (s : St) (cal : ℝ) : ℝ := exp (-(max (cal - s.tev) 0) / max s.S c.eps)

/-- `_g9_set_ret` (G9_DL 0): ret moves to `new` and theta by `G (new - ret)`; a rise is capped at the limit, a fall
stops at `min(theta, theta0)`. -/
noncomputable def setRet (s : St) (new : ℝ) : St :=
  { s with
    θ := if 0 ≤ s.G * (new - s.ret) then s.θ + min (s.G * (new - s.ret)) (max (s.L - s.θ) 0)
         else max (s.θ + s.G * (new - s.ret)) (min s.θ s.θ0)
    ret := new }

/-- `_g9_decay` (G9_TT 0, G9_CONS 0): where `G > 0`, ret falls to `min(ret, ret(cal))`. -/
noncomputable def g9Decay (c : C) (s : St) (cal : ℝ) : St :=
  if 0 < s.G then setRet s (min s.ret (ret c s cal)) else s

/-- `dur_kept`'s DUR_FORM 0 ratio as `decay_to` forms it: `(1 + t_prev / half) / (1 + t_now / half)`. -/
noncomputable def factor (tPrev tNow half : ℝ) : ℝ := (1 + tPrev / half) / (1 + tNow / half)

/-- The component floor in `decay_to` (R30_FLOOR_GAIN 0, G9_DL 0): `max(theta0, FLOOR_FRAC peak)`. -/
noncomputable def floorOf (c : C) (s : St) : ℝ := max s.θ0 (c.FF * s.peak)

/-- `decay_to`'s component step (one store, no memory rival, G9_GFIX 1): where the component has been practised and
theta is above the floor, theta moves towards the floor by the factor and G is multiplied by it. -/
noncomputable def compStep (c : C) (s : St) (tPrev tNow : ℝ) : St :=
  if 0 ≤ s.lastPrac ∧ floorOf c s < s.θ then
    { s with G := s.G * factor tPrev tNow s.half,
             θ := floorOf c s + (s.θ - floorOf c s) * factor tPrev tNow s.half }
  else s

/-- `decay_to`'s familiarity step: half-life `FAM_HALF_X half`, floor `min(FLOOR_FRAC ROLE_FLOOR_FAM, 1) fam_peak`. -/
noncomputable def famStep (c : C) (s : St) (tPrev tNow : ℝ) : St :=
  if 0 ≤ s.lastPrac ∧ min (c.FF * c.roleFloorFam) 1 * s.famPeak < s.fam then
    { s with fam := min (c.FF * c.roleFloorFam) 1 * s.famPeak
        + (s.fam - min (c.FF * c.roleFloorFam) 1 * s.famPeak) * factor tPrev tNow (c.famX * s.half) }
  else s

/-- `decay_to(w, cal)` from `w.decay_cal = dc`: nothing when `cal ≤ dc`; else `t_prev = max(0, dc - last_prac)`,
`t_now = max(0, cal - last_prac)`, then `_g9_decay`, the component step and the familiarity step, in that order. -/
noncomputable def decayTo (c : C) (s : St) (dc cal : ℝ) : St :=
  if cal ≤ dc then s
  else famStep c (compStep c (g9Decay c s cal) (max 0 (dc - s.lastPrac)) (max 0 (cal - s.lastPrac)))
    (max 0 (dc - s.lastPrac)) (max 0 (cal - s.lastPrac))

/-- `_g9_m1_event`'s new stability: a first success `max(S, S1)`; a later success
`S (1 + (m - 1)(1 - Rt) / (1 - e^-1))`; otherwise (a failure, kind 0, or a study, kinds 2 and 3)
`S0 + T1 AS (1 - Rt)` with `S0 = S` once seen, else `T1`; `Rt` is ret at the event when seen, else 0. -/
noncomputable def newS (c : C) (s : St) (cal : ℝ) (success : Bool) : ℝ :=
  let Rt := if s.seen then exp (-(max (cal - s.tev) 0) / max s.S c.eps) else 0
  if success && !s.succ then max s.S c.S1
  else if success then s.S * (1 + (c.m - 1) * (1 - Rt) / (1 - exp (-1)))
  else (if s.seen then s.S else c.T1) + c.T1 * c.AS * (1 - Rt)

/-- `_g9_event` with M1's `event`: the stability, seen, succ and `tev = cal` first, then `_g9_set_ret` to 1. -/
noncomputable def event (c : C) (s : St) (cal : ℝ) (success : Bool) : St :=
  setRet { s with S := newS c s cal success, succ := s.succ || success, seen := true, tev := cal } 1

/-- `_g9_add`: a positive gain `dg` enters G as `dg / max(ret, 1e-6)` (G9_TT 0, G9_DL 0, G9_CONS 0). -/
noncomputable def g9Add (c : C) (s : St) (dg : ℝ) : St :=
  if 0 < dg then { s with G := s.G + dg / max s.ret c.epsAdd } else s

/-- `space` (rule v7h, M1S 0, M1F 0): a retrieval on a new calendar day after earlier practice
(`last_prac ≥ 0`, `gap = cal - last_prac ≥ 1`) multiplies the half-life by `1 + SP_G2 (1 - R)` on a success,
`R = 1 / (1 + gap / half)`, and by SP_FAIL on a failure, capped at HALF_MAX. Otherwise nothing. -/
noncomputable def spaceMult (c : C) (half gap : ℝ) (ok : Bool) : ℝ :=
  if ok then 1 + c.spG2 * (1 - 1 / (1 + gap / half)) else c.spFail

noncomputable def space (c : C) (s : St) (cal : ℝ) (ok : Bool) : St :=
  if 0 ≤ s.lastPrac ∧ 1 ≤ cal - s.lastPrac then
    { s with half := min c.halfMax (s.half * spaceMult c s.half (cal - s.lastPrac) ok) }
  else s

/-- `attempt`'s memory path for one short-item retrieval that counts (`retr`: not guessed, gamed or copied), in the
code's order: theta gains `dg = g max(0, 1 - theta / L)` (`g` is the attempt's gain, `Practice.gain`); `space` reads
the gap before `last_prac` is set to `cal`; the G9 event (kind 1 when the answer was recalled, `via_recall`; else 0),
then `_g9_add` of `dg`; then familiarity `fam += FAM_G (1 - fam)` and its peak. -/
noncomputable def practice (c : C) (s : St) (cal g : ℝ) (correct recalled : Bool) : St :=
  let dg := g * max 0 (1 - s.θ / s.L)
  let s1 := space c { s with θ := s.θ + dg } cal correct
  let s2 := g9Add c (event c { s1 with lastPrac := cal } cal recalled) dg
  { s2 with fam := s2.fam + c.famG * (1 - s2.fam), famPeak := max s2.famPeak (s2.fam + c.famG * (1 - s2.fam)) }

/-! ## Bounds and signs -/

/-- Ret is positive. True of reals; in float64 exp(-x) underflows to 0 past x of about 745, and the code's ret is 0 there
(checks/test_spec_properties.py, test_ret_bounds_and_antitone). -/
theorem ret_pos (c : C) (s : St) (cal : ℝ) : 0 < ret c s cal := exp_pos _

/-- Ret is at most 1, at any time, when the guard is positive. -/
theorem ret_le_one (c : C) (s : St) (cal : ℝ) (he : 0 < c.eps) : ret c s cal ≤ 1 := by
  unfold ret
  rw [exp_le_one_iff]
  exact div_nonpos_of_nonpos_of_nonneg (by linarith [le_max_right (cal - s.tev) 0]) (le_max_of_le_right he.le)

/-- Ret never rises with time. -/
theorem ret_antitone (c : C) (s : St) (he : 0 < c.eps) {c1 c2 : ℝ} (h : c1 ≤ c2) : ret c s c2 ≤ ret c s c1 := by
  unfold ret
  apply exp_le_exp.2
  have hp : 0 < max s.S c.eps := lt_of_lt_of_le he (le_max_right _ _)
  rw [neg_div, neg_div, neg_le_neg_iff]
  exact div_le_div_of_nonneg_right (max_le_max (by linarith) le_rfl) hp.le

/-- A fall of ret never takes theta below `min(theta, theta0)`. -/
theorem setRet_fall_ge (s : St) (new : ℝ) : min s.θ s.θ0 ≤ (setRet s new).θ := by
  unfold setRet
  simp only
  split_ifs with h
  · have : 0 ≤ min (s.G * (new - s.ret)) (max (s.L - s.θ) 0) := le_min h (le_max_right _ _)
    linarith [min_le_left s.θ s.θ0]
  · exact le_max_right _ _

/-- A fall of ret never raises theta. -/
theorem setRet_fall_le (s : St) (new : ℝ) (hG : 0 ≤ s.G) (hn : new ≤ s.ret) : (setRet s new).θ ≤ s.θ := by
  unfold setRet
  simp only
  have hd : s.G * (new - s.ret) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hG (by linarith)
  split_ifs with h
  · have : s.G * (new - s.ret) = 0 := le_antisymm hd h
    rw [this, min_eq_left (le_max_right _ _)]; linarith
  · exact max_le (by linarith) (min_le_left _ _)

/-- Away from the theta0 clip a fall moves theta by exactly `G (new - ret)`. -/
theorem setRet_fall_eq (s : St) (new : ℝ) (hG : 0 ≤ s.G) (hn : new ≤ s.ret)
    (hclip : s.θ0 ≤ s.θ + s.G * (new - s.ret)) : (setRet s new).θ = s.θ + s.G * (new - s.ret) := by
  unfold setRet
  simp only
  have hd : s.G * (new - s.ret) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hG (by linarith)
  split_ifs with h
  · have : s.G * (new - s.ret) = 0 := le_antisymm hd h
    rw [this, min_eq_left (le_max_right _ _)]
  · exact max_eq_left ((min_le_right _ _).trans hclip)

/-- A rise of ret (an event) never takes theta above the limit when it starts at or below it. -/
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

theorem factor_pos {a b h : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hh : 0 < h) : 0 < factor a b h := by
  unfold factor
  have h1 := div_nonneg ha hh.le
  have h2 := div_nonneg hb hh.le
  apply div_pos <;> linarith

theorem factor_le_one {a b h : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hh : 0 < h) : factor a b h ≤ 1 := by
  unfold factor
  have hb : 0 < 1 + b / h := by have := div_nonneg (ha.trans hab) hh.le; linarith
  rw [div_le_one hb]
  have : a / h ≤ b / h := div_le_div_of_nonneg_right hab hh.le
  linarith

/-- The factors over consecutive intervals multiply: the decay over `[a, c]` is the decay over `[a, b]` then
`[b, c]`. -/
theorem factor_mul {a b c h : ℝ} (hb : 0 ≤ b) (hh : 0 < h) : factor a b h * factor b c h = factor a c h := by
  unfold factor
  have : 0 < 1 + b / h := by have := div_nonneg hb hh.le; linarith
  field_simp

/-- The component step never raises theta, and keeps it at or above the floor when it acts. -/
theorem compStep_le (c : C) (s : St) {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hh : 0 < s.half) :
    (compStep c s a b).θ ≤ s.θ := by
  unfold compStep
  split_ifs with h
  · have hf := factor_le_one ha hab hh
    have hθF : 0 < s.θ - floorOf c s := by linarith [h.2]
    have := mul_le_mul_of_nonneg_left hf hθF.le
    show floorOf c s + (s.θ - floorOf c s) * factor a b s.half ≤ s.θ
    linarith
  · exact le_rfl

/-- **Decay never raises theta.** The proof needs no bound on theta. In floating point `floor + (θ - floor) * factor` can
round above θ at a factor near 1 unless `θ - floor` is exact, which holds for θ / 2 ≤ floor ≤ θ (Sterbenz): so for
peak ≥ θ and FLOOR_FRAC ≥ 1/2, both checked by checks/test_spec_properties.py, test_decay_bounds. -/
theorem decayTo_θ_le (c : C) (s : St) (dc cal : ℝ) (hG : 0 ≤ s.G) (hh : 0 < s.half) :
    (decayTo c s dc cal).θ ≤ s.θ := by
  unfold decayTo
  split_ifs with hc
  · exact le_rfl
  · have h1 : (g9Decay c s cal).θ ≤ s.θ := by
      unfold g9Decay
      split_ifs with hg
      · exact setRet_fall_le s _ hG (min_le_left _ _)
      · exact le_rfl
    have hab : max 0 (dc - s.lastPrac) ≤ max 0 (cal - s.lastPrac) :=
      max_le_max le_rfl (by linarith [not_le.1 hc])
    have h2 := compStep_le c (g9Decay c s cal) (le_max_left 0 _) hab
      (by unfold g9Decay; split_ifs <;> exact hh)
    unfold famStep
    split_ifs <;> exact h2.trans h1

/-- **Decay keeps theta at or above theta0.** -/
theorem decayTo_θ0_le (c : C) (s : St) (dc cal : ℝ) (h0 : s.θ0 ≤ s.θ) (hh : 0 < s.half) :
    s.θ0 ≤ (decayTo c s dc cal).θ := by
  unfold decayTo
  split_ifs with hc
  · exact h0
  · have hab : max 0 (dc - s.lastPrac) ≤ max 0 (cal - s.lastPrac) :=
      max_le_max le_rfl (by linarith [not_le.1 hc])
    set s1 := g9Decay c s cal with hs1
    have h1 : s.θ0 ≤ s1.θ ∧ s1.θ0 = s.θ0 ∧ s1.half = s.half ∧ s1.peak = s.peak := by
      rw [hs1]; unfold g9Decay
      split_ifs
      · refine ⟨?_, rfl, rfl, rfl⟩
        have := setRet_fall_ge s (min s.ret (ret c s cal))
        exact le_trans (le_min h0 le_rfl) this
      · exact ⟨h0, rfl, rfl, rfl⟩
    have h2 : s.θ0 ≤ (compStep c s1 (max 0 (dc - s.lastPrac)) (max 0 (cal - s.lastPrac))).θ := by
      unfold compStep
      split_ifs with h
      · simp only
        have hp := factor_pos (le_max_left 0 (dc - s.lastPrac)) ((le_max_left 0 _).trans hab)
          (h1.2.2.1 ▸ hh)
        have hF : s.θ0 ≤ floorOf c s1 := by unfold floorOf; rw [h1.2.1]; exact le_max_left _ _
        nlinarith [h.2]
      · exact h1.1
    unfold famStep
    split_ifs <;> exact h2

/-! ## The call structure: splitting a gap into two `decay_to` calls -/

theorem famStep_θ (c : C) (u : St) (a b : ℝ) : (famStep c u a b).θ = u.θ := by unfold famStep; split_ifs <;> rfl
theorem famStep_G (c : C) (u : St) (a b : ℝ) : (famStep c u a b).G = u.G := by unfold famStep; split_ifs <;> rfl
theorem famStep_ret (c : C) (u : St) (a b : ℝ) : (famStep c u a b).ret = u.ret := by unfold famStep; split_ifs <;> rfl

/-- The fields `decay_to` never changes. -/
theorem decayTo_keeps (c : C) (s : St) (dc cal : ℝ) :
    (decayTo c s dc cal).tev = s.tev ∧ (decayTo c s dc cal).S = s.S ∧
    (decayTo c s dc cal).lastPrac = s.lastPrac ∧ (decayTo c s dc cal).half = s.half ∧
    (decayTo c s dc cal).θ0 = s.θ0 ∧ (decayTo c s dc cal).peak = s.peak ∧
    (decayTo c s dc cal).famPeak = s.famPeak ∧ (decayTo c s dc cal).L = s.L := by
  unfold decayTo famStep compStep g9Decay setRet
  split_ifs <;> exact ⟨rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

/-- Familiarity after `decay_to`, in closed form (the memory steps before it leave it alone). -/
theorem decayTo_fam (c : C) (s : St) (dc cal : ℝ) (hc : dc < cal) :
    (decayTo c s dc cal).fam = if 0 ≤ s.lastPrac ∧ min (c.FF * c.roleFloorFam) 1 * s.famPeak < s.fam then
      min (c.FF * c.roleFloorFam) 1 * s.famPeak + (s.fam - min (c.FF * c.roleFloorFam) 1 * s.famPeak) *
        factor (max 0 (dc - s.lastPrac)) (max 0 (cal - s.lastPrac)) (c.famX * s.half) else s.fam := by
  unfold decayTo
  rw [if_neg (not_le.2 hc)]
  unfold famStep compStep g9Decay setRet
  split_ifs <;> rfl

/-- **One call, above the floor**: theta moves to the floor plus the factor times what the labile fall leaves above
it, G is multiplied by the factor, and ret falls to `min(ret, ret(cal))`. -/
theorem decayTo_above (c : C) (s : St) {dc cal : ℝ} (hc : dc < cal) (hlp0 : 0 ≤ s.lastPrac)
    (hlp : s.lastPrac ≤ dc) (hG : 0 < s.G)
    (hab : floorOf c s < s.θ + s.G * (min s.ret (ret c s cal) - s.ret)) :
    (decayTo c s dc cal).θ = floorOf c s + (s.θ + s.G * (min s.ret (ret c s cal) - s.ret) - floorOf c s) *
      factor (dc - s.lastPrac) (cal - s.lastPrac) s.half ∧
    (decayTo c s dc cal).G = s.G * factor (dc - s.lastPrac) (cal - s.lastPrac) s.half ∧
    (decayTo c s dc cal).ret = min s.ret (ret c s cal) := by
  have tP : max 0 (dc - s.lastPrac) = dc - s.lastPrac := max_eq_right (by linarith)
  have tN : max 0 (cal - s.lastPrac) = cal - s.lastPrac := max_eq_right (by linarith)
  have hF0 : s.θ0 ≤ floorOf c s := le_max_left _ _
  have hθa := setRet_fall_eq s (min s.ret (ret c s cal)) hG.le (min_le_left _ _) (by linarith)
  have hFs : floorOf c (setRet s (min s.ret (ret c s cal))) = floorOf c s := rfl
  unfold decayTo g9Decay
  rw [if_neg (not_le.2 hc), if_pos hG, tP, tN, famStep_θ, famStep_G, famStep_ret]
  unfold compStep
  rw [if_pos ⟨hlp0, by rw [hFs, hθa]; exact hab⟩, hFs, hθa]
  exact ⟨rfl, rfl, rfl⟩

/-- **One call, ending at or below the floor**: the component step does nothing, so theta is what the labile fall
leaves (away from the theta0 clip) and G is kept. -/
theorem decayTo_below (c : C) (s : St) {dc cal : ℝ} (hc : dc < cal) (hG : 0 < s.G)
    (hclip : s.θ0 ≤ s.θ + s.G * (min s.ret (ret c s cal) - s.ret))
    (hbe : s.θ + s.G * (min s.ret (ret c s cal) - s.ret) ≤ floorOf c s) :
    (decayTo c s dc cal).θ = s.θ + s.G * (min s.ret (ret c s cal) - s.ret) ∧ (decayTo c s dc cal).G = s.G ∧
    (decayTo c s dc cal).ret = min s.ret (ret c s cal) := by
  have hθa := setRet_fall_eq s (min s.ret (ret c s cal)) hG.le (min_le_left _ _) hclip
  have hFs : floorOf c (setRet s (min s.ret (ret c s cal))) = floorOf c s := rfl
  unfold decayTo g9Decay
  rw [if_neg (not_le.2 hc), if_pos hG, famStep_θ, famStep_G, famStep_ret]
  unfold compStep
  rw [if_neg (by rintro ⟨-, h⟩; rw [hFs, hθa] at h; linarith), hθa]
  exact ⟨rfl, rfl, rfl⟩

/-- Familiarity telescopes over two calls: the floor is fixed and the factors multiply. -/
theorem famVal_split (Ff fam f1 f2 : ℝ) (hf1 : 0 < f1) :
    (if Ff < (if Ff < fam then Ff + (fam - Ff) * f1 else fam) then
        Ff + ((if Ff < fam then Ff + (fam - Ff) * f1 else fam) - Ff) * f2
      else (if Ff < fam then Ff + (fam - Ff) * f1 else fam)) =
    (if Ff < fam then Ff + (fam - Ff) * (f1 * f2) else fam) := by
  by_cases hf : Ff < fam
  · have : Ff < Ff + (fam - Ff) * f1 := by nlinarith
    rw [if_pos hf, if_pos this, if_pos hf]; ring
  · rw [if_neg hf, if_neg hf, if_neg hf]

/-- **Two calls are one, above the floor.** If the labile fall up to `c2` leaves theta above the floor, calling
`decay_to` at `c1` and then at `c2` gives the same theta, G, ret and familiarity as one call at `c2`. So above the
floor the trajectory does not depend on how often a readout or the school day calls it (G9_GFIX's purpose, D0060). -/
theorem decayTo_split (c : C) (s : St) {dc c1 c2 : ℝ} (h01 : dc < c1) (h12 : c1 < c2)
    (hlp0 : 0 ≤ s.lastPrac) (hlp : s.lastPrac ≤ dc) (hG : 0 < s.G) (hh : 0 < s.half) (he : 0 < c.eps)
    (hfx : 0 < c.famX)
    (habove : floorOf c s < s.θ + s.G * (min s.ret (ret c s c2) - s.ret)) :
    (decayTo c (decayTo c s dc c1) c1 c2).θ = (decayTo c s dc c2).θ ∧
    (decayTo c (decayTo c s dc c1) c1 c2).G = (decayTo c s dc c2).G ∧
    (decayTo c (decayTo c s dc c1) c1 c2).ret = (decayTo c s dc c2).ret ∧
    (decayTo c (decayTo c s dc c1) c1 c2).fam = (decayTo c s dc c2).fam := by
  have hR : ret c s c2 ≤ ret c s c1 := ret_antitone c s he h12.le
  have hn21 : min s.ret (ret c s c2) ≤ min s.ret (ret c s c1) := min_le_min le_rfl hR
  have hab1 : floorOf c s < s.θ + s.G * (min s.ret (ret c s c1) - s.ret) := by nlinarith
  obtain ⟨a1θ, a1G, a1r⟩ := decayTo_above c s h01 hlp0 hlp hG hab1
  obtain ⟨k1tev, k1S, k1lp, k1h, k1θ0, k1pk, k1fp, -⟩ := decayTo_keeps c s dc c1
  set s1 := decayTo c s dc c1 with hs1
  set F := floorOf c s
  set n1 := min s.ret (ret c s c1)
  set n2 := min s.ret (ret c s c2)
  set f1 := factor (dc - s.lastPrac) (c1 - s.lastPrac) s.half
  set f2 := factor (c1 - s.lastPrac) (c2 - s.lastPrac) s.half
  have hf1 : 0 < f1 := factor_pos (by linarith) (by linarith) hh
  have hmul : f1 * f2 = factor (dc - s.lastPrac) (c2 - s.lastPrac) s.half := factor_mul (by linarith) hh
  have hret1 : ret c s1 c2 = ret c s c2 := by unfold ret; rw [k1tev, k1S]
  have hn2 : min s1.ret (ret c s1 c2) = n2 := by
    rw [a1r, hret1, min_assoc, min_eq_right hR]
  have hF1 : floorOf c s1 = F := by show max s1.θ0 (c.FF * s1.peak) = max s.θ0 (c.FF * s.peak); rw [k1θ0, k1pk]
  have hG1 : 0 < s1.G := by rw [a1G]; exact mul_pos hG hf1
  have hval : s1.θ + s1.G * (min s1.ret (ret c s1 c2) - s1.ret) = F + (s.θ + s.G * (n2 - s.ret) - F) * f1 := by
    rw [hn2, a1θ, a1G, a1r]; ring
  have hpos : 0 < (s.θ + s.G * (n2 - s.ret) - F) * f1 := mul_pos (by linarith) hf1
  obtain ⟨a2θ, a2G, a2r⟩ := decayTo_above c s1 h12 (by rw [k1lp]; exact hlp0) (by rw [k1lp]; linarith) hG1
    (by rw [hF1, hval]; linarith)
  obtain ⟨a3θ, a3G, a3r⟩ := decayTo_above c s (h01.trans h12) hlp0 hlp hG habove
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [a2θ, a3θ, hF1, hval, k1lp, k1h, ← hmul]; ring
  · rw [a2G, a3G, a1G, k1lp, k1h, ← hmul]; ring
  · rw [a2r, a3r, hn2]
  · rw [decayTo_fam c s1 c1 c2 h12, decayTo_fam c s dc c2 (h01.trans h12), k1lp, k1fp, k1h,
      decayTo_fam c s dc c1 h01]
    have tP : max 0 (dc - s.lastPrac) = dc - s.lastPrac := max_eq_right (by linarith)
    have t1 : max 0 (c1 - s.lastPrac) = c1 - s.lastPrac := max_eq_right (by linarith)
    have t2 : max 0 (c2 - s.lastPrac) = c2 - s.lastPrac := max_eq_right (by linarith)
    simp only [hlp0, true_and, tP, t1, t2]
    have hm2 := factor_mul (a := dc - s.lastPrac) (c := c2 - s.lastPrac) (show 0 ≤ c1 - s.lastPrac by linarith)
      (mul_pos hfx hh)
    rw [← hm2]
    exact famVal_split _ _ _ _ (factor_pos (by linarith) (by linarith) (mul_pos hfx hh))

/-- **Where the labile fall crosses the floor between calls, two calls keep more than one.** If the labile fall up
to `c1` leaves theta above the floor but the fall up to `c2` takes it below (and above theta0), one call at `c2`
leaves `θ + G (n₂ - ret)`, below the floor, while calls at `c1` and `c2` leave the factor `f₁ < 1` times that
distance below the floor: theta is higher by `(1 - f₁)(F - θ - G (n₂ - ret))`. Above the floor the two agree
(`decayTo_split`); readouts at intermediate times move the trajectory only in this region, and upward. -/
theorem decayTo_split_crossing (c : C) (s : St) {dc c1 c2 : ℝ} (h01 : dc < c1) (h12 : c1 < c2)
    (hlp0 : 0 ≤ s.lastPrac) (hlp : s.lastPrac ≤ dc) (hG : 0 < s.G) (hh : 0 < s.half) (he : 0 < c.eps)
    (hab1 : floorOf c s < s.θ + s.G * (min s.ret (ret c s c1) - s.ret))
    (hbe : s.θ + s.G * (min s.ret (ret c s c2) - s.ret) < floorOf c s)
    (hclip : s.θ0 ≤ s.θ + s.G * (min s.ret (ret c s c2) - s.ret)) :
    (decayTo c (decayTo c s dc c1) c1 c2).θ - (decayTo c s dc c2).θ =
      (1 - factor (dc - s.lastPrac) (c1 - s.lastPrac) s.half) *
        (floorOf c s - (s.θ + s.G * (min s.ret (ret c s c2) - s.ret))) ∧
    (decayTo c s dc c2).θ < (decayTo c (decayTo c s dc c1) c1 c2).θ := by
  have hR : ret c s c2 ≤ ret c s c1 := ret_antitone c s he h12.le
  obtain ⟨a1θ, a1G, a1r⟩ := decayTo_above c s h01 hlp0 hlp hG hab1
  obtain ⟨k1tev, k1S, k1lp, k1h, k1θ0, k1pk, -, -⟩ := decayTo_keeps c s dc c1
  set s1 := decayTo c s dc c1 with hs1
  set F := floorOf c s
  set n2 := min s.ret (ret c s c2)
  set f1 := factor (dc - s.lastPrac) (c1 - s.lastPrac) s.half
  have hf1 : 0 < f1 := factor_pos (by linarith) (by linarith) hh
  have hf1' : f1 < 1 := by
    show (1 + (dc - s.lastPrac) / s.half) / (1 + (c1 - s.lastPrac) / s.half) < 1
    have hb : 0 < 1 + (c1 - s.lastPrac) / s.half := by have := div_nonneg (by linarith : (0:ℝ) ≤ c1 - s.lastPrac) hh.le; linarith
    rw [div_lt_one hb]
    have : (dc - s.lastPrac) / s.half < (c1 - s.lastPrac) / s.half := div_lt_div_of_pos_right (by linarith) hh
    linarith
  have hret1 : ret c s1 c2 = ret c s c2 := by unfold ret; rw [k1tev, k1S]
  have hn2 : min s1.ret (ret c s1 c2) = n2 := by rw [a1r, hret1, min_assoc, min_eq_right hR]
  have hF1 : floorOf c s1 = F := by show max s1.θ0 (c.FF * s1.peak) = max s.θ0 (c.FF * s.peak); rw [k1θ0, k1pk]
  have hG1 : 0 < s1.G := by rw [a1G]; exact mul_pos hG hf1
  have hval : s1.θ + s1.G * (min s1.ret (ret c s1 c2) - s1.ret) = F + (s.θ + s.G * (n2 - s.ret) - F) * f1 := by
    rw [hn2, a1θ, a1G, a1r]; ring
  have hneg : (s.θ + s.G * (n2 - s.ret) - F) * f1 ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by linarith) hf1.le
  have hF0 : s.θ0 ≤ F := le_max_left _ _
  obtain ⟨b2θ, -, -⟩ := decayTo_below c s1 h12 hG1
    (by rw [k1θ0, hval]; nlinarith) (by rw [hF1, hval]; linarith)
  obtain ⟨b3θ, -, -⟩ := decayTo_below c s (h01.trans h12) hG hclip hbe.le
  have hd : (decayTo c s1 c1 c2).θ - (decayTo c s dc c2).θ = (1 - f1) * (F - (s.θ + s.G * (n2 - s.ret))) := by
    rw [b2θ, b3θ, hval]; ring
  refine ⟨hd, ?_⟩
  have : 0 < (1 - f1) * (F - (s.θ + s.G * (n2 - s.ret))) := mul_pos (by linarith) (by linarith)
  linarith

/-- The witness state for `crossing_witness`: theta 1, theta0 -10, G 6/5, ret 1 from an event at day 0, stability 1,
peak 0 (so the floor is 0 whatever FLOOR_FRAC is), half-life 1, practised at day 0. -/
noncomputable def witness : St := ⟨1, -10, 10, 6 / 5, 1, 1, 0, 0, 1, 0, 0, 0, true, true⟩

/-- **The crossing region is reached**, for every value of the symbolic constants with `0 < eps ≤ 1`: from
`witness`, calls at days 1 and 2 leave theta strictly higher than one call at day 2. -/
theorem crossing_witness (c : C) (he : 0 < c.eps) (he1 : c.eps ≤ 1) :
    (decayTo c witness 0 2).θ < (decayTo c (decayTo c witness 0 1) 1 2).θ := by
  have hS : max (1 : ℝ) c.eps = 1 := max_eq_left he1
  have hF : floorOf c witness = 0 := by show max (-10 : ℝ) (c.FF * 0) = 0; simp
  have hr : ∀ t : ℝ, 0 ≤ t → ret c witness t = exp (-t) := by
    intro t ht; show exp (-(max (t - 0) 0) / max 1 c.eps) = _; rw [hS, sub_zero, max_eq_left ht, div_one]
  have x1 := exp_neg_one_gt_d9
  have x2 := exp_neg_one_lt_d9
  have e2 : exp (-2 : ℝ) = exp (-1) * exp (-1) := by rw [← exp_add]; norm_num
  have m1 : min witness.ret (ret c witness 1) = exp (-1) := by
    rw [hr 1 (by norm_num)]; show min 1 _ = _; exact min_eq_right (by linarith)
  have m2 : min witness.ret (ret c witness 2) = exp (-1) * exp (-1) := by
    rw [hr 2 (by norm_num), e2]; show min 1 _ = _; exact min_eq_right (by nlinarith)
  apply (decayTo_split_crossing c witness (by norm_num : (0:ℝ) < 1) (by norm_num : (1:ℝ) < 2)
    (by norm_num [witness]) (by norm_num [witness]) (by norm_num [witness]) (by norm_num [witness]) he _ _ _).2
  · rw [hF, m1]; show (0:ℝ) < 1 + 6 / 5 * (exp (-1) - 1); nlinarith
  · rw [hF, m2]; show 1 + 6 / 5 * (exp (-1) * exp (-1) - 1) < (0:ℝ); nlinarith
  · rw [m2]; show (-10:ℝ) ≤ 1 + 6 / 5 * (exp (-1) * exp (-1) - 1); nlinarith

/-! ## Events, spacing and practice -/

/-- After an event ret is 1, `tev` is the event's time, and theta has gained the labile loss `G (1 - ret)` (when it
fits under the limit). -/
theorem event_ret (c : C) (s : St) (cal : ℝ) (b : Bool) : (event c s cal b).ret = 1 ∧ (event c s cal b).tev = cal :=
  ⟨rfl, rfl⟩

theorem event_restores (c : C) (s : St) (cal : ℝ) (b : Bool) (hG : 0 ≤ s.G) (hr : s.ret ≤ 1)
    (hcap : s.G * (1 - s.ret) ≤ s.L - s.θ) : (event c s cal b).θ = s.θ + s.G * (1 - s.ret) := by
  unfold event setRet
  have hd : 0 ≤ s.G * (1 - s.ret) := mul_nonneg hG (by linarith)
  simp only [if_pos hd]
  rw [min_eq_left (hcap.trans (le_max_left _ _))]

/-- A later success never lowers the stability (G9_M1_M ≥ 1); a first success raises it to at least G9_M1_S1. -/
theorem newS_success_ge (c : C) (s : St) (cal : ℝ) (hm : 1 ≤ c.m) (hS : 0 ≤ s.S) :
    s.S ≤ newS c s cal true ∧ (s.succ = false → c.S1 ≤ newS c s cal true) := by
  unfold newS
  have hR : (if s.seen then exp (-(max (cal - s.tev) 0) / max s.S c.eps) else 0) ≤ 1 := by
    split_ifs
    · rw [exp_le_one_iff]
      apply div_nonpos_of_nonpos_of_nonneg (by linarith [le_max_right (cal - s.tev) 0])
      exact le_max_of_le_left hS
    · norm_num
  have he1 : exp (-1 : ℝ) < 1 := by rw [exp_lt_one_iff]; norm_num
  have he : 0 < 1 - exp (-1 : ℝ) := by linarith
  cases hs : s.succ
  · simp only [Bool.not_false, Bool.and_self, if_true]
    exact ⟨le_max_left _ _, fun _ => le_max_right _ _⟩
  · simp only [Bool.not_true, Bool.and_false, if_false, if_true]
    refine ⟨?_, fun h => absurd h (by simp)⟩
    set X := (c.m - 1) * (1 - (if s.seen then exp (-(max (cal - s.tev) 0) / max s.S c.eps) else 0)) /
        (1 - exp (-1))
    have hX : 0 ≤ X := div_nonneg (mul_nonneg (by linarith) (by linarith)) he.le
    have := mul_le_mul_of_nonneg_left (show (1:ℝ) ≤ 1 + X by linarith) hS
    simp only [Bool.false_eq_true, if_false]
    linarith

/-- **Spacing reads only the first retrieval of a day.** A retrieval on the calendar day of the component's last
practice leaves its half-life unchanged; since `practice` sets `last_prac` to the day, every later attempt that day
does. -/
theorem space_same_day (c : C) (s : St) (cal : ℝ) (ok : Bool) (h : s.lastPrac = cal) : space c s cal ok = s := by
  unfold space; rw [if_neg]; rintro ⟨-, h1⟩; rw [h] at h1; linarith

theorem space_le_max (c : C) (s : St) (cal : ℝ) (ok : Bool) (h : s.half ≤ c.halfMax) :
    (space c s cal ok).half ≤ c.halfMax := by
  unfold space; split_ifs
  · exact min_le_left _ _
  · exact h

/-- After a counted retrieval, ret is 1 and `tev` is the day. -/
theorem practice_ret (c : C) (s : St) (cal g : ℝ) (y r : Bool) :
    (practice c s cal g y r).ret = 1 ∧ (practice c s cal g y r).tev = cal ∧ (practice c s cal g y r).lastPrac = cal := by
  unfold practice g9Add; simp only; split_ifs <;> exact ⟨rfl, rfl, rfl⟩

/-- Within one calendar day, a second retrieval of the same component changes no half-life: after the first,
`last_prac` is the day. -/
theorem practice_then_space (c : C) (s : St) (cal g : ℝ) (y r ok : Bool) :
    space c (practice c s cal g y r) cal ok = practice c s cal g y r := by
  exact space_same_day c _ cal ok (practice_ret c s cal g y r).2.2

/-! ## Restated: the existing `MemoryM1` results, against these definitions

The map below sends the spec's state to `MemoryM1.St`; with the guard `1e-9` (MemoryM1 writes the code's literal)
the spec's `setRet` and `decayTo` are MemoryM1's. MemoryM1's theorems then hold of the spec. -/

/-- The spec's state as `MemoryM1.St`. -/
def toM1 (s : St) : MemoryM1.St := ⟨s.θ, s.θ0, s.L, s.G, s.ret, s.S, s.tev, s.peak, s.half⟩

theorem setRet_toM1 (s : St) (new : ℝ) : toM1 (setRet s new) = MemoryM1.setRet (toM1 s) new := rfl

theorem ret_toM1 (c : C) (s : St) (cal : ℝ) (he : c.eps = 1e-9) : ret c s cal = MemoryM1.m1Ret (toM1 s) cal := by
  unfold ret MemoryM1.m1Ret; rw [he]; rfl

/-- `decay_to`'s theta is MemoryM1's `decayTo`'s, after the familiarity step (which leaves theta alone), when the guard
is `1e-9` and the call is past `w.decay_cal`. -/
theorem decayTo_θ_eq_M1 (c : C) (s : St) (dc cal : ℝ) (he : c.eps = 1e-9) (hc : dc < cal) :
    (decayTo c s dc cal).θ = (MemoryM1.decayTo c.FF (toM1 s) cal dc s.lastPrac).θ := by
  have hfθ : ∀ (u : St) (a b : ℝ), (famStep c u a b).θ = u.θ := by
    intro u a b; unfold famStep; split_ifs <;> rfl
  unfold decayTo
  rw [if_neg (not_le.2 hc), hfθ]
  unfold MemoryM1.decayTo g9Decay
  have hr : ret c s cal = MemoryM1.m1Ret (toM1 s) cal := ret_toM1 c s cal he
  by_cases hG : 0 < s.G
  · have hG' : 0 < (toM1 s).G := hG
    rw [if_pos hG, if_pos hG', hr]
    unfold compStep MemoryM1.compDecay
    dsimp only
    split_ifs with h1 h2 h2 <;> first | rfl | exact absurd h1 h2 | exact absurd h2 h1
  · have hG' : ¬ 0 < (toM1 s).G := hG
    rw [if_neg hG, if_neg hG']
    unfold compStep MemoryM1.compDecay
    dsimp only
    split_ifs with h1 h2 h2 <;> first | rfl | exact absurd h1 h2 | exact absurd h2 h1

/-- Restated `MemoryM1.decayTo_closed`: after an event (ret 1) and a gap of `t` days with no event, one `decay_to`
call, away from the theta0 clip and above the floor, gives `after θ G F S half t`. -/
theorem decayTo_closed (c : C) (s : St) (t : ℝ) (he : c.eps = 1e-9) (ht : 0 < t) (hG : 0 < s.G) (hret : s.ret = 1)
    (hS : 1e-9 ≤ s.S) (hlp : s.lastPrac = s.tev) (htev : 0 ≤ s.tev)
    (hclip : s.θ0 ≤ s.θ - s.G * (1 - exp (-t / s.S)))
    (habove : floorOf c s < s.θ - s.G * (1 - exp (-t / s.S))) :
    (decayTo c s s.tev (s.tev + t)).θ = MemoryM1.after s.θ s.G (floorOf c s) s.S s.half t := by
  rw [decayTo_θ_eq_M1 c s _ _ he (by linarith), hlp]
  exact MemoryM1.decayTo_closed c.FF (toM1 s) t ht.le hG hret hS htev hclip habove

/-- Restated `MemoryM1.total_conserved`: away from both clips a move of ret conserves `theta + G (1 - ret)`. -/
theorem total_conserved (s : St) (new : ℝ)
    (hcap : 0 ≤ s.G * (new - s.ret) → s.G * (new - s.ret) ≤ max (s.L - s.θ) 0)
    (hclip : s.G * (new - s.ret) < 0 → min s.θ s.θ0 ≤ s.θ + s.G * (new - s.ret)) :
    MemoryM1.total (toM1 (setRet s new)) = MemoryM1.total (toM1 s) := by
  rw [setRet_toM1]; exact MemoryM1.total_conserved (toM1 s) new hcap hclip

/-- Restated `MemoryReach.spaceHalf_le_max` and `MemoryM1`'s spacing rule: where `space` acts it is
`MemoryM1.spaceHalf` at the gap `cal - last_prac`. -/
theorem space_eq_M1 (c : C) (s : St) (cal : ℝ) (ok : Bool) (h : 0 ≤ s.lastPrac ∧ 1 ≤ cal - s.lastPrac) :
    (space c s cal ok).half = MemoryM1.spaceHalf c.spG2 c.spFail c.halfMax s.half (cal - s.lastPrac) ok := by
  unfold space MemoryM1.spaceHalf spaceMult; rw [if_pos h]

/-- Restated `MemoryM1.m1S`: the spec's stability rule is MemoryM1's, with `Rt` the ret at the event. -/
theorem newS_eq_M1 (c : C) (s : St) (cal : ℝ) (b : Bool) :
    newS c s cal b = MemoryM1.m1S c.m c.S1 c.T1 c.AS s.S
      (if s.seen then exp (-(max (cal - s.tev) 0) / max s.S c.eps) else 0) s.seen b (b && !s.succ) := by
  unfold newS MemoryM1.m1S
  cases b <;> cases s.succ <;> simp

end LearnerSimSpec.Memory
