import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-!
# 4. Calibration carries over between populations, with a bound (backs P4/P5)

A finite set `Ω` of learner types; a population is a weight function `μ : Ω → ℝ` (in use, a
probability: nonnegative, total 1; the proofs need only that the two populations have the same total).
`claimed` is the set of types the pipeline issues the claim to, `trueSet` the set for which the claim is
true. Precision on a population is the mass of `claimed ∩ trueSet` divided by the mass of `claimed`:
**the bound is over the claimed subset**. Total variation is `tv μA μB = ½ Σ |μB ω − μA ω|`.

The requested form "precision on B ≥ τ − ε − δ" is false for the claimed subset: a shift of total
variation `δ` can be concentrated inside a claimed subset of small mass (`naive_bound_fails`). The correct
bound divides `δ` by the claimed mass on B (`precision_transfer`); it is attained
(`precision_transfer_attained`). Without division: `mB(claimed ∩ true) ≥ q · mB(claimed) − δ`, and over
the whole population the mass of false claims grows by at most `δ` (`false_claim_mass_transfer`).
-/

namespace CalibrationTransfer

open Finset

variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- The mass of a set of types. -/
def mass (μ : Ω → ℝ) (E : Finset Ω) : ℝ := ∑ ω ∈ E, μ ω

/-- Precision of the claim on a population: the share of claimed mass for which the claim is true. -/
noncomputable def precision (μ : Ω → ℝ) (claimed trueSet : Finset Ω) : ℝ :=
  mass μ (claimed ∩ trueSet) / mass μ claimed

/-- Total variation distance between two weight functions. -/
noncomputable def tv (μA μB : Ω → ℝ) : ℝ := (∑ ω, |μB ω - μA ω|) / 2

/-- Every event's mass moves by at most the total variation, when the two totals agree. -/
theorem event_shift_le_tv (μA μB : Ω → ℝ) (hsum : ∑ ω, μA ω = ∑ ω, μB ω) (E : Finset Ω) :
    |mass μB E - mass μA E| ≤ tv μA μB := by
  unfold mass tv
  have hE : |∑ ω ∈ E, μB ω - ∑ ω ∈ E, μA ω| ≤ ∑ ω ∈ E, |μB ω - μA ω| := by
    rw [← Finset.sum_sub_distrib]; exact Finset.abs_sum_le_sum_abs _ _
  have hEc : |∑ ω ∈ Eᶜ, μB ω - ∑ ω ∈ Eᶜ, μA ω| ≤ ∑ ω ∈ Eᶜ, |μB ω - μA ω| := by
    rw [← Finset.sum_sub_distrib]; exact Finset.abs_sum_le_sum_abs _ _
  have hA := Finset.sum_add_sum_compl E μA
  have hB := Finset.sum_add_sum_compl E μB
  have hT := Finset.sum_add_sum_compl E (fun ω => |μB ω - μA ω|)
  have hcomp : ∑ ω ∈ Eᶜ, μB ω - ∑ ω ∈ Eᶜ, μA ω = -(∑ ω ∈ E, μB ω - ∑ ω ∈ E, μA ω) := by
    linarith
  rw [hcomp, abs_neg] at hEc
  linarith

omit [Fintype Ω] in
/-- The claimed mass splits into true and false claims. -/
theorem mass_split (μ : Ω → ℝ) (C T : Finset Ω) :
    mass μ C = mass μ (C ∩ T) + mass μ (C \ T) := by
  unfold mass
  exact (Finset.sum_inter_add_sum_diff C T μ).symm

/-- **Division-free transfer.** If at least a share `q ∈ [0, 1]` of the claimed mass on A is true, then
on B the true claimed mass is at least `q` times the claimed mass, less `δ`. -/
theorem claimed_true_mass_transfer (μA μB : Ω → ℝ) (hsum : ∑ ω, μA ω = ∑ ω, μB ω)
    (C T : Finset Ω) (q δ : ℝ) (hq0 : 0 ≤ q) (hq1 : q ≤ 1)
    (hA : q * mass μA C ≤ mass μA (C ∩ T)) (htv : tv μA μB ≤ δ) :
    q * mass μB C - δ ≤ mass μB (C ∩ T) := by
  have hD := abs_le.1 ((event_shift_le_tv μA μB hsum (C ∩ T)).trans htv)
  have hN := abs_le.1 ((event_shift_le_tv μA μB hsum (C \ T)).trans htv)
  rw [mass_split μA C T] at hA
  rw [mass_split μB C T]
  nlinarith [hD.1, hN.2]

/-- **Precision transfer (claimed subset).** If precision on A is at least `q = τ − ε ∈ [0, 1]`,
A's claimed mass is positive, `tv A B ≤ δ`, and B's claimed mass is positive, then precision on B is at
least `q − δ / mass B claimed`. -/
theorem precision_transfer (μA μB : Ω → ℝ) (hsum : ∑ ω, μA ω = ∑ ω, μB ω)
    (C T : Finset Ω) (q δ : ℝ) (hq0 : 0 ≤ q) (hq1 : q ≤ 1)
    (hApos : 0 < mass μA C) (hA : q ≤ precision μA C T) (htv : tv μA μB ≤ δ)
    (hBpos : 0 < mass μB C) :
    q - δ / mass μB C ≤ precision μB C T := by
  have hA' : q * mass μA C ≤ mass μA (C ∩ T) := (le_div_iff₀ hApos).1 hA
  have h := claimed_true_mass_transfer μA μB hsum C T q δ hq0 hq1 hA' htv
  unfold precision
  rw [sub_le_iff_le_add, div_add_div_same, le_div_iff₀ hBpos]
  linarith

