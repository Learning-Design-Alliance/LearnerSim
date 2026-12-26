import LearnerSimSupports.ObservationTies
import LearnerSimSupports.RouteProvenance
import LearnerSimAudit.ScopedMasteryClaim
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Data.Real.StarOrdered

/-!
# Four results in the form their descriptions use

A proof can be sound and still say less than the sentence written about it. Each section here states a result of
`ObservationTies`, `RouteProvenance` or `ScopedMasteryClaim` in the wider form a reader would take from the words, proves
it, and shows by example what the narrower form left out. The narrower theorems stay as they are.

* **Gate ties for curricula that remember.** `ObservationTies.obsLaw` takes a curriculum that reads the step and the
  current state; `design_cannot_remember` gives one it cannot express. `adaptive_tie` covers any curriculum that reads
  the start and the whole history. `adaptive_both_gated`: gated on both prerequisites, AND, OR, additive and no gate tie.
  `adaptive_first_gated`: gated on the first only, OR and no gate tie; `wrong_one_prereq`: AND and OR do not.
* **One-lag twins that are processes.** `shock_can_be_negative`: for two arbitrary matrices the twin's shock variance can
  be negative. `one_lag_twin`: for covariances of a real pair of successive observations it is a covariance.
* **Every value of a bound is attained.** `every_value_attained` for the independent share, `every_scaffold_share` for the
  share that only the scaffold helps.
* **Calibration on the learners a claim is issued to.** `stricter_reader_can_fail`: a reader stricter than the mass rule can
  be wrong although the mass rule is calibrated. `scoped_claim_any_reader`: the claim holds for any such reader when
  calibration is checked on the learners it issues to.
-/

namespace FullStatements

/-! ## Gate ties for curricula that remember -/

section Gates
open ObservationTies Finset

def full : St := fun _ => true
/-- Only the first prerequisite mastered. -/
def half : St := fun i => i == 0

/-- A channel that reports one path exactly reads that path's probability, so two path laws that differ give two
observation laws that differ. -/
theorem obsLaw_point {σ α : Type*} [Fintype σ] [Fintype α] [DecidableEq σ] [DecidableEq α]
    (π : ℕ → σ → α → ℝ) (K : σ → α → σ → ℝ) (s0 : σ) (l : List (α × σ)) :
    obsLaw (fun s => if s = s0 then 1 else 0) π K l.length
      (fun _ ps (_ : Unit) => if ps = l then 1 else 0) () = pathProb π K 0 s0 l := by
  unfold obsLaw
  rw [Finset.sum_eq_single s0 (fun s _ h => by simp [h]) (by simp)]
  rw [Finset.sum_eq_single (fun i => l.get i) (fun ps _ h => ?_) (by simp)]
  · simp [List.ofFn_get]
  · have : List.ofFn ps ≠ l := by
      intro he; apply h; apply List.ofFn_injective; rw [he]; exact (List.ofFn_get l).symm
    simp [this]

/-- A design that offers skill 2 as soon as the FIRST prerequisite is mastered. -/
noncomputable def firstOnly : ℕ → St → Fin 3 → ℝ := fun _ s a =>
  if s 0 then 1 / 3 else if a = 2 then 0 else 1 / 2

theorem firstOnly_meets : ∀ t s, firstOnly t s 2 ≠ 0 → s 0 = true := by
  intro t s h; by_contra hc; apply h; simp [firstOnly, hc]

theorem half_ne : half ≠ Function.update half 2 true := by
  intro h; have := congrFun h 2; simp [half] at this

/-- **Dropped clause** (gate on the first prerequisite only): AND and OR no longer tie. -/
theorem wrong_one_prereq : ¬ ∀ (μ : St → ℝ) (π : ℕ → St → Fin 3 → ℝ), (∀ t s, π t s 2 ≠ 0 → s 0 = true) →
    ∀ (r0 r1 r : ℝ) (n : ℕ) (E : St → List (Fin 3 × St) → Unit → ℝ),
      obsLaw μ π (gateKernel r0 r1 (andGate r)) n E () = obsLaw μ π (gateKernel r0 r1 (orGate r)) n E () := by
  intro h
  have := h (fun s => if s = half then 1 else 0) firstOnly firstOnly_meets (1/2) (1/2) (3/10)
    [((2 : Fin 3), Function.update half 2 true)].length
    (fun _ ps _ => if ps = [(2, Function.update half 2 true)] then 1 else 0)
  rw [obsLaw_point, obsLaw_point] at this
  have h0 : half 0 = true := rfl
  have h1 : half 1 = false := rfl
  simp [pathProb, gateKernel, attempt, firstOnly, half_ne.symm, andGate, orGate, h0, h1] at this

