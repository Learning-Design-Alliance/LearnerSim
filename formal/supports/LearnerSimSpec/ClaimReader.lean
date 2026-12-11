import LearnerSimSpec.Practice
import LearnerSimAudit.ClaimQuantile
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fin.VecNotation

/-!
# Spec of version 1.2.0: the claim readers (`model/claim_reader.py`): E3's claim and LAPSE-RLC

Added for version 1.2.0, whose default claim reader is LAPSE-RLC (`CLAIM_READER = "lapse-rlc"`). A reader turns E3's
claim-time posterior on a component's state, `S ~ N(s, sd²)` on E3's state scale, into a mastery claim about the
component's domain score `f(S)`. It reads the posterior; it changes no learner and no posterior.

**E3's claim** (`decide`, the reader `"e3"`, the default before LAPSE-RLC; its condition is "announced"). With
`r = f⁻¹(c)` the curve's crossing of the cut `c` and `Q` the standard normal survival function (`norm.sf`), the mass is
`Q((r - s) / sd)` (`(s ≥ r)` when `sd = 0`). The decision is read at the lower quantile `q = s + sd z`, `Q z = τ`
(`z = norm.isf(tau)`): the margin `f(q) - c` issues the claim above the review band, sends it to review within the
band, and withholds it below; a cell with no answer (`n < 1`) is withheld; a cut at or below the curve's floor issues to
every eligible cell, and a cut the curve never reaches withholds from all (`e3Verdict`). The margin rule is the mass
rule (`e3_mass_iff_quantile`, which is `ClaimQuantile.claim_via_lower_quantile` on these definitions).

**LAPSE-RLC** (`read_claims` with reader `"lapse-rlc"`, `lapse_features`, `lapse_mass`, `_lapse_tail`, `_nodes`; its
condition is "unannounced"). On a cell with a taught neighbour (`nb ≥ 1`) the learner may choose a neighbour's
procedure: the claim reads `D = (1 - p) f(S) + p fl`, `fl` the curve's floor (`curve.low`), with a lapse
`p = sigmoid(x·θ + σ e)` per node `e` of a standard normal (`_nodes`: `Φ⁻¹((j + 1/2) / J)`, passed in as `e`). Its mass
is the mean over the nodes of `P(f(S) ≥ (c - p fl) / (1 - p))` (`lapseMass`), which is `P(D ≥ c)` node by node
(`lapse_event_iff`). It issues when `mass - τ` clears the band, reviews within it, and withholds below it or on a cell
with no answer; on a cell with no taught neighbour (`nb = 0`) it keeps E3's decision (`lapse_nb0`).

The design row `x` (`lapse_features`, in `FEATURES` order) is `[1, nb2, NEW, OLD, LI, CI, log(1 + n_u), log(1 + nn)]`:
`nb2` both neighbours taught; `NEW` for `0 ≤ rec ≤ N`, `OLD` for `rec > N` (`rec < 0`, being taught, is the reference);
`LI = (E - pbar U) / (U + m_learner)`, `pbar = (E + Eo) / (U + Uo)` the cohort's unannounced error rate that day (`E`,
`U` this learner's errors and answers that day, `Eo`, `Uo` the rest of the cohort's); `CI = (O - X) / (G + m_component)`.

**The domain curve is a parameter.** `decide` and `_lapse_tail` take any curve object (`Domain4PL`, `PiecewiseLinear`);
here it is `f`, its crossing function `cr` (`curve.crossings`), and its floor and top. Where a theorem needs the curve
increasing, that is a hypothesis (`DomainMonotone.domainCurve4PL_strictMono` gives it for a 4PL pool). `Q` is a
parameter too, with the order hypotheses a survival function has.

Every constant is a symbol (`C`): the cut, `τ`, the review band, `N`, `θ`, `σ`, `m_learner`, `m_component`. No value of
LAPSE-RLC's fit appears here. Floating-point error, the Newton and Brent crossings and the interval's bisection are not
modelled. Nothing here is about calibration (P4): which reader is calibrated on unannounced truth is an empirical
question for studies.
-/

namespace LearnerSimSpec.ClaimReader

open Real

/-- The symbolic constants of the readers (claim_reader.py names). -/
structure C where
  /-- CUT, the domain-score cut `c` -/
  cut : ℝ
  /-- TAU, the issuance threshold -/
  tau : ℝ
  /-- REVIEW_BAND -/
  band : ℝ
  /-- LAPSE_RLC["N"], the recency window -/
  N : ℝ
  /-- LAPSE_RLC["theta"], in FEATURES order -/
  theta : Fin 8 → ℝ
  /-- LAPSE_RLC["sigma"] -/
  sigma : ℝ
  /-- LAPSE_RLC["m_learner"] -/
  mL : ℝ
  /-- LAPSE_RLC["m_component"] -/
  mC : ℝ

/-- The readers (`READERS`). -/
inductive Reader
  | e3
  | lapseRlc
  deriving DecidableEq

/-- The task condition a claim names (`CONDITION`). -/
inductive Condition
  | announced
  | unannounced
  deriving DecidableEq

def condition : Reader → Condition
  | .e3 => .announced
  | .lapseRlc => .unannounced

/-- `CLAIM_READER`, the switch's default (D0075): LAPSE-RLC. -/
def defaultReader : Reader := .lapseRlc

/-- A decision: `issue`; `review` (`unresolved`, within the band); `withhold` (neither). -/
inductive Verdict
  | issue
  | withhold
  | review
  deriving DecidableEq

/-! ## E3's claim (`decide`) -/

/-- The mass `P(f(S) ≥ c)` for a crossing `r`: `Q((r - s) / sd)`, or `(s ≥ r)` when `sd = 0`. -/
noncomputable def mass (Q : ℝ → ℝ) (r s sd : ℝ) : ℝ :=
  if 0 < sd then Q ((r - s) / sd) else if r ≤ s then 1 else 0

