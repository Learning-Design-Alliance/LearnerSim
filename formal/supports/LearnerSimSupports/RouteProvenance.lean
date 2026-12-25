import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-!
# 28. The route of a correct answer, and success with a scaffold but not without

**Routes.** An attempt is answered by one of two routes: independently, or through an external route
(a supplied answer, a copied answer, a guess, a tool that solves the task, help that gives the answer).
On the independent route the observed outcome is the learner's independent potential outcome `Y_I`; on
an external route `Y_I` is not observed. A finite law on (route, observed outcome, `Y_I`) is `RouteLaw`:
`n11`, `n00` on the independent route (observed outcome equal to `Y_I`), `x y yi` on the external route.

* **Sharp bounds** (`indep_bounds`, `indep_lower_attained`, `indep_upper_attained`). With observed
  success `o` and external share `e`, independent success lies in `[o - e, o + e]` whatever the
  dependence between the route and `Y_I`, and both ends are attained by laws with the same `o` and `e`
  (when `e ≤ o` and `o + e ≤ 1`; otherwise the ends clip at 0 and 1). At `o = 9/10`, `e = 1/10` it is
  `[4/5, 1]` (`example_nine_tenths`).
* **A route whose answers are all correct** (a lucky guess, a supplied answer: `x 0 _ = 0`)
  (`correct_route_bounds`). Independent success lies in `[o - e, o]`; the reading "a learner on that
  route could not have done the task" (`x 1 1 = 0`) is exactly the lower end (`correct_route_cannot_do`).
* **Route independent of `Y_I`** (`indep_of_route`). If `Y_I` has the same rate on both routes, independent
  success is the independent route's success rate `n11 / (1 - e)`.

**Success with a scaffold but not without** (an operational reading of a zone of proximal development).
For one learner population and one task, `S_a` is success with a defined scaffold and `S_u` success
unaided, both potential outcomes. The joint law has four cells `p a u`. The share succeeding with the
scaffold and not without is `zpdShare = p 1 0`.

* **Sharp bounds from the two marginals** (`zpd_bounds`, `zpd_lower_attained`, `zpd_upper_attained`):
  `max 0 (s - u) ≤ zpdShare ≤ min s (1 - u)`, the lower end attained when `u ≤ s` and the upper when
  also `s + u ≥ 1`. At `s = 9/10`, `u = 3/5`: `[3/10, 2/5]`.
* **Monotone scaffold** (`zpd_monotone`): if no learner succeeds unaided and fails with the scaffold
  (`p 0 1 = 0`), the share is `s - u` exactly.

These are statements about finite laws. None says that a real corpus has a known external share, that a
scaffold is monotone, or that success with a scaffold causes later independent success: that needs a
design (randomised scaffold offers with a delayed unaided probe), not these identities.
-/

namespace RouteProvenance

/-- A law on (route, observed outcome, independent potential outcome). On the independent route the
observed outcome equals `Y_I`, so only `n11` (both 1) and `n00` (both 0) carry mass; on the external
route all four cells `x y yi` may. -/
structure RouteLaw where
  n11 : ℝ
  n00 : ℝ
  x11 : ℝ
  x10 : ℝ
  x01 : ℝ
  x00 : ℝ
  nonneg : 0 ≤ n11 ∧ 0 ≤ n00 ∧ 0 ≤ x11 ∧ 0 ≤ x10 ∧ 0 ≤ x01 ∧ 0 ≤ x00
  total : n11 + n00 + x11 + x10 + x01 + x00 = 1

/-- Observed success. -/
def RouteLaw.obs (L : RouteLaw) : ℝ := L.n11 + L.x11 + L.x10
/-- The external share. -/
def RouteLaw.ext (L : RouteLaw) : ℝ := L.x11 + L.x10 + L.x01 + L.x00
/-- Independent success, `P(Y_I = 1)`. -/
def RouteLaw.indep (L : RouteLaw) : ℝ := L.n11 + L.x11 + L.x01

/-- Independent success minus observed success is `x01 - x10`. -/
theorem indep_sub_obs (L : RouteLaw) : L.indep - L.obs = L.x01 - L.x10 := by
  unfold RouteLaw.indep RouteLaw.obs; ring

/-- **Bounds.** Whatever the dependence between route and `Y_I`, `o - e ≤ P(Y_I = 1) ≤ o + e`, and
`0 ≤ P(Y_I = 1) ≤ 1`. -/
theorem indep_bounds (L : RouteLaw) :
    L.obs - L.ext ≤ L.indep ∧ L.indep ≤ L.obs + L.ext ∧ 0 ≤ L.indep ∧ L.indep ≤ 1 := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := L.nonneg
  have ht := L.total
  unfold RouteLaw.indep RouteLaw.obs RouteLaw.ext
  refine ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- **The lower end is attained.** For `0 ≤ e ≤ o` and `o + e ≤ 1` there is a law with observed success
