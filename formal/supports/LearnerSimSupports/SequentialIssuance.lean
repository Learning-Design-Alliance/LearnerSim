import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-!
# 7. Issuing at the first crossing of repeated reads (backs P4 under repeated reads)

The pipeline reads the posterior after every answer and issues the claim the first time it crosses the
threshold. On a finite population `Ω` (weights `μ ≥ 0`, claim true on `T`), the learner's history after
`t` answers is `hist t ω`, and the posterior after `t` answers is `post t ω`.

* (b) **Exact posterior.** If histories refine over time, the posterior is a function of the history,
  and it is the exact conditional probability of `T` given the history under this (true) finite model,
  then issuing at the first `t < N` with `post t ω ≥ θ t`, for any thresholds `θ t ≥ τ`, has precision
  at least `τ` (`first_crossing_true_mass`, `first_crossing_precision`). This is the finite optional
  stopping argument, proved directly: each set "first crossing at `t`" is a union of history cells, and
  on each cell the true mass is the posterior times the cell's mass.
* (a) **Misspecified posterior.** A two-read world where each single read is calibrated on its own
  issuing tail (precision exactly `τ = 1/2` on each) but issuing at the first crossing has precision 1/3
  (`misspecified_first_crossing`).

"Exact conditional probability" is written without division,
`post t ω * mass (cell) = trueMass (cell)`, so cells of mass zero impose nothing.
-/

namespace SequentialIssuance

open Finset

variable {Ω H : Type*} [Fintype Ω] [DecidableEq Ω] [DecidableEq H]

/-- Weighted mass of a set. -/
def mass (μ : Ω → ℝ) (E : Finset Ω) : ℝ := ∑ ω ∈ E, μ ω

/-- Weighted mass of the part of a set where the claim is true. -/
def trueMass (μ : Ω → ℝ) (T E : Finset Ω) : ℝ := ∑ ω ∈ E, if ω ∈ T then μ ω else 0

/-- The cell of `ω` under the observation `c`: the learners with the same observation. -/
def cell (c : Ω → H) (ω : Ω) : Finset Ω := univ.filter fun ω' => c ω' = c ω