/-- **With a floor on coverage.** If B's claimed mass is at least `κ > 0`, precision on B is at least
`q − δ / κ` (for `δ ≥ 0`). The requested form `q − δ` is the case `κ = 1`: everyone is claimed. -/
theorem precision_transfer_coverage (μA μB : Ω → ℝ) (hsum : ∑ ω, μA ω = ∑ ω, μB ω)
    (C T : Finset Ω) (q δ κ : ℝ) (hq0 : 0 ≤ q) (hq1 : q ≤ 1) (hδ : 0 ≤ δ) (hκ : 0 < κ)
    (hApos : 0 < mass μA C) (hA : q ≤ precision μA C T) (htv : tv μA μB ≤ δ)
    (hcov : κ ≤ mass μB C) :
    q - δ / κ ≤ precision μB C T := by
  have hBpos : 0 < mass μB C := lt_of_lt_of_le hκ hcov
  have h := precision_transfer μA μB hsum C T q δ hq0 hq1 hApos hA htv hBpos
  have : δ / mass μB C ≤ δ / κ := div_le_div_of_nonneg_left hδ hκ hcov
  linarith

/-- **Whole population.** The mass of false claims (claimed and not true) grows by at most `δ`. -/
theorem false_claim_mass_transfer (μA μB : Ω → ℝ) (hsum : ∑ ω, μA ω = ∑ ω, μB ω)
    (C T : Finset Ω) (δ : ℝ) (htv : tv μA μB ≤ δ) :
    mass μB (C \ T) ≤ mass μA (C \ T) + δ := by
  have h := abs_le.1 ((event_shift_le_tv μA μB hsum (C \ T)).trans htv)
  linarith [h.2]

/-! ## The example: three types, (claimed and true), (claimed and false), (not claimed) -/

/-- Population A: half claimed and true, half not claimed. -/
noncomputable def exA : Fin 3 → ℝ := ![1/2, 0, 1/2]
/-- Population B: a quarter of the mass moved from claimed-and-true to claimed-and-false. -/
noncomputable def exB : Fin 3 → ℝ := ![1/4, 1/4, 1/2]
/-- Types 0 and 1 are claimed. -/
def exClaimed : Finset (Fin 3) := {0, 1}
/-- The claim is true for type 0 (type 2 is never claimed). -/
def exTrue : Finset (Fin 3) := {0, 2}

theorem ex_inter : exClaimed ∩ exTrue = {0} := by decide

theorem ex_facts :
    (∑ ω, exA ω = ∑ ω, exB ω) ∧ tv exA exB = 1/4 ∧ mass exB exClaimed = 1/2 ∧
    precision exA exClaimed exTrue = 1 ∧ precision exB exClaimed exTrue = 1/2 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · simp [exA, exB, Fin.sum_univ_three]; norm_num
  · simp [tv, exA, exB, Fin.sum_univ_three]; norm_num [abs_of_pos]
  · simp [mass, exB, exClaimed]; norm_num
  · unfold precision; rw [ex_inter]; simp [mass, exA, exClaimed]
  · unfold precision; rw [ex_inter]; simp [mass, exB, exClaimed]; norm_num

/-- **Attained.** In the example, precision on A is 1, `tv = 1/4`, B's claimed mass is `1/2`, and
precision on B is exactly `1 − (1/4)/(1/2) = 1/2`: the bound of `precision_transfer` holds with
equality. -/
theorem precision_transfer_attained :
    precision exB exClaimed exTrue = 1 - tv exA exB / mass exB exClaimed := by
  obtain ⟨-, h2, h3, -, h5⟩ := ex_facts
  rw [h2, h3, h5]; norm_num

/-- **The naive form fails.** In the same example precision on A is `1 ≥ τ − ε` with `τ − ε = 1`,
`tv ≤ 1/4`, yet precision on B is `1/2 < 1 − 1/4`. -/
theorem naive_bound_fails :
    ¬ (∀ (μA μB : Fin 3 → ℝ) (C T : Finset (Fin 3)) (q δ : ℝ),
        (∑ ω, μA ω = ∑ ω, μB ω) → (∀ ω, 0 ≤ μA ω) → (∀ ω, 0 ≤ μB ω) →
        q ≤ precision μA C T → tv μA μB ≤ δ → q - δ ≤ precision μB C T) := by
  intro h
  obtain ⟨h1, h2, -, h4, h5⟩ := ex_facts
  have hA : ∀ ω, 0 ≤ exA ω := by intro ω; fin_cases ω <;> simp [exA]
  have hB : ∀ ω, 0 ≤ exB ω := by intro ω; fin_cases ω <;> simp [exB]
  have := h exA exB exClaimed exTrue 1 (1/4) h1 hA hB h4.ge h2.le
  rw [h5] at this
  norm_num at this

end CalibrationTransfer
