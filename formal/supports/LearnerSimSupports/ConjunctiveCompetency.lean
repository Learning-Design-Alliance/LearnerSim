import LearnerSimSupports.MultipleClaims
import Mathlib.Analysis.SpecificLimits.Basic

/-!
# A competency that needs every component to pass

The core theorem's P2 fails for an all-components-must-pass competency: its event is not a single cut on one latent
quantity. This file says what can be said instead, about `k` components.

1. **Claim precision.** If each component's claim has precision at least `τ i` on the learners the conjunctive claim is
   issued to, the conjunctive claim has precision at least `1 − Σ (1 − τ i)` (`conj_precision`), whatever the
   dependence between components; attained (`conj_precision_attained`). Independent components give `∏ τ i`
   (`independent_conj`).
2. **False fails of true masters.** A learner who meets every component, observed once on each with pass
   probabilities `p i`, passes all with probability `∏ p i` under independence (`independent_conj`), which is at most
   every `p j` (`prod_le_each`); with every `p i = p < 1` it is `p ^ k`, strictly decreasing in `k` and tending to 0
   (`equal_pass_strictAnti`, `equal_pass_tendsto_zero`). Under any dependence it is at least `1 − Σ (1 − p i)`
   (`all_pass_lower`). Adding a component never raises it (`more_components_never_help`) and, under independence with
   `0 < ∏ p i` and a new `p j < 1`, strictly lowers it (`independent_more_components_hurt`).
3. **Pooling.** Judging a component by the majority of `2m + 1` independent attempts, each passing with probability
   `p ≥ 1/2`, gives a pass probability at least `p` that rises with `m` (`majority_mono`, `majority_ge_single`),
   strictly when `1/2 < p < 1` (`majority_strict`), so each component's false-fail falls; pooled per component, the
   conjunctive pass probability is at least `∏ p i` (`pooled_conj_ge`).
-/

namespace ConjunctiveCompetency

open Finset MultipleClaims

section Precision

variable {Ω ι : Type*} [Fintype Ω]

/-- **Union bound with per-claim levels.** On a probability space, if claim `i` holds with probability at least
`τ i`, all claims in `s` hold with probability at least `1 − Σ (1 − τ i)`. -/
theorem all_pass_lower (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (htot : ∑ ω, μ ω = 1)
    (s : Finset ι) (E : ι → Finset Ω) (τ : ι → ℝ) (hE : ∀ i ∈ s, τ i ≤ prob μ (E i)) :
    1 - ∑ i ∈ s, (1 - τ i) ≤ prob μ (allTrue s E) := by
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
  have hb : ∑ i ∈ s, (1 - prob μ (E i)) ≤ ∑ i ∈ s, (1 - τ i) :=
    Finset.sum_le_sum fun i hi => by linarith [hE i hi]
  linarith

/-- The learners in `C` restricted and renormalised: the population the conjunctive claim is issued to. -/
noncomputable def cond [DecidableEq Ω] (μ : Ω → ℝ) (C : Finset Ω) (ω : Ω) : ℝ :=
  if ω ∈ C then μ ω / prob μ C else 0

omit [Fintype Ω] in
theorem prob_cond [DecidableEq Ω] (μ : Ω → ℝ) (C E : Finset Ω) :
    prob (cond μ C) E = prob μ (C ∩ E) / prob μ C := by
  show ∑ x ∈ E, (if x ∈ C then μ x / prob μ C else 0) = (∑ x ∈ C ∩ E, μ x) / prob μ C
  rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.inter_comm, Finset.sum_div]