/-- **Cells.** If a set is a union of cells of `c`, the posterior is exact on each cell and at least `τ`
on the set, then the true mass of the set is at least `τ` times its mass. -/
theorem cells_true_mass (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (T : Finset Ω) (c : Ω → H) (post : Ω → ℝ)
    (hexact : ∀ ω, post ω * mass μ (cell c ω) = trueMass μ T (cell c ω))
    (S : Finset Ω) (hclosed : ∀ ω ∈ S, ∀ ω', c ω' = c ω → ω' ∈ S) (τ : ℝ)
    (hS : ∀ ω ∈ S, τ ≤ post ω) :
    τ * mass μ S ≤ trueMass μ T S := by
  have hmaps : ∀ ω ∈ S, c ω ∈ S.image c := fun ω hω => mem_image_of_mem c hω
  have e1 := Finset.sum_fiberwise_of_maps_to hmaps μ
  have e2 := Finset.sum_fiberwise_of_maps_to hmaps (fun ω => if ω ∈ T then μ ω else 0)
  unfold mass trueMass
  rw [← e1, ← e2, Finset.mul_sum]
  refine Finset.sum_le_sum fun h hh => ?_
  obtain ⟨ω0, hω0, rfl⟩ := mem_image.1 hh
  have hfib : S.filter (fun ω => c ω = c ω0) = cell c ω0 := by
    ext ω
    simp only [cell, mem_filter, mem_univ, true_and]
    exact ⟨fun h => h.2, fun h => ⟨hclosed ω0 hω0 ω h, h⟩⟩
  rw [hfib]
  have hm : 0 ≤ mass μ (cell c ω0) := sum_nonneg fun ω _ => hμ ω
  calc τ * ∑ ω ∈ cell c ω0, μ ω ≤ post ω0 * mass μ (cell c ω0) :=
        mul_le_mul_of_nonneg_right (hS ω0 hω0) hm
    _ = _ := hexact ω0

/-- The learner first crosses at read `t`: at or above `θ t` at `t`, below `θ s` at every earlier read. -/
def firstCross (post : ℕ → Ω → ℝ) (θ : ℕ → ℝ) (t : ℕ) (ω : Ω) : Prop :=
  θ t ≤ post t ω ∧ ∀ s < t, post s ω < θ s

/-- The learners who first cross at read `t`. -/
noncomputable def stoppedAt (post : ℕ → Ω → ℝ) (θ : ℕ → ℝ) (t : ℕ) : Finset Ω :=
  by classical exact univ.filter (firstCross post θ t)

/-- The learners issued the claim within the first `N` reads. -/
noncomputable def issuedBy (post : ℕ → Ω → ℝ) (θ : ℕ → ℝ) (N : ℕ) : Finset Ω :=
  (range N).biUnion (stoppedAt post θ)

omit [DecidableEq Ω] in
theorem mem_stoppedAt {post : ℕ → Ω → ℝ} {θ : ℕ → ℝ} {t : ℕ} {ω : Ω} :
    ω ∈ stoppedAt post θ t ↔ firstCross post θ t ω := by
  classical
  simp [stoppedAt]

omit [DecidableEq Ω] in
theorem stoppedAt_disjoint (post : ℕ → Ω → ℝ) (θ : ℕ → ℝ) (N : ℕ) :
    ((range N : Finset ℕ) : Set ℕ).PairwiseDisjoint (stoppedAt post θ) := by
  intro s _ t _ hst
  rw [Function.onFun, Finset.disjoint_left]
  intro ω hs ht
  rw [mem_stoppedAt] at hs ht
  rcases lt_or_gt_of_ne hst with h | h
  · exact absurd hs.1 (not_le.2 (ht.2 s h))
  · exact absurd ht.1 (not_le.2 (hs.2 t h))

/-- **(b), division-free.** Under the exact posterior of the true finite model, the true mass of the
learners issued at their first crossing is at least `τ` times their mass. -/
theorem first_crossing_true_mass (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (T : Finset Ω)
    (hist : ℕ → Ω → H) (post : ℕ → Ω → ℝ)
    (hrefine : ∀ s t, s ≤ t → ∀ ω ω', hist t ω' = hist t ω → hist s ω' = hist s ω)
    (hadapted : ∀ t ω ω', hist t ω' = hist t ω → post t ω' = post t ω)
    (hexact : ∀ t ω, post t ω * mass μ (cell (hist t) ω) = trueMass μ T (cell (hist t) ω))
    (θ : ℕ → ℝ) (τ : ℝ) (hθ : ∀ t, τ ≤ θ t) (N : ℕ) :
    τ * mass μ (issuedBy post θ N) ≤ trueMass μ T (issuedBy post θ N) := by
  have hd := stoppedAt_disjoint post θ N
  have e1 : mass μ (issuedBy post θ N) = ∑ t ∈ range N, mass μ (stoppedAt post θ t) := by
    unfold mass issuedBy; exact Finset.sum_biUnion hd
  have e2 : trueMass μ T (issuedBy post θ N) = ∑ t ∈ range N, trueMass μ T (stoppedAt post θ t) := by
    unfold trueMass issuedBy; exact Finset.sum_biUnion hd
  rw [e1, e2, Finset.mul_sum]
  refine Finset.sum_le_sum fun t _ => ?_
  refine cells_true_mass μ hμ T (hist t) (post t) (hexact t) _ ?_ τ ?_
  · intro ω hω ω' hc
    rw [mem_stoppedAt] at hω ⊢
    refine ⟨by rw [hadapted t ω ω' hc]; exact hω.1, fun s hs => ?_⟩
    rw [hadapted s ω ω' (hrefine s t hs.le ω ω' hc)]
    exact hω.2 s hs
  · intro ω hω
    exact (hθ t).trans (mem_stoppedAt.1 hω).1

/-- **(b)** Precision at least `τ` for the first-crossing rule, when anyone is issued. -/
theorem first_crossing_precision (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (T : Finset Ω)
    (hist : ℕ → Ω → H) (post : ℕ → Ω → ℝ)
    (hrefine : ∀ s t, s ≤ t → ∀ ω ω', hist t ω' = hist t ω → hist s ω' = hist s ω)
    (hadapted : ∀ t ω ω', hist t ω' = hist t ω → post t ω' = post t ω)
    (hexact : ∀ t ω, post t ω * mass μ (cell (hist t) ω) = trueMass μ T (cell (hist t) ω))
    (θ : ℕ → ℝ) (τ : ℝ) (hθ : ∀ t, τ ≤ θ t) (N : ℕ) (hpos : 0 < mass μ (issuedBy post θ N)) :
    τ ≤ trueMass μ T (issuedBy post θ N) / mass μ (issuedBy post θ N) := by
  rw [le_div_iff₀ hpos]
  exact first_crossing_true_mass μ hμ T hist post hrefine hadapted hexact θ τ hθ N

/-! ## (a) The misspecified two-read world -/

/-- Three learner types of weight 1/3. -/
noncomputable def exμ : Fin 3 → ℝ := fun _ => 1/3
/-- The claim is true only for type 0. -/
def exT : Finset (Fin 3) := {0}
/-- Read 0 puts types 0 and 1 at 1/2; read 1 puts types 0 and 2 at 1/2; everything else at 0. -/
noncomputable def exPost (t : ℕ) : Fin 3 → ℝ := if t = 0 then ![1/2, 1/2, 0] else ![1/2, 0, 1/2]
/-- The single-read issuing tail at read `t` (threshold 1/2). -/
noncomputable def exTail (t : ℕ) : Finset (Fin 3) :=
  by classical exact univ.filter fun ω => (1/2 : ℝ) ≤ exPost t ω

theorem ex_tail0 : exTail 0 = {0, 1} := by
  ext ω; fin_cases ω <;> simp [exTail, exPost]

theorem ex_tail1 : exTail 1 = {0, 2} := by
  ext ω; fin_cases ω <;> simp [exTail, exPost]

theorem ex_issued : issuedBy exPost (fun _ => 1/2) 2 = univ := by
  ext ω
  simp only [mem_univ, iff_true, issuedBy, mem_biUnion, mem_range, mem_stoppedAt, firstCross]
  fin_cases ω
  · exact ⟨0, by norm_num, by simp [exPost], fun s hs => absurd hs (Nat.not_lt_zero s)⟩
  · exact ⟨0, by norm_num, by simp [exPost], fun s hs => absurd hs (Nat.not_lt_zero s)⟩
  · refine ⟨1, by norm_num, by simp [exPost], fun s hs => ?_⟩
    obtain rfl : s = 0 := by omega
    simp [exPost]

/-- **(a)** Each single read is calibrated on its issuing tail (predicted mass equals true mass there,
so precision is exactly `1/2 = τ`), but issuing at the first crossing gives precision `1/3 < 1/2`. -/
theorem misspecified_first_crossing :
    (∑ ω ∈ exTail 0, exμ ω * exPost 0 ω = trueMass exμ exT (exTail 0)) ∧
    (∑ ω ∈ exTail 1, exμ ω * exPost 1 ω = trueMass exμ exT (exTail 1)) ∧
    trueMass exμ exT (exTail 0) / mass exμ (exTail 0) = 1/2 ∧
    trueMass exμ exT (exTail 1) / mass exμ (exTail 1) = 1/2 ∧
    trueMass exμ exT (issuedBy exPost (fun _ => 1/2) 2) /
      mass exμ (issuedBy exPost (fun _ => 1/2) 2) = 1/3 := by
  rw [ex_tail0, ex_tail1, ex_issued]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;>
    simp [trueMass, mass, exμ, exT, exPost, Fin.sum_univ_three] <;> norm_num

/-! ## Approximately exact posterior -/

/-- **Approximately exact posterior.** The model's posterior `postHat` is a function of the history and is within
`η` of the exact posterior `postStar` at every read (`postStar` is the exact conditional probability under the true
finite model). Issuing at the first read `t < N` where `postHat t ω ≥ θ t`, with every `θ t ≥ τ`, gives true mass at
least `(τ − η)` times the issued mass. -/
theorem first_crossing_approx_true_mass (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (T : Finset Ω)
    (hist : ℕ → Ω → H) (postHat postStar : ℕ → Ω → ℝ)
    (hrefine : ∀ s t, s ≤ t → ∀ ω ω', hist t ω' = hist t ω → hist s ω' = hist s ω)
    (hadapted : ∀ t ω ω', hist t ω' = hist t ω → postHat t ω' = postHat t ω)
    (hexact : ∀ t ω, postStar t ω * mass μ (cell (hist t) ω) = trueMass μ T (cell (hist t) ω))
    (η : ℝ) (hclose : ∀ t ω, |postHat t ω - postStar t ω| ≤ η)
    (θ : ℕ → ℝ) (τ : ℝ) (hθ : ∀ t, τ ≤ θ t) (N : ℕ) :
    (τ - η) * mass μ (issuedBy postHat θ N) ≤ trueMass μ T (issuedBy postHat θ N) := by
  have hd := stoppedAt_disjoint postHat θ N
  have e1 : mass μ (issuedBy postHat θ N) = ∑ t ∈ range N, mass μ (stoppedAt postHat θ t) := by
    unfold mass issuedBy; exact Finset.sum_biUnion hd
  have e2 : trueMass μ T (issuedBy postHat θ N)
      = ∑ t ∈ range N, trueMass μ T (stoppedAt postHat θ t) := by
    unfold trueMass issuedBy; exact Finset.sum_biUnion hd
  rw [e1, e2, Finset.mul_sum]
  refine Finset.sum_le_sum fun t _ => ?_
  refine cells_true_mass μ hμ T (hist t) (postStar t) (hexact t) _ ?_ (τ - η) ?_
  · intro ω hω ω' hc
    rw [mem_stoppedAt] at hω ⊢
    refine ⟨by rw [hadapted t ω ω' hc]; exact hω.1, fun s hs => ?_⟩
    rw [hadapted s ω ω' (hrefine s t hs.le ω ω' hc)]
    exact hω.2 s hs
  · intro ω hω
    have h1 := (hθ t).trans (mem_stoppedAt.1 hω).1
    have h2 := (abs_le.1 (hclose t ω)).2
    linarith

/-- **`first_crossing_approx`.** With a posterior within `η` of the exact one at every read, first-crossing
precision is at least `τ − η` (when anyone is issued). -/
theorem first_crossing_approx (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (T : Finset Ω)
    (hist : ℕ → Ω → H) (postHat postStar : ℕ → Ω → ℝ)
    (hrefine : ∀ s t, s ≤ t → ∀ ω ω', hist t ω' = hist t ω → hist s ω' = hist s ω)
    (hadapted : ∀ t ω ω', hist t ω' = hist t ω → postHat t ω' = postHat t ω)
    (hexact : ∀ t ω, postStar t ω * mass μ (cell (hist t) ω) = trueMass μ T (cell (hist t) ω))
    (η : ℝ) (hclose : ∀ t ω, |postHat t ω - postStar t ω| ≤ η)
    (θ : ℕ → ℝ) (τ : ℝ) (hθ : ∀ t, τ ≤ θ t) (N : ℕ) (hpos : 0 < mass μ (issuedBy postHat θ N)) :
    τ - η ≤ trueMass μ T (issuedBy postHat θ N) / mass μ (issuedBy postHat θ N) := by
  rw [le_div_iff₀ hpos]
  exact first_crossing_approx_true_mass μ hμ T hist postHat postStar hrefine hadapted hexact η hclose θ τ hθ N

/-! ### The bound `τ − η` is attained -/

/-- Two types of weight 1/2; the claim is true for type 0. -/
noncomputable def apμ : Fin 2 → ℝ := fun _ => 1/2
/-- The claim is true for type 0 only. -/
def apT : Finset (Fin 2) := {0}
/-- No answer distinguishes the two types: one history for everyone. -/
def apHist : ℕ → Fin 2 → Unit := fun _ _ => ()
/-- The exact posterior: 1/2 for everyone. -/
noncomputable def apStar : ℕ → Fin 2 → ℝ := fun _ _ => 1/2
/-- The model's posterior: 3/4 for everyone, within `η = 1/4` of the exact one. -/
noncomputable def apHat : ℕ → Fin 2 → ℝ := fun _ _ => 3/4

theorem ap_issued : issuedBy apHat (fun _ => 3/4) 1 = univ := by
  ext ω
  simp only [mem_univ, iff_true, issuedBy, mem_biUnion, mem_range, mem_stoppedAt, firstCross]
  exact ⟨0, by norm_num, by simp [apHat], fun s hs => absurd hs (Nat.not_lt_zero s)⟩

/-- **Attained.** In this one-read world every hypothesis of `first_crossing_approx` holds with `τ = 3/4`,
`η = 1/4`, and first-crossing precision is exactly `1/2 = τ − η`. -/
theorem first_crossing_approx_attained :
    (∀ t ω, apStar t ω * mass apμ (cell (apHist t) ω) = trueMass apμ apT (cell (apHist t) ω)) ∧
    (∀ t ω, |apHat t ω - apStar t ω| ≤ 1/4) ∧
    trueMass apμ apT (issuedBy apHat (fun _ => 3/4) 1) / mass apμ (issuedBy apHat (fun _ => 3/4) 1)
      = 3/4 - 1/4 := by
  have hcell : ∀ t (ω : Fin 2), cell (apHist t) ω = univ := by
    intro t ω; ext ω'; simp [cell, apHist]
  refine ⟨fun t ω => ?_, fun t ω => ?_, ?_⟩
  · rw [hcell]; simp [mass, trueMass, apStar, apμ, apT, Fin.sum_univ_two]
  · simp [apHat, apStar]; norm_num [abs_of_pos]
  · rw [ap_issued]; simp [mass, trueMass, apμ, apT, Fin.sum_univ_two]; norm_num

end SequentialIssuance