/-- `P(f(S) ≥ x)` for the curve's crossing function `cr` (`crossing`, `crossings`). -/
noncomputable def tail (Q cr : ℝ → ℝ) (s sd x : ℝ) : ℝ := mass Q (cr x) s sd

/-- `decide`'s margin at the lower quantile: `f(s + sd z) - c`. -/
noncomputable def margin (k : C) (f : ℝ → ℝ) (s sd z : ℝ) : ℝ := f (s + sd * z) - k.cut

/-- The three-way rule on a margin `m` against the band, for a cell with `n` answers. -/
noncomputable def bandVerdict (band m n : ℝ) : Verdict :=
  if n < 1 then .withhold else if |m| ≤ band then .review else if band < m then .issue else .withhold

/-- `decide`'s "never": the curve does not reach the cut (`cut > high` when the floor is attained, else `cut ≥ high`). -/
abbrev never (attainsLow : Bool) (high cut : ℝ) : Prop :=
  (attainsLow = true ∧ high < cut) ∨ (attainsLow = false ∧ high ≤ cut)

/-- E3's claim decision (`decide`). -/
noncomputable def e3Verdict (k : C) (f : ℝ → ℝ) (low high : ℝ) (attainsLow : Bool) (s sd z n : ℝ) : Verdict :=
  if n < 1 then .withhold
  else if k.cut ≤ low then .issue
  else if never attainsLow high k.cut then .withhold
  else bandVerdict k.band (margin k f s sd z) n

/-! ## LAPSE-RLC (`lapse_features`, `lapse_mass`, `_lapse_tail`, `read_claims`) -/

/-- The cut on `f(S)` that `D ≥ c` means at lapse `p`: `(c - p fl) / (1 - p)` (`_lapse_tail`). -/
noncomputable def cutAdj (c fl p : ℝ) : ℝ := (c - p * fl) / (1 - p)

/-- The unannounced score at lapse `p`: `(1 - p) f(S) + p fl`. -/
noncomputable def lapseScore (fS fl p : ℝ) : ℝ := (1 - p) * fS + p * fl

/-- The linear predictor `x·θ` (`X @ theta`). -/
noncomputable def eta (k : C) (x : Fin 8 → ℝ) : ℝ := ∑ i, x i * k.theta i

/-- The lapse at a node `e`: `expit(x·θ + σ e)`. -/
noncomputable def node (k : C) (x : Fin 8 → ℝ) (e : ℝ) : ℝ := Practice.sigmoid (eta k x + k.sigma * e)

/-- LAPSE-RLC's mass: the mean over the `J` nodes of `P(f(S) ≥ cutAdj)` (`lapse_mass`). -/
noncomputable def lapseMass (k : C) {J : ℕ} (e : Fin J → ℝ) (Q cr : ℝ → ℝ) (fl s sd : ℝ) (x : Fin 8 → ℝ) : ℝ :=
  (∑ j, tail Q cr s sd (cutAdj k.cut fl (node k x (e j)))) / J

/-- LAPSE-RLC's decision (`read_claims`): E3's on a cell with no taught neighbour, else the band rule on `mass - τ`. -/
noncomputable def lapseVerdict (k : C) (nb : ℕ) (e3 : Verdict) (n m : ℝ) : Verdict :=
  if nb = 0 then e3 else bandVerdict k.band (m - k.tau) n

/-- `read_claims` under a reader, given E3's decision and LAPSE-RLC's mass for the cell. -/
noncomputable def verdict (k : C) : Reader → ℕ → Verdict → ℝ → ℝ → Verdict
  | .e3, _, v, _, _ => v
  | .lapseRlc, nb, v, n, m => lapseVerdict k nb v n m

/-- `nb2`: both in-domain neighbours taught. -/
noncomputable def nb2 (nb : ℕ) : ℝ := if nb = 2 then 1 else 0

/-- `NEW`: `0 ≤ rec ≤ N`. -/
noncomputable def isNew (k : C) (rec : ℝ) : ℝ := if 0 ≤ rec ∧ rec ≤ k.N then 1 else 0

/-- `OLD`: `rec > N`. -/
noncomputable def isOld (k : C) (rec : ℝ) : ℝ := if k.N < rec then 1 else 0

/-- The cohort's unannounced error rate that day (0 when it has no unannounced answer). -/
noncomputable def pbar (E U Eo Uo : ℝ) : ℝ := if 0 < U + Uo then (E + Eo) / (U + Uo) else 0

/-- `LI`, the learner's lapse index. -/
noncomputable def LI (k : C) (E U Eo Uo : ℝ) : ℝ := (E - pbar E U Eo Uo * U) / (U + k.mL)

/-- `CI`, the component's confusability index: excess errors `O - X` over the gap mass `G`. -/
noncomputable def CI (k : C) (O X G : ℝ) : ℝ := (O - X) / (G + k.mC)

/-- The design row, in `FEATURES` order. -/
noncomputable def features (k : C) (nb : ℕ) (rec li ci nu nn : ℝ) : Fin 8 → ℝ :=
  ![1, nb2 nb, isNew k rec, isOld k rec, li, ci, log (1 + nu), log (1 + nn)]

/-! ## Averages over the nodes -/

theorem avg_le {J : ℕ} (hJ : 0 < J) (a : Fin J → ℝ) (b : ℝ) (h : ∀ j, a j ≤ b) : (∑ j, a j) / J ≤ b := by
  have hJ' : (0 : ℝ) < J := Nat.cast_pos.2 hJ
  rw [div_le_iff₀ hJ']
  calc (∑ j, a j) ≤ ∑ _j : Fin J, b := Finset.sum_le_sum (fun j _ => h j)
    _ = b * J := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_comm]