/-- **Conjunctive precision.** On the learners `C` the conjunctive claim is issued to (positive mass, weights `μ ≥ 0`),
if component `i`'s claim is true for a share at least `τ i` of them, the conjunctive claim (every component true) is
true for a share at least `1 − Σ (1 − τ i)`, whatever the dependence between components. -/
theorem conj_precision [DecidableEq Ω] (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω) (C : Finset Ω) (hC : 0 < prob μ C)
    (s : Finset ι) (E : ι → Finset Ω) (τ : ι → ℝ)
    (hE : ∀ i ∈ s, τ i ≤ prob μ (C ∩ E i) / prob μ C) :
    1 - ∑ i ∈ s, (1 - τ i) ≤ prob μ (C ∩ allTrue s E) / prob μ C := by
  have hν : ∀ ω, 0 ≤ cond μ C ω := by
    intro ω; unfold cond; split_ifs
    · exact div_nonneg (hμ ω) hC.le
    · exact le_rfl
  have htot : ∑ ω, cond μ C ω = 1 := by
    have := prob_cond μ C univ
    unfold prob at this
    rw [this, Finset.inter_univ]; exact div_self hC.ne'
  have h := all_pass_lower (cond μ C) hν htot s E τ fun i hi => by rw [prob_cond]; exact hE i hi
  rwa [prob_cond] at h

end Precision

/-! ### Attained: two components, each true for 2/3 of the claimed learners, both for 1/3 -/

theorem conj_precision_attained :
    (∀ i, prob exμ (univ ∩ exE i) / prob exμ univ = 2/3) ∧
    prob exμ (univ ∩ allTrue (univ : Finset (Fin 2)) exE) / prob exμ univ
      = 1 - ∑ _i : Fin 2, (1 - (2/3 : ℝ)) := by
  have hU : prob exμ univ = 1 := by simp [prob, exμ, Fin.sum_univ_three]
  obtain ⟨h1, h2⟩ := union_bound_attained
  refine ⟨fun i => by rw [univ_inter, hU, div_one, h1 i], ?_⟩
  rw [univ_inter, hU, div_one, h2]
  simp; norm_num

/-! ## Independence: product spaces -/

/-- **Independent components.** On a product of finite spaces with product weights, the event that every component
holds (component `i` a condition on coordinate `i` alone) has probability `∏ P(E i)`, at least `∏ τ i` when each
`P(E i) ≥ τ i ≥ 0`. With `E i` the event "true master passes component `i`", this is the `∏ p i` of a true master
passing every component. -/
theorem independent_conj {k : ℕ} {α : Fin k → Type*} [∀ i, DecidableEq (α i)]
    (μ : ∀ i, α i → ℝ) (E : ∀ i, Finset (α i)) (τ : Fin k → ℝ) (hτ : ∀ i, 0 ≤ τ i)
    (hE : ∀ i, τ i ≤ ∑ a ∈ E i, μ i a) :
    (∑ x ∈ Fintype.piFinset E, ∏ i, μ i (x i)) = ∏ i, ∑ a ∈ E i, μ i a ∧
    ∏ i, τ i ≤ ∑ x ∈ Fintype.piFinset E, ∏ i, μ i (x i) := by
  have h := (Finset.prod_univ_sum E μ).symm
  exact ⟨h, by rw [h]; exact Finset.prod_le_prod (fun i _ => hτ i) fun i _ => hE i⟩

/-! ## False fails of true masters -/

/-- The all-pass probability is at most each component's pass probability. -/
theorem prod_le_each {ι : Type*} (s : Finset ι) (p : ι → ℝ) (h0 : ∀ i ∈ s, 0 ≤ p i) (h1 : ∀ i ∈ s, p i ≤ 1)
    {j : ι} (hj : j ∈ s) : ∏ i ∈ s, p i ≤ p j := by
  classical
  rw [← Finset.mul_prod_erase s p hj]
  exact mul_le_of_le_one_right (h0 j hj)
    (Finset.prod_le_one (fun i hi => h0 i (mem_of_mem_erase hi)) fun i hi => h1 i (mem_of_mem_erase hi))

/-- With every component passed with probability `p ∈ (0, 1)`, the all-pass probability `p ^ k` strictly decreases
in the number of components `k`. -/
theorem equal_pass_strictAnti {p : ℝ} (h0 : 0 < p) (h1 : p < 1) : StrictAnti fun k : ℕ => p ^ k :=
  pow_right_strictAnti₀ h0 h1

/-- ... and tends to 0. -/
theorem equal_pass_tendsto_zero {p : ℝ} (h0 : 0 ≤ p) (h1 : p < 1) :
    Filter.Tendsto (fun k : ℕ => p ^ k) Filter.atTop (nhds 0) :=
  tendsto_pow_atTop_nhds_zero_of_lt_one h0 h1

