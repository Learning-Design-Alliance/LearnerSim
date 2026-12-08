import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic

/-!
# A tacit stage, and motives spread over several activity systems

Two candidate mechanisms, stated in the smallest form that carries the argument. Witnesses are synthetic.

* **A tacit stage.** Knowledge a learner can use before they can report it. Against one strength read through
  increasing links, no two measures can reverse the order of two learners or items (`one_strength_no_reversal`), and a
  performance lag before explanation is no evidence of a stage (`lag_from_one_strength`). A familiarity route that adds
  to recognition alone already reverses recall against recognition (`familiarity_reverses_recall_recognition`), so
  that contrast cannot tell a tacit stage from it. On constructed responses, where familiarity does not enter, only a
  store that adds to performance and not to explanation reverses them (`tacit_reverses_perform_explain`).
* **Several activity systems.** A learner who maximises a weighted sum of increasing outcomes, all weights positive,
  is on the Pareto frontier of those outcomes (`optimal_is_pareto`). Scaling every weight leaves the choice unchanged,
  so allocation shows only the ratios of weights (`optimal_scale_invariant`). Raising one system's weight cannot lower
  the time it gets (`weight_raises_own_time`), and with a fixed budget cannot raise the time the other gets
  (`weight_lowers_other_time`).
-/

namespace TacitPolymotive

open Finset

/-! ## A tacit stage -/

/-- Unit `i` is behind unit `j` on the first measure and ahead of it on the second. -/
def Reversal {ι : Type*} (m₁ m₂ : ι → ℝ) (i j : ι) : Prop := m₁ i < m₁ j ∧ m₂ j < m₂ i

/-- **One strength gives no reversal**: if every measure is a strictly increasing function of one strength, no two
units are ordered one way by one measure and the other way by another. -/
theorem one_strength_no_reversal {ι : Type*} (s : ι → ℝ) {f g : ℝ → ℝ} (hf : StrictMono f) (hg : StrictMono g)
    (i j : ι) : ¬ Reversal (fun k => f (s k)) (fun k => g (s k)) i j := by
  rintro ⟨h1, h2⟩
  have e1 : f (s i) < f (s j) := h1
  have e2 : g (s j) < g (s i) := h2
  exact lt_asymm (hf.lt_iff_lt.mp e1) (hg.lt_iff_lt.mp e2)

/-- **A familiarity route reverses recall and recognition**: with recall `f (s)` and recognition `g (s + φ)`, a unit
with more strength and less familiarity recalls better and recognises worse. -/
theorem familiarity_reverses_recall_recognition {f g : ℝ → ℝ} (hf : StrictMono f) (hg : StrictMono g) :
    ∃ s φ : Bool → ℝ, Reversal (fun k => g (s k + φ k)) (fun k => f (s k)) false true := by
  refine ⟨fun b => bif b then 0 else 1, fun b => bif b then 2 else 0, ?_, ?_⟩
  · show g (1 + 0) < g (0 + 2)
    exact hg (by norm_num)
  · show f 0 < f 1
    exact hf (by norm_num)

/-- **On constructed responses the current form gives no performance-explanation reversal**: familiarity does not
enter a constructed response, so performance and explanation both read the one strength. -/
theorem constructed_no_reversal {ι : Type*} (s : ι → ℝ) {h e : ℝ → ℝ} (hh : StrictMono h) (he : StrictMono e)
    (i j : ι) : ¬ Reversal (fun k => h (s k)) (fun k => e (s k)) i j :=
  one_strength_no_reversal s hh he i j

/-- **A tacit store reverses performance and explanation**: with performance `h (s + τ)` and explanation `e (s)`, a
unit with more tacit knowledge and less explicit knowledge performs better and explains worse. -/
theorem tacit_reverses_perform_explain {h e : ℝ → ℝ} (hh : StrictMono h) (he : StrictMono e) :
    ∃ s τ : Bool → ℝ, Reversal (fun k => h (s k + τ k)) (fun k => e (s k)) false true := by
  refine ⟨fun b => bif b then 0 else 1, fun b => bif b then 2 else 0, ?_, ?_⟩
  · show h (1 + 0) < h (0 + 2)
    exact hh (by norm_num)
  · show e 0 < e 1
    exact he (by norm_num)

/-- **A lag is no evidence of a stage**: with one strength and a higher threshold for explaining than for
performing, every learner who explains also performs, so performance comes first in time without any tacit store. -/
theorem lag_from_one_strength {θP θE : ℝ} (hθ : θP ≤ θE) (s : ℝ) (hs : θE ≤ s) : θP ≤ s :=
  hθ.trans hs

