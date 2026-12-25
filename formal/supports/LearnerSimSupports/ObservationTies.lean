import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Pi
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic

/-!
# Observation ties: when a design or a channel cannot separate two structures

Each result names two worlds, a design and a channel, and says the observation laws are equal (a tie) or differ (a
separation). The models are small and generic; every numeric witness is synthetic.

* **Design support** (`pathProb_congr`, `obsLaw_congr`): if two transition kernels agree at every (state, action) the
  design can choose with positive probability, every channel has the same law under the two, whatever it reads (the
  states, the actions, a noisy grade of either). The design need not be fixed: it may depend on the latent state
  (gated on mastery, self-selected) or be randomised.
* **Gate arity** (`gated_tie`, `gated_and_or_add_none_tie`, `mapA_tie`, `mapA_or_none_tie`): a skill whose
  prerequisites combine by AND, OR, a compensatory sum or not at all ties under a design that offers it only after
  every named prerequisite is mastered; a design naming only one prerequisite ties OR with no prerequisite.
* **Pairwise marginals** (`and_clause_pairwise_certified`, `parity_preserves_pairs`, `or_clause_not_pairwise_certified`,
  `pairs_differ_by_parity`, `or_clause_pairwise_certified`):
  for three binary skills, a law that never shows the dependant without a prerequisite pins that zero in one pairwise
  marginal, so every law with the same pairwise marginals keeps it; a law whose even-parity cells are positive (an OR
  clause, for one) has a law with the same pairwise marginals that puts positive mass on the dependant alone;
  if an even-parity cell is empty, no law with the same pairwise marginals as an OR clause does.
* **Serial and parallel stores** (`serial_eq_parallel`, `transfer_eq`, `impulse_eq`, `disruption_separates`,
  `twin_weight_mem_iff`): a fast store consolidating into a slow one and two independent stores give the same
  readout for every input schedule; a selective disruption of the fast store separates them; the parallel twin has a
  weight in [0, 1] exactly when the fast store's own loss is at least the slow store's.
* **A product of two rates** (`product_tie`, `product_jacobian_minor`): a kernel that depends on two rates only
  through their product ties every pair with the same product, and its Jacobian in the two rates has rank at most one.
* **Self-selection** (`twin_logged_eq`, `twin_ate`, `selfselect_true_ate`, `selfselect_twin_ate`): every confounded
  world has an unconfounded twin with the same logged (choice, outcome) law, whose effect is the naive difference; an
  example where the effect is +3/20 and the twin's is -29/100.
* **Covariance and susceptibility** (`snapshot_twin`, `var_twin_lag0`, `var_twin_lag1`, `influence_spillover`,
  `factor_twin_lag0`, `factor_twin_lag1`, `factor_twin_lag2_separates`, `factor_twin_spillover`,
  `factor_twin_noise_posdef`): every stationary covariance is that of a world with no influence; every pair of
  lag-0 and lag-1 covariances with an invertible lag 0 is matched by a first-order autoregression (the lemmas do not
  show that its implied shock matrix is a covariance; it is one when the two come from the same stationary process, and
  `factor_twin_noise_posdef` shows it for the example); a common factor with no spillover is matched at lags 0
  and 1 by an autoregression with spillover 4/11, and lag 2 separates them.

What is not shown: any law at a sample size (the separations are of exact laws), that a real design or corpus meets a
hypothesis, or anything about structures other than the ones defined here.
-/

namespace ObservationTies

open Finset

/-! ## Design support -/

section Support

variable {σ α : Type*}

/-- The probability of a path (a list of action and next state) from state `s` at step `t`: the design picks the
action with probability `π t s a`, the kernel moves to the next state with probability `K s a s'`. -/
def pathProb (π : ℕ → σ → α → ℝ) (K : σ → α → σ → ℝ) : ℕ → σ → List (α × σ) → ℝ
  | _, _, [] => 1
  | t, s, p :: ps => π t s p.1 * K s p.1 p.2 * pathProb π K (t + 1) p.2 ps

