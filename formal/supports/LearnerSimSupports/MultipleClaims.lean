import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic

/-!
# 8. Credentials that hold many claims

On a finite probability space (weights `μ ≥ 0`, total 1), claims indexed by a finite set `s` of size `k`,
each true on an event `E i` of probability at least `τ`:

* **Union bound.** All `k` are true with probability at least `1 − k (1 − τ)` (`all_true_union_bound`).
  It is attained (`union_bound_attained`: `k = 2`, `τ = 2/3`, failures disjoint, probability `1/3`).
* **Independence.** On a product space (claim `i` depends only on coordinate `i`, product weights),
  all are true with probability `∏ P(E i) ≥ τ ^ k` (`independent_all_true`).
* **Positive dependence.** Two claims true on the same event of probability 1/2 are both true with
  probability `1/2 > (1/2)^2` (`positive_dependence_beats_independence`).
* **The joint claim from its marginals** (`all_true_le`, `four_claims_frechet`). All claims are true with
  probability at most the smallest marginal, so with four claims at `9/10` the joint claim is identified only
  to `[3/5, 9/10]`, and both ends are attained (failures disjoint; claims nested). A joint claim needs a
  joint law or an assumption; its marginals do not entail it above `1 − k (1 − τ)`.
-/

namespace MultipleClaims

open Finset

section General

variable {Ω ι : Type*} [Fintype Ω]

/-- The probability of an event. -/
def prob (μ : Ω → ℝ) (E : Finset Ω) : ℝ := ∑ ω ∈ E, μ ω

/-- The event that every claim in `s` is true. -/
noncomputable def allTrue (s : Finset ι) (E : ι → Finset Ω) : Finset Ω :=
  by classical exact univ.filter fun ω => ∀ i ∈ s, ω ∈ E i

theorem mem_allTrue {s : Finset ι} {E : ι → Finset Ω} {ω : Ω} :
    ω ∈ allTrue s E ↔ ∀ i ∈ s, ω ∈ E i := by
  classical
  simp [allTrue]

/-- **Union bound.** If each of the `k = s.card` claims holds with probability at least `τ`, all hold
with probability at least `1 − k (1 − τ)`. -/
theorem all_true_union_bound (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (htot : ∑ ω, μ ω = 1)
    (s : Finset ι) (E : ι → Finset Ω) (τ : ℝ) (hE : ∀ i ∈ s, τ ≤ prob μ (E i)) :
    1 - s.card * (1 - τ) ≤ prob μ (allTrue s E) := by
  classical
  have key : ∀ ω, μ ω * (1 - ∑ i ∈ s, (1 - if ω ∈ E i then (1:ℝ) else 0))
      ≤ if ω ∈ allTrue s E then μ ω else 0 := by
    intro ω
    by_cases h : ∀ i ∈ s, ω ∈ E i
    · have h0 : ∑ i ∈ s, (1 - if ω ∈ E i then (1:ℝ) else 0) = 0 :=
        sum_eq_zero fun i hi => by simp [h i hi]
      rw [h0, if_pos (mem_allTrue.2 h)]
      simp
    · push_neg at h
      obtain ⟨i, hi, hni⟩ := h
      have h1 : 1 ≤ ∑ j ∈ s, (1 - if ω ∈ E j then (1:ℝ) else 0) := by
        have := Finset.single_le_sum (f := fun j => (1 - if ω ∈ E j then (1:ℝ) else 0))
          (fun j _ => by dsimp only; split_ifs <;> norm_num) hi
        simpa [hni] using this
      rw [if_neg (fun hm => hni (mem_allTrue.1 hm i hi))]
      nlinarith [hμ ω]
  have hsum := Finset.sum_le_sum (fun ω (_ : ω ∈ (univ : Finset Ω)) => key ω)
  have hR : ∑ ω, (if ω ∈ allTrue s E then μ ω else 0) = prob μ (allTrue s E) := by
    rw [Finset.sum_ite_mem, univ_inter]; rfl
  have hInd : ∀ i, ∑ ω, μ ω * (if ω ∈ E i then (1:ℝ) else 0) = prob μ (E i) := by
    intro i
    simp only [mul_ite, mul_one, mul_zero]
    rw [Finset.sum_ite_mem, univ_inter]; rfl
  have hL : ∑ ω, μ ω * (1 - ∑ i ∈ s, (1 - if ω ∈ E i then (1:ℝ) else 0))
      = 1 - ∑ i ∈ s, (1 - prob μ (E i)) := by
    have hω : ∀ ω, μ ω * (1 - ∑ i ∈ s, (1 - if ω ∈ E i then (1:ℝ) else 0))
        = μ ω - ∑ i ∈ s, (μ ω - μ ω * if ω ∈ E i then (1:ℝ) else 0) := by
      intro ω
      rw [mul_sub, mul_one, Finset.mul_sum]
      simp only [mul_sub, mul_one]
    rw [Finset.sum_congr rfl fun ω _ => hω ω, Finset.sum_sub_distrib, Finset.sum_comm, htot]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_sub_distrib, htot, hInd i]
  rw [hL, hR] at hsum
  have hb : ∑ i ∈ s, (1 - prob μ (E i)) ≤ ∑ i ∈ s, (1 - τ) :=
    Finset.sum_le_sum fun i hi => by linarith [hE i hi]
  rw [Finset.sum_const, nsmul_eq_mul] at hb
  linarith