theorem le_avg {J : ℕ} (hJ : 0 < J) (a : Fin J → ℝ) (b : ℝ) (h : ∀ j, b ≤ a j) : b ≤ (∑ j, a j) / J := by
  have hJ' : (0 : ℝ) < J := Nat.cast_pos.2 hJ
  rw [le_div_iff₀ hJ']
  calc b * J = ∑ _j : Fin J, b := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_comm]
    _ ≤ ∑ j, a j := Finset.sum_le_sum (fun j _ => h j)

theorem avg_lt {J : ℕ} (hJ : 0 < J) (a : Fin J → ℝ) (b : ℝ) (h : ∀ j, a j < b) : (∑ j, a j) / J < b := by
  have hJ' : (0 : ℝ) < J := Nat.cast_pos.2 hJ
  have : Nonempty (Fin J) := ⟨⟨0, hJ⟩⟩
  rw [div_lt_iff₀ hJ']
  calc (∑ j, a j) < ∑ _j : Fin J, b := Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty (fun j _ => h j)
    _ = b * J := by rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_comm]

theorem avg_mono {J : ℕ} (a a' : Fin J → ℝ) (h : ∀ j, a j ≤ a' j) : (∑ j, a j) / J ≤ (∑ j, a' j) / J :=
  div_le_div_of_nonneg_right (Finset.sum_le_sum (fun j _ => h j)) (Nat.cast_nonneg J)

/-! ## E3's mass and decision -/

/-- **The mass is a probability** when `Q` is. -/
theorem mass_mem {Q : ℝ → ℝ} (hQ : ∀ x, 0 ≤ Q x ∧ Q x ≤ 1) (r s sd : ℝ) :
    0 ≤ mass Q r s sd ∧ mass Q r s sd ≤ 1 := by
  unfold mass
  split_ifs
  · exact hQ _
  · norm_num
  · norm_num

/-- A later crossing never raises the mass. -/
theorem mass_anti_r {Q : ℝ → ℝ} (hQ : Antitone Q) {r r' : ℝ} (h : r ≤ r') (s sd : ℝ) :
    mass Q r' s sd ≤ mass Q r s sd := by
  unfold mass
  split_ifs <;> first
    | linarith
    | exact hQ (div_le_div_of_nonneg_right (by linarith) (by linarith))

/-- **A higher posterior mean never lowers the mass.** -/
theorem mass_mono_s {Q : ℝ → ℝ} (hQ : Antitone Q) (r sd : ℝ) {s s' : ℝ} (h : s ≤ s') :
    mass Q r s sd ≤ mass Q r s' sd := by
  unfold mass
  split_ifs <;> first
    | linarith
    | exact hQ (div_le_div_of_nonneg_right (by linarith) (by linarith))

/-- **A higher bar never raises the tail**: `x ↦ P(f(S) ≥ x)` is antitone when the crossing is monotone. -/
theorem tail_anti {Q cr : ℝ → ℝ} (hQ : Antitone Q) (hcr : Monotone cr) (s sd : ℝ) : Antitone (tail Q cr s sd) := by
  intro a b h
  unfold tail
  exact mass_anti_r hQ (hcr h) s sd

/-- With `sd > 0`, the mass orders crossings in reverse when `Q` is strictly decreasing. -/
theorem mass_le_iff {Q : ℝ → ℝ} (hQ : StrictAnti Q) {s sd : ℝ} (hsd : 0 < sd) (x y : ℝ) :
    mass Q x s sd ≤ mass Q y s sd ↔ y ≤ x := by
  unfold mass
  rw [if_pos hsd, if_pos hsd, hQ.le_iff_le, div_le_div_iff₀ hsd hsd]
  constructor
  · intro h; nlinarith
  · intro h; nlinarith

/-- The mass at the lower quantile `s + sd z`, `Q z = τ`, is `τ`. -/
theorem mass_at_quantile {Q : ℝ → ℝ} {s sd z τ : ℝ} (hsd : 0 < sd) (hz : Q z = τ) :
    mass Q (s + sd * z) s sd = τ := by
  unfold mass
  rw [if_pos hsd]
  have : (s + sd * z - s) / sd = z := by rw [div_eq_iff hsd.ne']; ring
  rw [this, hz]

/-- **The margin rule is the mass rule** (`ClaimQuantile.claim_via_lower_quantile`, restated on these definitions):
for a strictly increasing curve crossing the cut at `r`, the mass at the crossing reaches `τ` exactly when the curve at
the lower quantile `s + sd z` (`Q z = τ`) reaches the cut. -/
theorem e3_mass_iff_quantile {f Q : ℝ → ℝ} (hf : StrictMono f) (hQ : StrictAnti Q) {r s sd z τ c : ℝ}
    (hsd : 0 < sd) (hr : f r = c) (hz : Q z = τ) :
    τ ≤ mass Q r s sd ↔ c ≤ f (s + sd * z) :=
  ClaimQuantile.claim_via_lower_quantile f (fun x => mass Q x s sd) (fun _ _ => hf.le_iff_le)
    (fun x y => mass_le_iff hQ hsd x y) r (s + sd * z) c τ hr (mass_at_quantile hsd hz)

theorem bandVerdict_issue_iff (band m n : ℝ) : bandVerdict band m n = .issue ↔ 1 ≤ n ∧ band < m := by
  unfold bandVerdict
  by_cases h1 : n < 1
  · rw [if_pos h1]
    exact ⟨fun h => absurd h (by decide), fun h => absurd h.1 (not_le.2 h1)⟩
  · rw [if_neg h1]
    by_cases h2 : |m| ≤ band
    · rw [if_pos h2]
      refine ⟨fun h => absurd h (by decide), fun h => ?_⟩
      have := (abs_le.1 h2).2
      linarith [h.2]
    · rw [if_neg h2]
      by_cases h3 : band < m
      · rw [if_pos h3]
        exact ⟨fun _ => ⟨not_lt.1 h1, h3⟩, fun _ => rfl⟩
      · rw [if_neg h3]
        exact ⟨fun h => absurd h (by decide), fun h => absurd h.2 h3⟩

theorem bandVerdict_review_iff (band m n : ℝ) : bandVerdict band m n = .review ↔ 1 ≤ n ∧ |m| ≤ band := by
  unfold bandVerdict
  by_cases h1 : n < 1
  · rw [if_pos h1]
    exact ⟨fun h => absurd h (by decide), fun h => absurd h.1 (not_le.2 h1)⟩
  · rw [if_neg h1]
    by_cases h2 : |m| ≤ band
    · rw [if_pos h2]
      exact ⟨fun _ => ⟨not_lt.1 h1, h2⟩, fun _ => rfl⟩
    · rw [if_neg h2]
      by_cases h3 : band < m
      · rw [if_pos h3]
        exact ⟨fun h => absurd h (by decide), fun h => absurd h.2 h2⟩
      · rw [if_neg h3]
        exact ⟨fun h => absurd h (by decide), fun h => absurd h.2 h2⟩

/-- **No claim without an answer**, under E3. -/
theorem e3_ineligible (k : C) (f : ℝ → ℝ) (low high : ℝ) (attainsLow : Bool) (s sd z : ℝ) {n : ℝ} (hn : n < 1) :
    e3Verdict k f low high attainsLow s sd z n = .withhold := by
  unfold e3Verdict
  rw [if_pos hn]

/-- **A cut at or below the curve's floor issues to every eligible cell.** -/
theorem e3_certain (k : C) (f : ℝ → ℝ) {low : ℝ} (high : ℝ) (attainsLow : Bool) (s sd z : ℝ) {n : ℝ} (hn : 1 ≤ n)
    (h : k.cut ≤ low) : e3Verdict k f low high attainsLow s sd z n = .issue := by
  unfold e3Verdict
  rw [if_neg (not_lt.2 hn), if_pos h]

/-- **A cut the curve never reaches issues to no one.** -/
theorem e3_never (k : C) (f : ℝ → ℝ) {low high : ℝ} {attainsLow : Bool} (s sd z : ℝ) {n : ℝ} (hn : 1 ≤ n)
    (hlow : low < k.cut) (h : never attainsLow high k.cut) : e3Verdict k f low high attainsLow s sd z n = .withhold := by
  unfold e3Verdict
  rw [if_neg (not_lt.2 hn), if_neg (not_le.2 hlow), if_pos h]

/-- Between the floor and the top, E3's decision is the band rule on the margin. -/
theorem e3Verdict_core (k : C) (f : ℝ → ℝ) {low high : ℝ} {attainsLow : Bool} (s sd z : ℝ) {n : ℝ} (hn : 1 ≤ n)
    (hlow : low < k.cut) (hnever : ¬ never attainsLow high k.cut) :
    e3Verdict k f low high attainsLow s sd z n = bandVerdict k.band (margin k f s sd z) n := by
  unfold e3Verdict
  rw [if_neg (not_lt.2 hn), if_neg (not_le.2 hlow), if_neg hnever]

/-- **E3 meets P3 outside the review band**: between the floor and the top, an issued claim has mass at least `τ`
and a withheld eligible claim has mass below `τ` (with `sd > 0`, a strictly increasing curve crossing the cut at `r`,
and `Q z = τ`). -/
theorem e3_issue_mass (k : C) {f Q : ℝ → ℝ} (hf : StrictMono f) (hQ : StrictAnti Q) {low high : ℝ}
    {attainsLow : Bool} {r s sd z n : ℝ} (hsd : 0 < sd) (hr : f r = k.cut) (hz : Q z = k.tau) (hb : 0 ≤ k.band)
    (hlow : low < k.cut) (hnever : ¬ never attainsLow high k.cut) (hn : 1 ≤ n) :
    (e3Verdict k f low high attainsLow s sd z n = .issue → k.tau ≤ mass Q r s sd) ∧
    (e3Verdict k f low high attainsLow s sd z n = .withhold → mass Q r s sd < k.tau) := by
  rw [e3Verdict_core k f s sd z hn hlow hnever]
  have key := e3_mass_iff_quantile (s := s) hf hQ hsd hr hz
  constructor
  · intro h
    have := ((bandVerdict_issue_iff _ _ _).1 h).2
    unfold margin at this
    exact key.2 (by linarith)
  · intro h
    by_contra hm
    have hq := key.1 (not_lt.1 hm)
    have hm0 : 0 ≤ margin k f s sd z := by unfold margin; linarith
    unfold bandVerdict at h
    rw [if_neg (not_lt.2 hn)] at h
    by_cases h2 : |margin k f s sd z| ≤ k.band
    · rw [if_pos h2] at h; exact absurd h (by decide)
    · rw [if_neg h2] at h
      have h3 : k.band < margin k f s sd z := by
        have := not_le.1 h2
        rwa [abs_of_nonneg hm0] at this
      rw [if_pos h3] at h
      exact absurd h (by decide)

/-! ## LAPSE-RLC: the lapse, its threshold and its mass -/

theorem node_pos (k : C) (x : Fin 8 → ℝ) (e : ℝ) : 0 < node k x e := Practice.sigmoid_pos _

theorem node_lt_one (k : C) (x : Fin 8 → ℝ) (e : ℝ) : node k x e < 1 := Practice.sigmoid_lt_one _

/-- **A higher linear predictor never lowers the lapse.** -/
theorem node_mono (k : C) {x x' : Fin 8 → ℝ} (h : eta k x ≤ eta k x') (e : ℝ) : node k x e ≤ node k x' e := by
  unfold node
  exact Practice.sigmoid_mono (by linarith)

theorem cutAdj_eq {c fl p : ℝ} (hp : p ≠ 1) : cutAdj c fl p = fl + (c - fl) / (1 - p) := by
  have h : (1 - p) ≠ 0 := fun h0 => hp (by linarith)
  unfold cutAdj
  rw [eq_comm, add_div' _ _ _ h]
  congr 1
  ring

/-- **No lapse, no change**: at `p = 0` the threshold is the cut (LAPSE-RLC's mass is then E3's). -/
theorem cutAdj_zero (c fl : ℝ) : cutAdj c fl 0 = c := by
  unfold cutAdj
  simp

/-- **A floor at the cut makes the lapse irrelevant**: when a confused answer scores the cut, the threshold is the
cut whatever the lapse. -/
theorem cutAdj_floor {c p : ℝ} (hp : p ≠ 1) : cutAdj c c p = c := by
  rw [cutAdj_eq hp, sub_self, zero_div, add_zero]

/-- **The threshold rises with the lapse** when the floor is at or below the cut. -/
theorem cutAdj_mono {c fl p p' : ℝ} (hfl : fl ≤ c) (h : p ≤ p') (h1 : p' < 1) : cutAdj c fl p ≤ cutAdj c fl p' := by
  have hp : p < 1 := lt_of_le_of_lt h h1
  rw [cutAdj_eq hp.ne, cutAdj_eq h1.ne]
  have := div_le_div_of_nonneg_left (sub_nonneg.2 hfl) (by linarith : (0 : ℝ) < 1 - p') (by linarith : 1 - p' ≤ 1 - p)
  linarith

/-- **The threshold is at least the cut** for a lapse in `[0, 1)` and a floor at or below the cut. -/
theorem cutAdj_ge {c fl p : ℝ} (hfl : fl ≤ c) (h0 : 0 ≤ p) (h1 : p < 1) : c ≤ cutAdj c fl p := by
  have := cutAdj_mono hfl h0 h1
  rwa [cutAdj_zero] at this

/-- Strictly above the cut, for a positive lapse and a floor strictly below the cut. -/
theorem cutAdj_gt {c fl p : ℝ} (hfl : fl < c) (h0 : 0 < p) (h1 : p < 1) : c < cutAdj c fl p := by
  have hp : 0 < 1 - p := by linarith
  have key : (c - fl) / (1 - p) = (c - fl) + (c - fl) * p / (1 - p) := by
    rw [eq_comm, add_div' _ _ _ hp.ne']
    congr 1
    ring
  have : 0 < (c - fl) * p / (1 - p) := div_pos (mul_pos (sub_pos.2 hfl) h0) hp
  rw [cutAdj_eq h1.ne]
  linarith

/-- **The node threshold is exact**: `D = (1 - p) f(S) + p fl` reaches the cut exactly when `f(S)` reaches
`cutAdj c fl p`. So `_lapse_tail` at the cut is `P(D ≥ c)` node by node. -/
theorem lapse_event_iff {c fl p fS : ℝ} (h1 : p < 1) : c ≤ lapseScore fS fl p ↔ cutAdj c fl p ≤ fS := by
  unfold lapseScore cutAdj
  have hp : 0 < 1 - p := by linarith
  rw [div_le_iff₀ hp]
  constructor <;> intro h <;> linarith

/-- **The unannounced score lies between the floor and the domain score.** -/
theorem lapseScore_between {fS fl p : ℝ} (hfl : fl ≤ fS) (h0 : 0 ≤ p) (h1 : p ≤ 1) :
    fl ≤ lapseScore fS fl p ∧ lapseScore fS fl p ≤ fS := by
  unfold lapseScore
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 hfl)]
  · nlinarith [mul_nonneg h0 (sub_nonneg.2 hfl)]

/-- **LAPSE-RLC's mass is a probability** (`J ≥ 1` nodes). -/
theorem lapseMass_mem (k : C) {J : ℕ} (hJ : 0 < J) (e : Fin J → ℝ) {Q : ℝ → ℝ} (hQ : ∀ x, 0 ≤ Q x ∧ Q x ≤ 1)
    (cr : ℝ → ℝ) (fl s sd : ℝ) (x : Fin 8 → ℝ) :
    0 ≤ lapseMass k e Q cr fl s sd x ∧ lapseMass k e Q cr fl s sd x ≤ 1 := by
  unfold lapseMass
  exact ⟨le_avg hJ _ _ (fun j => (mass_mem hQ _ s sd).1), avg_le hJ _ _ (fun j => (mass_mem hQ _ s sd).2)⟩

/-- **The lapse never raises the mass above E3's** (`lapse_mass` against `decide`'s mass at the same posterior):
with the floor at or below the cut, every node's threshold is at least the cut. -/
theorem lapseMass_le_e3 (k : C) {J : ℕ} (hJ : 0 < J) (e : Fin J → ℝ) {Q cr : ℝ → ℝ} (hQ : Antitone Q)
    (hcr : Monotone cr) {fl : ℝ} (hfl : fl ≤ k.cut) (s sd : ℝ) (x : Fin 8 → ℝ) :
    lapseMass k e Q cr fl s sd x ≤ tail Q cr s sd k.cut := by
  unfold lapseMass
  apply avg_le hJ
  intro j
  exact tail_anti hQ hcr s sd (cutAdj_ge hfl (node_pos k x (e j)).le (node_lt_one k x (e j)))

/-- **Strictly below**, where the floor is below the cut and the tail falls past the cut. -/
theorem lapseMass_lt_e3 (k : C) {J : ℕ} (hJ : 0 < J) (e : Fin J → ℝ) {Q cr : ℝ → ℝ} {fl s sd : ℝ}
    (hfl : fl < k.cut) (hfall : ∀ y, k.cut < y → tail Q cr s sd y < tail Q cr s sd k.cut) (x : Fin 8 → ℝ) :
    lapseMass k e Q cr fl s sd x < tail Q cr s sd k.cut := by
  unfold lapseMass
  exact avg_lt hJ _ _ (fun j => hfall _ (cutAdj_gt hfl (node_pos k x (e j)) (node_lt_one k x (e j))))

/-- **The readers' masses agree when the floor is the cut.** -/
theorem lapseMass_floor (k : C) {J : ℕ} (hJ : 0 < J) (e : Fin J → ℝ) (Q cr : ℝ → ℝ) (s sd : ℝ) (x : Fin 8 → ℝ) :
    lapseMass k e Q cr k.cut s sd x = tail Q cr s sd k.cut := by
  unfold lapseMass
  have h : ∀ j, cutAdj k.cut k.cut (node k x (e j)) = k.cut := fun j => cutAdj_floor (node_lt_one k x (e j)).ne
  simp only [h]
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  exact mul_div_cancel_left₀ _ (Nat.cast_pos.2 hJ).ne'

/-- **A higher linear predictor never raises the mass.** -/
theorem lapseMass_anti_eta (k : C) {J : ℕ} (e : Fin J → ℝ) {Q cr : ℝ → ℝ} (hQ : Antitone Q) (hcr : Monotone cr)
    {fl : ℝ} (hfl : fl ≤ k.cut) (s sd : ℝ) {x x' : Fin 8 → ℝ} (h : eta k x ≤ eta k x') :
    lapseMass k e Q cr fl s sd x' ≤ lapseMass k e Q cr fl s sd x := by
  unfold lapseMass
  apply avg_mono
  intro j
  exact tail_anti hQ hcr s sd (cutAdj_mono hfl (node_mono k h (e j)) (node_lt_one k x' (e j)))

/-- **A higher posterior mean never lowers the mass.** -/
theorem lapseMass_mono_s (k : C) {J : ℕ} (e : Fin J → ℝ) {Q : ℝ → ℝ} (hQ : Antitone Q) (cr : ℝ → ℝ) (fl sd : ℝ)
    (x : Fin 8 → ℝ) {s s' : ℝ} (h : s ≤ s') :
    lapseMass k e Q cr fl s sd x ≤ lapseMass k e Q cr fl s' sd x := by
  unfold lapseMass
  apply avg_mono
  intro j
  exact mass_mono_s hQ _ sd h

/-- Raising one input of the design row (the others fixed) raises the linear predictor when its coefficient is not
negative. -/
theorem eta_raise_pos (k : C) {x x' : Fin 8 → ℝ} {i : Fin 8} (hθ : 0 ≤ k.theta i) (hi : x i ≤ x' i)
    (hothers : ∀ j, j ≠ i → x' j = x j) : eta k x ≤ eta k x' := by
  unfold eta
  apply Finset.sum_le_sum
  intro j _
  by_cases hj : j = i
  · subst hj
    exact mul_le_mul_of_nonneg_right hi hθ
  · exact le_of_eq (by rw [hothers j hj])

/-- ... and lowers it when its coefficient is not positive. -/
theorem eta_raise_neg (k : C) {x x' : Fin 8 → ℝ} {i : Fin 8} (hθ : k.theta i ≤ 0) (hi : x i ≤ x' i)
    (hothers : ∀ j, j ≠ i → x' j = x j) : eta k x' ≤ eta k x := by
  unfold eta
  apply Finset.sum_le_sum
  intro j _
  by_cases hj : j = i
  · subst hj
    exact mul_le_mul_of_nonpos_right hi hθ
  · exact le_of_eq (by rw [hothers j hj])

/-- **The sign of each input**: raising input `i` of the design row never raises the mass when `θ_i ≥ 0`
(`mass_raise_neg` is the other sign). -/
theorem mass_raise_pos (k : C) {J : ℕ} (e : Fin J → ℝ) {Q cr : ℝ → ℝ} (hQ : Antitone Q) (hcr : Monotone cr)
    {fl : ℝ} (hfl : fl ≤ k.cut) (s sd : ℝ) {x x' : Fin 8 → ℝ} {i : Fin 8} (hθ : 0 ≤ k.theta i) (hi : x i ≤ x' i)
    (hothers : ∀ j, j ≠ i → x' j = x j) :
    lapseMass k e Q cr fl s sd x' ≤ lapseMass k e Q cr fl s sd x :=
  lapseMass_anti_eta k e hQ hcr hfl s sd (eta_raise_pos k hθ hi hothers)

/-- Raising input `i` never lowers the mass when `θ_i ≤ 0`. -/
theorem mass_raise_neg (k : C) {J : ℕ} (e : Fin J → ℝ) {Q cr : ℝ → ℝ} (hQ : Antitone Q) (hcr : Monotone cr)
    {fl : ℝ} (hfl : fl ≤ k.cut) (s sd : ℝ) {x x' : Fin 8 → ℝ} {i : Fin 8} (hθ : k.theta i ≤ 0) (hi : x i ≤ x' i)
    (hothers : ∀ j, j ≠ i → x' j = x j) :
    lapseMass k e Q cr fl s sd x ≤ lapseMass k e Q cr fl s sd x' :=
  lapseMass_anti_eta k e hQ hcr hfl s sd (eta_raise_neg k hθ hi hothers)

/-! ## LAPSE-RLC's features -/

theorem nb2_mem (nb : ℕ) : nb2 nb = 0 ∨ nb2 nb = 1 := by
  unfold nb2
  split_ifs
  · exact Or.inr rfl
  · exact Or.inl rfl

/-- `NEW` and `OLD` are never both on. -/
theorem isNew_add_isOld (k : C) (rec : ℝ) : isNew k rec + isOld k rec ≤ 1 := by
  unfold isNew isOld
  split_ifs with h1 h2 <;> first | linarith [h1.2] | norm_num

/-- **Being taught is the reference**: while the component is taught (`rec < 0`) neither `NEW` nor `OLD` is on. -/
theorem taught_reference (k : C) (hN : 0 ≤ k.N) {rec : ℝ} (h : rec < 0) : isNew k rec = 0 ∧ isOld k rec = 0 := by
  unfold isNew isOld
  constructor
  · rw [if_neg (fun h' : 0 ≤ rec ∧ rec ≤ k.N => by linarith [h'.1])]
  · rw [if_neg (not_lt.2 (by linarith) : ¬ k.N < rec)]

theorem isNew_on (k : C) {rec : ℝ} (h0 : 0 ≤ rec) (h1 : rec ≤ k.N) : isNew k rec = 1 := by
  unfold isNew
  rw [if_pos (And.intro h0 h1)]

theorem isOld_on (k : C) {rec : ℝ} (h : k.N < rec) : isOld k rec = 1 := by
  unfold isOld
  rw [if_pos h]

theorem pbar_mem {E U Eo Uo : ℝ} (hE : 0 ≤ E) (hEU : E ≤ U) (hEo : 0 ≤ Eo) (hEUo : Eo ≤ Uo) :
    0 ≤ pbar E U Eo Uo ∧ pbar E U Eo Uo ≤ 1 := by
  unfold pbar
  split_ifs with h
  · exact ⟨div_nonneg (by linarith) h.le, (div_le_one h).2 (by linarith)⟩
  · norm_num

/-- **The lapse index is bounded**: `|LI| ≤ U / (U + m_learner) < 1` for errors within answers. -/
theorem LI_bounds (k : C) (hm : 0 < k.mL) {E U Eo Uo : ℝ} (hE : 0 ≤ E) (hEU : E ≤ U) (hEo : 0 ≤ Eo)
    (hEUo : Eo ≤ Uo) :
    -(U / (U + k.mL)) ≤ LI k E U Eo Uo ∧ LI k E U Eo Uo ≤ U / (U + k.mL) ∧ U / (U + k.mL) < 1 := by
  have hU : 0 ≤ U := le_trans hE hEU
  have hd : 0 < U + k.mL := by linarith
  obtain ⟨p0, p1⟩ := pbar_mem hE hEU hEo hEUo
  have a1 : -U ≤ E - pbar E U Eo Uo * U := by nlinarith
  have a2 : E - pbar E U Eo Uo * U ≤ U := by nlinarith
  unfold LI
  refine ⟨?_, div_le_div_of_nonneg_right a2 hd.le, (div_lt_one hd).2 (by linarith)⟩
  rw [← neg_div]
  exact div_le_div_of_nonneg_right a1 hd.le

/-- **More errors never lower the learner's lapse index** (the cohort's rate counts them too). -/
theorem LI_mono_E (k : C) (hm : 0 < k.mL) {E E' U Eo Uo : ℝ} (hU : 0 ≤ U) (hUo : 0 ≤ Uo) (h : E ≤ E') :
    LI k E U Eo Uo ≤ LI k E' U Eo Uo := by
  unfold LI
  refine div_le_div_of_nonneg_right ?_ (by linarith)
  unfold pbar
  split_ifs with hT
  · have hq : U / (U + Uo) ≤ 1 := (div_le_one hT).2 (by linarith)
    have e1 : (E + Eo) / (U + Uo) * U = (E + Eo) * (U / (U + Uo)) := by ring
    have e2 : (E' + Eo) / (U + Uo) * U = (E' + Eo) * (U / (U + Uo)) := by ring
    rw [e1, e2]
    nlinarith [mul_le_mul_of_nonneg_left hq (sub_nonneg.2 h)]
  · linarith

/-- **The lapse index is zero at the cohort's rate**: a learner whose error rate equals the rest of the cohort's
(`E Uo = Eo U`) has `LI = 0`. -/
theorem LI_zero (k : C) {E U Eo Uo : ℝ} (hT : 0 < U + Uo) (h : E * Uo = Eo * U) : LI k E U Eo Uo = 0 := by
  unfold LI pbar
  rw [if_pos hT]
  have : E - (E + Eo) / (U + Uo) * U = 0 := by
    rw [sub_eq_zero, div_mul_eq_mul_div, eq_div_iff hT.ne']
    linear_combination h
  rw [this, zero_div]

/-- A learner with no unannounced answer has `LI = 0`. -/
theorem LI_no_answers (k : C) (Eo Uo : ℝ) : LI k 0 0 Eo Uo = 0 := by
  unfold LI
  simp

/-- **More unannounced errors on the pair never lower the confusability index.** -/
theorem CI_mono_O (k : C) {O O' X G : ℝ} (hG : 0 < G + k.mC) (h : O ≤ O') : CI k O X G ≤ CI k O' X G := by
  unfold CI
  exact div_le_div_of_nonneg_right (by linarith) hG.le

/-- **No excess errors, no confusability**: `CI = 0` when the errors are those expected with no lapse. -/
theorem CI_zero (k : C) (X G : ℝ) : CI k X X G = 0 := by
  unfold CI
  rw [sub_self, zero_div]

/-- `log(1 + n)` is non-negative and rises with the count. -/
theorem lcount_mono {n n' : ℝ} (h0 : 0 ≤ n) (h : n ≤ n') : 0 ≤ log (1 + n) ∧ log (1 + n) ≤ log (1 + n') :=
  ⟨log_nonneg (by linarith), log_le_log (by linarith) (by linarith)⟩

/-! ## LAPSE-RLC's decision, and the rival pair with E3's -/

/-- **On a cell with no taught neighbour LAPSE-RLC keeps E3's decision.** -/
theorem lapse_nb0 (k : C) (v : Verdict) (n m : ℝ) : lapseVerdict k 0 v n m = v := by
  unfold lapseVerdict
  rw [if_pos rfl]

/-- **When LAPSE-RLC issues**: with a taught neighbour, exactly when the cell has an answer and `mass - τ` clears the
band. -/
theorem lapse_issue_iff (k : C) {nb : ℕ} (hnb : nb ≠ 0) (v : Verdict) (n m : ℝ) :
    lapseVerdict k nb v n m = .issue ↔ 1 ≤ n ∧ k.band < m - k.tau := by
  unfold lapseVerdict
  rw [if_neg hnb]
  exact bandVerdict_issue_iff _ _ _

/-- ... and sends to review exactly when `mass - τ` is within the band. -/
theorem lapse_review_iff (k : C) {nb : ℕ} (hnb : nb ≠ 0) (v : Verdict) (n m : ℝ) :
    lapseVerdict k nb v n m = .review ↔ 1 ≤ n ∧ |m - k.tau| ≤ k.band := by
  unfold lapseVerdict
  rw [if_neg hnb]
  exact bandVerdict_review_iff _ _ _

/-- **No claim without an answer**, under either reader. -/
theorem verdict_ineligible (k : C) (r : Reader) (nb : ℕ) (f : ℝ → ℝ) (low high : ℝ) (attainsLow : Bool)
    (s sd z m : ℝ) {n : ℝ} (hn : n < 1) :
    verdict k r nb (e3Verdict k f low high attainsLow s sd z n) n m = .withhold := by
  have he := e3_ineligible k f low high attainsLow s sd z hn
  cases r with
  | e3 => exact he
  | lapseRlc =>
    show lapseVerdict k nb _ n m = .withhold
    unfold lapseVerdict
    split_ifs
    · exact he
    · unfold bandVerdict; rw [if_pos hn]

/-- The readers' conditions; the default is LAPSE-RLC, an unannounced claim. -/
theorem default_unannounced : defaultReader = .lapseRlc ∧ condition defaultReader = .unannounced ∧
    condition .e3 = .announced := ⟨rfl, rfl, rfl⟩

/-- **LAPSE-RLC is a mass rule on the unannounced event**: an issued claim has mass above `τ` and a withheld eligible
claim with a taught neighbour has mass below `τ` (the event is `D ≥ c` node by node, `lapse_event_iff`). -/
theorem lapse_is_mass_rule (k : C) (hb : 0 ≤ k.band) {nb : ℕ} (hnb : nb ≠ 0) (v : Verdict) {n m : ℝ} :
    (lapseVerdict k nb v n m = .issue → k.tau < m) ∧
    (1 ≤ n → lapseVerdict k nb v n m = .withhold → m < k.tau) := by
  constructor
  · intro h
    have := ((lapse_issue_iff k hnb v n m).1 h).2
    linarith
  · intro hn h
    by_contra hm
    unfold lapseVerdict bandVerdict at h
    rw [if_neg hnb, if_neg (not_lt.2 hn)] at h
    by_cases h2 : |m - k.tau| ≤ k.band
    · rw [if_pos h2] at h; exact absurd h (by decide)
    · rw [if_neg h2] at h
      have h3 : k.band < m - k.tau := by
        have := not_le.1 h2
        rwa [abs_of_nonneg (show (0 : ℝ) ≤ m - k.tau by linarith)] at this
      rw [if_pos h3] at h
      exact absurd h (by decide)

/-- **The rival pair: LAPSE-RLC never issues where E3 withholds.** Where LAPSE-RLC issues a claim with a taught
neighbour, E3's decision on the same posterior is issue or review (between the curve's floor and top, with `sd > 0`,
a strictly increasing curve crossing the cut at `cr c`, a monotone crossing function, `Q z = τ`, a floor at or below
the cut and a non-negative band). Where they differ, LAPSE-RLC is the more conservative (`lapseMass_le_e3`,
strictly when the floor is below the cut, `lapseMass_lt_e3`); on a cell with no taught neighbour they agree
(`lapse_nb0`). -/
theorem rival_lapse_issue_e3 (k : C) {f Q cr : ℝ → ℝ} (hf : StrictMono f) (hQ : StrictAnti Q) (hcr : Monotone cr)
    {J : ℕ} (hJ : 0 < J) (e : Fin J → ℝ) {fl low high s sd z n : ℝ} {attainsLow : Bool} {nb : ℕ}
    (hfl : fl ≤ k.cut) (hsd : 0 < sd) (hr : f (cr k.cut) = k.cut) (hz : Q z = k.tau) (hb : 0 ≤ k.band)
    (hlow : low < k.cut) (hnever : ¬ never attainsLow high k.cut) (x : Fin 8 → ℝ) (hnb : nb ≠ 0)
    (hiss : lapseVerdict k nb (e3Verdict k f low high attainsLow s sd z n) n (lapseMass k e Q cr fl s sd x)
      = .issue) :
    e3Verdict k f low high attainsLow s sd z n = .issue ∨ e3Verdict k f low high attainsLow s sd z n = .review := by
  obtain ⟨hn, hm⟩ := (lapse_issue_iff k hnb _ _ _).1 hiss
  have hle := lapseMass_le_e3 k hJ e hQ.antitone hcr hfl s sd x
  have hτ : k.tau ≤ mass Q (cr k.cut) s sd := by unfold tail at hle; linarith
  have hq : k.cut ≤ f (s + sd * z) := (e3_mass_iff_quantile hf hQ hsd hr hz).1 hτ
  have hm0 : 0 ≤ margin k f s sd z := by unfold margin; linarith
  rw [e3Verdict_core k f s sd z hn hlow hnever]
  unfold bandVerdict
  rw [if_neg (not_lt.2 hn)]
  by_cases h2 : |margin k f s sd z| ≤ k.band
  · right
    rw [if_pos h2]
  · left
    have h3 : k.band < margin k f s sd z := by
      have := not_le.1 h2
      rwa [abs_of_nonneg hm0] at this
    rw [if_neg h2, if_pos h3]

end LearnerSimSpec.ClaimReader
