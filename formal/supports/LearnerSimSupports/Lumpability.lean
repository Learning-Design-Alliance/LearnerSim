import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic

/-!
# Coarse grains of a learner state: claim sufficiency and lumpability

A coarse grain is a map `φ` from fine learner states to coarse ones. It can be used in place of the fine state when two
things hold: every claim is a function of it (`C = g ∘ φ`), and it evolves as a Markov chain of its own. The second is
**strong (ordinary) lumpability** (Kemeny & Snell, *Finite Markov chains*, 1960, ch. 6): every state in a fiber puts
the same mass on every fiber. Nothing in the definitions is new; this file makes them checkable beside the
`MergeExactness` module, which treats the deterministic case for learning spaces.

* `exists_coarse_kernel`, `lumpable_of_coarse_kernel`: strong lumpability holds exactly when the fiber masses factor
  through `φ`, i.e. some coarse kernel `Q` has `blockMass φ P x v = Q (φ x) v`.
* `push_step`, `push_iter`: then the image of **every** law after any number of steps is the coarse chain run on the
  image of the law: `φ ∘ T = T' ∘ φ` on laws. This is the sense in which a lumped grain "evolves on its own".
* `det_lumpable_iff`: for a deterministic transition `T`, strong lumpability is exactly the commutation
  `φ x = φ y → φ (T x) = φ (T y)`, the condition the scope follow-on's toy counts.
* `toy_claim_sufficient`, `toy_not_commuting`, `toy_ambiguous_card`: in that toy (two components with three levels and
  a composability bit; the integrated target needs both at the top and the bit), the grain "sum of levels plus the bit"
  keeps the target claim, does not commute with practising one component, and 10 of the 18 states lie in a fiber that
  some action splits.
* `uncoupled_rise`, `coupled_rise_eq_iff`: with the gain `a (1 - l / T)` and no coupling, the chance that a random
  component of a skill rises is a function of the skill's total alone, so the skill average is lumpable for single
  practice; with coupling `c ≥ 0` added to the limit, the states (1, 1) and (2, 0) of one total agree only at `c = 0`.
-/

namespace Lumpability

open Finset

section Kernel

variable {S U : Type*} [Fintype S] [Fintype U] [DecidableEq U]

/-- The mass row `x` of kernel `P` puts on the fiber of `u`. -/
def blockMass (φ : S → U) (P : S → S → ℝ) (x : S) (u : U) : ℝ :=
  ∑ y ∈ univ.filter (fun y => φ y = u), P x y

/-- **Strong (ordinary) lumpability**: states in one fiber put equal mass on every fiber. -/
def StronglyLumpable (φ : S → U) (P : S → S → ℝ) : Prop :=
  ∀ x y, φ x = φ y → ∀ u, blockMass φ P x u = blockMass φ P y u

/-- One step of a law `μ` under `P`. -/
def stepLaw (P : S → S → ℝ) (μ : S → ℝ) : S → ℝ := fun y => ∑ x, μ x * P x y

/-- The image of a law under `φ`. -/
def push (φ : S → U) (μ : S → ℝ) (u : U) : ℝ := ∑ x ∈ univ.filter (fun x => φ x = u), μ x

/-- One step of a coarse law under a coarse kernel `Q`. -/
def coarseStep (Q : U → U → ℝ) (ν : U → ℝ) : U → ℝ := fun v => ∑ u, ν u * Q u v

omit [Fintype U] in
theorem lumpable_of_coarse_kernel {φ : S → U} {P : S → S → ℝ} (Q : U → U → ℝ)
    (hQ : ∀ x v, blockMass φ P x v = Q (φ x) v) : StronglyLumpable φ P := by
  intro x y hxy u
  rw [hQ, hQ, hxy]

omit [Fintype U] in
theorem exists_coarse_kernel {φ : S → U} {P : S → S → ℝ} (h : StronglyLumpable φ P) :
    ∃ Q : U → U → ℝ, ∀ x v, blockMass φ P x v = Q (φ x) v := by
  classical
  refine ⟨fun u v => if hu : ∃ x, φ x = u then blockMass φ P hu.choose v else 0, ?_⟩
  intro x v
  have hx : ∃ z, φ z = φ x := ⟨x, rfl⟩
  simp only [dif_pos hx]
  exact h x hx.choose hx.choose_spec.symm v

/-- **One step commutes with the grain**: the image of a stepped law is the coarse step of the image. -/
theorem push_step {φ : S → U} {P : S → S → ℝ} (Q : U → U → ℝ)
    (hQ : ∀ x v, blockMass φ P x v = Q (φ x) v) (μ : S → ℝ) :
    push φ (stepLaw P μ) = coarseStep Q (push φ μ) := by
  funext v
  unfold push stepLaw coarseStep
  calc ∑ y ∈ univ.filter (fun y => φ y = v), ∑ x, μ x * P x y
      = ∑ x, ∑ y ∈ univ.filter (fun y => φ y = v), μ x * P x y := Finset.sum_comm
    _ = ∑ x, μ x * Q (φ x) v := by
        refine Finset.sum_congr rfl fun x _ => ?_
        rw [← Finset.mul_sum, ← hQ x v]; rfl
    _ = ∑ u, ∑ x ∈ univ.filter (fun x => φ x = u), μ x * Q (φ x) v :=
        (Finset.sum_fiberwise univ φ (fun x => μ x * Q (φ x) v)).symm
    _ = ∑ u, (∑ x ∈ univ.filter (fun x => φ x = u), μ x) * Q u v := by
        refine Finset.sum_congr rfl fun u _ => ?_
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun x hx => ?_
        rw [(Finset.mem_filter.mp hx).2]