end General

/-! ## The union bound is attained -/

/-- Three outcomes of probability 1/3. -/
noncomputable def exμ : Fin 3 → ℝ := fun _ => 1/3
/-- Claim 0 fails on outcome 2, claim 1 fails on outcome 1: disjoint failures. -/
def exE : Fin 2 → Finset (Fin 3) := ![{0, 1}, {0, 2}]

theorem ex_allTrue : allTrue (univ : Finset (Fin 2)) exE = {0} := by
  ext ω
  rw [mem_allTrue]
  fin_cases ω <;> simp [exE, Fin.forall_fin_two]

/-- **Attained.** Each claim holds with probability `2/3`, and both hold with probability
`1/3 = 1 − 2 (1 − 2/3)`. -/
theorem union_bound_attained :
    (∀ i, prob exμ (exE i) = 2/3) ∧
    prob exμ (allTrue (univ : Finset (Fin 2)) exE) = 1 - (univ : Finset (Fin 2)).card * (1 - 2/3) := by
  refine ⟨fun i => ?_, ?_⟩
  · fin_cases i <;> simp [prob, exE, exμ] <;> norm_num
  · rw [ex_allTrue]; simp [prob, exμ]; norm_num

/-! ## Independence -/

/-- **Independence.** On the product of finite spaces `α i` with product weights, the event that every
claim holds (claim `i` holds on `E i`, a condition on coordinate `i` alone) has probability
`∏ P(E i)`, which is at least `τ ^ k` when each `P(E i) ≥ τ ≥ 0`. -/
theorem independent_all_true {k : ℕ} {α : Fin k → Type*} [∀ i, DecidableEq (α i)]
    (μ : ∀ i, α i → ℝ) (E : ∀ i, Finset (α i)) (τ : ℝ) (hτ : 0 ≤ τ)
    (hE : ∀ i, τ ≤ ∑ a ∈ E i, μ i a) :
    (∑ x ∈ Fintype.piFinset E, ∏ i, μ i (x i)) = ∏ i, ∑ a ∈ E i, μ i a ∧
    τ ^ k ≤ ∑ x ∈ Fintype.piFinset E, ∏ i, μ i (x i) := by
  have h := (Finset.prod_univ_sum E μ).symm
  refine ⟨h, ?_⟩
  rw [h]
  calc τ ^ k = ∏ _i : Fin k, τ := by rw [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
    _ ≤ ∏ i, ∑ a ∈ E i, μ i a := Finset.prod_le_prod (fun _ _ => hτ) fun i _ => hE i

/-! ## Positive dependence -/

/-- Two outcomes of probability 1/2. -/
noncomputable def depμ : Fin 2 → ℝ := fun _ => 1/2
/-- Both claims hold on outcome 0 only: perfectly positively dependent. -/
def depE : Fin 2 → Finset (Fin 2) := fun _ => {0}

/-- **Positive dependence beats independence.** Each claim holds with probability 1/2 and both with
probability `1/2`, more than the `(1/2)^2 = 1/4` of independent claims. -/
theorem positive_dependence_beats_independence :
    (∀ i, prob depμ (depE i) = 1/2) ∧
    prob depμ (allTrue (univ : Finset (Fin 2)) depE) = 1/2 ∧ ((1:ℝ)/2) ^ 2 < 1/2 := by
  have hall : allTrue (univ : Finset (Fin 2)) depE = {0} := by
    ext ω; rw [mem_allTrue]; fin_cases ω <;> simp [depE]
  refine ⟨fun i => by simp [prob, depE, depμ], ?_, by norm_num⟩
  rw [hall]; simp [prob, depμ]

/-! ## The joint claim lies below every marginal -/

section Upper

variable {Ω ι : Type*} [Fintype Ω]

/-- All claims in `s` are true with probability at most that of any one of them. -/
theorem all_true_le (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (s : Finset ι) (E : ι → Finset Ω) {i : ι}
    (hi : i ∈ s) : prob μ (allTrue s E) ≤ prob μ (E i) := by
  classical
  unfold prob
  apply Finset.sum_le_sum_of_subset_of_nonneg
  · intro ω hω; exact mem_allTrue.1 hω i hi
  · intro ω _ _; exact hμ ω

end Upper

/-! ## Four claims at 9/10: the joint claim is identified only to [3/5, 9/10] -/

/-- Ten outcomes of probability 1/10. -/
noncomputable def tenμ : Fin 10 → ℝ := fun _ => 1/10
/-- Claim `i` fails on outcome `i` only: disjoint failures. -/
def disjE : Fin 4 → Finset (Fin 10) := fun i => univ.erase (Fin.castLE (by norm_num) i)
/-- Every claim fails on outcome 0 and nowhere else: nested (here, equal) events. -/
def nestE : Fin 4 → Finset (Fin 10) := fun _ => univ.erase 0

/-- **Four claims at 9/10.** For any law and any four events each of probability at least `9/10`, all four
hold with probability in `[3/5, 9/10]` (the lower end needs each at least 9/10, the upper end each at most
9/10); disjoint failures attain `3/5` and nested ones `9/10`. -/
theorem four_claims_frechet {Ω : Type*} [Fintype Ω] :
    (∀ (μ : Ω → ℝ), (∀ ω, 0 ≤ μ ω) → ∑ ω, μ ω = 1 → ∀ E : Fin 4 → Finset Ω,
      (∀ i, prob μ (E i) = 9/10) →
      3/5 ≤ prob μ (allTrue univ E) ∧ prob μ (allTrue univ E) ≤ 9/10) ∧
    (∀ i, prob tenμ (disjE i) = 9/10) ∧ prob tenμ (allTrue univ disjE) = 3/5 ∧
    (∀ i, prob tenμ (nestE i) = 9/10) ∧ prob tenμ (allTrue univ nestE) = 9/10 := by
  classical
  refine ⟨fun μ hμ htot E hE => ⟨?_, ?_⟩, ?_, ?_, ?_, ?_⟩
  · have := all_true_union_bound μ hμ htot univ E (9/10) (fun i _ => (hE i).ge)
    simp at this; linarith
  · exact (all_true_le μ hμ univ E (mem_univ 0)).trans (hE 0).le
  · intro i
    fin_cases i <;> simp [prob, disjE, tenμ, Finset.sum_const, Finset.card_erase_of_mem] <;> norm_num
  · have h : allTrue (univ : Finset (Fin 4)) disjE = {4, 5, 6, 7, 8, 9} := by
      ext ω; rw [mem_allTrue]; revert ω; decide
    rw [h]; simp [prob, tenμ]; norm_num
  · intro i; simp [prob, nestE, tenμ, Finset.card_erase_of_mem]; norm_num
  · have h : allTrue (univ : Finset (Fin 4)) nestE = univ.erase 0 := by
      ext ω; rw [mem_allTrue]; simp [nestE]
    rw [h]; simp [prob, tenμ, Finset.card_erase_of_mem]; norm_num

end MultipleClaims
