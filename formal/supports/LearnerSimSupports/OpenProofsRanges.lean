import LearnerSimSupports.RivalBacklog

/-!
# Proved conditions that constrain unsourced constants

Each result turns a proved sign or region condition into a condition on constants that `model/constants.yaml` flags
unsourced. The constants stay symbolic; a range follows only once a target's direction is adopted, and the box and
band arithmetic is done with Z3 (`formal/supports/tests/z3_constant_ranges.py`). Every witness is synthetic.

* **HELP_TAU and EFF_TAU, across days** (`postError_lagged_nonneg_iff`, `postError_nonneg_needs`,
  `default_on_negative_side`). In school-day practice effort is computed once per day per domain (`school_day`,
  `tau = effort(w, np.arange(n), d)`), so `attribute()`'s change to `w.helpless` reaches effort only on later days, and
  `school_day` multiplies `w.helpless` by HELP_DECAY at each day's end. An error's effect on the logit `m` school days
  later is `−ZETA · HELP_DECAY^m · (p_a HELP_TAU − p_e EFF_TAU)`, less the smaller gain. Its sign is non-negative
  exactly on one side of a line in (HELP_TAU, EFF_TAU), and only if `p_e EFF_TAU ≥ p_a HELP_TAU`, whatever ZETA,
  HELP_DECAY and the lag.
* **The contrast loading and a negative far path** (`contrast_crossPath_normal_eqs`, `contrast_crossPath_neg_iff`,
  `contrast_threshold_le`). With self-concept `a M − A V + g + u` and classical measurement error, the population cross
  path on the far domain is negative exactly when `A (1 + sm − ρ²) > a ρ sm + c (1 + sm − ρ)`; with no general factor
  and the achievement correlation and error in a box, a bound on `A / a` follows.
* **The autonomy constants** (`autGap_pos_iff`, `aut_region`). `weekly_adolescence`'s gap
  `max(0, AUT_NEED0 + AUT_P p − offer)` is positive exactly when `AUT_NEED0 + AUT_P p > offer`; the form's own claim (no
  gap before onset, `p ≤ 1/2`; a gap at full puberty, `p → 1`, in an elementary class) holds for every puberty level
  exactly when `AUT_ELEM − AUT_P < AUT_NEED0 ≤ AUT_ELEM − AUT_P / 2`. This is the mechanism's claim, not a target.
-/

namespace OpenProofsRanges

open Real

/-! ## HELP_TAU and EFF_TAU -/

/-- **The lagged post-error change.** `m` school days after an error, the helplessness change has been multiplied by
`D = HELP_DECAY` `m` times; the change in the logit is `RivalBacklog.postErrorShift` with `k = ζ D^m`. It is
non-negative exactly when `ζ D^m p_a HT + g (1 − fl) ≤ ζ D^m p_e ET`. -/
theorem postError_lagged_nonneg_iff (pa pe HT ET ζ D g fl : ℝ) (m : ℕ) :
    0 ≤ RivalBacklog.postErrorShift pa pe HT ET (ζ * D ^ m) g fl ↔
      ζ * D ^ m * pa * HT + g * (1 - fl) ≤ ζ * D ^ m * pe * ET :=
  RivalBacklog.postError_shift_nonneg_iff pa pe HT ET (ζ * D ^ m) g fl

/-- **A necessary condition, free of ZETA, HELP_DECAY, the lag and the gain**: with `ζ D^m > 0` and a smaller gain
after a failure (`g (1 − fl) ≥ 0`), a non-negative change needs `p_a HELP_TAU ≤ p_e EFF_TAU`. -/
theorem postError_nonneg_needs {pa pe HT ET ζ D g fl : ℝ} {m : ℕ} (hk : 0 < ζ * D ^ m) (hg : 0 ≤ g * (1 - fl))
    (h : 0 ≤ RivalBacklog.postErrorShift pa pe HT ET (ζ * D ^ m) g fl) : pa * HT ≤ pe * ET := by
  rw [postError_lagged_nonneg_iff] at h
  have h' : ζ * D ^ m * (pa * HT) ≤ ζ * D ^ m * (pe * ET) := by nlinarith
  exact le_of_mul_le_mul_left h' hk

/-- **The defaults (HELP_TAU .3, EFF_TAU .15) sit on the negative side** whenever ability attributions of a failure
are more than half as common as effort attributions (`p_a > p_e / 2`, with `p_e > 0`), at any ZETA, decay and lag. -/
theorem default_on_negative_side {pa pe ζ D g fl : ℝ} {m : ℕ} (hk : 0 < ζ * D ^ m) (hg : 0 ≤ g * (1 - fl))
    (hr : pe / 2 < pa) : RivalBacklog.postErrorShift pa pe 0.3 0.15 (ζ * D ^ m) g fl < 0 := by
  by_contra h
  push_neg at h
  have := postError_nonneg_needs hk hg h
  linarith

/-! ## The contrast loading and a negative far path -/

/-- The determinant of the observed achievements' covariance (as `RivalBacklog.det2`). -/
def det2 (ρ sm sv : ℝ) : ℝ := (1 + sm) * (1 + sv) - ρ ^ 2

/-- The cross path with a contrast: self-concept `a M − A V + g + u`, regressed on the two observed achievements. -/
noncomputable def crossPathC (a A c ρ sm sv : ℝ) : ℝ :=
  (a * ρ * sm + c * (1 + sm - ρ) - A * (1 + sm - ρ ^ 2)) / det2 ρ sm sv

/-- The own-domain path in the same regression. -/
noncomputable def ownPathC (a A c ρ sm sv : ℝ) : ℝ :=
  (a * (1 + sv - ρ ^ 2) + c * (1 + sv - ρ) - A * ρ * sv) / det2 ρ sm sv

