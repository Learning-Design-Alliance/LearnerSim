import LearnerSimSupports.CalibrationTransfer
import Mathlib.Tactic

/-!
# Certificate soundness for finite, scoped claims

The workbench uses real linear functionals of a finite common law. The
certificate interface is the *minimization* convention in KTL's
`mixture_ambiguity` / HiGHS: Ax ≤ b, Ex = f, x ≥ 0, y ≤ 0,
Aᵀy + Eᵀz ≤ c. Equality multipliers are unrestricted.
The proof is weak duality; no assertion that a numerical solver is
correct, that a certificate exists, or that the roster is empirically valid.
Two independent certificates on the SAME feasible set are needed for a
conditional claim: positive conditioning support, then the margin.
-/

namespace ClaimCertificates

open Finset

variable {Ω I J : Type*} [Fintype Ω] [Fintype I] [Fintype J]

/-- Inner product in the same orientation as the LP's coefficient rows. -/
def dot {α : Type*} [Fintype α] (a x : α → ℝ) : ℝ := ∑ i, a i * x i

/-- A finite system of linear constraints. Normalization and excluded atoms
are expressed as equality rows, rather than assumed by the theorem. -/
def Feasible (A : I → Ω → ℝ) (b : I → ℝ) (E : J → Ω → ℝ) (f : J → ℝ)
    (x : Ω → ℝ) : Prop :=
  (∀ i, 0 ≤ x i) ∧ (∀ i, dot (A i) x ≤ b i) ∧ (∀ j, dot (E j) x = f j)

/-- The exact certificate, allowing a bound weaker than the dual objective. -/
def LowerCert (A : I → Ω → ℝ) (b : I → ℝ) (E : J → Ω → ℝ) (f : J → ℝ)
    (c : Ω → ℝ) (bound : ℝ) (y : I → ℝ) (z : J → ℝ) : Prop :=
  (∀ i, y i ≤ 0) ∧
  (∀ k, (∑ i, y i * A i k) + (∑ j, z j * E j k) ≤ c k) ∧
  bound ≤ dot b y + dot f z