theorem stay (a : Fin 3) : Function.update full a true = full := by
  funext i; by_cases hi : i = a <;> simp [full, Function.update, hi]

theorem stay_prob (r0 r1 : ℝ) (g : Bool → Bool → ℝ) (a : Fin 3) : gateKernel r0 r1 g full a full = 1 := by
  simp [gateKernel, attempt, stay]

theorem design_cannot_remember (r0 r1 r : ℝ) :
    ¬ ∃ π : ℕ → St → Fin 3 → ℝ, ∀ a b : Fin 3,
      pathProb π (gateKernel r0 r1 (andGate r)) 0 full [(a, full), (b, full)] = if a = b then 1 / 3 else 0 := by
  rintro ⟨π, h⟩
  have h00 := h 0 0; have h11 := h 1 1; have h01 := h 0 1
  simp only [pathProb, stay_prob, mul_one] at h00 h11 h01
  norm_num at h00 h11 h01
  rcases h01 with h01 | h01 <;> simp [h01] at h00 h11

section Adaptive
variable {σ α υ : Type*}

/-- The current state after a history. -/
def cur (s0 : σ) : List (α × σ × υ) → σ
  | [] => s0
  | p :: ps => cur p.2.1 ps

def stepProb (π : σ → List (α × σ × υ) → α → ℝ) (K : σ → α → σ → ℝ) (G : σ → α → σ → υ → ℝ) (s0 : σ)
    (h : List (α × σ × υ)) (p : α × σ × υ) : ℝ :=
  π s0 h p.1 * K (cur s0 h) p.1 p.2.1 * G (cur s0 h) p.1 p.2.1 p.2.2

/-- Histories that can happen. -/
inductive Reach (π : σ → List (α × σ × υ) → α → ℝ) (K : σ → α → σ → ℝ) (G : σ → α → σ → υ → ℝ) (s0 : σ) :
    List (α × σ × υ) → Prop
  | nil : Reach π K G s0 []
  | snoc {h p} : Reach π K G s0 h → stepProb π K G s0 h p ≠ 0 → Reach π K G s0 (h ++ [p])

def histProb (π : σ → List (α × σ × υ) → α → ℝ) (K : σ → α → σ → ℝ) (G : σ → α → σ → υ → ℝ) (s0 : σ) :
    List (α × σ × υ) → List (α × σ × υ) → ℝ
  | _, [] => 1
  | h, p :: ps => stepProb π K G s0 h p * histProb π K G s0 (h ++ [p]) ps

