import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic

/-!
# Open proofs: lesson-attachment against rate-only (#316), discrimination against spacing-only (#319)

Each result transcribes one step of `model/world.py` as the simulator calls it, at the smallest model that carries the
argument; `formal/supports/tests/test_open_proofs_ld.py` checks each step on the real functions (common random numbers
on branched worlds). The witnesses are synthetic.

**#316, lesson-attachment / rate-only: separated by a new observation.** In `lessons()` (and its targeted copy
`_lesson_targeted`) the anchor `A` enters three places: the encoding chance, the half-life, and the misconception hybrid
gate. With the same draws, an organiser (`anchor_strength(..., organiser=True)`, every anchor fully active) never lowers
`A`, so every learner's lesson increment and half-life are at least the control's.

* `sig_strictMono`, `encP_mono`, `encP_strictMono`, `encP_one`: the encoding chance `ENC_FLOOR + (1 − ENC_FLOOR) σ(ENC_K
  (A − ENC_MID))` rises with `A`; at `ENC_FLOOR = 1` (the rival) it is `1`.
* `anchor_organiser_ge`: `act = 1` never lowers the anchor (nonnegative `θ` and coupling).
* `hyb_anti`, `lesson_inc_crn_mono`: with common uniforms the increment `(½ if hybrid) × (raw if encoded else G_U raw)`
  is monotone in `A`.
* `rateOnly_organiser_zero`: the rival (every lesson encoded) gives the same increment in both arms where no hybrid is
  possible (`μ ≤ A`); `rateOnly_hybrid_separates`: where a hybrid is possible it does not; the gap is `raw / 2`. The
  signature's "rate-only predicts 0" needs the hybrid gate cut from `A` as well.
* `organiser_effect_eq`, `organiser_effect_ratio`, `organiser_effect_pos`: without hybrids the expected organiser
  effect is `raw (1 − G_U)(p' − p) = (m'/m − 1) × control gain` with `m = p + G_U (1 − p)`, the expected multiplier;
  `encChance_reading_differs`: reading `m` as the encoding chance gives another number.
* `halfLife_mono`, `halfLife_rival`, `decayFactor_eq`, `decayFactor_mono_half`, `decayStep_mono`: a longer half-life
  and a higher `θ` keep more after any delay, so the sign holds at every delay.
* `g9_excess`, `g9_excess_shrinks`: under the release memory (G9, M1) a study event sets `ret` to 1 and the gain enters
  the labile level, so above the floor the organiser's excess after `t` days is `Δ e^{−t/S}`: positive, but on a
  never-practised component (`S` near `G9_T1`) almost gone in a week. "Nearly constant with delay" holds with G9 off.

**#319, discrimination / spacing-only: separated by the confusion share; IL3's ordering does not separate.**

* `conf_comm`, `conf_anti_left`, `conf_strictAnti_left`, `conf_strictAnti_right`: the confusion chance
  `1 − (1 − s_l σ(c − d_l))(1 − s_r σ(c − d_r))` falls strictly in each side's discrimination.
* `flags_subset`: with a common uniform, a higher-discrimination learner is confused only where the lower one is.
* `incD1_nonneg`, `incD1_rival_zero`, `cued_no_update`, `interleaved_disc_ge`, `spacingOnly_disc_fixed`: a cued
  (blocked) attempt makes no choice and trains nothing; an interleaved one adds `D1_G (1 + DISC_ERR c) ≥ 0` after a
  different component; the rival (`D1_G = 0`) leaves discrimination where it was in both arms.
* `confusionShare_separates`, `spacingOnly_confusion_tie`: blocked-minus-interleaved confusion chance is `> 0` under
  the form and `= 0` under the rival, with spacing equated.
* `d2run_closed`, `d2_effect_grows_with_similarity`: IL_D2's commonality term alone makes the interleaving effect
  (interleaved minus blocked) grow with similarity, so an IL3-style ordering is produced without any discrimination
  learning.
-/

namespace OpenProofsLD

open Real Finset

/-! ## The logistic -/

/-- The logistic `1 / (1 + e^{−x})`, as `world.py` writes it inline in `lessons()`, `attempt()` and `test_score()`. -/
noncomputable def sig (x : ℝ) : ℝ := 1 / (1 + exp (-x))

theorem sig_pos (x : ℝ) : 0 < sig x := by unfold sig; positivity

theorem sig_lt_one (x : ℝ) : sig x < 1 := by
  unfold sig
  rw [div_lt_one (by positivity)]
  linarith [exp_pos (-x)]

