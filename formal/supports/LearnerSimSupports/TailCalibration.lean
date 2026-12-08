import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-!
# 6. Calibration on the issuing tail, not overall (sharpens P4)

A finite set `Ω` of learner types with weights `μ ≥ 0`. Each type has a predicted mass `post ω` (the
posterior probability that the claim is true) and a true rate `rate ω` (the share of learners of that
type for whom it is true). The claim is issued to the types with `τ ≤ post ω`.

* Calibration in the large (`∑ μ post = ∑ μ rate`) does not give precision `≥ τ` on the issued types
  (`calibrated_overall_not_enough`).
* Calibration on the issued region (true mass there `≥` predicted mass there) does
  (`tail_calibrated_precision`).
-/

namespace TailCalibration

open Finset

variable {Ω : Type*} [Fintype Ω]

/-- The issued types at threshold `τ`. -/
noncomputable def issued (post : Ω → ℝ) (τ : ℝ) : Finset Ω :=
  by classical exact univ.filter fun ω => τ ≤ post ω

/-- Weighted mass of a set of types. -/
def mass (μ : Ω → ℝ) (E : Finset Ω) : ℝ := ∑ ω ∈ E, μ ω

/-- Weighted true mass (learners for whom the claim is true) in a set of types. -/
def trueMass (μ rate : Ω → ℝ) (E : Finset Ω) : ℝ := ∑ ω ∈ E, μ ω * rate ω

/-- Weighted predicted mass in a set of types. -/
def predMass (μ post : Ω → ℝ) (E : Finset Ω) : ℝ := ∑ ω ∈ E, μ ω * post ω

/-- Precision on the issued types. -/
noncomputable def precision (μ rate post : Ω → ℝ) (τ : ℝ) : ℝ :=
  trueMass μ rate (issued post τ) / mass μ (issued post τ)

theorem mem_issued {post : Ω → ℝ} {τ : ℝ} {ω : Ω} : ω ∈ issued post τ ↔ τ ≤ post ω := by
  classical
  simp [issued]

/-- **Positive form (division-free).** If the posterior is calibrated on the issued region (true mass
there at least the predicted mass there) and the weights are nonnegative, the true mass on the issued
region is at least `τ` times its weight. -/
theorem tail_calibrated_true_mass (μ rate post : Ω → ℝ) (τ : ℝ) (hμ : ∀ ω, 0 ≤ μ ω)
    (hcal : predMass μ post (issued post τ) ≤ trueMass μ rate (issued post τ)) :
    τ * mass μ (issued post τ) ≤ trueMass μ rate (issued post τ) := by
  refine le_trans ?_ hcal
  unfold mass predMass
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun ω hω => ?_
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_left (mem_issued.1 hω) (hμ ω)

/-- **Positive form.** Calibration on the issued region gives precision at least `τ`. -/
theorem tail_calibrated_precision (μ rate post : Ω → ℝ) (τ : ℝ) (hμ : ∀ ω, 0 ≤ μ ω)
    (hpos : 0 < mass μ (issued post τ))
    (hcal : predMass μ post (issued post τ) ≤ trueMass μ rate (issued post τ)) :
    τ ≤ precision μ rate post τ := by
  unfold precision
  rw [le_div_iff₀ hpos]
  exact tail_calibrated_true_mass μ rate post τ hμ hcal

/-! ## The counterexample: two types of equal weight -/

/-- Type 0 is predicted at 0.9, type 1 at 0.1. -/
noncomputable def exPost : Fin 2 → ℝ := ![9/10, 1/10]
/-- Both types are true at rate 1/2. -/
noncomputable def exRate : Fin 2 → ℝ := ![1/2, 1/2]
/-- Equal weights. -/
noncomputable def exμ : Fin 2 → ℝ := ![1/2, 1/2]

theorem ex_issued : issued exPost (4/5) = {0} := by
  ext ω
  rw [mem_issued]
  fin_cases ω <;> simp [exPost] <;> norm_num

/-- **Calibration overall is not enough.** The posterior is calibrated in the large (mean predicted
mass 1/2 equals mean true rate 1/2) yet, at `τ = 4/5`, the issued type is true at rate `1/2 < τ`. -/
theorem calibrated_overall_not_enough :
    predMass exμ exPost univ = trueMass exμ exRate univ ∧
    precision exμ exRate exPost (4/5) = 1/2 ∧ precision exμ exRate exPost (4/5) < 4/5 := by
  have hp : precision exμ exRate exPost (4/5) = 1/2 := by
    unfold precision; rw [ex_issued]
    simp [trueMass, mass, exμ, exRate]
  refine ⟨?_, hp, by rw [hp]; norm_num⟩
  simp [predMass, trueMass, Fin.sum_univ_two, exμ, exPost, exRate]; norm_num

end TailCalibration