/-- Kernels that agree wherever the design acts give every path the same probability. -/
theorem pathProb_congr {π : ℕ → σ → α → ℝ} {K K' : σ → α → σ → ℝ}
    (h : ∀ t s a, π t s a ≠ 0 → K s a = K' s a) :
    ∀ (ps : List (α × σ)) (t : ℕ) (s : σ), pathProb π K t s ps = pathProb π K' t s ps := by
  intro ps
  induction ps with
  | nil => intro t s; rfl
  | cons p ps ih =>
    intro t s
    simp only [pathProb]
    by_cases hπ : π t s p.1 = 0
    · simp [hπ]
    · rw [h t s p.1 hπ, ih]

variable [Fintype σ] [Fintype α]

/-- The law of an observation `o` over `n` steps: the initial state is drawn from `μ`, and the channel `E` gives the
probability of `o` from the initial state and the whole path (so it may read states, actions, or a noisy grade of
either). -/
def obsLaw {ο : Type*} (μ : σ → ℝ) (π : ℕ → σ → α → ℝ) (K : σ → α → σ → ℝ) (n : ℕ)
    (E : σ → List (α × σ) → ο → ℝ) (o : ο) : ℝ :=
  ∑ s, ∑ ps : Fin n → α × σ, μ s * pathProb π K 0 s (List.ofFn ps) * E s (List.ofFn ps) o

/-- **Design support.** Kernels that agree wherever the design acts give every channel the same law. -/
theorem obsLaw_congr {ο : Type*} (μ : σ → ℝ) (π : ℕ → σ → α → ℝ) {K K' : σ → α → σ → ℝ}
    (h : ∀ t s a, π t s a ≠ 0 → K s a = K' s a) (n : ℕ) (E : σ → List (α × σ) → ο → ℝ) (o : ο) :
    obsLaw μ π K n E o = obsLaw μ π K' n E o := by
  unfold obsLaw
  simp only [pathProb_congr h]

end Support

/-! ## Gate arity: three skills, the third with two named prerequisites -/

section Arity

/-- A learner state: which of the three skills (0, 1: prerequisites; 2: the dependant) are mastered. -/
abbrev St := Fin 3 → Bool

/-- One attempt at skill `i` from state `s`: the skill is acquired with probability `p`, else nothing changes. -/
noncomputable def attempt (p : ℝ) (s : St) (i : Fin 3) (s' : St) : ℝ :=
  (if s' = Function.update s i true then p else 0) + (if s' = s then 1 - p else 0)

/-- The kernel: skills 0 and 1 are acquired at rates `r0`, `r1`; skill 2 at `g (s 0) (s 1)`, the gate's rate given
the two prerequisites' mastery. -/
noncomputable def gateKernel (r0 r1 : ℝ) (g : Bool → Bool → ℝ) (s : St) (i : Fin 3) : St → ℝ :=
  attempt (if i = 0 then r0 else if i = 1 then r1 else g (s 0) (s 1)) s i

/-- AND: both prerequisites needed. -/
def andGate (r : ℝ) (x y : Bool) : ℝ := if x && y then r else 0
/-- OR: either prerequisite is enough. -/
def orGate (r : ℝ) (x y : Bool) : ℝ := if x || y then r else 0
/-- Compensatory: the rate grows with the share of prerequisites mastered. -/
noncomputable def addGate (r : ℝ) (x y : Bool) : ℝ := r * ((if x then 1 else 0) + (if y then 1 else 0)) / 2
/-- No prerequisite. -/
def noneGate (r : ℝ) (_ _ : Bool) : ℝ := r

/-- **Gated design.** If the design offers skill 2 only when both prerequisites are mastered, any two gates with the
same rate at full mastery give every channel the same law. -/
theorem gated_tie (μ : St → ℝ) (π : ℕ → St → Fin 3 → ℝ)
    (hπ : ∀ t s, π t s 2 ≠ 0 → s 0 = true ∧ s 1 = true) (r0 r1 : ℝ) {g g' : Bool → Bool → ℝ}
    (hg : g true true = g' true true) (n : ℕ) {ο : Type*} (E : St → List (Fin 3 × St) → ο → ℝ) (o : ο) :
    obsLaw μ π (gateKernel r0 r1 g) n E o = obsLaw μ π (gateKernel r0 r1 g') n E o := by
  apply obsLaw_congr
  intro t s a ha
  funext s'
  unfold gateKernel
  by_cases h0 : a = 0
  · simp [h0]
  by_cases h1 : a = 1
  · simp [h1]
  have h2 : a = 2 := by omega
  subst h2
  obtain ⟨hs0, hs1⟩ := hπ t s ha
  simp [hs0, hs1, hg]

/-- AND, OR, compensatory and no-prerequisite gates with one rate all tie under the gated design. -/
theorem gated_and_or_add_none_tie (μ : St → ℝ) (π : ℕ → St → Fin 3 → ℝ)
    (hπ : ∀ t s, π t s 2 ≠ 0 → s 0 = true ∧ s 1 = true) (r0 r1 r : ℝ) (n : ℕ) {ο : Type*}
    (E : St → List (Fin 3 × St) → ο → ℝ) (o : ο) :
    obsLaw μ π (gateKernel r0 r1 (andGate r)) n E o = obsLaw μ π (gateKernel r0 r1 (orGate r)) n E o ∧
    obsLaw μ π (gateKernel r0 r1 (andGate r)) n E o = obsLaw μ π (gateKernel r0 r1 (addGate r)) n E o ∧
    obsLaw μ π (gateKernel r0 r1 (andGate r)) n E o = obsLaw μ π (gateKernel r0 r1 (noneGate r)) n E o := by
  refine ⟨gated_tie μ π hπ r0 r1 ?_ n E o, gated_tie μ π hπ r0 r1 ?_ n E o, gated_tie μ π hπ r0 r1 ?_ n E o⟩ <;>
    (simp [andGate, orGate, addGate, noneGate]; try ring)

/-- **A map naming one prerequisite.** If the design offers skill 2 only when skill 0 is mastered, two gates that agree
whenever skill 0 is mastered give every channel the same law. -/
theorem mapA_tie (μ : St → ℝ) (π : ℕ → St → Fin 3 → ℝ) (hπ : ∀ t s, π t s 2 ≠ 0 → s 0 = true) (r0 r1 : ℝ)
    {g g' : Bool → Bool → ℝ} (hg : ∀ y, g true y = g' true y) (n : ℕ) {ο : Type*}
    (E : St → List (Fin 3 × St) → ο → ℝ) (o : ο) :
    obsLaw μ π (gateKernel r0 r1 g) n E o = obsLaw μ π (gateKernel r0 r1 g') n E o := by
  apply obsLaw_congr
  intro t s a ha
  funext s'
  unfold gateKernel
  by_cases h0 : a = 0
  · simp [h0]
  by_cases h1 : a = 1
  · simp [h1]
  have h2 : a = 2 := by omega
  subst h2
  simp [hπ t s ha, hg]

/-- OR and no prerequisite tie under a design that names only skill 0. -/
theorem mapA_or_none_tie (μ : St → ℝ) (π : ℕ → St → Fin 3 → ℝ) (hπ : ∀ t s, π t s 2 ≠ 0 → s 0 = true)
    (r0 r1 r : ℝ) (n : ℕ) {ο : Type*} (E : St → List (Fin 3 × St) → ο → ℝ) (o : ο) :
    obsLaw μ π (gateKernel r0 r1 (orGate r)) n E o = obsLaw μ π (gateKernel r0 r1 (noneGate r)) n E o :=
  mapA_tie μ π hπ r0 r1 (fun y => by simp [orGate, noneGate]) n E o

end Arity

/-! ## Pairwise marginals of three binary skills -/

section Pairwise

/-- A law on three binary skills `(x, y, z)`; `z` is the dependant. -/
abbrev Law3 := Bool → Bool → Bool → ℝ

/-- The pairwise marginals. -/
def m01 (μ : Law3) (x y : Bool) : ℝ := μ x y false + μ x y true
def m02 (μ : Law3) (x z : Bool) : ℝ := μ x false z + μ x true z
def m12 (μ : Law3) (y z : Bool) : ℝ := μ false y z + μ true y z

/-- **AND is certified by a pair.** If a law `ν` never shows the dependant without the first prerequisite, every
nonnegative law with the same (first prerequisite, dependant) marginal never does either. -/
theorem and_clause_pairwise_certified {μ ν : Law3} (hμ : ∀ x y z, 0 ≤ μ x y z) (hν : ∀ y, ν false y true = 0)
    (h02 : m02 μ false true = m02 ν false true) (y : Bool) : μ false y true = 0 := by
  have hsum : μ false false true + μ false true true = 0 := by
    have := h02; simp only [m02, hν] at this; linarith
  have a := hμ false false true
  have b := hμ false true true
  cases y <;> linarith

/-- The parity direction: `+1` on cells with an odd number of mastered skills, `-1` on the rest. -/
def parity (x y z : Bool) : ℝ := if xor (xor x y) z then 1 else -1

/-- Adding any multiple of the parity direction leaves every pairwise marginal unchanged. -/
theorem parity_preserves_pairs (ν : Law3) (ε : ℝ) :
    let μ : Law3 := fun x y z => ν x y z + ε * parity x y z
    (∀ x y, m01 μ x y = m01 ν x y) ∧ (∀ x z, m02 μ x z = m02 ν x z) ∧ (∀ y z, m12 μ y z = m12 ν y z) := by
  refine ⟨?_, ?_, ?_⟩ <;> intro a b <;> cases a <;> cases b <;> simp [m01, m02, m12, parity] <;> ring

/-- **OR is not certified by pairs.** If a nonnegative law puts at least `ε > 0` on every even-parity cell, a
nonnegative law with the same pairwise marginals puts `ν false false true + ε > 0` on the dependant alone. An OR law
(the dependant needs either prerequisite) with positive mass on the four even-parity cells is such a law. -/
theorem or_clause_not_pairwise_certified {ν : Law3} (hν : ∀ x y z, 0 ≤ ν x y z) {ε : ℝ} (hε : 0 < ε)
    (heven : ∀ x y z, xor (xor x y) z = false → ε ≤ ν x y z) :
    ∃ μ : Law3, (∀ x y z, 0 ≤ μ x y z) ∧ (∀ x y, m01 μ x y = m01 ν x y) ∧ (∀ x z, m02 μ x z = m02 ν x z) ∧
      (∀ y z, m12 μ y z = m12 ν y z) ∧ 0 < μ false false true := by
  refine ⟨fun x y z => ν x y z + ε * parity x y z, ?_, (parity_preserves_pairs ν ε).1,
    (parity_preserves_pairs ν ε).2.1, (parity_preserves_pairs ν ε).2.2, ?_⟩
  · intro x y z
    by_cases hp : xor (xor x y) z = true
    · simp only [parity, hp, if_true]; nlinarith [hν x y z]
    · have hp' : xor (xor x y) z = false := by simpa using hp
      simp only [parity, hp', Bool.false_eq_true, if_false]; nlinarith [heven x y z hp']
  · simp only [parity]; simp; nlinarith [hν false false true]

/-- **The converse of `parity_preserves_pairs`.** Two laws with the same pairwise marginals differ by one multiple of
the parity direction: the same amount `t` is added on every odd-parity cell and taken from every even-parity cell. -/
theorem pairs_differ_by_parity {μ ν : Law3} (h01 : ∀ x y, m01 μ x y = m01 ν x y)
    (h02 : ∀ x z, m02 μ x z = m02 ν x z) (h12 : ∀ y z, m12 μ y z = m12 ν y z) :
    ∃ t : ℝ, ∀ x y z, μ x y z = ν x y z + t * parity x y z := by
  refine ⟨μ false false true - ν false false true, ?_⟩
  have a00 := h01 false false
  have a01 := h01 false true
  have a10 := h01 true false
  have a11 := h01 true true
  have b01 := h02 false true
  have c01 := h12 false true
  have c10 := h12 true false
  simp only [m01, m02, m12] at a00 a01 a10 a11 b01 c01 c10
  intro x y z
  cases x <;> cases y <;> cases z <;> simp [parity] <;> linarith

/-- **OR is certified by pairs when an even-parity cell is empty.** Let `ν` never show the dependant alone (an OR law,
for one) and have no mass on some even-parity cell (none mastered, or exactly two). Then no nonnegative law with the
same pairwise marginals shows the dependant alone either: mass there would make that empty cell negative. -/
theorem or_clause_pairwise_certified {μ ν : Law3} (hμ : ∀ x y z, 0 ≤ μ x y z) (hν : ν false false true = 0)
    {x y z : Bool} (hcell : xor (xor x y) z = false) (hempty : ν x y z = 0)
    (h01 : ∀ x y, m01 μ x y = m01 ν x y) (h02 : ∀ x z, m02 μ x z = m02 ν x z)
    (h12 : ∀ y z, m12 μ y z = m12 ν y z) : μ false false true = 0 := by
  obtain ⟨t, ht⟩ := pairs_differ_by_parity h01 h02 h12
  have halone : parity false false true = 1 := by simp [parity]
  have heven : parity x y z = -1 := by simp only [parity, hcell, Bool.false_eq_true, if_false]
  have h1 := ht false false true
  have h2 := ht x y z
  rw [halone, hν] at h1
  rw [heven, hempty] at h2
  linarith [hμ x y z, hμ false false true]

end Pairwise

/-! ## Serial and parallel stores -/

section Stores

open Real

/-- Discrete time. The fast store keeps `α` of itself each step and receives the input `u t`. -/
def fast (α : ℝ) (u : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | t + 1 => α * fast α u t + u t

/-- The slow store keeps `β` of itself and receives `γ` times the fast store (consolidation). -/
def slow (α β γ : ℝ) (u : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | t + 1 => β * slow α β γ u t + γ * fast α u t

/-- An independent store keeping `ρ` of itself and receiving `k` times the input. -/
def store (ρ k : ℝ) (u : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | t + 1 => ρ * store ρ k u t + k * u t

theorem store_fast (α k : ℝ) (u : ℕ → ℝ) : ∀ t, store α k u t = k * fast α u t := by
  intro t; induction t with
  | zero => simp [store, fast]
  | succ t ih => simp only [store, fast, ih]; ring

theorem store_slow {α β γ : ℝ} (h : β - α ≠ 0) (u : ℕ → ℝ) :
    ∀ t, store β (γ / (β - α)) u t = slow α β γ u t + γ / (β - α) * fast α u t := by
  intro t; induction t with
  | zero => simp [store, slow, fast]
  | succ t ih =>
    simp only [store, slow, fast, ih]
    field_simp
    ring

/-- **Serial and parallel stores tie for every input schedule.** With `w = γ / (β - α)`, the summed readout of the
serial pair equals that of two independent stores receiving `1 - w` and `w` of the input. So every channel that reads
a function of the summed readout (a log, a snapshot, a delayed probe, any readout noise) ties. -/
theorem serial_eq_parallel {α β γ : ℝ} (h : β - α ≠ 0) (u : ℕ → ℝ) (t : ℕ) :
    fast α u t + slow α β γ u t = store α (1 - γ / (β - α)) u t + store β (γ / (β - α)) u t := by
  rw [store_fast, store_slow h]; ring

/-- Continuous time: the transfer functions are equal (`a = c + lf`, `b = ls`, `w = c / (a - b)`). -/
theorem transfer_eq {c lf ls z : ℝ} (hab : c + lf - ls ≠ 0) (h1 : z + (c + lf) ≠ 0) (h2 : z + ls ≠ 0) :
    (z + ls + c) / ((z + ls) * (z + (c + lf))) =
      (1 - c / (c + lf - ls)) / (z + (c + lf)) + c / (c + lf - ls) / (z + ls) := by
  field_simp
  ring

/-- Continuous time: the serial impulse response `e^{-at} + w (e^{-bt} - e^{-at})` (fast store `e^{-at}`, slow store
`w (e^{-bt} - e^{-at})`) solves the serial equations and equals the parallel one. -/
theorem impulse_eq {a b c t : ℝ} (hab : a - b ≠ 0) :
    HasDerivAt (fun s => c / (a - b) * (exp (-b * s) - exp (-a * s)))
      (c * exp (-a * t) - b * (c / (a - b) * (exp (-b * t) - exp (-a * t)))) t ∧
    exp (-a * t) + c / (a - b) * (exp (-b * t) - exp (-a * t)) =
      (1 - c / (a - b)) * exp (-a * t) + c / (a - b) * exp (-b * t) := by
  refine ⟨?_, by ring⟩
  have hb : HasDerivAt (fun s => exp (-b * s)) (exp (-b * t) * (-b)) t := by
    have := ((hasDerivAt_id t).const_mul (-b)).exp; simpa using this
  have ha : HasDerivAt (fun s => exp (-a * s)) (exp (-a * t) * (-a)) t := by
    have := ((hasDerivAt_id t).const_mul (-a)).exp; simpa using this
  have := (hb.sub ha).const_mul (c / (a - b))
  convert this using 1
  field_simp
  ring

/-- **A selective disruption of the fast store separates them.** Removing a share `q` of the fast store at `τ` lowers
the serial readout at `τ + d` by `w e^{-a τ}` more than the parallel one's, times `q e^{-b d}`; never zero when
`q, w ≠ 0`. -/
theorem disruption_separates {a b q w τ d : ℝ} (hq : q ≠ 0) (hw : w ≠ 0) :
    -(q * exp (-a * τ) * (exp (-a * d) + w * (exp (-b * d) - exp (-a * d)))) +
        q * ((1 - w) * exp (-a * τ)) * exp (-a * d) = -(q * w * exp (-a * τ - b * d)) ∧
      -(q * w * exp (-a * τ - b * d)) ≠ 0 := by
  constructor
  · rw [show -a * τ - b * d = -a * τ + -b * d by ring, exp_add]; ring
  · have := exp_pos (-a * τ - b * d)
    simpa using mul_ne_zero (mul_ne_zero hq hw) this.ne'

/-- **When the parallel twin is physical.** With positive rates, a weight `w ∈ [0, 1]` with
`w (c + lf - ls) = c` exists exactly when `ls ≤ lf`. -/
theorem twin_weight_mem_iff {c lf ls : ℝ} (hc : 0 < c) (_hlf : 0 < lf) (_hls : 0 < ls) :
    (∃ w, 0 ≤ w ∧ w ≤ 1 ∧ w * (c + lf - ls) = c) ↔ ls ≤ lf := by
  constructor
  · rintro ⟨w, hw0, hw1, hw⟩
    by_contra hlt
    push_neg at hlt
    by_cases hpos : 0 < c + lf - ls
    · nlinarith
    · nlinarith
  · intro hle
    have hpos : 0 < c + lf - ls := by linarith
    refine ⟨c / (c + lf - ls), div_nonneg hc.le hpos.le, ?_, by field_simp⟩
    rw [div_le_one hpos]; linarith

end Stores

/-! ## A product of two rates -/

section Product

variable {σ α : Type*} [Fintype σ] [Fintype α]

/-- **Product tie.** If the kernel depends on two rates only through their product, any two settings with the same
product give every channel the same law. -/
theorem product_tie (μ : σ → ℝ) (π : ℕ → σ → α → ℝ) (Kp : ℝ → σ → α → σ → ℝ) {a e a' e' : ℝ}
    (h : a * e = a' * e') (n : ℕ) {ο : Type*} (E : σ → List (α × σ) → ο → ℝ) (o : ο) :
    obsLaw μ π (Kp (a * e)) n E o = obsLaw μ π (Kp (a' * e')) n E o := by
  rw [h]

/-- **Rank one.** For any two observables `f (a e)`, `g (a e)`, the 2 × 2 minor of their Jacobian in `(a, e)` is zero. -/
theorem product_jacobian_minor {f g : ℝ → ℝ} {f' g' a e : ℝ} (hf : HasDerivAt f f' (a * e))
    (hg : HasDerivAt g g' (a * e)) :
    HasDerivAt (fun x => f (x * e)) (f' * e) a ∧ HasDerivAt (fun y => f (a * y)) (f' * a) e ∧
    HasDerivAt (fun x => g (x * e)) (g' * e) a ∧ HasDerivAt (fun y => g (a * y)) (g' * a) e ∧
    (f' * e) * (g' * a) - (f' * a) * (g' * e) = 0 := by
  have h1 : HasDerivAt (fun x : ℝ => x * e) e a := by simpa using (hasDerivAt_id a).mul_const e
  have h2 : HasDerivAt (fun y : ℝ => a * y) a e := by simpa using (hasDerivAt_id e).const_mul a
  exact ⟨hf.comp a h1, hf.comp e h2, hg.comp a h1, hg.comp e h2, by ring⟩

end Product

/-! ## Self-selection -/

section SelfSelect

/-- A confounded world: strata `ι` with weights `w`, help chosen with probability `q`, the outcome acquired with
probability `y1` with help and `y0` without. -/
structure Confounded (ι : Type*) where
  w : ι → ℝ
  q : ι → ℝ
  y1 : ι → ℝ
  y0 : ι → ℝ

variable {ι : Type*} [Fintype ι]

/-- The logged law of (help chosen, outcome); the stratum is not logged. -/
def logged (W : Confounded ι) : Bool → Bool → ℝ
  | true, true => ∑ i, W.w i * W.q i * W.y1 i
  | true, false => ∑ i, W.w i * W.q i * (1 - W.y1 i)
  | false, true => ∑ i, W.w i * (1 - W.q i) * W.y0 i
  | false, false => ∑ i, W.w i * (1 - W.q i) * (1 - W.y0 i)

/-- The average effect of help. -/
def ate (W : Confounded ι) : ℝ := ∑ i, W.w i * (W.y1 i - W.y0 i)

/-- The share choosing help. -/
def helpShare (W : Confounded ι) : ℝ := ∑ i, W.w i * W.q i

/-- The unconfounded twin: one stratum, help chosen at the logged share, outcomes at the logged conditional rates. -/
noncomputable def twin (W : Confounded ι) : Confounded Unit :=
  ⟨fun _ => 1, fun _ => helpShare W, fun _ => logged W true true / helpShare W,
    fun _ => logged W false true / (1 - helpShare W)⟩

/-- **Every confounded world has an unconfounded twin with the same logged law.** -/
theorem twin_logged_eq (W : Confounded ι) (hw : ∑ i, W.w i = 1) (h0 : helpShare W ≠ 0) (h1 : 1 - helpShare W ≠ 0)
    (d y : Bool) : logged (twin W) d y = logged W d y := by
  have hs : helpShare W = ∑ i, W.w i * W.q i := rfl
  cases d <;> cases y <;>
    simp only [logged, twin, Finset.univ_unique, Finset.sum_singleton, one_mul]
  · -- false, false
    have e1 : ∑ i, W.w i * (1 - W.q i) * (1 - W.y0 i) =
        (∑ i, W.w i) - helpShare W - ∑ i, W.w i * (1 - W.q i) * W.y0 i := by
      rw [hs, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]; congr 1; funext i; ring
    rw [e1, hw]; field_simp
  · field_simp
  · have e1 : ∑ i, W.w i * W.q i * (1 - W.y1 i) = helpShare W - ∑ i, W.w i * W.q i * W.y1 i := by
      rw [hs, ← Finset.sum_sub_distrib]; congr 1; funext i; ring
    rw [e1]; field_simp
  · field_simp

/-- The twin's effect is the naive difference of logged conditional rates. -/
theorem twin_ate (W : Confounded ι) :
    ate (twin W) = logged W true true / helpShare W - logged W false true / (1 - helpShare W) := by
  simp [ate, twin]

/-- An example: two equal strata; the high stratum chooses help with probability 1/10 and acquires the outcome at
9/10 alone and 19/20 with help; the low stratum chooses help at 9/10 and acquires it at 1/4 alone and 1/2 with help. -/
noncomputable def example1 : Confounded Bool :=
  ⟨fun _ => 1 / 2, fun h => if h then 1 / 10 else 9 / 10, fun h => if h then 19 / 20 else 1 / 2,
    fun h => if h then 9 / 10 else 1 / 4⟩

/-- Its effect of help is +3/20. -/
theorem selfselect_true_ate : ate example1 = 3 / 20 := by
  simp [ate, example1, Fintype.sum_bool]; norm_num

/-- Its twin, with the same logged law, has effect -29/100: the sign is not identified from the log. -/
theorem selfselect_twin_ate : ate (twin example1) = -29 / 100 := by
  rw [twin_ate]; simp [logged, helpShare, example1, Fintype.sum_bool]; norm_num

end SelfSelect

/-! ## Covariance and susceptibility (two skills, `x_{t+1} = A x_t + noise`) -/

section Covariance

open Matrix

/-- **A snapshot ties influence with a common cause.** Any stationary covariance `Σ = A Σ Aᵀ + Q` is also the
stationary covariance of the world with no influence (`A = 0`) and shocks of covariance `Σ`; so is anything read from
`Σ` alone, such as the forecast of one skill from another. -/
theorem snapshot_twin {n : Type*} [Fintype n] [DecidableEq n] (S : Matrix n n ℝ) :
    S = (0 : Matrix n n ℝ) * S * (0 : Matrix n n ℝ)ᵀ + S := by simp

/-- **One lag is matched by an autoregression.** For any lag-0 covariance `S0` that is invertible and any lag-1
covariance `S1`, the autoregression `A = S1 S0⁻¹` with shock matrix `S0 - A S0 Aᵀ` has the same lag-0 and lag-1
covariances. This lemma and the next do not show that the shock matrix is a covariance. It is one when `S0` and `S1` come
from the same stationary process (a standard fact, not proved here); `factor_twin_noise_posdef` shows it for the example. -/
theorem var_twin_lag0 {n : Type*} [Fintype n] [DecidableEq n] (S0 S1 : Matrix n n ℝ) :
    S0 = (S1 * S0⁻¹) * S0 * (S1 * S0⁻¹)ᵀ + (S0 - (S1 * S0⁻¹) * S0 * (S1 * S0⁻¹)ᵀ) := by abel

theorem var_twin_lag1 {n : Type*} [Fintype n] [DecidableEq n] (S0 S1 : Matrix n n ℝ) (h : IsUnit S0.det) :
    (S1 * S0⁻¹) * S0 = S1 := by
  rw [Matrix.mul_assoc, Matrix.nonsing_inv_mul _ h, Matrix.mul_one]

/-- Influence `A = [[1/2, 0], [1/4, 1/2]]`: the resolvent `(I - A)⁻¹ = [[2, 0], [1, 2]]`, so sustained practice on
skill 0 moves skill 1 by 1 per unit (spillover 1, against 0 in its common-cause twin). -/
theorem influence_spillover :
    (1 - !![(1 / 2 : ℚ), 0; 1 / 4, 1 / 2]) * !![(2 : ℚ), 0; 1, 2] = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

/-- A common factor with loadings (1, 1), autocorrelation 1/2, unit shocks and unique variance 1/2 per skill, no
spillover: lag-0, lag-1 and lag-2 covariances. -/
def factorS0 : Matrix (Fin 2) (Fin 2) ℚ := !![11 / 6, 4 / 3; 4 / 3, 11 / 6]
def factorS1 : Matrix (Fin 2) (Fin 2) ℚ := !![2 / 3, 2 / 3; 2 / 3, 2 / 3]
def factorS2 : Matrix (Fin 2) (Fin 2) ℚ := !![1 / 3, 1 / 3; 1 / 3, 1 / 3]
/-- Its autoregressive twin `A* = S1 S0⁻¹` and shock covariance `S0 - A* S0 A*ᵀ`. -/
def twinA : Matrix (Fin 2) (Fin 2) ℚ := !![4 / 19, 4 / 19; 4 / 19, 4 / 19]
def twinQ : Matrix (Fin 2) (Fin 2) ℚ := !![59 / 38, 20 / 19; 20 / 19, 59 / 38]

theorem factor_twin_lag0 : twinA * factorS0 * twinAᵀ + twinQ = factorS0 := by
  have hT : twinAᵀ = twinA := by ext i j; fin_cases i <;> fin_cases j <;> rfl
  rw [hT]
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [twinA, twinQ, factorS0, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

/-- `A* S0 = S1` (and `S0` is invertible, so `A* = S1 S0⁻¹`). -/
theorem factor_twin_lag1 : twinA * factorS0 = factorS1 ∧ factorS0.det ≠ 0 := by
  constructor
  · ext i j; fin_cases i <;> fin_cases j <;>
      simp [twinA, factorS0, factorS1, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num
  · simp [factorS0, Matrix.det_fin_two]; norm_num

/-- Lag 2 separates them: the twin's `A* S1` is not the factor's `S2`. -/
theorem factor_twin_lag2_separates : twinA * factorS1 ≠ factorS2 := by
  intro h
  have := congrFun (congrFun h 0) 0
  simp [twinA, factorS1, factorS2, Matrix.mul_apply, Fin.sum_univ_two] at this
  norm_num at this

/-- The twin reads a spillover of 4/11 from skill 0 to skill 1 where the factor world has none:
`(I - A*)⁻¹ = [[15/11, 4/11], [4/11, 15/11]]`. -/
theorem factor_twin_spillover :
    (1 - twinA) * !![(15 / 11 : ℚ), 4 / 11; 4 / 11, 15 / 11] = 1 := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [twinA, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

/-- The twin's shock covariance is positive definite (positive leading entry and determinant). -/
theorem factor_twin_noise_posdef : 0 < twinQ 0 0 ∧ 0 < twinQ.det := by
  simp [twinQ, Matrix.det_fin_two]; norm_num

end Covariance

end ObservationTies