theorem sig_strictMono {x y : ℝ} (h : x < y) : sig x < sig y := by
  unfold sig
  apply one_div_lt_one_div_of_lt (by positivity)
  have : exp (-y) < exp (-x) := exp_lt_exp.mpr (by linarith)
  linarith

theorem sig_mono {x y : ℝ} (h : x ≤ y) : sig x ≤ sig y := by
  rcases h.lt_or_eq with h | h
  · exact (sig_strictMono h).le
  · rw [h]

/-! ## #316. Lesson attachment against rate-only -/

/-- `lessons()` / `_lesson_targeted()` (world.py 2594): the encoding chance
`ENC_FLOOR + (1 − ENC_FLOOR) / (1 + exp(−ENC_K (A − ENC_MID)))`. -/
noncomputable def encP (F k mid A : ℝ) : ℝ := F + (1 - F) * sig (k * (A - mid))

/-- The encoding chance does not fall with the anchor. -/
theorem encP_mono {F k mid A A' : ℝ} (hF : F ≤ 1) (hk : 0 ≤ k) (hA : A ≤ A') :
    encP F k mid A ≤ encP F k mid A' := by
  unfold encP
  have hs : sig (k * (A - mid)) ≤ sig (k * (A' - mid)) :=
    sig_mono (mul_le_mul_of_nonneg_left (by linarith) hk)
  have h1 : 0 ≤ 1 - F := by linarith
  nlinarith [mul_nonneg h1 (sub_nonneg.mpr hs)]

/-- With `ENC_FLOOR < 1` and `ENC_K > 0` it rises strictly. -/
theorem encP_strictMono {F k mid A A' : ℝ} (hF : F < 1) (hk : 0 < k) (hA : A < A') :
    encP F k mid A < encP F k mid A' := by
  unfold encP
  have hs : sig (k * (A - mid)) < sig (k * (A' - mid)) :=
    sig_strictMono (mul_lt_mul_of_pos_left (by linarith) hk)
  have h1 : 0 < 1 - F := by linarith
  nlinarith [mul_pos h1 (sub_pos.mpr hs)]

/-- The rival's every-lesson-encoded, built as `ENC_FLOOR = 1`: the chance is `1` at every anchor. -/
theorem encP_one (k mid A : ℝ) : encP 1 k mid A = 1 := by simp [encP]

/-- `anchor_strength()` (world.py 2621-2625) for one lesson component: `Σ_j θ_j act_j M_kj / Σ_j L_j M_kj`, with the
denominator `D` (which does not read `act`) taken as given. -/
noncomputable def anchorA {n : ℕ} (θ act m : Fin n → ℝ) (D : ℝ) : ℝ := (∑ j, θ j * act j * m j) / D

/-- `anchor_strength(..., organiser=True)` sets `act = 1` (world.py 2623); since `act = exp(−(cal − last)/ACT_DAYS) ≤ 1`
or `0`, `θ ≥ 0` and `M ≥ 0`, the organiser never lowers the anchor. -/
theorem anchor_organiser_ge {n : ℕ} (θ act m : Fin n → ℝ) {D : ℝ} (hD : 0 < D) (hθ : ∀ j, 0 ≤ θ j)
    (hm : ∀ j, 0 ≤ m j) (hact : ∀ j, act j ≤ 1) : anchorA θ act m D ≤ anchorA θ (fun _ => 1) m D := by
  unfold anchorA
  apply div_le_div_of_nonneg_right _ hD.le
  apply Finset.sum_le_sum
  intro j _
  have h0 : 0 ≤ θ j * m j := mul_nonneg (hθ j) (hm j)
  show θ j * act j * m j ≤ θ j * 1 * m j
  calc θ j * act j * m j = (θ j * m j) * act j := by ring
    _ ≤ (θ j * m j) * 1 := mul_le_mul_of_nonneg_left (hact j) h0
    _ = θ j * 1 * m j := by ring

/-- `lessons()` (world.py 2602): a learner with misconception strength `μ` takes the hybrid when `μ > A` and its
uniform `u` is below `σ(6 (μ − A))`. -/
def hyb (mu A u : ℝ) : Prop := A < mu ∧ u < sig (6 * (mu - A))

/-- A higher anchor never makes a hybrid where the lower one did not (same uniform). -/
theorem hyb_anti {mu A A' u : ℝ} (hA : A ≤ A') (h : hyb mu A' u) : hyb mu A u :=
  ⟨lt_of_le_of_lt hA h.1, lt_of_lt_of_le h.2 (sig_mono (by linarith))⟩

/-- `lessons()` (world.py 2600, 2607): the increment on one learner and component, `raw` the unencoded-free gain
`G_LESSON rate prep (1 − θ/L)` (which does not read `A`), `u` the encoding uniform and `u2` the hybrid uniform. -/
noncomputable def lessonInc (raw gU F k mid mu A u u2 : ℝ) : ℝ :=
  (if hyb mu A u2 then (1 / 2 : ℝ) else 1) * (if u < encP F k mid A then raw else gU * raw)

/-- **The organiser arm's increment is at least the control's, learner by learner**, with the same two uniforms (the
branches share the rng). -/
theorem lesson_inc_crn_mono {raw gU F k mid mu A A' u u2 : ℝ} (hraw : 0 ≤ raw) (hg0 : 0 ≤ gU) (hg1 : gU ≤ 1)
    (hF : F ≤ 1) (hk : 0 ≤ k) (hA : A ≤ A') :
    lessonInc raw gU F k mid mu A u u2 ≤ lessonInc raw gU F k mid mu A' u u2 := by
  have hmono := encP_mono (mid := mid) hF hk hA
  have he : (if u < encP F k mid A then raw else gU * raw) ≤ (if u < encP F k mid A' then raw else gU * raw) := by
    by_cases h1 : u < encP F k mid A
    · have h2 : u < encP F k mid A' := lt_of_lt_of_le h1 hmono
      simp only [if_pos h1, if_pos h2, le_refl]
    · by_cases h2 : u < encP F k mid A'
      · rw [if_neg h1, if_pos h2]
        exact mul_le_of_le_one_left hraw hg1
      · simp only [if_neg h1, if_neg h2, le_refl]
  have hf : (if hyb mu A u2 then (1 / 2 : ℝ) else 1) ≤ (if hyb mu A' u2 then (1 / 2 : ℝ) else 1) := by
    by_cases h2 : hyb mu A' u2
    · have h1 : hyb mu A u2 := hyb_anti hA h2
      simp only [if_pos h1, if_pos h2, le_refl]
    · rw [if_neg h2]
      by_cases h1 : hyb mu A u2
      · rw [if_pos h1]; norm_num
      · rw [if_neg h1]
  have he0 : 0 ≤ (if u < encP F k mid A then raw else gU * raw) := by
    split_ifs
    exacts [hraw, mul_nonneg hg0 hraw]
  have hf0 : 0 ≤ (if hyb mu A' u2 then (1 / 2 : ℝ) else 1) := by
    split_ifs <;> norm_num
  unfold lessonInc
  exact mul_le_mul hf he he0 hf0

/-- **Rate-only ties where no hybrid is possible.** The rival built as `ENC_FLOOR = 1` (every lesson encoded): for a
learner with `μ ≤ A` (no misconception above the control anchor) the organiser changes nothing. -/
theorem rateOnly_organiser_zero {raw gU k mid mu A A' u u2 : ℝ} (hu : u < 1) (hA : A ≤ A') (hmu : mu ≤ A) :
    lessonInc raw gU 1 k mid mu A u u2 = lessonInc raw gU 1 k mid mu A' u u2 := by
  have n1 : ¬ hyb mu A u2 := fun h => absurd h.1 (not_lt.mpr hmu)
  have n2 : ¬ hyb mu A' u2 := fun h => absurd h.1 (not_lt.mpr (le_trans hmu hA))
  unfold lessonInc
  rw [encP_one, encP_one, if_pos hu, if_neg n1, if_neg n2]

/-- **Rate-only does not tie where a hybrid is possible.** The hybrid gate reads `A` (world.py 2602), so a learner
who takes the hybrid under the control anchor but not under the organiser's gains `raw / 2` more: the rival as written
predicts a positive organiser effect on a misconception component unless its hybrid gate is cut from `A`. -/
theorem rateOnly_hybrid_separates {raw gU k mid mu A A' u u2 : ℝ} (hraw : 0 < raw) (hu : u < 1)
    (hh : hyb mu A u2) (hno : mu ≤ A') :
    lessonInc raw gU 1 k mid mu A' u u2 - lessonInc raw gU 1 k mid mu A u u2 = raw / 2 ∧ 0 < raw / 2 := by
  have n2 : ¬ hyb mu A' u2 := fun h => absurd h.1 (not_lt.mpr hno)
  unfold lessonInc
  rw [encP_one, encP_one, if_pos hu, if_pos hh, if_neg n2]
  exact ⟨by ring, by positivity⟩

/-- The expected lesson multiplier with encoding chance `p`: `p + G_U (1 − p)` (world.py 2600). -/
def mult (gU p : ℝ) : ℝ := p + gU * (1 - p)

/-- Without hybrids, the expected organiser effect is `raw (1 − G_U)(p' − p)`. -/
theorem organiser_effect_eq (raw gU p p' : ℝ) :
    raw * mult gU p' - raw * mult gU p = raw * (1 - gU) * (p' - p) := by
  unfold mult; ring

/-- The signature's form `(m(A_org)/m(A_ctrl) − 1) × control gain` holds with `m` the expected multiplier. -/
theorem organiser_effect_ratio {raw gU p p' : ℝ} (hm : mult gU p ≠ 0) :
    raw * mult gU p' - raw * mult gU p = (mult gU p' / mult gU p - 1) * (raw * mult gU p) := by
  field_simp
  ring

/-- It is positive whenever the organiser raises the encoding chance. -/
theorem organiser_effect_pos {raw gU p p' : ℝ} (hraw : 0 < raw) (hg : gU < 1) (hp : p < p') :
    0 < raw * mult gU p' - raw * mult gU p := by
  rw [organiser_effect_eq]
  exact mul_pos (mul_pos hraw (by linarith)) (by linarith)

/-- Reading `m` as the encoding chance itself gives a different number (synthetic: `G_U = 1/8`, `p = 1/2`,
`p' = 3/4`, `raw = 1`: `9/32` against the code's `7/32`). -/
theorem encChance_reading_differs :
    ((3 / 4 : ℝ) / (1 / 2) - 1) * (1 * mult (1 / 8) (1 / 2)) ≠ 1 * mult (1 / 8) (3 / 4) - 1 * mult (1 / 8) (1 / 2) := by
  norm_num [mult]

/-- `lessons()` (world.py 2608): the half-life `KC_HALF exp(BETA_LAMBDA (A − ENC_MID))`. -/
noncomputable def halfLife (kc beta mid A : ℝ) : ℝ := kc * exp (beta * (A - mid))

theorem halfLife_mono {kc beta mid A A' : ℝ} (hkc : 0 ≤ kc) (hb : 0 ≤ beta) (hA : A ≤ A') :
    halfLife kc beta mid A ≤ halfLife kc beta mid A' := by
  unfold halfLife
  apply mul_le_mul_of_nonneg_left _ hkc
  exact exp_le_exp.mpr (mul_le_mul_of_nonneg_left (by linarith) hb)

/-- The rival's half-life `KC_HALF` is `BETA_LAMBDA = 0`. -/
theorem halfLife_rival (kc mid A : ℝ) : halfLife kc 0 mid A = kc := by simp [halfLife]

/-- `decay_to()` (world.py 2418, DUR_FORM 0): the kept share from `t_prev` to `t_now` days after last practice. -/
noncomputable def decayFactor (tp tn h : ℝ) : ℝ := (1 + tp / h) / (1 + tn / h)

theorem decayFactor_eq {tp tn h : ℝ} (hh : 0 < h) : decayFactor tp tn h = (h + tp) / (h + tn) := by
  unfold decayFactor
  rw [one_add_div hh.ne', one_add_div hh.ne', div_div_div_cancel_right₀ hh.ne']

/-- A longer half-life keeps more over any interval. -/
theorem decayFactor_mono_half {tp tn h h' : ℝ} (htp : 0 ≤ tp) (ht : tp ≤ tn) (hh : 0 < h) (hh' : h ≤ h') :
    decayFactor tp tn h ≤ decayFactor tp tn h' := by
  rw [decayFactor_eq hh, decayFactor_eq (lt_of_lt_of_le hh hh'),
    div_le_div_iff₀ (by linarith) (by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hh') (sub_nonneg.mpr ht)]

/-- `decay_to()` (world.py 2428): above the floor, `floor + (θ − floor) × factor`; at or below it, unchanged. -/
noncomputable def decayStep (fl f θ : ℝ) : ℝ := if fl < θ then fl + (θ - fl) * f else θ

/-- The decay step keeps the order of `θ` (`0 ≤ factor ≤ 1`). -/
theorem decayStep_mono {fl f θ θ' : ℝ} (hf0 : 0 ≤ f) (hf1 : f ≤ 1) (hθ : θ ≤ θ') :
    decayStep fl f θ ≤ decayStep fl f θ' := by
  unfold decayStep
  by_cases h1 : fl < θ
  · have h2 : fl < θ' := lt_of_lt_of_le h1 hθ
    rw [if_pos h1, if_pos h2]
    nlinarith
  · by_cases h2 : fl < θ'
    · rw [if_neg h1, if_pos h2]
      nlinarith
    · rw [if_neg h1, if_neg h2]
      exact hθ

/-- G9 (M1): every event sets `ret` to 1 (world.py 4800) and the gain enters the labile level (4558); at `t` days
`_g9_set_ret` moves `θ` by `G (r − 1)`, so an excess `Δ` of the organiser arm becomes `Δ r` (above the floor). -/
theorem g9_excess (Δ r : ℝ) : Δ - Δ * (1 - r) = Δ * r := by ring

/-- With `r = e^{−t/S}`, the excess stays positive and shrinks. -/
theorem g9_excess_shrinks {Δ t S : ℝ} (hΔ : 0 < Δ) (ht : 0 < t) (hS : 0 < S) :
    0 < Δ * exp (-t / S) ∧ Δ * exp (-t / S) < Δ := by
  refine ⟨by positivity, ?_⟩
  have : exp (-t / S) < 1 := exp_lt_one_iff.mpr (by rw [neg_div]; exact neg_neg_of_pos (div_pos ht hS))
  nlinarith

/-! ## #319. Discrimination against spacing-only -/

/-- `test_score()` with `select` (world.py 4237-4245) and `attempt()` (3100-3105), IL_D1: the chance that an uncued
item calls up a neighbour's procedure, `s` the pair similarities, `d` the pair discriminations, `c = D1_C0`. -/
noncomputable def conf (sl dl sr dr c : ℝ) : ℝ := 1 - (1 - sl * sig (c - dl)) * (1 - sr * sig (c - dr))

theorem conf_comm (sl dl sr dr c : ℝ) : conf sl dl sr dr c = conf sr dr sl dl c := by unfold conf; ring

theorem conf_anti_left {sl sr dl dl' dr c : ℝ} (hsl : 0 ≤ sl) (hsr0 : 0 ≤ sr) (hsr1 : sr ≤ 1) (hd : dl ≤ dl') :
    conf sl dl' sr dr c ≤ conf sl dl sr dr c := by
  have hs : sig (c - dl') ≤ sig (c - dl) := sig_mono (by linarith)
  have hq : 0 < 1 - sr * sig (c - dr) := by
    have : sr * sig (c - dr) ≤ 1 * sig (c - dr) := mul_le_mul_of_nonneg_right hsr1 (sig_pos _).le
    linarith [sig_lt_one (c - dr)]
  unfold conf
  nlinarith [mul_nonneg (mul_nonneg hsl (sub_nonneg.mpr hs)) hq.le]

/-- **The confusion chance falls strictly with the discrimination** of a pair with positive similarity. -/
theorem conf_strictAnti_left {sl sr dl dl' dr c : ℝ} (hsl : 0 < sl) (hsr0 : 0 ≤ sr) (hsr1 : sr ≤ 1)
    (hd : dl < dl') : conf sl dl' sr dr c < conf sl dl sr dr c := by
  have hs : sig (c - dl') < sig (c - dl) := sig_strictMono (by linarith)
  have hq : 0 < 1 - sr * sig (c - dr) := by
    have : sr * sig (c - dr) ≤ 1 * sig (c - dr) := mul_le_mul_of_nonneg_right hsr1 (sig_pos _).le
    linarith [sig_lt_one (c - dr)]
  unfold conf
  nlinarith [mul_pos (mul_pos hsl (sub_pos.mpr hs)) hq]

theorem conf_strictAnti_right {sl sr dl dr dr' c : ℝ} (hsr : 0 < sr) (hsl0 : 0 ≤ sl) (hsl1 : sl ≤ 1)
    (hd : dr < dr') : conf sl dl sr dr' c < conf sl dl sr dr c := by
  rw [conf_comm sl dl sr dr', conf_comm sl dl sr dr]
  exact conf_strictAnti_left hsr hsl0 hsl1 hd

/-- `confused = rng.random() < conf` (world.py 4245): with a common uniform, a lower chance is confused only where a
higher one is. -/
theorem flags_subset {u p p' : ℝ} (hp : p' ≤ p) (h : u < p') : u < p := lt_of_lt_of_le h hp

/-- `attempt()` (world.py 3111): the IL_D1 increment `D1_G (1 + DISC_ERR confused)` on a choice whose previous attempt
that day was on a different component (`juxt` 1), else 0. -/
def incD1 (g e cf juxt : ℝ) : ℝ := g * (1 + e * cf) * juxt

theorem incD1_nonneg {g e cf juxt : ℝ} (hg : 0 ≤ g) (he : 0 ≤ e) (hc : 0 ≤ cf) (hj : 0 ≤ juxt) :
    0 ≤ incD1 g e cf juxt := by
  unfold incD1; positivity

/-- The rival (`D1_G = 0`): no increment, whatever the order. -/
theorem incD1_rival_zero (e cf juxt : ℝ) : incD1 0 e cf juxt = 0 := by simp [incD1]

/-- `attempt()` (world.py 3092-3093, 3212): discrimination moves only on a choice (`choose_it`), and a cued item (the
blocked arm, `cued = not interleaved` in the IL harness) is no choice. -/
noncomputable def discUpdate (d inc : ℝ) (chose : Prop) [Decidable chose] : ℝ := if chose then d + inc else d

theorem cued_no_update (d inc : ℝ) : discUpdate d inc False = d := by simp [discUpdate]

/-- The interleaved arm ends at or above where it started (and where the blocked arm stays). -/
theorem interleaved_disc_ge (d : ℝ) (l : List ℝ) (hl : ∀ x ∈ l, 0 ≤ x) : d ≤ d + l.sum :=
  le_add_of_nonneg_right (List.sum_nonneg hl)

/-- Under the rival every increment is `incD1 0 …`, so discrimination ends where it started in either arm. -/
theorem spacingOnly_disc_fixed (d : ℝ) (l : List (ℝ × ℝ × ℝ)) :
    d + (l.map fun x => incD1 0 x.1 x.2.1 x.2.2).sum = d := by
  simp [incD1]

/-- **The confusion share separates**: with spacing equated (one calendar day, so `space()` never fires) and the
interleaved arm's discrimination above the blocked arm's, the blocked-minus-interleaved confusion chance is positive. -/
theorem confusionShare_separates {sl sr dB dI dr c : ℝ} (hsl : 0 < sl) (hsr0 : 0 ≤ sr) (hsr1 : sr ≤ 1)
    (hd : dB < dI) : 0 < conf sl dB sr dr c - conf sl dI sr dr c :=
  sub_pos.mpr (conf_strictAnti_left hsl hsr0 hsr1 hd)

/-- **Spacing-only ties on it**: equal discrimination in the two arms gives equal confusion chances. -/
theorem spacingOnly_confusion_tie {sl sr dB dI dr c : ℝ} (hd : dI = dB) :
    conf sl dB sr dr c - conf sl dI sr dr c = 0 := by
  rw [hd, sub_self]

/-- `attempt()` (world.py 3115): commonality after `n` attempts each following the same component that day, from 0. -/
noncomputable def d2run (G : ℝ) : ℕ → ℝ
  | 0 => 0
  | n + 1 => d2run G n + G * (1 - d2run G n)

theorem d2run_closed (G : ℝ) (n : ℕ) : d2run G n = 1 - (1 - G) ^ n := by
  induction n with
  | zero => simp [d2run]
  | succ n ih => rw [d2run, ih]; ring

/-- `d2_eta()` / `d2_eta_grid()` (world.py 4258, 4263, 4216): IL_D2's execution term `D2_B r (1 − s / top)`, `s` the
larger neighbour similarity. -/
noncomputable def d2eta (B r s top : ℝ) : ℝ := B * r * (1 - s / top)

/-- **IL_D2 alone makes the interleaving effect grow with similarity.** The blocked arm builds more commonality
(`r_B > r_I`), so the D2 part of interleaved-minus-blocked, `B (r_I − r_B)(1 − s/top)`, is negative and rises with
`s`: an IL3-style ordering (high minus low `> 0`) with no discrimination learning at all. -/
theorem d2_effect_grows_with_similarity {B rB rI s s' top : ℝ} (hB : 0 < B) (hr : rI < rB) (htop : 0 < top)
    (hs : s < s') : d2eta B rI s top - d2eta B rB s top < d2eta B rI s' top - d2eta B rB s' top := by
  have h : s / top < s' / top := div_lt_div_of_pos_right hs htop
  unfold d2eta
  nlinarith [mul_pos (mul_pos hB (sub_pos.mpr hr)) (sub_pos.mpr h)]

end OpenProofsLD
