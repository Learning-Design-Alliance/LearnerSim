import LearnerSimSpec.Observation
import LearnerSimSupports.RivalBacklog

/-!
# Spec of version 1.1.0: the school day's call structure (`model/world.py` `school_day`, `effort`, `attribute`)

What `school_day` calls, and when, on the 1.1.0 release base (SIT_SCHED 0, SIT_MASS 0, TWO_STORE off, ABSENT_DAYS 0):

1. `decay_to(w, calendar(w.day))` once, then `lessons(w)`;
2. for each taught domain `d` in turn: `tau = effort(w, all, d)` **once**; then slot by slot, each learner still
   practising makes `attempt(..., tau = tau - 0.05 slot)`; after a failure the learner may stop (`quit_chance`);
3. after every domain: `w.helpless *= HELP_DECAY`, the day state's AR(1) step, intrinsic growth, the peak;
4. `w.day += 1`.

`attribute` (called inside `attempt` on a learner's own, ungamed practice) moves `w.helpless[., d]`, `w.beta[., d]`
and `w.goal_state[., d, PAV]` at once; `effort` reads `w.helpless[., d]` only at step 2, so an attribution reaches
effort first on the next school day, after one HELP_DECAY. Within a sitting the effort of every slot is fixed before
the sitting starts (`taus_fixed`). This is the timing a proof about the post-error change has to model (#332).

The learner state is abstract here (`σ`): `eff` is `effort`, `att` an attempt at a given tau, `quit` the stop draw.
-/

namespace LearnerSimSpec.SchoolDay

/-- The slot loop of one domain from slot `j`, with `n` slots planned and effort `τ` read before the loop: slot `j`'s
attempt gets `τ - dec j` (`dec` is the `0.05`); a failure followed by a quit ends the loop. Returns the state and the
taus passed, in order. -/
def slots {σ : Type*} (dec τ : ℝ) (att : σ → ℝ → σ × Bool) (quit : σ → ℕ → Bool) : ℕ → ℕ → σ → σ × List ℝ
  | _, 0, s => (s, [])
  | j, n + 1, s =>
    let r := att s (τ - dec * j)
    if !r.2 && quit r.1 j then (r.1, [τ - dec * j])
    else ((slots dec τ att quit (j + 1) n r.1).1, (τ - dec * j) :: (slots dec τ att quit (j + 1) n r.1).2)

/-- One domain of `school_day`: `effort` read once from the state at the domain's start, then the slots. -/
def domainDay {σ : Type*} (dec : ℝ) (eff : σ → ℝ) (att : σ → ℝ → σ × Bool) (quit : σ → ℕ → Bool) (count : ℕ)
    (s : σ) : σ × List ℝ :=
  slots dec (eff s) att quit 0 count s

/-- **Effort is fixed before the sitting**: the taus passed are a prefix of `τ - dec j, j = 0, 1, ...`, whatever
the attempts return and however their state moves. -/
theorem slots_taus {σ : Type*} (dec τ : ℝ) (att : σ → ℝ → σ × Bool) (quit : σ → ℕ → Bool) :
    ∀ (n j : ℕ) (s : σ), ∃ k ≤ n, (slots dec τ att quit j n s).2 =
      (List.range' j k).map (fun i : ℕ => τ - dec * i)
  | 0, j, s => ⟨0, le_rfl, rfl⟩
  | n + 1, j, s => by
    simp only [slots]
    split_ifs
    · exact ⟨1, by omega, rfl⟩
    · obtain ⟨k, hk, h⟩ := slots_taus dec τ att quit n (j + 1) (att s (τ - dec * j)).1
      refine ⟨k + 1, by omega, ?_⟩
      rw [h, List.range'_succ]; rfl

theorem taus_fixed {σ : Type*} (dec : ℝ) (eff : σ → ℝ) (att : σ → ℝ → σ × Bool) (quit : σ → ℕ → Bool) (count : ℕ)
    (s : σ) : ∃ k ≤ count, (domainDay dec eff att quit count s).2 =
      (List.range k).map (fun i : ℕ => eff s - dec * i) := by
  obtain ⟨k, hk, h⟩ := slots_taus dec (eff s) att quit count 0 s
  exact ⟨k, hk, by rw [domainDay, h, List.range_eq_range']⟩

/-- **The attempts' outcomes do not reach the sitting's effort**: two runs from the same state, with any two attempt
rules (one where an attribution moves helplessness, one where it does not), pass taus that agree slot by slot. -/
theorem effort_ignores_outcomes {σ : Type*} (dec : ℝ) (eff : σ → ℝ) (att att' : σ → ℝ → σ × Bool)
    (quit quit' : σ → ℕ → Bool) (count : ℕ) (s : σ) (i : ℕ)
    (h1 : i < (domainDay dec eff att quit count s).2.length)
    (h2 : i < (domainDay dec eff att' quit' count s).2.length) :
    (domainDay dec eff att quit count s).2[i] = (domainDay dec eff att' quit' count s).2[i] := by
  obtain ⟨k, -, hk⟩ := taus_fixed dec eff att quit count s
  obtain ⟨k', -, hk'⟩ := taus_fixed dec eff att' quit' count s
  simp only [hk, hk', List.getElem_map, List.getElem_range]

/-! ## Helplessness reaches effort on the next school day -/

/-- `w.helpless[., d]` at the start of each school day: `h (t + 1) = HELP_DECAY (h t + Δ t)`, `Δ t` the day's
attributions (`+HELP_TAU` for each failure attributed to ability, `-EFF_TAU` for each attributed to effort). -/
def helpless (HD : ℝ) (h0 : ℝ) (Δ : ℕ → ℝ) : ℕ → ℝ
  | 0 => h0
  | t + 1 => HD * (helpless HD h0 Δ t + Δ t)

/-- Effort on day `t` reads `h t`, which depends only on the attributions of earlier days. -/
theorem helpless_ignores_today (HD h0 : ℝ) (Δ Δ' : ℕ → ℝ) (t : ℕ) (h : ∀ u < t, Δ u = Δ' u) :
    helpless HD h0 Δ t = helpless HD h0 Δ' t := by
  induction t with
  | zero => rfl
  | succ t ih =>
    simp only [helpless]
    rw [ih (fun u hu => h u (by omega)), h t (by omega)]

/-- A day's attributions enter the next day's helplessness once, multiplied by HELP_DECAY. -/
theorem helpless_next (HD h0 : ℝ) (Δ : ℕ → ℝ) (t : ℕ) :
    helpless HD h0 Δ (t + 1) = HD * helpless HD h0 Δ t + HD * Δ t := by
  simp only [helpless]; ring

/-! ## The post-error change within a sitting is not signed

`RivalBacklog.postErrorShift`'s docstring reads the within-sitting change as `−g (1 − fl) ≤ 0`: effort is fixed for
the day, so only the smaller gain of a failed attempt acts. The code has a second within-sitting channel that the
docstring leaves out: a misconception error on a trap item is followed, in the same `attempt`, by `correct_error`,
which lowers the fragment's priority and raises the schema's cue. The fragment's readout is a stable threshold, so the
correction can switch it off for the rest of the sitting: the next trap answer on that component and framing then has
chance `p` where, after a success that triggered no correction, it had 0 (`postError_within_sitting_positive`). -/

/-- **After a misconception error, the next trap answer can be more likely correct than after a success.** If the
correction lowers the readout chance below what the success leaves (`hlt`), some learners' thresholds lie between:
the success leaves the fragment answering (chance 0), the error and its correction switch it off (chance `p`). -/
theorem postError_within_sitting_positive (c : Observation.C) {p mis frac sc frac' hyper pk : ℝ} (hK : 0 < c.misK)
    (hlt : Observation.misAfter c mis frac hyper pk - frac * Observation.scAfter c sc hyper < mis - frac' * sc) :
    ∃ u, Observation.correctChance c p mis frac' sc u = 0 ∧
      Observation.correctChance c p (Observation.misAfter c mis frac hyper pk) frac
        (Observation.scAfter c sc hyper) u = p := by
  refine ⟨Practice.sigmoid (c.misK * (Observation.misAfter c mis frac hyper pk - frac *
    Observation.scAfter c sc hyper)), ?_, ?_⟩
  · unfold Observation.correctChance
    rw [if_pos]
    unfold Observation.fires Practice.sigmoid
    apply one_div_lt_one_div_of_lt (by have := Real.exp_pos (-(c.misK * (mis - frac' * sc))); linarith)
    have : Real.exp (-(c.misK * (mis - frac' * sc))) < Real.exp (-(c.misK *
        (Observation.misAfter c mis frac hyper pk - frac * Observation.scAfter c sc hyper))) :=
      Real.exp_lt_exp.2 (by nlinarith)
    linarith
  · unfold Observation.correctChance
    rw [if_neg]
    unfold Observation.fires; exact lt_irrefl _

/-- The hypothesis of `postError_within_sitting_positive` is met, whatever theta the success leaves, by a learner whose
schema cue is still 0 and whose correction is partial: then the success leaves the readout at `MIS_K mis`, and the
correction lowers the priority to `mis (1 - x)` while the cue becomes non-negative. -/
theorem postError_hyp_met (c : Observation.C) {mis frac frac' hyper pk : ℝ} (hm : 0 < mis) (hf : 0 ≤ frac)
    (hx0 : 0 < c.misCorrect * frac * hyper) (hx1 : c.misCorrect * frac * hyper ≤ 1)
    (hfl : c.misFloor * pk ≤ mis * (1 - c.misCorrect * frac * hyper)) (hsm : 0 ≤ c.scMax)
    (hy : 0 ≤ c.scErr * hyper) :
    Observation.misAfter c mis frac hyper pk - frac * Observation.scAfter c 0 hyper < mis - frac' * 0 := by
  unfold Observation.misAfter
  rw [min_eq_right hx1, max_eq_right hfl]
  have hsc : 0 ≤ Observation.scAfter c 0 hyper := by
    unfold Observation.scAfter; apply le_min hsm; nlinarith
  have : 0 ≤ frac * Observation.scAfter c 0 hyper := mul_nonneg hf hsc
  nlinarith

/-- The existing lemma's algebra stands (restated): across days the change in the answer logit is
`postErrorShift`, signed by `postError_shift_nonneg_iff`. What fails is only its within-sitting reading. -/
theorem postError_across_days (pa pe HT ET k g fl : ℝ) :
    0 ≤ RivalBacklog.postErrorShift pa pe HT ET k g fl ↔ k * pa * HT + g * (1 - fl) ≤ k * pe * ET :=
  RivalBacklog.postError_shift_nonneg_iff pa pe HT ET k g fl

end LearnerSimSpec.SchoolDay