/-! ## Several activity systems -/

/-- The weighted value of an allocation `x` of time over systems, with outcome `u k (x k)` in system `k`. -/
def score {ι : Type*} [Fintype ι] (w : ι → ℝ) (u : ι → ℝ → ℝ) (x : ι → ℝ) : ℝ := ∑ k, w k * u k (x k)

/-- `x` is a best allocation in the feasible set `F` for weights `w`. -/
def IsOptimal {ι : Type*} [Fintype ι] (F : Set (ι → ℝ)) (w : ι → ℝ) (u : ι → ℝ → ℝ) (x : ι → ℝ) : Prop :=
  x ∈ F ∧ ∀ y ∈ F, score w u y ≤ score w u x

/-- **A best allocation is on the frontier**: with every weight positive, no feasible allocation does at least as well
in every system and better in one. -/
theorem optimal_is_pareto {ι : Type*} [Fintype ι] {F : Set (ι → ℝ)} {w : ι → ℝ} {u : ι → ℝ → ℝ} {x : ι → ℝ}
    (hw : ∀ k, 0 < w k) (hx : IsOptimal F w u x) :
    ¬ ∃ y ∈ F, (∀ k, u k (x k) ≤ u k (y k)) ∧ ∃ k, u k (x k) < u k (y k) := by
  rintro ⟨y, hy, hle, k, hlt⟩
  have hgt : score w u x < score w u y := by
    unfold score
    apply Finset.sum_lt_sum
    · intro j _
      exact mul_le_mul_of_nonneg_left (hle j) (hw j).le
    · exact ⟨k, Finset.mem_univ k, mul_lt_mul_of_pos_left hlt (hw k)⟩
  exact absurd (hx.2 y hy) (not_le.mpr hgt)

theorem score_scale {ι : Type*} [Fintype ι] (c : ℝ) (w : ι → ℝ) (u : ι → ℝ → ℝ) (x : ι → ℝ) :
    score (fun k => c * w k) u x = c * score w u x := by
  unfold score
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl (fun k _ => by ring)

/-- **Only the ratios of weights are visible**: scaling every weight by the same positive number leaves the set of
best allocations unchanged. -/
theorem optimal_scale_invariant {ι : Type*} [Fintype ι] {F : Set (ι → ℝ)} {w : ι → ℝ} {u : ι → ℝ → ℝ}
    {x : ι → ℝ} {c : ℝ} (hc : 0 < c) : IsOptimal F (fun k => c * w k) u x ↔ IsOptimal F w u x := by
  unfold IsOptimal
  simp only [score_scale]
  constructor
  · rintro ⟨hx, h⟩
    exact ⟨hx, fun y hy => le_of_mul_le_mul_left (h y hy) hc⟩
  · rintro ⟨hx, h⟩
    exact ⟨hx, fun y hy => mul_le_mul_of_nonneg_left (h y hy) hc.le⟩

/-- **Raising a system's weight cannot lower its time.** `x` is the time given to one system, `A` the value of
everything else given that time, and `u` the system's increasing outcome. No concavity is needed. -/
theorem weight_raises_own_time {A u : ℝ → ℝ} (hu : StrictMono u) {S : Set ℝ} {w w' x x' : ℝ} (hw : w < w')
    (hx : x ∈ S) (hx' : x' ∈ S) (opt : ∀ y ∈ S, A y + w * u y ≤ A x + w * u x)
    (opt' : ∀ y ∈ S, A y + w' * u y ≤ A x' + w' * u x') : x ≤ x' := by
  have h1 := opt x' hx'
  have h2 := opt' x hx
  by_contra hlt
  push_neg at hlt
  have hu' : u x' < u x := hu hlt
  have hpos : 0 < (w' - w) * (u x - u x') := mul_pos (by linarith) (by linarith)
  nlinarith

/-- **With a fixed budget, raising one system's weight cannot raise the time the other system gets.** -/
theorem weight_lowers_other_time {A u : ℝ → ℝ} (hu : StrictMono u) {S : Set ℝ} {T w w' x x' : ℝ} (hw : w < w')
    (hx : x ∈ S) (hx' : x' ∈ S) (opt : ∀ y ∈ S, A y + w * u y ≤ A x + w * u x)
    (opt' : ∀ y ∈ S, A y + w' * u y ≤ A x' + w' * u x') : T - x' ≤ T - x := by
  have := weight_raises_own_time hu hw hx hx' opt opt'
  linarith

end TacitPolymotive