/-- **Every horizon**: `n` fine steps then `φ` equal `φ` then `n` coarse steps, for every initial law. -/
theorem push_iter {φ : S → U} {P : S → S → ℝ} (Q : U → U → ℝ)
    (hQ : ∀ x v, blockMass φ P x v = Q (φ x) v) (μ : S → ℝ) :
    ∀ n : ℕ, push φ ((stepLaw P)^[n] μ) = (coarseStep Q)^[n] (push φ μ)
  | 0 => rfl
  | n + 1 => by
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', push_step Q hQ, push_iter Q hQ μ n]

/-- A deterministic transition as a kernel. -/
def detKernel [DecidableEq S] (T : S → S) : S → S → ℝ := fun x y => if y = T x then 1 else 0

omit [Fintype U] in
theorem det_blockMass [DecidableEq S] (φ : S → U) (T : S → S) (x : S) (u : U) :
    blockMass φ (detKernel T) x u = if φ (T x) = u then 1 else 0 := by
  unfold blockMass detKernel
  rw [Finset.sum_ite_eq' (univ.filter fun y => φ y = u) (T x) (fun _ => (1 : ℝ))]
  simp [Finset.mem_filter]

omit [Fintype U] in
/-- **Deterministic case**: lumpable exactly when the grain commutes with the transition. -/
theorem det_lumpable_iff [DecidableEq S] (φ : S → U) (T : S → S) :
    StronglyLumpable φ (detKernel T) ↔ ∀ x y, φ x = φ y → φ (T x) = φ (T y) := by
  constructor
  · intro h x y hxy
    have := h x y hxy (φ (T x))
    rw [det_blockMass, det_blockMass, if_pos rfl] at this
    by_contra hne
    rw [if_neg (Ne.symm hne)] at this
    exact one_ne_zero this
  · intro h x y hxy u
    rw [det_blockMass, det_blockMass, h x y hxy]

end Kernel

/-! ## The scope follow-on's toy: average plus schema -/

section Toy

/-- A toy state: two component levels in `{0, 1, 2}` and a composability bit. -/
abbrev St := Fin 3 × Fin 3 × Fin 2

/-- Practise component A (B is symmetric). -/
def practiseA (x : St) : St := (⟨min 2 (x.1.val + 1), by omega⟩, x.2.1, x.2.2)

def practiseB (x : St) : St := (x.1, ⟨min 2 (x.2.1.val + 1), by omega⟩, x.2.2)

/-- Integration: the bit turns on once both components are at least 1. -/
def integrate (x : St) : St :=
  (x.1, x.2.1, if 1 ≤ x.1.val ∧ 1 ≤ x.2.1.val then 1 else x.2.2)

/-- The integrated target: both components at the top and the bit on. -/
def target (x : St) : Bool := x.1.val = 2 && x.2.1.val = 2 && x.2.2.val = 1

/-- Average plus schema: the sum of the levels and the bit. -/
def avgSchema (x : St) : ℕ × ℕ := (x.1.val + x.2.1.val, x.2.2.val)

/-- **The grain keeps the claim**: the target is a function of average plus schema. -/
theorem toy_claim_sufficient : ∀ x y : St, avgSchema x = avgSchema y → target x = target y := by decide

/-- **It does not commute with practice**: (0, 2, 0) and (2, 0, 0) share a fiber; practising A separates them. -/
theorem toy_not_commuting :
    avgSchema (0, 2, 0) = avgSchema (2, 0, 0) ∧ avgSchema (practiseA (0, 2, 0)) ≠ avgSchema (practiseA (2, 0, 0)) := by
  decide

/-- A state lies in an ambiguous fiber when some state of its fiber is sent to another fiber by some action. -/
def ambiguous (x : St) : Bool :=
  decide (∃ y : St, avgSchema y = avgSchema x ∧
    (avgSchema (practiseA x) ≠ avgSchema (practiseA y) ∨ avgSchema (practiseB x) ≠ avgSchema (practiseB y) ∨
      avgSchema (integrate x) ≠ avgSchema (integrate y)))

/-- **10 of the 18 states** lie in a fiber that some action splits (the scope follow-on's count). -/
theorem toy_ambiguous_card : (univ.filter fun x : St => ambiguous x = true).card = 10 := by decide

end Toy

/-! ## The skill average under LearnerSim's gain -/

/-- **No coupling**: the chance that a random one of a skill's components rises, `(1/n) ∑ a (1 - l k / T)`, is
`a (1 - S / (n T))` with `S` the skill's total: a function of the total alone. -/
theorem uncoupled_rise {ι : Type*} (s : Finset ι) (l : ι → ℝ) (a T : ℝ) :
    ∑ k ∈ s, a * (1 - l k / T) = a * (s.card - (∑ k ∈ s, l k) / T) := by
  have h : ∀ k, a * (1 - l k / T) = a - a / T * l k := fun k => by ring
  rw [Finset.sum_congr rfl (fun k _ => h k), Finset.sum_sub_distrib, Finset.sum_const, ← Finset.mul_sum,
    nsmul_eq_mul]
  ring

/-- **With coupling** `c ≥ 0` in the limit `2 + c l'`: from (1, 1) a random component rises with chance
`a (1 + c) / (2 + c)`, from (2, 0) with `a / 2`; they agree only when `c = 0` (for `a > 0`). -/
theorem coupled_rise_eq_iff {a c : ℝ} (ha : 0 < a) (hc : 0 ≤ c) :
    a * (1 - 1 / (2 + c)) = a / 2 ↔ c = 0 := by
  have h2 : (0 : ℝ) < 2 + c := by linarith
  constructor
  · intro h
    field_simp at h
    nlinarith
  · intro h
    subst h
    norm_num
    ring

end Lumpability
