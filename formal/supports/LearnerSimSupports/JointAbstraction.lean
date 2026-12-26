import LearnerSimSupports.Lumpability

/-!
# Coarse grains as probability models, and what survives a history of answers

`Lumpability` is about real matrices: its coarse kernel gives mass zero to a coarse label no fine state has. That is
harmless for laws that start from fine states, but such a row is not a probability. This file adds the probability
reading, then the version a controlled learner model needs, where one action gives an answer **and** a next state.

* `exists_stochastic_coarse_kernel`: a lumpable stochastic `P` has a stochastic coarse kernel on the whole codomain.
  `coarse_kernel_unique_on_image`, `coarse_row_support`: its rows are fixed on the image of `φ` and stay there. Rows at
  unused labels are a free choice, and no result here says anything about a law started from one.
* `Certified q J K`: for every action, the fine joint law of (answer, coarse next state) is `K`'s row at `q s`.
  `certified_iff_augmented`: this is `Lumpability`'s own factorisation for the chain on (answer, state) pairs.
  `exists_stochastic_certificate`: a stochastic `K` exists when those joint laws agree on the fibers of `q`.
* `certified_comp`: certificates compose, with the actions matched by a stated map at each stage.
* `push_fineW`: for any number of steps and any policy that reads the past actions and answers and the coarse state, the
  weight of each history and final coarse state is the same in both models. `expect_eq`: so is the mean of anything that
  is a function of those, such as a terminal claim on `q s` or a cost or duration that is read off actions and answers.
* `history_error`: if each row is off by at most `ε` in summed absolute difference, `n` steps are off by at most `n ε`
  (total variation is half of each). It bounds the law of histories, not any one learner and not a law conditional on
  being selected.
* `marginals_agree`, `not_certified`: agreement of the answer law and of the next-state law, each alone, is not enough.
-/

namespace JointAbstraction

open Finset Lumpability

/-! ## The probability reading of a coarse kernel -/

section Stochastic

variable {S U : Type*} [Fintype S] [Fintype U] [DecidableEq U]

/-- Every row is a probability law. -/
def Stochastic {X Y : Type*} [Fintype Y] (P : X → Y → ℝ) : Prop :=
  (∀ x y, 0 ≤ P x y) ∧ ∀ x, ∑ y, P x y = 1

omit [Fintype U] in
theorem blockMass_nonneg {φ : S → U} {P : S → S → ℝ} (hP : Stochastic P) (x : S) (u : U) :
    0 ≤ blockMass φ P x u :=
  Finset.sum_nonneg fun y _ => hP.1 x y

theorem blockMass_sum {φ : S → U} {P : S → S → ℝ} (hP : Stochastic P) (x : S) :
    ∑ u, blockMass φ P x u = 1 := by
  unfold blockMass
  rw [Finset.sum_fiberwise univ φ (P x), hP.2 x]

/-- **A lumpable stochastic matrix has a stochastic coarse kernel**, on every coarse label, used or not. -/
theorem exists_stochastic_coarse_kernel {φ : S → U} {P : S → S → ℝ} (hP : Stochastic P)
    (h : StronglyLumpable φ P) :
    ∃ Q : U → U → ℝ, Stochastic Q ∧ ∀ x v, blockMass φ P x v = Q (φ x) v := by
  classical
  obtain ⟨Q, hQ⟩ := exists_coarse_kernel h
  refine ⟨fun u v => if ∃ x, φ x = u then Q u v else if v = u then 1 else 0, ⟨?_, ?_⟩, ?_⟩
  · intro u v
    by_cases hu : ∃ x, φ x = u
    · obtain ⟨x, rfl⟩ := hu
      simp only [exists_apply_eq_apply, if_true]
      rw [← hQ x v]
      exact blockMass_nonneg hP x v
    · simp only [if_neg hu]
      split_ifs <;> norm_num
  · intro u
    by_cases hu : ∃ x, φ x = u
    · obtain ⟨x, rfl⟩ := hu
      simp only [exists_apply_eq_apply, if_true]
      rw [← blockMass_sum (φ := φ) hP x]
      exact Finset.sum_congr rfl fun v _ => (hQ x v).symm
    · simp [if_neg hu]
  · intro x v
    simp only [exists_apply_eq_apply, if_true]
    exact hQ x v