/-- Changing the order of a finite sum is the only matrix algebra needed. -/
theorem weighted_rows {α β : Type*} [Fintype α] [Fintype β]
    (M : α → β → ℝ) (w : α → ℝ) (x : β → ℝ) :
    dot (fun k => ∑ i, w i * M i k) x = dot w (fun i => dot (M i) x) := by
  unfold dot
  simp only [Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro k _
  ring

/-- Weak duality: a certificate is valid for EVERY feasible law, regardless
of how the dual multipliers were proposed. -/
theorem lower_bound_sound
    (A : I → Ω → ℝ) (b : I → ℝ) (E : J → Ω → ℝ) (f : J → ℝ)
    (c x : Ω → ℝ) (bound : ℝ) (y : I → ℝ) (z : J → ℝ)
    (hX : Feasible A b E f x) (hCert : LowerCert A b E f c bound y z) :
    bound ≤ dot c x := by
  rcases hX with ⟨hx, hA, hE⟩
  rcases hCert with ⟨hy, hcol, hobj⟩
  have hc : dot (fun k => (∑ i, y i * A i k) + (∑ j, z j * E j k)) x ≤ dot c x :=
    Finset.sum_le_sum fun k _ => mul_le_mul_of_nonneg_right (hcol k) (hx k)
  have hadd : dot (fun k => (∑ i, y i * A i k) + (∑ j, z j * E j k)) x =
      dot (fun k => ∑ i, y i * A i k) x + dot (fun k => ∑ j, z j * E j k) x := by
    simp only [dot, add_mul, Finset.sum_add_distrib]
  rw [hadd, weighted_rows, weighted_rows] at hc
  have hAy : dot y b ≤ dot y (fun i => dot (A i) x) :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonpos_left (hA i) (hy i)
  have hEz : dot z (fun j => dot (E j) x) = dot z f := by
    unfold dot
    apply Finset.sum_congr rfl
    intro j _
    change z j * dot (E j) x = z j * f j
    rw [hE j]
  have hb : dot b y = dot y b := by
    unfold dot
    apply Finset.sum_congr rfl
    intro i _
    ring
  have hf : dot f z = dot z f := by
    unfold dot
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [hEz] at hc
  rw [hb, hf] at hobj
  linarith

/-- A feasible primal witness at the certified bound proves sharpness,
and excludes vacuity caused by an empty feasible population. -/
theorem sharp_if_attained
    (A : I → Ω → ℝ) (b : I → ℝ) (E : J → Ω → ℝ) (f : J → ℝ)
    (c xStar : Ω → ℝ) (bound : ℝ) (y : I → ℝ) (z : J → ℝ)
    (hX : Feasible A b E f xStar) (hCert : LowerCert A b E f c bound y z)
    (hAt : dot c xStar = bound) :
    (∃ x, Feasible A b E f x ∧ dot c x = bound) ∧
    (∀ x, Feasible A b E f x → bound ≤ dot c x) := by
  exact ⟨⟨xStar, hX, hAt⟩, fun x hx => lower_bound_sound A b E f c x bound y z hx hCert⟩

/-- The conditional objective has no division. -/
def margin (n d : Ω → ℝ) (τ : ℝ) : Ω → ℝ := fun k => n k - τ * d k

theorem margin_dot (n d x : Ω → ℝ) (τ : ℝ) :
    dot (margin n d τ) x = dot n x - τ * dot d x := by
  simp only [dot, margin, sub_mul, Finset.sum_sub_distrib, Finset.mul_sum, mul_assoc]

/-- Necessary and sufficient at a given positive-support law. At zero
support it is NOT a conditional probability assertion. -/
theorem conditional_threshold_iff (n d x : Ω → ℝ) (τ : ℝ) (hpos : 0 < dot d x) :
    (τ ≤ dot n x / dot d x) ↔ 0 ≤ dot (margin n d τ) x := by
  rw [le_div_iff₀ hpos, margin_dot]
  exact (sub_nonneg).symm

/-- A feasible witness and two certificates suffice to issue a threshold
over all compatible laws. The support floor is checked, not inserted as an
observation; the same system A,b,E,f occurs in both certificates. -/
theorem guarded_conditional_sound
    (A : I → Ω → ℝ) (b : I → ℝ) (E : J → Ω → ℝ) (f : J → ℝ)
    (n d x0 : Ω → ℝ) (τ κ : ℝ)
    (yS yM : I → ℝ) (zS zM : J → ℝ)
    (h0 : Feasible A b E f x0) (hκ : 0 < κ)
    (hS : LowerCert A b E f d κ yS zS)
    (hM : LowerCert A b E f (margin n d τ) 0 yM zM) :
    (∃ x, Feasible A b E f x) ∧
    ∀ x, Feasible A b E f x → κ ≤ dot d x ∧ τ ≤ dot n x / dot d x := by
  refine ⟨⟨x0, h0⟩, ?_⟩
  intro x hx
  have hs := lower_bound_sound A b E f d x κ yS zS hx hS
  have hm := lower_bound_sound A b E f (margin n d τ) x 0 yM zM hx hM
  exact ⟨hs, (conditional_threshold_iff n d x τ (hκ.trans_le hs)).2 hm⟩

section Events

variable [DecidableEq Ω]

def indicator (C : Finset Ω) (k : Ω) : ℝ := if k ∈ C then 1 else 0

/-- Link LP indicator coefficients to the existing CalibrationTransfer.mass,
rather than inventing an alternative definition of precision. -/
theorem indicator_dot_mass (C : Finset Ω) (x : Ω → ℝ) :
    dot (indicator C) x = CalibrationTransfer.mass x C := by
  unfold dot indicator CalibrationTransfer.mass
  simp only [ite_mul, one_mul, zero_mul]
  rw [Finset.sum_ite_mem, univ_inter]

/-- Same-law conditional precision for the actual existing event-mass
definition; T must be the scoped truth event, C the scoped history/claim. -/
theorem guarded_precision_sound
    (A : I → Ω → ℝ) (b : I → ℝ) (E : J → Ω → ℝ) (f : J → ℝ)
    (C T : Finset Ω) (x0 : Ω → ℝ) (τ κ : ℝ)
    (yS yM : I → ℝ) (zS zM : J → ℝ)
    (h0 : Feasible A b E f x0) (hκ : 0 < κ)
    (hS : LowerCert A b E f (indicator C) κ yS zS)
    (hM : LowerCert A b E f (margin (indicator (C ∩ T)) (indicator C) τ) 0 yM zM) :
    (∃ x, Feasible A b E f x) ∧
    ∀ x, Feasible A b E f x →
      κ ≤ CalibrationTransfer.mass x C ∧ τ ≤ CalibrationTransfer.precision x C T := by
  have h := guarded_conditional_sound A b E f (indicator (C ∩ T)) (indicator C)
    x0 τ κ yS yM zS zM h0 hκ hS hM
  simpa only [indicator_dot_mass, CalibrationTransfer.precision] using h

end Events

/-- A target in the row span of the observation map is constant on every
observation fiber. Sufficient direction only; the normalized simplex and
nullspace converse require additional premises. -/
theorem same_readout_row_span
    (M : I → Ω → ℝ) (w : I → ℝ) (c x x' : Ω → ℝ)
    (hrep : ∀ k, c k = ∑ i, w i * M i k)
    (hobs : ∀ i, dot (M i) x = dot (M i) x') :
    dot c x = dot c x' := by
  have hc : c = fun k => ∑ i, w i * M i k := funext hrep
  rw [hc, weighted_rows, weighted_rows]
  unfold dot
  apply Finset.sum_congr rfl
  intro i _
  change w i * dot (M i) x = w i * dot (M i) x'
  rw [hobs i]

end ClaimCertificates