/-- The two paths solve the normal equations: covariances of self-concept with observed maths `a − A ρ + c` and with
observed verbal `a ρ − A + c`. -/
theorem contrast_crossPath_normal_eqs {a A c ρ sm sv : ℝ} (hdet : det2 ρ sm sv ≠ 0) :
    (1 + sm) * ownPathC a A c ρ sm sv + ρ * crossPathC a A c ρ sm sv = a - A * ρ + c ∧
      ρ * ownPathC a A c ρ sm sv + (1 + sv) * crossPathC a A c ρ sm sv = a * ρ - A + c := by
  unfold ownPathC crossPathC
  unfold det2 at hdet ⊢
  constructor
  · field_simp; ring
  · field_simp; ring

theorem det2_pos {ρ sm sv : ℝ} (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) (hsm : 0 ≤ sm) (hsv : 0 ≤ sv) : 0 < det2 ρ sm sv := by
  unfold det2; nlinarith [mul_nonneg hsm hsv]

/-- **The far path is negative exactly when the contrast clears a threshold.** -/
theorem contrast_crossPath_neg_iff {a A c ρ sm sv : ℝ} (hρ0 : 0 ≤ ρ) (hρ1 : ρ < 1) (hsm : 0 ≤ sm) (hsv : 0 ≤ sv) :
    crossPathC a A c ρ sm sv < 0 ↔ a * ρ * sm + c * (1 + sm - ρ) < A * (1 + sm - ρ ^ 2) := by
  unfold crossPathC
  rw [div_neg_iff]
  have hd := det2_pos hρ0 hρ1 hsm hsv
  constructor
  · rintro (⟨_, h⟩ | ⟨h, _⟩)
    · exact absurd h (not_lt.mpr hd.le)
    · linarith
  · intro h; right; exact ⟨by linarith, hd⟩

/-- **The threshold over a box, with no general factor**: the ratio `A / a` that makes the far path negative is
`ρ sm / (1 + sm − ρ²)`, increasing in the achievement correlation `ρ` and the error ratio `sm`; so over
`0 ≤ ρ ≤ ρmax < 1`, `0 ≤ sm ≤ smax` it never exceeds `ρmax smax / (1 + smax − ρmax²)`. Cross-multiplied. -/
theorem contrast_threshold_le {ρ sm ρmax smax : ℝ} (hρ0 : 0 ≤ ρ) (hρ : ρ ≤ ρmax) (hρ1 : ρmax < 1)
    (hsm0 : 0 ≤ sm) (hsm : sm ≤ smax) :
    ρ * sm * (1 + smax - ρmax ^ 2) ≤ ρmax * smax * (1 + sm - ρ ^ 2) := by
  have hρm0 : 0 ≤ ρmax := hρ0.trans hρ
  have hs0 : 0 ≤ smax := hsm0.trans hsm
  have hpp : ρ * ρmax ≤ 1 := by nlinarith
  nlinarith [mul_nonneg (mul_nonneg hρ0 (sub_nonneg.2 hsm)) (sub_nonneg.2 hpp),
    mul_nonneg hs0 (sub_nonneg.2 hρ), mul_nonneg (mul_nonneg hsm0 hs0) (sub_nonneg.2 hρ),
    mul_nonneg (mul_nonneg (mul_nonneg hρ0 hρm0) hsm0) (sub_nonneg.2 hρ)]

/-- At the DV1 band's upper end (ρ .35) and an error ratio up to 1 (reliability 1/2), the threshold is below .19. -/
theorem contrast_threshold_box_value : (0.35 : ℝ) * 1 / (1 + 1 - 0.35 ^ 2) < 0.19 := by norm_num

/-! ## The autonomy constants -/

/-- `weekly_adolescence`'s gap `max(0, AUT_NEED0 + AUT_P p − offer)`. -/
noncomputable def autGap (need0 P p offer : ℝ) : ℝ := max 0 (need0 + P * p - offer)

theorem autGap_pos_iff (need0 P p offer : ℝ) : 0 < autGap need0 P p offer ↔ offer < need0 + P * p := by
  unfold autGap
  rw [lt_max_iff]
  constructor
  · rintro (h | h)
    · exact absurd h (lt_irrefl 0)
    · linarith
  · intro h; right; linarith

/-- **The region of the form's claim.** With `AUT_P ≥ 0`: no gap at any puberty level up to 1/2 and a gap at every
level near 1 (all `p ∈ (p₁, 1]` for some `p₁ < 1`) in an elementary class, exactly when
`AUT_ELEM − AUT_P < AUT_NEED0 ≤ AUT_ELEM − AUT_P / 2`. -/
theorem aut_region {need0 P E : ℝ} (hP : 0 ≤ P) :
    ((∀ p, p ≤ 1 / 2 → autGap need0 P p E = 0) ∧ 0 < autGap need0 P 1 E) ↔
      (E - P < need0 ∧ need0 ≤ E - P / 2) := by
  constructor
  · rintro ⟨h0, h1⟩
    have a := h0 (1 / 2) le_rfl
    rw [autGap_pos_iff] at h1
    unfold autGap at a
    have : need0 + P * (1 / 2) - E ≤ 0 := by
      have := le_max_right 0 (need0 + P * (1 / 2) - E); linarith
    constructor <;> linarith
  · rintro ⟨h1, h2⟩
    refine ⟨fun p hp => ?_, ?_⟩
    · unfold autGap
      apply max_eq_left
      nlinarith
    · rw [autGap_pos_iff]; linarith

end OpenProofsRanges