omit [Fintype U] in
/-- Two coarse kernels for one grain agree on every label some fine state has. -/
theorem coarse_kernel_unique_on_image {φ : S → U} {P : S → S → ℝ} {Q Q' : U → U → ℝ}
    (hQ : ∀ x v, blockMass φ P x v = Q (φ x) v) (hQ' : ∀ x v, blockMass φ P x v = Q' (φ x) v) (x : S) :
    Q (φ x) = Q' (φ x) := by
  funext v
  rw [← hQ, ← hQ']

omit [Fintype U] in
/-- A row at a used label puts no mass on an unused one. -/
theorem coarse_row_support {φ : S → U} {P : S → S → ℝ} {Q : U → U → ℝ}
    (hQ : ∀ x v, blockMass φ P x v = Q (φ x) v) (x : S) (v : U) (hv : ∀ y, φ y ≠ v) : Q (φ x) v = 0 := by
  rw [← hQ x v]
  unfold blockMass
  rw [Finset.filter_false_of_mem fun y _ => hv y, Finset.sum_empty]

end Stochastic

/-! ## Joint kernels: an action gives an answer and a next state -/

section Joint

variable {A B C O S U V : Type*} [Fintype S] [DecidableEq U] [DecidableEq V]

/-- The joint law of the answer and the coarse next state, from fine state `s` under action `a`. -/
def jointPush (q : S → U) (J : A → S → O × S → ℝ) (a : A) (s : S) (o : O) (v : U) : ℝ :=
  ∑ t ∈ univ.filter (fun t => q t = v), J a s (o, t)

/-- **The certificate**, with fine action `a` read as the coarse action `f a`. -/
def CertifiedVia (f : A → B) (q : S → U) (J : A → S → O × S → ℝ) (K : B → U → O × U → ℝ) : Prop :=
  ∀ a s o v, jointPush q J a s o v = K (f a) (q s) (o, v)

/-- The certificate when both models have the same actions. -/
abbrev Certified (q : S → U) (J : A → S → O × S → ℝ) (K : A → U → O × U → ℝ) : Prop :=
  CertifiedVia id q J K

/-- One action's joint kernel as an ordinary kernel on (last answer, state) pairs; the last answer is not read. -/
def augment (J : S → O × S → ℝ) : O × S → O × S → ℝ := fun x y => J x.2 y

theorem blockMass_augment [Fintype O] [DecidableEq O] (q : S → U) (J : A → S → O × S → ℝ) (a : A) (x : O × S)
    (w : O × U) : blockMass (Prod.map id q) (augment (J a)) x w = jointPush q J a x.2 w.1 w.2 := by
  obtain ⟨o, v⟩ := w
  unfold blockMass jointPush augment
  rw [Finset.sum_filter, Fintype.sum_prod_type, Finset.sum_filter]
  rw [Finset.sum_eq_single o]
  · refine Finset.sum_congr rfl fun t _ => ?_
    simp [Prod.map]
  · intro o' _ ho
    refine Finset.sum_eq_zero fun t _ => ?_
    simp [Prod.map, ho]
  · intro h
    exact absurd (Finset.mem_univ o) h

/-- **Nothing new is assumed**: the joint certificate is `Lumpability`'s factorisation on (answer, state) pairs. -/
theorem certified_iff_augmented [Fintype O] [DecidableEq O] [Nonempty O] (q : S → U) (J : A → S → O × S → ℝ)
    (K : A → U → O × U → ℝ) :
    Certified q J K ↔
      ∀ a x w, blockMass (Prod.map id q) (augment (J a)) x w = augment (K a) (Prod.map id q x) w := by
  constructor
  · intro h a x w
    rw [blockMass_augment]
    exact h a x.2 w.1 w.2
  · intro h a s o v
    have := h a (Classical.arbitrary O, s) (o, v)
    rwa [blockMass_augment] at this

/-- **A stochastic certificate exists** as soon as the joint laws of (answer, coarse next state) agree on fibers. -/
theorem exists_stochastic_certificate [Fintype O] [Fintype U] [Nonempty O] {q : S → U} {J : A → S → O × S → ℝ}
    (hJ : ∀ a, Stochastic (J a))
    (h : ∀ a s s', q s = q s' → ∀ o v, jointPush q J a s o v = jointPush q J a s' o v) :
    ∃ K : A → U → O × U → ℝ, (∀ a, Stochastic (K a)) ∧ Certified q J K := by
  classical
  have key : ∀ a : A, ∃ Q : O × U → O × U → ℝ, Stochastic Q ∧
      ∀ x w, blockMass (Prod.map id q) (augment (J a)) x w = Q (Prod.map id q x) w := by
    intro a
    refine exists_stochastic_coarse_kernel ⟨fun x y => (hJ a).1 x.2 y, fun x => (hJ a).2 x.2⟩ ?_
    intro x y hxy w
    rw [blockMass_augment, blockMass_augment]
    exact h a x.2 y.2 (congrArg Prod.snd hxy) w.1 w.2
  choose Q hQ hfac using key
  let o₀ : O := Classical.arbitrary O
  refine ⟨fun a u w => Q a (o₀, u) w, fun a => ⟨fun u w => (hQ a).1 _ w, fun u => (hQ a).2 _⟩, ?_⟩
  intro a s o v
  have := hfac a (o₀, s) (o, v)
  rw [blockMass_augment] at this
  exact this

/-- **Two stages compose**: the middle model must be the same one, state for state and action for action. -/
theorem certified_comp [Fintype U] {f : A → B} {g : B → C} {q : S → U} {r : U → V} {J : A → S → O × S → ℝ}
    {K : B → U → O × U → ℝ} {L : C → V → O × V → ℝ} (h₁ : CertifiedVia f q J K) (h₂ : CertifiedVia g r K L) :
    CertifiedVia (g ∘ f) (r ∘ q) J L := by
  intro a s o v
  have e : jointPush (r ∘ q) J a s o v = ∑ u ∈ univ.filter (fun u => r u = v), jointPush q J a s o u := by
    unfold jointPush
    simp only [Finset.sum_filter, Function.comp]
    rw [← Finset.sum_fiberwise univ q (fun t => if r (q t) = v then J a s (o, t) else 0)]
    refine Finset.sum_congr rfl fun u _ => ?_
    rw [Finset.sum_filter]
    by_cases hu : r u = v
    · rw [if_pos hu]
      refine Finset.sum_congr rfl fun t _ => ?_
      by_cases ht : q t = u
      · simp [ht, hu]
      · simp [ht]
    · rw [if_neg hu]
      refine Finset.sum_eq_zero fun t _ => ?_
      by_cases ht : q t = u
      · simp [ht, hu]
      · simp [ht]
  rw [e]
  refine Eq.trans ?_ (h₂ (f a) (q s) o v)
  exact Finset.sum_congr rfl fun u _ => h₁ a s o u

end Joint

/-! ## Histories under a policy that reads only what the coarse model keeps -/

section History

/-- A history of `n` entries, latest last. -/
def Hist (X : Type*) : ℕ → Type _
  | 0 => PUnit
  | n + 1 => Hist X n × X

instance histFintype (X : Type*) [Fintype X] : ∀ n, Fintype (Hist X n)
  | 0 => inferInstanceAs (Fintype PUnit)
  | n + 1 => letI := histFintype X n; inferInstanceAs (Fintype (Hist X n × X))

variable {A O S U : Type*} [Fintype S] [Fintype U] [DecidableEq U]

/-- A policy: the chance of each action given the past actions and answers and the current coarse state. One that reads
answers only ignores its second argument. -/
abbrev Policy (A O U : Type*) := ∀ n, Hist (A × O) n → U → A → ℝ

/-- Weight of a history ending in a state, for a model with joint kernel `J` whose states are read through `q`. -/
def fineW (π : Policy A O U) (q : S → U) (J : A → S → O × S → ℝ) (μ : S → ℝ) : ∀ n, Hist (A × O) n → S → ℝ
  | 0, _ => μ
  | n + 1, h => fun t => ∑ s, fineW π q J μ n h.1 s * π n h.1 (q s) h.2.1 * J h.2.1 s (h.2.2, t)

/-- The same for the coarse model, which reads its own state. -/
abbrev coarseW (π : Policy A O U) (K : A → U → O × U → ℝ) (ν : U → ℝ) : ∀ n, Hist (A × O) n → U → ℝ :=
  fineW π id K ν

omit [Fintype U] in
theorem push_fineW_succ (π : Policy A O U) (q : S → U) (J : A → S → O × S → ℝ) (μ : S → ℝ) (n : ℕ)
    (h : Hist (A × O) n) (a : A) (o : O) (v : U) :
    push q (fineW π q J μ (n + 1) (h, (a, o))) v
      = ∑ s, fineW π q J μ n h s * π n h (q s) a * jointPush q J a s o v := by
  unfold push jointPush
  simp only [fineW]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [Finset.mul_sum]

/-- A sum over fine states of a function of the coarse state is a sum over coarse states. -/
theorem sum_push (q : S → U) (w : S → ℝ) (F : U → ℝ) : ∑ s, w s * F (q s) = ∑ u, push q w u * F u := by
  unfold push
  rw [← Finset.sum_fiberwise univ q (fun s => w s * F (q s))]
  refine Finset.sum_congr rfl fun u _ => ?_
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun s hs => ?_
  rw [(Finset.mem_filter.mp hs).2]

/-- **Every horizon, every compatible policy**: the coarse model gives each history and final coarse state the weight the
fine model gives it, from any starting law of fine states. -/
theorem push_fineW (π : Policy A O U) {q : S → U} {J : A → S → O × S → ℝ} {K : A → U → O × U → ℝ}
    (hc : Certified q J K) (μ : S → ℝ) :
    ∀ n (h : Hist (A × O) n), push q (fineW π q J μ n h) = coarseW π K (push q μ) n h
  | 0, _ => rfl
  | n + 1, (h, (a, o)) => by
      funext v
      rw [push_fineW_succ]
      have : ∀ s, fineW π q J μ n h s * π n h (q s) a * jointPush q J a s o v
          = fineW π q J μ n h s * (fun u => π n h u a * K a u (o, v)) (q s) := by
        intro s
        rw [hc a s o v]
        simp only [id]
        ring
      rw [Finset.sum_congr rfl fun s _ => this s,
        sum_push q (fineW π q J μ n h) (fun u => π n h u a * K a u (o, v)), push_fineW π hc μ n h]
      simp only [fineW, id]
      exact Finset.sum_congr rfl fun u _ => by ring

/-- **What a decision reads is kept**: any quantity that is a function of the actions, the answers and the final coarse
state has the same mean in both models. -/
theorem expect_eq [Fintype A] [Fintype O] (π : Policy A O U) {q : S → U} {J : A → S → O × S → ℝ}
    {K : A → U → O × U → ℝ} (hc : Certified q J K) (μ : S → ℝ) (n : ℕ) (F : Hist (A × O) n → U → ℝ) :
    ∑ h, ∑ s, fineW π q J μ n h s * F h (q s) = ∑ h, ∑ u, coarseW π K (push q μ) n h u * F h u := by
  refine Finset.sum_congr rfl fun h _ => ?_
  rw [sum_push, push_fineW π hc μ n h]

/-- A policy whose action chances are probabilities. -/
def IsPolicy [Fintype A] (π : Policy A O U) : Prop := ∀ n h u, (∀ a, 0 ≤ π n h u a) ∧ ∑ a, π n h u a = 1

omit [Fintype U] [DecidableEq U] in
theorem fineW_nonneg [Fintype A] [Fintype O] {π : Policy A O U} (hπ : IsPolicy π) {q : S → U}
    {J : A → S → O × S → ℝ} (hJ : ∀ a, Stochastic (J a)) {μ : S → ℝ} (hμ : ∀ s, 0 ≤ μ s) :
    ∀ n (h : Hist (A × O) n) s, 0 ≤ fineW π q J μ n h s
  | 0, _, s => hμ s
  | n + 1, h, t => by
      simp only [fineW]
      exact Finset.sum_nonneg fun s _ =>
        mul_nonneg (mul_nonneg (fineW_nonneg hπ hJ hμ n h.1 s) ((hπ n h.1 (q s)).1 _)) ((hJ _).1 _ _)

/-- A sum over histories one longer splits into the history, the action and the answer. -/
theorem sum_hist_succ [Fintype A] [Fintype O] (n : ℕ) (F : Hist (A × O) (n + 1) → ℝ) :
    ∑ h, F h = ∑ h : Hist (A × O) n, ∑ a, ∑ o, F (h, (a, o)) := by
  have : ∑ h, F h = ∑ x : Hist (A × O) n × (A × O), F x := rfl
  rw [this, Fintype.sum_prod_type]
  exact Finset.sum_congr rfl fun h _ => Fintype.sum_prod_type _

omit [Fintype U] [DecidableEq U] in
/-- Nothing is lost: the weights of all histories and states add up to the starting mass. -/
theorem fineW_total [Fintype A] [Fintype O] {π : Policy A O U} (hπ : IsPolicy π) {q : S → U}
    {J : A → S → O × S → ℝ} (hJ : ∀ a, Stochastic (J a)) (μ : S → ℝ) :
    ∀ n, ∑ h : Hist (A × O) n, ∑ s, fineW π q J μ n h s = ∑ s, μ s
  | 0 => by
      have : ∑ h : Hist (A × O) 0, ∑ s, fineW π q J μ 0 h s = ∑ _h : PUnit, ∑ s, μ s := rfl
      rw [this]
      simp
  | n + 1 => by
      rw [sum_hist_succ, ← fineW_total hπ hJ μ n]
      refine Finset.sum_congr rfl fun h _ => ?_
      simp only [fineW]
      have swap : ∀ a : A, ∑ o, ∑ t, ∑ s, fineW π q J μ n h s * π n h (q s) a * J a s (o, t)
          = ∑ s, fineW π q J μ n h s * π n h (q s) a := by
        intro a
        rw [← Fintype.sum_prod_type (fun x : O × S => ∑ s, fineW π q J μ n h s * π n h (q s) a * J a s x),
          Finset.sum_comm]
        refine Finset.sum_congr rfl fun s _ => ?_
        rw [← Finset.mul_sum, (hJ a).2 s, mul_one]
      rw [Finset.sum_congr rfl fun a _ => swap a, Finset.sum_comm]
      refine Finset.sum_congr rfl fun s _ => ?_
      rw [← Finset.mul_sum, (hπ n h (q s)).2, mul_one]

/-- **Errors add up, no faster**: if each fine row, read coarsely, is within `ε` of the coarse row in summed absolute
difference, the two laws of (history, final coarse state) after `n` steps are within `n ε`, for a starting law. -/
theorem history_error [Fintype A] [Fintype O] {π : Policy A O U} (hπ : IsPolicy π) {q : S → U}
    {J : A → S → O × S → ℝ} {K : A → U → O × U → ℝ} (hJ : ∀ a, Stochastic (J a)) (hK : ∀ a, Stochastic (K a))
    {μ : S → ℝ} (hμ : ∀ s, 0 ≤ μ s) (hμ1 : ∑ s, μ s = 1) {ε : ℝ}
    (he : ∀ a s, ∑ o, ∑ v, |jointPush q J a s o v - K a (q s) (o, v)| ≤ ε) :
    ∀ n, ∑ h : Hist (A × O) n, ∑ u, |push q (fineW π q J μ n h) u - coarseW π K (push q μ) n h u| ≤ n * ε
  | 0 => by
      refine le_of_eq ?_
      rw [Nat.cast_zero, zero_mul]
      refine Finset.sum_eq_zero fun h _ => Finset.sum_eq_zero fun u _ => ?_
      simp [fineW]
  | n + 1 => by
      have ih := history_error hπ hJ hK hμ hμ1 he n
      have w0 := fineW_nonneg hπ (q := q) hJ hμ n
      have p0 := fun h u a => (hπ n h u).1 a
      -- one step, history by history
      have one : ∀ h : Hist (A × O) n,
          ∑ a, ∑ o, ∑ v, |push q (fineW π q J μ (n + 1) (h, (a, o))) v
              - coarseW π K (push q μ) (n + 1) (h, (a, o)) v|
            ≤ (∑ s, fineW π q J μ n h s) * ε
              + ∑ u, |push q (fineW π q J μ n h) u - coarseW π K (push q μ) n h u| := by
        intro h
        have cell : ∀ a o v, |push q (fineW π q J μ (n + 1) (h, (a, o))) v
              - coarseW π K (push q μ) (n + 1) (h, (a, o)) v|
            ≤ ∑ s, fineW π q J μ n h s * π n h (q s) a * |jointPush q J a s o v - K a (q s) (o, v)|
              + ∑ u, |push q (fineW π q J μ n h) u - coarseW π K (push q μ) n h u| * π n h u a * K a u (o, v) := by
          intro a o v
          have split : push q (fineW π q J μ (n + 1) (h, (a, o))) v - coarseW π K (push q μ) (n + 1) (h, (a, o)) v
              = ∑ s, fineW π q J μ n h s * π n h (q s) a * (jointPush q J a s o v - K a (q s) (o, v))
                + ∑ u, (push q (fineW π q J μ n h) u - coarseW π K (push q μ) n h u) * π n h u a * K a u (o, v) := by
            have mid : ∑ s, fineW π q J μ n h s * π n h (q s) a * K a (q s) (o, v)
                = ∑ u, push q (fineW π q J μ n h) u * π n h u a * K a u (o, v) := by
              have := sum_push q (fineW π q J μ n h) (fun u => π n h u a * K a u (o, v))
              simpa only [mul_assoc] using this
            rw [push_fineW_succ]
            simp only [mul_sub, sub_mul, Finset.sum_sub_distrib]
            rw [mid]
            simp only [fineW, id]
            ring
          rw [split]
          refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
          · refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq (Finset.sum_congr rfl fun s _ => ?_))
            rw [abs_mul, abs_of_nonneg (mul_nonneg (w0 h s) (p0 h (q s) a))]
          · refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq (Finset.sum_congr rfl fun u _ => ?_))
            rw [abs_mul, abs_mul, abs_of_nonneg (p0 h u a), abs_of_nonneg ((hK a).1 u _)]
        refine (Finset.sum_le_sum fun a _ => Finset.sum_le_sum fun o _ => Finset.sum_le_sum fun v _ =>
          cell a o v).trans ?_
        simp only [Finset.sum_add_distrib]
        refine add_le_add ?_ (le_of_eq ?_)
        · have e1 : ∀ a, ∑ o, ∑ v, ∑ s, fineW π q J μ n h s * π n h (q s) a
                * |jointPush q J a s o v - K a (q s) (o, v)|
              ≤ ∑ s, fineW π q J μ n h s * π n h (q s) a * ε := by
            intro a
            rw [← Fintype.sum_prod_type (fun x : O × U => ∑ s, fineW π q J μ n h s * π n h (q s) a
              * |jointPush q J a s x.1 x.2 - K a (q s) (x.1, x.2)|), Finset.sum_comm]
            refine Finset.sum_le_sum fun s _ => ?_
            rw [← Finset.mul_sum, Fintype.sum_prod_type]
            exact mul_le_mul_of_nonneg_left (he a s) (mul_nonneg (w0 h s) (p0 h (q s) a))
          refine (Finset.sum_le_sum fun a _ => e1 a).trans (le_of_eq ?_)
          rw [Finset.sum_comm, Finset.sum_mul]
          refine Finset.sum_congr rfl fun s _ => ?_
          rw [← Finset.sum_mul, ← Finset.mul_sum, (hπ n h (q s)).2, mul_one]
        · have e2 : ∀ a, ∑ o, ∑ v, ∑ u, |push q (fineW π q J μ n h) u - coarseW π K (push q μ) n h u|
                * π n h u a * K a u (o, v)
              = ∑ u, |push q (fineW π q J μ n h) u - coarseW π K (push q μ) n h u| * π n h u a := by
            intro a
            rw [← Fintype.sum_prod_type (fun x : O × U => ∑ u, |push q (fineW π q J μ n h) u
              - coarseW π K (push q μ) n h u| * π n h u a * K a u x), Finset.sum_comm]
            refine Finset.sum_congr rfl fun u _ => ?_
            rw [← Finset.mul_sum, (hK a).2 u, mul_one]
          rw [Finset.sum_congr rfl fun a _ => e2 a, Finset.sum_comm]
          refine Finset.sum_congr rfl fun u _ => ?_
          rw [← Finset.mul_sum, (hπ n h u).2, mul_one]
      rw [sum_hist_succ]
      simp only [Finset.sum_comm (s := (univ : Finset U)) (t := (univ : Finset O))] at *
      have total := fineW_total hπ (q := q) hJ μ n
      calc _ ≤ ∑ h : Hist (A × O) n, ((∑ s, fineW π q J μ n h s) * ε
              + ∑ u, |push q (fineW π q J μ n h) u - coarseW π K (push q μ) n h u|) :=
            Finset.sum_le_sum fun h _ => one h
        _ ≤ ((n + 1 : ℕ) : ℝ) * ε := by
            rw [Finset.sum_add_distrib, ← Finset.sum_mul, total, hμ1, one_mul]
            push_cast
            linarith

end History

/-! ## Witnesses: one that works, and three ways to fail -/

section Examples

/-- Reading the third entry of a list of three. -/
theorem vec {α : Type*} (a b c : α) : ![a, b, c] 2 = c := rfl

/-- Three fine states, three coarse labels, the third unused. -/
def lab : Fin 3 → Fin 3 := ![0, 0, 1]

/-- States 0 and 1 differ but move alike between fibers. -/
noncomputable def chain : Fin 3 → Fin 3 → ℝ := ![![1/2, 0, 1/2], ![0, 1/2, 1/2], ![1/4, 0, 3/4]]

theorem chain_stochastic : Stochastic chain := by
  constructor
  · intro x y; fin_cases x <;> fin_cases y <;> norm_num [chain]
  · intro x; fin_cases x <;> norm_num [chain, Fin.sum_univ_three, vec]

theorem chain_lumpable : StronglyLumpable lab chain := by
  intro x y hxy u
  fin_cases x <;> fin_cases y <;> fin_cases u <;>
    simp_all [lab, chain, blockMass, Finset.sum_filter, Fin.sum_univ_three, vec]

/-- The grain is not onto, so its coarse kernel has a row nothing fixes. -/
theorem lab_not_onto : ¬ Function.Surjective lab := by
  intro h
  obtain ⟨x, hx⟩ := h 2
  fin_cases x <;> simp [lab] at hx

/-- **The gap this file closes**: a coarse kernel can meet `Lumpability`'s equation and not be a probability. -/
theorem factor_not_stochastic :
    ∃ Q : Fin 3 → Fin 3 → ℝ, (∀ x v, blockMass lab chain x v = Q (lab x) v) ∧ ¬ Stochastic Q := by
  refine ⟨![![1/2, 1/2, 0], ![1/4, 3/4, 0], ![0, 0, 0]], ?_, ?_⟩
  · intro x v
    fin_cases x <;> fin_cases v <;>
      norm_num [lab, chain, blockMass, Finset.sum_filter, Fin.sum_univ_three, vec]
  · intro h
    have := h.2 2
    rw [Fin.sum_univ_three] at this
    have e : (0 : ℝ) + 0 + 0 = 1 := this
    norm_num at e

/-- A claim about state 2 is read off the grain; one that tells 0 from 1 is not. -/
theorem claim_kept_and_lost :
    (∀ x y, lab x = lab y → (x = 2 ↔ y = 2)) ∧ ¬ ∀ x y, lab x = lab y → (x = 0 ↔ y = 0) := by
  constructor
  · decide
  · decide

/-- State (level, mode). The answer is a fair coin. In mode true a right answer raises the level; in mode false a wrong
one does. The mode never changes. -/
noncomputable def coupled : Unit → Bool × Bool → Bool × (Bool × Bool) → ℝ := fun _ s y =>
  if y.2.2 = s.2 ∧ y.2.1 = (s.1 || (y.1 == s.2)) then 1/2 else 0

theorem coupled_stochastic : ∀ a, Stochastic (coupled a) := by
  intro a
  constructor
  · intro s y; unfold coupled; split_ifs <;> norm_num
  · rintro ⟨l, m⟩
    cases l <;> cases m <;> norm_num [coupled, Fintype.sum_prod_type]

/-- **Each half agrees**: with the level as the grain, both modes give the same answer law and the same level law. -/
theorem marginals_agree (l m m' : Bool) :
    (∀ o, ∑ v, jointPush Prod.fst coupled () (l, m) o v = ∑ v, jointPush Prod.fst coupled () (l, m') o v) ∧
    ∀ v, ∑ o, jointPush Prod.fst coupled () (l, m) o v = ∑ o, jointPush Prod.fst coupled () (l, m') o v := by
  constructor
  · intro o
    cases l <;> cases m <;> cases m' <;> cases o <;>
      norm_num [jointPush, coupled, Finset.sum_filter, Fintype.sum_prod_type]
  · intro v
    cases l <;> cases m <;> cases m' <;> cases v <;>
      norm_num [jointPush, coupled, Finset.sum_filter, Fintype.sum_prod_type]

/-- **Together they do not**: no coarse model on the level alone has the right joint law. -/
theorem not_certified : ¬ ∃ K : Unit → Bool → Bool × Bool → ℝ, Certified Prod.fst coupled K := by
  rintro ⟨K, h⟩
  have h1 := h () (false, true) true true
  have h2 := h () (false, false) true true
  rw [← h2] at h1
  norm_num [jointPush, coupled, Finset.sum_filter, Fintype.sum_prod_type] at h1

/-- The identity grain is always a certificate, so the mode is what has to be kept. -/
theorem certified_with_mode : Certified id coupled coupled := by
  intro a s o v
  simp [jointPush, Finset.filter_eq']

end Examples

end JointAbstraction
