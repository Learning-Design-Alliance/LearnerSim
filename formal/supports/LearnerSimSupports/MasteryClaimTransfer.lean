import LearnerSimAudit.ScopedMasteryClaim
import LearnerSimSupports.CalibrationTransfer

/-!
# P6: from the simulated population to a real one (a transfer premise, outside the core theorem)

`scoped_mastery_claim` gives claim precision at least `τ − ε` on the simulated population `S.population`. Read
that population as weights on a finite set of learner types `L` (each type's share of the list), and let a real
population be other weights on the same types. A type fixes everything the pipeline and the world see: its
evidence, hence whether the claim is issued, and whether the claim is true. If the two populations differ by at most
`δ` in total variation, then (`scoped_mastery_claim_transfer`)

* real claim precision is at least `q_sim − δ / mass_real(claimed)`, where `q_sim ≥ τ − ε` is the simulated
  precision, and
* over the whole population, the mass of false claims rises by at most `δ`.

The bound is attained (`scoped_mastery_claim_transfer_attained`).
-/

namespace MasteryClaimTransfer

open Finset ScopedMasteryClaim CalibrationTransfer

variable {L : Type} [Fintype L] [DecidableEq L]

/-- Whether the pipeline issues the claim to a learner of this type. -/
def issues (S : Setting L) (l : L) : Bool := S.reader (S.post (S.evidence l))

/-- The types the claim is issued to. -/
def claimedSet (S : Setting L) : Finset L := univ.filter fun l => issues S l = true

/-- The types for which the claim is true on the requirement's scope. -/
def trueSet (S : Setting L) (req : ClaimScope) : Finset L := univ.filter fun l => S.truth req l = true

/-- The simulated population as weights: each type's share of `S.population`. -/
noncomputable def simWeights (S : Setting L) (l : L) : ℝ :=
  (S.population.count l : ℝ) / S.population.length

omit [Fintype L] in
theorem sum_count_filter [Fintype L] (pop : List L) (p : L → Bool) :
    ∑ l ∈ univ.filter (fun l => p l = true), pop.count l = (pop.filter p).length := by
  induction pop with
  | nil => simp
  | cons a xs ih =>
    simp only [List.count_cons, Finset.sum_add_distrib, ih, List.filter_cons]
    by_cases ha : p a = true <;> simp [ha]

theorem mass_sim_filter (S : Setting L) (p : L → Bool) :
    mass (simWeights S) (univ.filter fun l => p l = true)
      = ((S.population.filter p).length : ℝ) / S.population.length := by
  unfold mass simWeights
  rw [← Finset.sum_div, ← sum_count_filter S.population p]
  push_cast
  rfl

theorem claimed_inter_true (S : Setting L) (req : ClaimScope) :
    claimedSet S ∩ trueSet S req = univ.filter fun l => (issues S l && S.truth req l) = true := by
  ext l; simp [claimedSet, trueSet]

omit [Fintype L] [DecidableEq L] in
theorem issued_eq (S : Setting L) : issued S = S.population.filter (issues S) := rfl

omit [Fintype L] [DecidableEq L] in
theorem issued_true_eq (S : Setting L) (req : ClaimScope) :
    (issued S).filter (S.truth req) = S.population.filter fun l => issues S l && S.truth req l := by
  rw [issued_eq, List.filter_filter]
  congr 1
  funext l
  exact Bool.and_comm _ _

/-- The simulated precision is the share of issued learners for whom the claim is true. -/
theorem sim_precision_eq (S : Setting L) (req : ClaimScope) (hI : 0 < (issued S).length) :
    precision (simWeights S) (claimedSet S) (trueSet S req)
      = (((issued S).filter (S.truth req)).length : ℝ) / (issued S).length := by
  have hn : (0 : ℝ) < S.population.length := by
    have := List.length_filter_le (issues S) S.population
    rw [← issued_eq] at this
    exact_mod_cast lt_of_lt_of_le hI this
  unfold precision
  rw [claimed_inter_true, mass_sim_filter, claimedSet, mass_sim_filter, ← issued_eq,
    ← issued_true_eq]
  field_simp

theorem sim_total (S : Setting L) (hI : 0 < (issued S).length) : ∑ l, simWeights S l = 1 := by
  have hn : (0 : ℝ) < S.population.length := by
    have := List.length_filter_le (issues S) S.population
    rw [← issued_eq] at this
    exact_mod_cast lt_of_lt_of_le hI this
  have h := mass_sim_filter S (fun _ => true)
  simp only [List.filter_true, Finset.filter_True] at h
  unfold mass at h
  rw [h]
  exact div_self hn.ne'

/-- **`scoped_mastery_claim_transfer` (P6).** If P0 to P5 hold on the simulated population and someone is issued
the claim there, the simulated precision `q_sim` is at least `τ − ε`. If a real population of the same types differs
from the simulated one by at most `δ` in total variation and gives the claimed types positive mass, real precision is
at least `q_sim − δ / mass_real(claimed)`, hence at least `τ − ε − δ / mass_real(claimed)`; and the real mass of
false claims is at most the simulated one plus `δ`. -/
theorem scoped_mastery_claim_transfer (S : Setting L) (req : ClaimScope)
    (p0 : P0_draws S) (p1 : P1_preClaimEvidence S) (p2 : P2_domainIsLatentCut S) (p3 : P3_readerIsMassRule S)
    (p4 : P4_calibrated S) (p5 : P5_scopeMatches S req)
    (hden : 0 < S.den) (hI : 0 < (issued S).length)
    (μreal : L → ℝ) (hreal : ∑ l, μreal l = 1) (δ : ℝ) (htv : tv (simWeights S) μreal ≤ δ)
    (hpos : 0 < mass μreal (claimedSet S)) :
    (S.tauN : ℝ) / S.den - S.epsN / S.den ≤ precision (simWeights S) (claimedSet S) (trueSet S req) ∧
    precision (simWeights S) (claimedSet S) (trueSet S req) - δ / mass μreal (claimedSet S)
      ≤ precision μreal (claimedSet S) (trueSet S req) ∧
    (S.tauN : ℝ) / S.den - S.epsN / S.den - δ / mass μreal (claimedSet S)
      ≤ precision μreal (claimedSet S) (trueSet S req) ∧
    mass μreal (claimedSet S \ trueSet S req) ≤ mass (simWeights S) (claimedSet S \ trueSet S req) + δ := by
  have hc := scoped_mastery_claim S req p0 p1 p2 p3 p4 p5
  unfold Conclusion at hc
  have hsum : ∑ l, simWeights S l = ∑ l, μreal l := by rw [sim_total S hI, hreal]
  have hq := sim_precision_eq S req hI
  have hIr : (0 : ℝ) < (issued S).length := by exact_mod_cast hI
  have hdr : (0 : ℝ) < S.den := by exact_mod_cast hden
  have hk : (((issued S).filter (S.truth req)).length : ℝ) ≤ (issued S).length := by
    exact_mod_cast List.length_filter_le _ _
  have hcr : (S.tauN : ℝ) * (issued S).length
      ≤ S.den * ((issued S).filter (S.truth req)).length + S.epsN * (issued S).length := by
    exact_mod_cast hc
  -- the simulated precision is at least τ − ε
  have h1 : (S.tauN : ℝ) / S.den - S.epsN / S.den ≤ precision (simWeights S) (claimedSet S) (trueSet S req) := by
    rw [hq, le_div_iff₀ hIr, div_sub_div_same, div_mul_eq_mul_div, div_le_iff₀ hdr]
    nlinarith
  have hq0 : 0 ≤ precision (simWeights S) (claimedSet S) (trueSet S req) := by
    rw [hq]; positivity
  have hq1 : precision (simWeights S) (claimedSet S) (trueSet S req) ≤ 1 := by
    rw [hq, div_le_one hIr]; exact hk
  have hApos : 0 < mass (simWeights S) (claimedSet S) := by
    have hn : (0 : ℝ) < S.population.length := by
      have := List.length_filter_le (issues S) S.population
      rw [← issued_eq] at this
      exact_mod_cast lt_of_lt_of_le hI this
    rw [claimedSet, mass_sim_filter, ← issued_eq]
    positivity
  have h2 := precision_transfer (simWeights S) μreal hsum (claimedSet S) (trueSet S req) _ δ hq0 hq1
    hApos le_rfl htv hpos
  refine ⟨h1, h2, by linarith, false_claim_mass_transfer (simWeights S) μreal hsum _ _ δ htv⟩

/-! ## The bound is attained

Three learner types: 0 (answers right, claim true), 1 (answers right, claim false), 2 (answers wrong, not claimed).
The simulated population is one learner of type 0 and one of type 2; the real population puts weight 1/4 on type 0,
1/4 on type 1 and 1/2 on type 2. -/

/-- The claim's scope (any fixed scope). -/
def exScope : ClaimScope := ⟨[], 0, 0⟩

/-- The example setting: one answer at time 0, the claim at time 1, one posterior draw (1 after a right answer,
0 after a wrong one), domain curve the identity, cut 1, `τ = 1`, `ε = 0`, the claim true for type 0 only. -/
def exS : Setting (Fin 3) where
  population := [0, 2]
  log l := [(0, decide (l ≠ 2))]
  claimTime _ := 1
  evidence l := [(0, decide (l ≠ 2))]
  post ev := if ev.any (fun a => a.2) then [1] else [0]
  reader ds := decide (1 * ds.length ≤ 1 * latentCount 1 ds)
  domain s := s
  cut := 1
  latentCut := 1
  draws := 1
  den := 1
  tauN := 1
  epsN := 0
  claimScope := exScope
  truth _ l := decide (l = 0)

/-- The real population. -/
noncomputable def exReal : Fin 3 → ℝ := ![1/4, 1/4, 1/2]

theorem ex_claimed : claimedSet exS = {0, 1} := by decide
theorem ex_true : trueSet exS exScope = {0} := by decide
theorem ex_inter : ({0, 1} : Finset (Fin 3)) ∩ {0} = {0} := by decide

theorem ex_sim : simWeights exS = ![1/2, 0, 1/2] := by
  funext l
  fin_cases l <;> simp [simWeights, exS]

/-- **Attained.** P0 to P5 hold on the simulated population, where precision is 1. The real population is at total
variation 1/4 and gives the claimed types mass 1/2, and real precision is exactly `1 − (1/4)/(1/2) = 1/2`, the
bound of `scoped_mastery_claim_transfer`. -/
theorem scoped_mastery_claim_transfer_attained :
    P0_draws exS ∧ P1_preClaimEvidence exS ∧ P2_domainIsLatentCut exS ∧ P3_readerIsMassRule exS ∧
    P4_calibrated exS ∧ P5_scopeMatches exS exScope ∧
    precision (simWeights exS) (claimedSet exS) (trueSet exS exScope) = 1 ∧
    tv (simWeights exS) exReal = 1/4 ∧ mass exReal (claimedSet exS) = 1/2 ∧
    precision exReal (claimedSet exS) (trueSet exS exScope)
      = precision (simWeights exS) (claimedSet exS) (trueSet exS exScope)
        - tv (simWeights exS) exReal / mass exReal (claimedSet exS) := by
  have hq : precision (simWeights exS) (claimedSet exS) (trueSet exS exScope) = 1 := by
    rw [precision, ex_claimed, ex_true, ex_inter, ex_sim]; simp [mass]
  have htv : tv (simWeights exS) exReal = 1/4 := by
    rw [ex_sim]; simp [tv, exReal, Fin.sum_univ_three]; norm_num [abs_of_pos]
  have hm : mass exReal (claimedSet exS) = 1/2 := by
    rw [ex_claimed]; simp [mass, exReal]; norm_num
  have hr : precision exReal (claimedSet exS) (trueSet exS exScope) = 1/2 := by
    rw [precision, ex_claimed, ex_true, ex_inter]; simp [mass, exReal]; norm_num
  refine ⟨by unfold P0_draws; decide, by unfold P1_preClaimEvidence; decide,
    fun s => Iff.rfl, fun ds => rfl, by unfold P4_calibrated; decide, rfl, hq, htv, hm, ?_⟩
  rw [hr, hq, htv, hm]; norm_num

end MasteryClaimTransfer