/-- **More components never help**, under any dependence: requiring more components can only lower the
probability that every required component is passed. -/
theorem more_components_never_help {Ω ι : Type*} [Fintype Ω] (μ : Ω → ℝ) (hμ : ∀ ω, 0 ≤ μ ω)
    (E : ι → Finset Ω) {s s' : Finset ι} (hss : s ⊆ s') :
    prob μ (allTrue s' E) ≤ prob μ (allTrue s E) := by
  unfold prob
  refine Finset.sum_le_sum_of_subset_of_nonneg (fun ω hω => ?_) fun ω _ _ => hμ ω
  exact mem_allTrue.2 fun i hi => mem_allTrue.1 hω i (hss hi)

/-- **Under independence, a further component strictly hurts** a true master, when the current all-pass
probability is positive and the new component is passed with probability below 1. -/
theorem independent_more_components_hurt {ι : Type*} [DecidableEq ι] (s : Finset ι) (p : ι → ℝ) {j : ι}
    (hj : j ∉ s) (hpos : 0 < ∏ i ∈ s, p i) (hpj : p j < 1) :
    ∏ i ∈ insert j s, p i < ∏ i ∈ s, p i := by
  rw [Finset.prod_insert hj]
  nlinarith

/-! ## Pooling: the majority of several attempts -/

section Pooling

variable (p : ℝ)

/-- The probability of exactly `j` passes in `n` independent attempts, each passing with probability `p`
(conditioning on the last attempt). -/
def exactly : ℕ → ℕ → ℝ
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, 0 => (1 - p) * exactly n 0
  | n + 1, j + 1 => p * exactly n j + (1 - p) * exactly n (j + 1)

/-- The probability of at least `j` passes in `n` independent attempts (conditioning on the last attempt). -/
def atLeast : ℕ → ℕ → ℝ
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, j + 1 => p * atLeast n j + (1 - p) * atLeast n (j + 1)

/-- The probability that a majority of `2m + 1` attempts pass. -/
def majority (m : ℕ) : ℝ := atLeast p (2 * m + 1) (m + 1)

theorem exactly_closed (n j : ℕ) :
    exactly p n j = (n.choose j : ℝ) * p ^ j * (1 - p) ^ (n - j) := by
  induction n generalizing j with
  | zero => cases j <;> simp [exactly]
  | succ n ih =>
    cases j with
    | zero => simp [exactly, ih, pow_succ]; ring
    | succ j =>
      rw [exactly, ih, ih]
      rcases lt_trichotomy j n with h | h | h
      · obtain ⟨d, rfl⟩ : ∃ d, n = j + 1 + d := ⟨n - (j + 1), by omega⟩
        have e1 : j + 1 + d - j = d + 1 := by omega
        have e2 : j + 1 + d - (j + 1) = d := by omega
        have e3 : j + 1 + d + 1 - (j + 1) = d + 1 := by omega
        rw [e1, e2, e3, Nat.choose_succ_succ (j + 1 + d) j]
        push_cast
        ring
      · subst h
        simp [Nat.choose_succ_self]
        ring
      · rw [Nat.choose_eq_zero_of_lt h, Nat.choose_eq_zero_of_lt (by omega : n < j + 1),
          Nat.choose_eq_zero_of_lt (by omega : n + 1 < j + 1)]
        simp

theorem atLeast_zero (n : ℕ) : atLeast p n 0 = 1 := by cases n <;> rfl

theorem atLeast_step (n j : ℕ) : atLeast p n j = atLeast p n (j + 1) + exactly p n j := by
  induction n generalizing j with
  | zero => cases j <;> simp [atLeast, exactly]
  | succ n ih =>
    cases j with
    | zero =>
      rw [atLeast_zero, atLeast, atLeast_zero, exactly]
      have := ih 0
      rw [atLeast_zero] at this
      linear_combination (1 - p) * this
    | succ j =>
      rw [atLeast, atLeast, exactly]
      linear_combination p * ih j + (1 - p) * ih (j + 1)

theorem majority_zero : majority p 0 = p := by
  simp [majority, atLeast]

/-- The step from `2m + 1` to `2m + 3` attempts adds `C(2m+1, m) (p (1 − p))^(m+1) (2p − 1)`. -/
theorem majority_succ (m : ℕ) :
    majority p (m + 1) - majority p m
      = ((2 * m + 1).choose m : ℝ) * (p * (1 - p)) ^ (m + 1) * (2 * p - 1) := by
  have hA := atLeast_step p (2 * m + 1) m
  have hB := atLeast_step p (2 * m + 1) (m + 1)
  have hx := exactly_closed p (2 * m + 1) m
  have hy := exactly_closed p (2 * m + 1) (m + 1)
  rw [Nat.choose_symm_half] at hy
  have e1 : 2 * m + 1 - m = m + 1 := by omega
  have e2 : 2 * m + 1 - (m + 1) = m := by omega
  rw [e1] at hx
  rw [e2] at hy
  have hM : majority p (m + 1) = p * (p * atLeast p (2 * m + 1) m + (1 - p) * atLeast p (2 * m + 1) (m + 1))
      + (1 - p) * (p * atLeast p (2 * m + 1) (m + 1) + (1 - p) * atLeast p (2 * m + 1) (m + 2)) := by
    show atLeast p (2 * (m + 1) + 1) (m + 1 + 1) = _
    rw [show 2 * (m + 1) + 1 = (2 * m + 1) + 1 + 1 by ring]
    rfl
  rw [hM, majority]
  rw [hA, hB, hx, hy, mul_pow]
  ring

/-- **Pooling helps, and more attempts help more.** For `p ∈ [1/2, 1]`, the majority-of-`2m+1` pass probability
does not decrease in `m`. -/
theorem majority_mono {p : ℝ} (hp : 1/2 ≤ p) (hp1 : p ≤ 1) : Monotone (majority p) := by
  refine monotone_nat_of_le_succ fun m => ?_
  have h := majority_succ p m
  have : 0 ≤ ((2 * m + 1).choose m : ℝ) * (p * (1 - p)) ^ (m + 1) * (2 * p - 1) := by
    apply mul_nonneg (mul_nonneg (by positivity) (pow_nonneg (mul_nonneg (by linarith) (by linarith)) _))
    linarith
  linarith

/-- **Majority of an odd number of attempts beats a single attempt**, for `p ∈ [1/2, 1]`. -/
theorem majority_ge_single {p : ℝ} (hp : 1/2 ≤ p) (hp1 : p ≤ 1) (m : ℕ) : p ≤ majority p m := by
  have := majority_mono hp hp1 (Nat.zero_le m)
  rwa [majority_zero] at this

/-- **Strictly**, for `1/2 < p < 1`: each further pair of attempts raises the pass probability. -/
theorem majority_strict {p : ℝ} (hp : 1/2 < p) (hp1 : p < 1) : StrictMono (majority p) := by
  refine strictMono_nat_of_lt_succ fun m => ?_
  have h := majority_succ p m
  have : 0 < ((2 * m + 1).choose m : ℝ) * (p * (1 - p)) ^ (m + 1) * (2 * p - 1) := by
    apply mul_pos (mul_pos _ (pow_pos (mul_pos (by linarith) (by linarith)) _)) (by linarith)
    exact_mod_cast Nat.choose_pos (by omega)
  linarith

end Pooling

/-- **Pooled conjunctive pass probability.** Under independence across components, judging each component by the
majority of `2m + 1` attempts gives a true master an all-pass probability at least the single-attempt `∏ p i`,
when every `p i ∈ [1/2, 1]`. -/
theorem pooled_conj_ge {ι : Type*} (s : Finset ι) (p : ι → ℝ) (hp : ∀ i ∈ s, 1/2 ≤ p i)
    (hp1 : ∀ i ∈ s, p i ≤ 1) (m : ℕ) :
    ∏ i ∈ s, p i ≤ ∏ i ∈ s, majority (p i) m :=
  Finset.prod_le_prod (fun i hi => by linarith [hp i hi]) fun i hi => majority_ge_single (hp i hi) (hp1 i hi) m

end ConjunctiveCompetency