theorem histProb_congr {π : σ → List (α × σ × υ) → α → ℝ} {K K' : σ → α → σ → ℝ} {G : σ → α → σ → υ → ℝ} {s0 : σ}
    (hK : ∀ h, Reach π K G s0 h → ∀ a, π s0 h a ≠ 0 → K (cur s0 h) a = K' (cur s0 h) a) :
    ∀ ps h, Reach π K G s0 h → histProb π K G s0 h ps = histProb π K' G s0 h ps := by
  intro ps
  induction ps with
  | nil => intros; rfl
  | cons p ps ih =>
    intro h hr
    have e : stepProb π K G s0 h p = stepProb π K' G s0 h p := by
      unfold stepProb
      by_cases hπ : π s0 h p.1 = 0
      · simp [hπ]
      · rw [hK h hr p.1 hπ]
    by_cases h0 : stepProb π K G s0 h p = 0
    · simp only [histProb, ← e, h0, zero_mul]
    · simp only [histProb, ← e]; rw [ih _ (hr.snoc h0)]

/-- The law of any observation of the whole record. -/
def histLaw [Fintype σ] [Fintype α] [Fintype υ] {ο : Type*} (μ : σ → ℝ) (π : σ → List (α × σ × υ) → α → ℝ)
    (K : σ → α → σ → ℝ) (G : σ → α → σ → υ → ℝ) (n : ℕ) (E : σ → List (α × σ × υ) → ο → ℝ) (o : ο) : ℝ :=
  ∑ s, ∑ ps : Fin n → α × σ × υ, μ s * histProb π K G s [] (List.ofFn ps) * E s (List.ofFn ps) o

end Adaptive

/-- The curriculum of `design_cannot_remember`. -/
noncomputable def sticky : St → List (Fin 3 × St × Unit) → Fin 3 → ℝ := fun _ h a =>
  match h with
  | [] => 1 / 3
  | p :: _ => if a = p.1 then 1 else 0

theorem sticky_law (r0 r1 r : ℝ) (a b : Fin 3) :
    histProb sticky (gateKernel r0 r1 (andGate r)) (fun _ _ _ _ => 1) full [] [(a, full, ()), (b, full, ())]
      = if a = b then 1 / 3 else 0 := by
  by_cases hab : a = b
  · subst hab; simp [histProb, stepProb, cur, sticky, stay_prob]
  · simp [histProb, stepProb, cur, sticky, stay_prob, hab, Ne.symm hab]

/-- **The tie for any curriculum that reads the start and the whole history**: if two gates agree at every history that
can happen where skill 2 is offered, every observation of the record has the same law. -/
theorem adaptive_tie {υ : Type*} [Fintype υ] (μ : St → ℝ) (π : St → List (Fin 3 × St × υ) → Fin 3 → ℝ)
    (G : St → Fin 3 → St → υ → ℝ) (r0 r1 : ℝ) {g g' : Bool → Bool → ℝ}
    (hπ : ∀ s0 h, Reach π (gateKernel r0 r1 g) G s0 h → π s0 h 2 ≠ 0 →
      g (cur s0 h 0) (cur s0 h 1) = g' (cur s0 h 0) (cur s0 h 1))
    (n : ℕ) {ο : Type*} (E : St → List (Fin 3 × St × υ) → ο → ℝ) (o : ο) :
    histLaw μ π (gateKernel r0 r1 g) G n E o = histLaw μ π (gateKernel r0 r1 g') G n E o := by
  unfold histLaw
  refine Finset.sum_congr rfl fun s _ => Finset.sum_congr rfl fun ps _ => ?_
  rw [histProb_congr (K' := gateKernel r0 r1 g') ?_ _ _ Reach.nil]
  intro h hr a ha
  funext s'
  by_cases h0 : a = 0
  · simp [gateKernel, h0]
  by_cases h1 : a = 1
  · simp [gateKernel, h1]
  have h2 : a = 2 := by omega
  subst h2
  simp [gateKernel, hπ s h hr ha]

/-- **Offered only after both prerequisites**: AND, OR, additive and no gate tie. -/
theorem adaptive_both_gated {υ : Type*} [Fintype υ] (μ : St → ℝ) (π : St → List (Fin 3 × St × υ) → Fin 3 → ℝ)
    (G : St → Fin 3 → St → υ → ℝ) (r0 r1 r : ℝ)
    (hπ : ∀ s0 h, Reach π (gateKernel r0 r1 (andGate r)) G s0 h → π s0 h 2 ≠ 0 →
      cur s0 h 0 = true ∧ cur s0 h 1 = true) (n : ℕ) {ο : Type*} (E : St → List (Fin 3 × St × υ) → ο → ℝ) (o : ο) :
    ∀ g' : Bool → Bool → ℝ, g' = orGate r ∨ g' = addGate r ∨ g' = noneGate r →
      histLaw μ π (gateKernel r0 r1 (andGate r)) G n E o = histLaw μ π (gateKernel r0 r1 g') G n E o := by
  intro g' hg'
  refine adaptive_tie μ π G r0 r1 (fun s0 h hr ha => ?_) n E o
  obtain ⟨x, y⟩ := hπ s0 h hr ha
  rw [x, y]
  rcases hg' with rfl | rfl | rfl
  · simp [andGate, orGate]
  · simp [andGate, addGate]; ring
  · simp [andGate, noneGate]

/-- **Offered only after the first prerequisite**: OR and no gate tie. -/
theorem adaptive_first_gated {υ : Type*} [Fintype υ] (μ : St → ℝ) (π : St → List (Fin 3 × St × υ) → Fin 3 → ℝ)
    (G : St → Fin 3 → St → υ → ℝ) (r0 r1 r : ℝ)
    (hπ : ∀ s0 h, Reach π (gateKernel r0 r1 (orGate r)) G s0 h → π s0 h 2 ≠ 0 → cur s0 h 0 = true)
    (n : ℕ) {ο : Type*} (E : St → List (Fin 3 × St × υ) → ο → ℝ) (o : ο) :
    histLaw μ π (gateKernel r0 r1 (orGate r)) G n E o = histLaw μ π (gateKernel r0 r1 (noneGate r)) G n E o := by
  refine adaptive_tie μ π G r0 r1 (fun s0 h hr ha => ?_) n E o
  rw [hπ s0 h hr ha]
  simp [orGate, noneGate]

/-- A curriculum that remembers and is gated on the first prerequisite: it repeats its last choice, and offers skill 2
only while skill 0 is mastered. -/
noncomputable def rememberFirst : St → List (Fin 3 × St × Unit) → Fin 3 → ℝ := fun s0 h a =>
  if a = 2 ∧ cur s0 h 0 = false then 0 else
    match h with
    | [] => 1 / 3
    | p :: _ => if a = p.1 then 1 else 0

theorem rememberFirst_gated (s0 : St) (h : List (Fin 3 × St × Unit)) (hne : rememberFirst s0 h 2 ≠ 0) :
    cur s0 h 0 = true := by
  by_contra hc
  exact hne (by simp [rememberFirst, hc])

/-- It does remember, and does offer skill 2 to a learner without the second prerequisite. -/
theorem rememberFirst_remembers :
    rememberFirst half [] 2 = 1 / 3 ∧ rememberFirst half [(2, half, ())] 2 = 1 ∧
      rememberFirst half [(0, half, ())] 2 = 0 := by
  refine ⟨?_, ?_, ?_⟩ <;> simp [rememberFirst, cur, half]

end Gates

/-! ## One-lag twins that are processes -/

section OneLag
open ObservationTies Matrix

/-- The twin's shock covariance, as the library writes it. -/
noncomputable def shock {n : Type*} [Fintype n] [DecidableEq n] (S0 S1 : Matrix n n ℝ) : Matrix n n ℝ :=
  S0 - (S1 * S0⁻¹) * S0 * (S1 * S0⁻¹)ᵀ

/-- **`S0 = 1`, `S1 = 2` meets every hypothesis and the twin's shock variance is `-3`.** -/
theorem shock_can_be_negative : IsUnit (!![(1 : ℝ)]).det ∧ shock !![(1 : ℝ)] !![2] 0 0 = -3 := by
  refine ⟨by simp, ?_⟩
  have h1 : (!![(1 : ℝ)]) = 1 := by ext i j; fin_cases i; fin_cases j; rfl
  have h2 : (!![(2 : ℝ)]) = (2 : ℝ) • 1 := by ext i j; fin_cases i; fin_cases j; simp
  unfold shock
  rw [h1, h2]
  simp [Matrix.sub_apply, Matrix.smul_apply]
  norm_num

/-- **For covariances the twin is a process.** If `S0` is a positive definite lag-0 covariance and the joint covariance of two successive
observations, `[[S0, S1ᵀ], [S1, S0]]`, is one (positive semidefinite), the twin's shock covariance is positive
semidefinite and its lag-0 and lag-1 covariances are `S0` and `S1`. -/
theorem one_lag_twin {n : Type*} [Fintype n] [DecidableEq n] (S0 S1 : Matrix n n ℝ) (h0 : S0.PosDef)
    (hj : (fromBlocks S0 S1ᵀ S1 S0).PosSemidef) :
    (shock S0 S1).PosSemidef ∧ S0 = (S1 * S0⁻¹) * S0 * (S1 * S0⁻¹)ᵀ + shock S0 S1 ∧ (S1 * S0⁻¹) * S0 = S1 := by
  have hu : IsUnit S0.det := h0.det_pos.ne'.isUnit
  haveI : Invertible S0 := Matrix.invertibleOfIsUnitDet S0 hu
  have hsym : S0ᵀ = S0 := by simpa [Matrix.IsHermitian, conjTranspose_eq_transpose_of_trivial] using h0.isHermitian
  have e : shock S0 S1 = S0 - S1 * S0⁻¹ * S1ᵀ := by
    unfold shock
    rw [var_twin_lag1 S0 S1 hu, transpose_mul, transpose_nonsing_inv, hsym, ← Matrix.mul_assoc]
  refine ⟨?_, var_twin_lag0 S0 S1, var_twin_lag1 S0 S1 hu⟩
  have key := (Matrix.PosSemidef.fromBlocks₁₁ (A := S0) S1ᵀ S0 h0).1
    (by simpa [conjTranspose_eq_transpose_of_trivial] using hj)
  rw [e]
  simpa [conjTranspose_eq_transpose_of_trivial] using key

/-- Lag-1 covariance 1/2. -/
noncomputable def halfM : Matrix (Fin 1) (Fin 1) ℝ := Matrix.diagonal fun _ => 1 / 2

/-- The hypotheses are met: unit variance with lag-1 correlation 1/2. -/
theorem one_lag_twin_example : (1 : Matrix (Fin 1) (Fin 1) ℝ).PosDef ∧
    (fromBlocks (1 : Matrix (Fin 1) (Fin 1) ℝ) halfMᵀ halfM 1).PosSemidef := by
  refine ⟨Matrix.PosDef.one, ?_⟩
  haveI : Invertible (1 : Matrix (Fin 1) (Fin 1) ℝ) := invertibleOne
  have e : (1 : Matrix (Fin 1) (Fin 1) ℝ) - halfMᵀᴴ * (1 : Matrix (Fin 1) (Fin 1) ℝ)⁻¹ * halfMᵀ
      = Matrix.diagonal (fun _ => (3/4 : ℝ)) := by
    ext i j; fin_cases i; fin_cases j; simp [halfM, Matrix.mul_apply, conjTranspose_apply]; norm_num
  have := (Matrix.PosSemidef.fromBlocks₁₁ (A := (1 : Matrix (Fin 1) (Fin 1) ℝ)) halfMᵀ 1 Matrix.PosDef.one).2
    (by rw [e]; exact Matrix.posSemidef_diagonal_iff.2 (fun _ => by norm_num))
  simpa [conjTranspose_eq_transpose_of_trivial] using this

end OneLag

/-! ## Every value of a bound is attained -/

section Bounds
open RouteProvenance

/-- **Every value between the clipped ends occurs**, for the share right by the learner's own route. -/
theorem every_value_attained (o e t : ℝ) (ho0 : 0 ≤ o) (ho : o ≤ 1) (he : e ≤ 1)
    (hlo : max 0 (o - e) ≤ t) (hhi : t ≤ min 1 (o + e)) :
    ∃ L : RouteLaw, L.obs = o ∧ L.ext = e ∧ L.indep = t := by
  have t0 := (le_max_left _ _).trans hlo
  have t1 := (le_max_right _ _).trans hlo
  have t2 := hhi.trans (min_le_left _ _)
  have t3 := hhi.trans (min_le_right _ _)
  by_cases hd : o ≤ t
  · obtain ⟨x, hx⟩ : ∃ x, x = max 0 (o + e - 1) := ⟨_, rfl⟩
    have a := le_max_left 0 (o + e - 1); have b := le_max_right 0 (o + e - 1)
    have c1 : x ≤ o := by rw [hx]; exact max_le ho0 (by linarith)
    have c2 : x ≤ e - (t - o) := by rw [hx]; exact max_le (by linarith) (by linarith)
    rw [← hx] at a b
    exact ⟨⟨o - x, 1 - e - (o - x), x, 0, t - o, e - (t - o) - x,
      ⟨by linarith, by linarith, a, le_rfl, by linarith, by linarith⟩, by ring⟩,
      by simp only [RouteLaw.obs]; ring, by simp only [RouteLaw.ext]; ring, by simp only [RouteLaw.indep]; ring⟩
  · push_neg at hd
    obtain ⟨x, hx⟩ : ∃ x, x = max 0 (t + e - 1) := ⟨_, rfl⟩
    have a := le_max_left 0 (t + e - 1); have b := le_max_right 0 (t + e - 1)
    have c1 : x ≤ t := by rw [hx]; exact max_le t0 (by linarith)
    have c2 : x ≤ e - (o - t) := by rw [hx]; exact max_le (by linarith) (by linarith)
    rw [← hx] at a b
    exact ⟨⟨t - x, 1 - e - (t - x), x, o - t, 0, e - (o - t) - x,
      ⟨by linarith, by linarith, a, by linarith, le_rfl, by linarith⟩, by ring⟩,
      by simp only [RouteLaw.obs]; ring, by simp only [RouteLaw.ext]; ring, by simp only [RouteLaw.indep]; ring⟩

/-- **Every scaffold-only share between the ends occurs**, for success rates `s` with and `u` without the scaffold. -/
theorem every_scaffold_share (s u z : ℝ) (h0 : 0 ≤ z) (h1 : s - u ≤ z) (h2 : z ≤ s) (h3 : z ≤ 1 - u) :
    ∃ L : PairLaw, L.s = s ∧ L.u = u ∧ L.zpdShare = z := by
  exact ⟨mk (s - z) z (u - s + z) (1 - u - z) ⟨by linarith, h0, by linarith, by linarith⟩ (by ring),
    by simp only [PairLaw.s, mk]; ring, by simp only [PairLaw.u, mk]; ring, by simp only [PairLaw.zpdShare, mk]⟩

end Bounds

/-! ## Calibration on the learners a claim is issued to -/

section Claims
open ScopedMasteryClaim

/-- Nineteen draws at or above 80 and one below; or a learner who is not there yet. -/
def drawsHigh : List Nat := 60 :: List.replicate 19 85
def drawsLow : List Nat := List.replicate 10 85 ++ List.replicate 10 60

/-- Learner 20 answered wrongly before the claim; learners 0 to 19 answered right. -/
def world (readerX : List Nat → Bool) (post : List (Nat × Bool) → List Nat) (ok : Nat → Bool) : Setting Nat :=
  { population := List.range 21, log := fun l => [(3, l != 20), (30, true)], claimTime := fun _ => 30,
    evidence := fun l => [(3, l != 20)], post := post, reader := readerX, domain := fun s => s, cut := 80,
    latentCut := 80, draws := 20, den := 100, tauN := 95, epsN := 5, claimScope := scopeA,
    truth := fun sc l => decide (sc = scopeA) && ok l }

def postA : List (Nat × Bool) → List Nat := fun ev => if ev = [(3, true)] then drawsHigh else drawsLow

def postB : List (Nat × Bool) → List Nat := fun ev => if ev = [(3, true)] then drawsHigh else List.replicate 20 90
/-- Issues only where the mass rule does, and only at the higher estimate. -/
def strict : List Nat → Bool := fun ds => latentReader 80 ds && decide (ds = List.replicate 20 90)
def strictWorld : Setting Nat := world strict postB (fun l => decide (l < 20))

theorem stricter_reader_can_fail :
    P0_draws strictWorld ∧ P1_preClaimEvidence strictWorld ∧ P2_domainIsLatentCut strictWorld ∧
    P4_calibrated strictWorld ∧ P5_scopeMatches strictWorld scopeA ∧
    (∀ ds, strictWorld.reader ds = true → massRule strictWorld ds = true) ∧ ¬ Conclusion strictWorld scopeA := by
  refine ⟨?_, ?_, fun s => Iff.rfl, ?_, rfl, ?_, ?_⟩
  · unfold P0_draws; decide
  · unfold P1_preClaimEvidence; decide
  · unfold P4_calibrated; decide
  · intro ds h
    have h' : (latentReader 80 ds && decide (ds = List.replicate 20 90)) = true := h
    have h1 : latentReader 80 ds = true := by
      cases hl : latentReader 80 ds
      · rw [hl] at h'; simp at h'
      · rfl
    exact h1
  · unfold Conclusion; decide

/-- P4 on the issued set. -/
def P4_onIssued {L : Type} (S : Setting L) : Prop :=
  S.den * total ((issued S).map fun l => domainCount S.domain S.cut (S.post (preClaim S l)))
    ≤ S.draws * (S.den * ((issued S).filter (S.truth S.claimScope)).length + S.epsN * (issued S).length)

/-- **The claim for any reader that never issues below the mass threshold**, if calibration is checked on the learners
it issues to. P2 is not needed, and one latent cut for everyone is not assumed. -/
theorem scoped_claim_any_reader {L : Type} (S : Setting L) (req : ClaimScope) (p0 : P0_draws S)
    (hr : ∀ l ∈ issued S, massRule S (S.post (preClaim S l)) = true) (p4 : P4_onIssued S)
    (p5 : P5_scopeMatches S req) : Conclusion S req := by
  unfold P5_scopeMatches at p5; subst p5
  obtain ⟨hpos, hlen⟩ := p0
  have hmem : ∀ l ∈ issued S, S.tauN * S.draws ≤ S.den * domainCount S.domain S.cut (S.post (preClaim S l)) := by
    intro l hl
    have hpop : l ∈ S.population := (List.mem_filter.1 hl).1
    have h := hr l hl
    unfold massRule at h
    rw [← hlen l hpop]; exact of_decide_eq_true h
  have h4 := sum_lower_mul (issued S) (fun l => domainCount S.domain S.cut (S.post (preClaim S l)))
    (S.tauN * S.draws) S.den hmem
  have e : S.draws * (S.tauN * (issued S).length) = S.tauN * S.draws * (issued S).length :=
    (Nat.mul_left_comm S.draws S.tauN _).trans (Nat.mul_assoc S.tauN S.draws _).symm
  unfold Conclusion
  refine Nat.le_of_mul_le_mul_left ?_ hpos
  rw [e]; exact Nat.le_trans h4 p4

end Claims

end FullStatements