`o`, external share `e` and independent success `o - e` (every external attempt succeeds, and none of
those learners could have done it independently). -/
theorem indep_lower_attained (o e : ℝ) (he : 0 ≤ e) (heo : e ≤ o) (hoe : o + e ≤ 1) :
    ∃ L : RouteLaw, L.obs = o ∧ L.ext = e ∧ L.indep = o - e :=
  ⟨⟨o - e, 1 - o, 0, e, 0, 0, ⟨by linarith, by linarith, le_refl _, he, le_refl _, le_refl _⟩,
      by ring⟩, by simp [RouteLaw.obs], by simp [RouteLaw.ext], by simp [RouteLaw.indep]⟩

/-- **The upper end is attained.** For `0 ≤ e ≤ o` and `o + e ≤ 1` there is a law with observed success
`o`, external share `e` and independent success `o + e` (every external attempt fails, and every one of
those learners would have succeeded independently). -/
theorem indep_upper_attained (o e : ℝ) (he : 0 ≤ e) (heo : e ≤ o) (hoe : o + e ≤ 1) :
    ∃ L : RouteLaw, L.obs = o ∧ L.ext = e ∧ L.indep = o + e :=
  ⟨⟨o, 1 - o - e, 0, 0, e, 0, ⟨by linarith, by linarith, le_refl _, le_refl _, he, le_refl _⟩,
      by ring⟩, by simp [RouteLaw.obs], by simp [RouteLaw.ext], by simp only [RouteLaw.indep]; ring⟩

/-- **The example.** At 90% observed success and a 10% external share, independent success is in
`[4/5, 1]`, and both ends are attained. -/
theorem example_nine_tenths :
    (∀ L : RouteLaw, L.obs = 9/10 → L.ext = 1/10 → 4/5 ≤ L.indep ∧ L.indep ≤ 1) ∧
    (∃ L : RouteLaw, L.obs = 9/10 ∧ L.ext = 1/10 ∧ L.indep = 4/5) ∧
    (∃ L : RouteLaw, L.obs = 9/10 ∧ L.ext = 1/10 ∧ L.indep = 1) := by
  refine ⟨fun L ho he => ?_, ?_, ?_⟩
  · obtain ⟨h1, -, -, h4⟩ := indep_bounds L
    exact ⟨by linarith, h4⟩
  · obtain ⟨L, h1, h2, h3⟩ := indep_lower_attained (9/10) (1/10) (by norm_num) (by norm_num) (by norm_num)
    exact ⟨L, h1, h2, by rw [h3]; norm_num⟩
  · obtain ⟨L, h1, h2, h3⟩ := indep_upper_attained (9/10) (1/10) (by norm_num) (by norm_num) (by norm_num)
    exact ⟨L, h1, h2, by rw [h3]; norm_num⟩

/-- **A route whose answers are all correct** (`x00 = x01 = 0`: a lucky guess or a supplied answer is
scored correct). Independent success lies in `[o - e, o]`. -/
theorem correct_route_bounds (L : RouteLaw) (h0 : L.x00 = 0) (h1 : L.x01 = 0) :
    L.obs - L.ext ≤ L.indep ∧ L.indep ≤ L.obs := by
  obtain ⟨-, -, h3, h4, -, -⟩ := L.nonneg
  unfold RouteLaw.indep RouteLaw.obs RouteLaw.ext
  rw [h0, h1]
  constructor <;> linarith

/-- On such a route, reading "a learner on that route could not have done the task" (`x11 = 0`, the
reading a guessing asymptote makes) gives exactly the lower end `o - e`. -/
theorem correct_route_cannot_do (L : RouteLaw) (h0 : L.x00 = 0) (h1 : L.x01 = 0) (h11 : L.x11 = 0) :
    L.indep = L.obs - L.ext := by
  unfold RouteLaw.indep RouteLaw.obs RouteLaw.ext
  rw [h0, h1, h11]; ring

