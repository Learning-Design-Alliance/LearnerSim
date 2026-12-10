import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
# 1. A positive-weighted sum of increasing item curves is strictly increasing (backs P2)

An item curve with lower asymptote `c`, upper asymptote `d`, discrimination `a` and location `b` is
`θ ↦ c + (d - c) * link (a * (θ - b))`. For any strictly increasing link, `a > 0` and `d > c` make it
strictly increasing; a positive-weighted sum of strictly increasing curves over a nonempty item set is
strictly increasing. The 4PL case takes the logistic link. One item with `a < 0` can break the result.
-/

namespace DomainMonotone

open Finset

/-- An item's parameters: discrimination `a`, location `b`, lower asymptote `c`, upper asymptote `d`. -/
structure Item where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ

/-- The item curve for a given link function. -/
noncomputable def itemCurve (link : ℝ → ℝ) (it : Item) (θ : ℝ) : ℝ :=
  it.c + (it.d - it.c) * link (it.a * (θ - it.b))

/-- The domain curve: the `w`-weighted sum of item curves over the item set `s`. -/
noncomputable def domainCurve {ι : Type*} (link : ℝ → ℝ) (s : Finset ι) (w : ι → ℝ) (items : ι → Item)
    (θ : ℝ) : ℝ :=
  ∑ i ∈ s, w i * itemCurve link (items i) θ

/-- The logistic function `σ x = 1 / (1 + exp (-x))`. -/
noncomputable def logistic (x : ℝ) : ℝ := 1 / (1 + Real.exp (-x))

theorem logistic_strictMono : StrictMono logistic := by
  intro x y hxy
  unfold logistic
  apply one_div_lt_one_div_of_lt (by positivity)
  have : Real.exp (-y) < Real.exp (-x) := Real.exp_lt_exp.2 (neg_lt_neg hxy)
  linarith

/-- A positive-weighted sum of strictly increasing functions over a nonempty finite set is strictly
increasing. -/
theorem weighted_sum_strictMono {ι : Type*} (s : Finset ι) (hs : s.Nonempty) (w : ι → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) (f : ι → ℝ → ℝ) (hf : ∀ i ∈ s, StrictMono (f i)) :
    StrictMono (fun θ => ∑ i ∈ s, w i * f i θ) := by
  intro x y hxy
  exact Finset.sum_lt_sum_of_nonempty hs fun i hi => mul_lt_mul_of_pos_left (hf i hi hxy) (hw i hi)

/-- One item curve is strictly increasing for any strictly increasing link, when `a > 0` and `c < d`. -/
theorem itemCurve_strictMono (link : ℝ → ℝ) (hlink : StrictMono link) (it : Item)
    (ha : 0 < it.a) (hcd : it.c < it.d) : StrictMono (itemCurve link it) := by
  intro x y hxy
  unfold itemCurve
  have h1 : it.a * (x - it.b) < it.a * (y - it.b) := mul_lt_mul_of_pos_left (by linarith) ha
  have h2 := mul_lt_mul_of_pos_left (hlink h1) (sub_pos.2 hcd)
  linarith

/-- **General link.** The domain curve is strictly increasing when the link is strictly increasing,
the item set is nonempty, and every item in it has a positive weight, `a > 0` and `c < d`. -/
theorem domainCurve_strictMono {ι : Type*} (link : ℝ → ℝ) (hlink : StrictMono link)
    (s : Finset ι) (hs : s.Nonempty) (w : ι → ℝ) (hw : ∀ i ∈ s, 0 < w i) (items : ι → Item)
    (ha : ∀ i ∈ s, 0 < (items i).a) (hcd : ∀ i ∈ s, (items i).c < (items i).d) :
    StrictMono (domainCurve link s w items) :=
  weighted_sum_strictMono s hs w hw (fun i => itemCurve link (items i))
    fun i hi => itemCurve_strictMono link hlink (items i) (ha i hi) (hcd i hi)

/-- **4PL.** The same with the logistic link: a positive-weighted sum of 4PL item curves with
`a > 0` and `d > c` is strictly increasing in `θ`. -/
theorem domainCurve4PL_strictMono {ι : Type*} (s : Finset ι) (hs : s.Nonempty) (w : ι → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) (items : ι → Item)
    (ha : ∀ i ∈ s, 0 < (items i).a) (hcd : ∀ i ∈ s, (items i).c < (items i).d) :
    StrictMono (domainCurve logistic s w items) :=
  domainCurve_strictMono logistic logistic_strictMono s hs w hw items ha hcd

theorem logistic_add_logistic_neg (x : ℝ) : logistic x + logistic (-x) = 1 := by
  unfold logistic
  rw [neg_neg, Real.exp_neg]
  have hx : 0 < Real.exp x := Real.exp_pos x
  field_simp
  ring

/-- **Counterexample.** Two equally weighted 4PL items, `(a, b, c, d) = (1, 0, 0, 1)` and
`(-1, 0, 0, 1)`: the second has `a < 0`, and the domain curve is constant (equal to 1), so it is not
strictly increasing. -/
theorem negative_discrimination_breaks_strictMono :
    ¬ StrictMono (domainCurve logistic (Finset.univ : Finset (Fin 2)) (fun _ => 1)
      ![⟨1, 0, 0, 1⟩, ⟨-1, 0, 0, 1⟩]) := by
  intro h
  have hconst : ∀ θ, domainCurve logistic (Finset.univ : Finset (Fin 2)) (fun _ => 1)
      ![⟨1, 0, 0, 1⟩, ⟨-1, 0, 0, 1⟩] θ = 1 := by
    intro θ
    simp only [domainCurve, itemCurve, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.head_cons]
    have := logistic_add_logistic_neg θ
    simp only [sub_zero, one_mul, zero_add, neg_mul] at this ⊢
    linarith
  have := h (show (0 : ℝ) < 1 by norm_num)
  rw [hconst, hconst] at this
  exact lt_irrefl _ this

end DomainMonotone
