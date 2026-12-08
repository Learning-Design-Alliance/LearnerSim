import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# 3. A noisy probe (bears on how P4's evidence is read)

A learner has mastered the target (`true`) with probability `p`. A probe misses a master with
probability `m` and passes a non-master with probability `f`. The joint law of (mastered, passed) is
`joint p m f`; its pass marginal, the expected realised pass rate, is `p (1 - m) + (1 - p) f`.
When `m + f ≠ 1` (in particular when `m + f < 1`), `p = (r - f) / (1 - m - f)`; when `m + f = 1`, the
pass rate is `f` whatever `p` is. The miss and false-pass rates are inputs here, not estimated.
-/

namespace NoisyProbe

/-- The joint law of (mastered, passed). -/
def joint (p m f : ℝ) : Bool → Bool → ℝ
  | true, true => p * (1 - m)
  | true, false => p * m
  | false, true => (1 - p) * f
  | false, false => (1 - p) * (1 - f)

/-- The expected realised pass rate. -/
def passRate (p m f : ℝ) : ℝ := p * (1 - m) + (1 - p) * f

/-- The joint law has total mass 1, and its pass marginal is `passRate`. -/
theorem joint_total_and_marginal (p m f : ℝ) :
    (joint p m f true true + joint p m f true false + joint p m f false true
      + joint p m f false false = 1) ∧
    joint p m f true true + joint p m f false true = passRate p m f := by
  simp only [joint, passRate]
  constructor <;> ring_nf

/-- Recovery whenever `m + f ≠ 1`. -/
theorem recover_of_ne (p m f : ℝ) (h : m + f ≠ 1) :
    (passRate p m f - f) / (1 - m - f) = p := by
  have h' : 1 - m - f ≠ 0 := fun h0 => h (by linarith)
  unfold passRate
  field_simp
  ring

/-- **Recovery.** If `m + f < 1`, then `p = (r - f) / (1 - m - f)` for the pass rate `r`. -/
theorem recover (p m f : ℝ) (h : m + f < 1) :
    (passRate p m f - f) / (1 - m - f) = p :=
  recover_of_ne p m f (ne_of_lt h)

/-- So when `m + f ≠ 1`, distinct mastery rates give distinct pass rates. -/
theorem passRate_injective (m f : ℝ) (h : m + f ≠ 1) :
    Function.Injective (fun p => passRate p m f) := by
  intro p q hpq
  rw [← recover_of_ne p m f h, ← recover_of_ne q m f h]
  simp only at hpq
  rw [hpq]

/-- **No information.** If `m + f = 1`, the pass rate is `f` for every `p`. -/
theorem uninformative (p m f : ℝ) (h : m + f = 1) : passRate p m f = f := by
  unfold passRate
  have : 1 - m = f := by linarith
  rw [this]
  ring

/-- Hence with `m + f = 1` any two mastery rates give the same pass rate. -/
theorem uninformative_pair (p q m f : ℝ) (h : m + f = 1) : passRate p m f = passRate q m f := by
  rw [uninformative p m f h, uninformative q m f h]

end NoisyProbe