/-- **Route independent of `Y_I`.** If `Y_I` has the same rate `r` on the external route as overall and the
independent route has positive share, then `r` is the independent route's success rate. -/
theorem indep_of_route (L : RouteLaw) (r : ℝ) (hpos : 0 < L.n11 + L.n00)
    (hr : L.x11 + L.x01 = r * L.ext) (hI : L.indep = r) :
    r = L.n11 / (L.n11 + L.n00) := by
  have ht := L.total
  unfold RouteLaw.indep at hI
  unfold RouteLaw.ext at hr
  rw [eq_div_iff hpos.ne', show L.n11 + L.n00 = 1 - (L.x11 + L.x10 + L.x01 + L.x00) by linarith]
  linear_combination hr - hI

/-! ## Success with a scaffold but not without -/

/-- A joint law of (success with the scaffold, success unaided). -/
structure PairLaw where
  p : Bool → Bool → ℝ
  nonneg : ∀ a u, 0 ≤ p a u
  total : p true true + p true false + p false true + p false false = 1

/-- Success with the scaffold. -/
def PairLaw.s (P : PairLaw) : ℝ := P.p true true + P.p true false
/-- Success unaided. -/
def PairLaw.u (P : PairLaw) : ℝ := P.p true true + P.p false true
/-- The share that succeeds with the scaffold and not unaided. -/
def PairLaw.zpdShare (P : PairLaw) : ℝ := P.p true false

/-- **Bounds.** `s - u ≤ zpdShare`, `0 ≤ zpdShare`, `zpdShare ≤ s` and `zpdShare ≤ 1 - u`. -/
theorem zpd_bounds (P : PairLaw) :
    P.s - P.u ≤ P.zpdShare ∧ 0 ≤ P.zpdShare ∧ P.zpdShare ≤ P.s ∧ P.zpdShare ≤ 1 - P.u := by
  have h := P.nonneg
  have ht := P.total
  unfold PairLaw.s PairLaw.u PairLaw.zpdShare
  refine ⟨by linarith [h false true], h true false, by linarith [h true true], by linarith [h false false]⟩

/-- **Monotone scaffold.** If nobody succeeds unaided and fails with the scaffold, the share is `s - u`. -/
theorem zpd_monotone (P : PairLaw) (hm : P.p false true = 0) : P.zpdShare = P.s - P.u := by
  unfold PairLaw.s PairLaw.u PairLaw.zpdShare
  rw [hm]; ring

/-- The law with cells `tt, tf, ft, ff`. -/
def mk (tt tf ft ff : ℝ) (h : 0 ≤ tt ∧ 0 ≤ tf ∧ 0 ≤ ft ∧ 0 ≤ ff) (ht : tt + tf + ft + ff = 1) : PairLaw where
  p := fun a u => match a, u with
    | true, true => tt
    | true, false => tf
    | false, true => ft
    | false, false => ff
  nonneg := by
    obtain ⟨h1, h2, h3, h4⟩ := h
    intro a u; cases a <;> cases u <;> assumption
  total := ht

/-- **The lower end is attained** (monotone law) for `0 ≤ u ≤ s ≤ 1`. -/
theorem zpd_lower_attained (s u : ℝ) (hu : 0 ≤ u) (hus : u ≤ s) (hs : s ≤ 1) :
    ∃ P : PairLaw, P.s = s ∧ P.u = u ∧ P.zpdShare = s - u :=
  ⟨mk u (s - u) 0 (1 - s) ⟨hu, by linarith, le_refl _, by linarith⟩ (by ring),
    by simp [PairLaw.s, mk], by simp [PairLaw.u, mk], by simp [PairLaw.zpdShare, mk]⟩

/-- **The upper end is attained** for `s ≤ 1`, `s + u ≥ 1` and `u ≤ s` (the end is `1 - u`). -/
theorem zpd_upper_attained (s u : ℝ) (hs : s ≤ 1) (hsu : 1 ≤ s + u) (hus : u ≤ s) :
    ∃ P : PairLaw, P.s = s ∧ P.u = u ∧ P.zpdShare = 1 - u :=
  ⟨mk (s + u - 1) (1 - u) (1 - s) 0 ⟨by linarith, by linarith, by linarith, le_refl _⟩ (by ring),
    by simp only [PairLaw.s, mk]; ring, by simp only [PairLaw.u, mk]; ring, by simp [PairLaw.zpdShare, mk]⟩

/-- **The example.** Unaided 3/5 and with the scaffold 9/10: the share is in `[3/10, 2/5]`, both ends
attained, and exactly 3/10 under a monotone scaffold. -/
theorem example_zpd :
    (∀ P : PairLaw, P.s = 9/10 → P.u = 3/5 → 3/10 ≤ P.zpdShare ∧ P.zpdShare ≤ 2/5) ∧
    (∃ P : PairLaw, P.s = 9/10 ∧ P.u = 3/5 ∧ P.zpdShare = 3/10) ∧
    (∃ P : PairLaw, P.s = 9/10 ∧ P.u = 3/5 ∧ P.zpdShare = 2/5) := by
  refine ⟨fun P hs hu => ?_, ?_, ?_⟩
  · obtain ⟨h1, -, -, h4⟩ := zpd_bounds P
    exact ⟨by linarith, by linarith⟩
  · obtain ⟨P, h1, h2, h3⟩ := zpd_lower_attained (9/10) (3/5) (by norm_num) (by norm_num) (by norm_num)
    exact ⟨P, h1, h2, by rw [h3]; norm_num⟩
  · obtain ⟨P, h1, h2, h3⟩ := zpd_upper_attained (9/10) (3/5) (by norm_num) (by norm_num) (by norm_num)
    exact ⟨P, h1, h2, by rw [h3]; norm_num⟩

end RouteProvenance
