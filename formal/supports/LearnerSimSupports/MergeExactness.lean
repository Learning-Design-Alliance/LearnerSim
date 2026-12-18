import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic

/-!
# Merging two skills: an AND merge is never exact for single-skill offers

A knowledge structure on a finite set of skills is a family `F` of feasible states containing the empty state and the
full state, closed under union, and accessible (every nonempty feasible state loses some skill and stays feasible).
These are the antimatroids, or learning spaces, of knowledge space theory. Offering skill `a` in state `S` moves to
`S ∪ {a}` when that is feasible and stays at `S` otherwise (`step`); a list of offers is a `run`.

A map `π` of states (a coarser grain) is **exact** for single-skill offers when states with the same image move to
states with the same image under every offer: the coarse grain then has its own transition rule. This is the standard
condition for a lumped (bisimulation) quotient of a deterministic system; nothing in it is new.

* `eligible_mono`, `step_mono`, `run_mono`: union closure makes eligibility monotone, so a learner who knows more
  never ends a run knowing less.
* `augment`: a feasible state other than the full one can add some skill and stay feasible.
* `reach_univ`: from any feasible state some list of offers, all of skills it lacks, reaches the full state.
* `exact_injective`: a map that is exact and shows whether the full state has been reached is one to one on feasible
  states (a skill present in one state and absent from the other is never offered on the way to the full state).
* `and_merge_not_injective`, `and_merge_not_exact`: merging two distinct skills into one that counts as mastered only
  when both are (an AND merge) identifies two distinct feasible states, so it is never exact for single-skill offers,
  in any such structure. Restricting the offers (macros that add both skills at once) can restore exactness for some
  structures; that is not covered here.
-/

namespace MergeExactness

open Finset

variable {X : Type*} [Fintype X] [DecidableEq X]

/-- A knowledge structure: an antimatroid (learning space) on the finite skill set `X`. -/
structure Structure (X : Type*) [Fintype X] [DecidableEq X] where
  F : Finset (Finset X)
  empty_mem : ∅ ∈ F
  univ_mem : univ ∈ F
  union_mem : ∀ S ∈ F, ∀ T ∈ F, S ∪ T ∈ F
  access : ∀ S ∈ F, S ≠ ∅ → ∃ a ∈ S, S.erase a ∈ F

variable (A : Structure X)

/-- Offer skill `a` in state `S`. -/
def step (S : Finset X) (a : X) : Finset X := if insert a S ∈ A.F then insert a S else S

/-- A list of offers. -/
def run : Finset X → List X → Finset X
  | S, [] => S
  | S, a :: w => run (step A S a) w

theorem step_mem {S : Finset X} (hS : S ∈ A.F) (a : X) : step A S a ∈ A.F := by
  unfold step; split_ifs with h <;> assumption

theorem run_mem : ∀ (w : List X) {S : Finset X}, S ∈ A.F → run A S w ∈ A.F
  | [], _, hS => hS
  | a :: w, _, hS => run_mem w (step_mem A hS a)

theorem subset_step (S : Finset X) (a : X) : S ⊆ step A S a := by
  unfold step; split_ifs
  · exact subset_insert a S
  · exact subset_refl S

/-- **Eligibility is monotone.** If `S ⊆ T` are feasible and `S ∪ {a}` is feasible, so is `T ∪ {a}`. -/
theorem eligible_mono {S T : Finset X} (hST : S ⊆ T) (hT : T ∈ A.F) {a : X} (ha : insert a S ∈ A.F) :
    insert a T ∈ A.F := by
  have : T ∪ insert a S = insert a T := by
    ext z; simp only [mem_union, mem_insert]
    constructor
    · rintro (h | h | h)
      · exact Or.inr h
      · exact Or.inl h
      · exact Or.inr (hST h)
    · rintro (h | h)
      · exact Or.inr (Or.inl h)
      · exact Or.inl h
  rw [← this]; exact A.union_mem T hT _ ha

/-- Offers preserve the order of feasible states. -/
theorem step_mono {S T : Finset X} (hST : S ⊆ T) (hT : T ∈ A.F) (a : X) : step A S a ⊆ step A T a := by
  by_cases ha : insert a S ∈ A.F
  · have hT' := eligible_mono A hST hT ha
    simp only [step, ha, hT', if_true]
    exact insert_subset_insert a hST
  · simp only [step, ha, if_false]
    exact hST.trans (subset_step A T a)

/-- Runs preserve the order of feasible states: a learner who knows more never ends knowing less. -/
theorem run_mono : ∀ (w : List X) {S T : Finset X}, S ⊆ T → T ∈ A.F → run A S w ⊆ run A T w
  | [], _, _, h, _ => h
  | a :: w, _, _, h, hT => run_mono w (step_mono A h hT a) (step_mem A hT a)

/-- A skill neither in the state nor offered is never acquired. -/
theorem not_mem_run : ∀ (w : List X) {S : Finset X} {b : X}, b ∉ S → b ∉ w → b ∉ run A S w
  | [], _, _, hS, _ => hS
  | a :: w, S, b, hS, hw => by
    have hba : b ≠ a := fun h => hw (h ▸ List.mem_cons_self)
    have hstep : b ∉ step A S a := by
      unfold step; split_ifs
      · simp [hba, hS]
      · exact hS
    exact not_mem_run w hstep (fun h => hw (List.mem_cons_of_mem a h))

/-- **Augmentation.** A feasible state other than the full one can add some skill it lacks and stay feasible. -/
theorem augment {T : Finset X} (hT : T ∈ A.F) (hne : T ≠ univ) : ∃ e ∉ T, insert e T ∈ A.F := by
  classical
  set G := A.F.filter (fun U => ¬ U ⊆ T) with hG
  have huniv : univ ∈ G := by
    simp only [hG, mem_filter]
    exact ⟨A.univ_mem, fun h => hne (Finset.eq_univ_of_forall fun x => h (mem_univ x))⟩
  obtain ⟨U, hUG, hmin⟩ := G.exists_min_image card ⟨univ, huniv⟩
  simp only [hG, mem_filter] at hUG
  obtain ⟨hUF, hUT⟩ := hUG
  have hU0 : U ≠ ∅ := by rintro rfl; exact hUT (empty_subset _)
  obtain ⟨a, haU, hera⟩ := A.access U hUF hU0
  have hsub : U.erase a ⊆ T := by
    by_contra hns
    have hmem : U.erase a ∈ G := by simp only [hG, mem_filter]; exact ⟨hera, hns⟩
    have := hmin _ hmem
    have hlt := card_erase_lt_of_mem haU
    omega
  have haT : a ∉ T := by
    intro haT
    apply hUT
    intro z hz
    by_cases hza : z = a
    · exact hza ▸ haT
    · exact hsub (mem_erase.mpr ⟨hza, hz⟩)
  refine ⟨a, haT, ?_⟩
  have heq : T ∪ U = insert a T := by
    ext z
    simp only [mem_union, mem_insert]
    constructor
    · rintro (hz | hz)
      · exact Or.inr hz
      · by_cases hza : z = a
        · exact Or.inl hza
        · exact Or.inr (hsub (mem_erase.mpr ⟨hza, hz⟩))
    · rintro (hz | hz)
      · exact Or.inr (hz ▸ haU)
      · exact Or.inl hz
  rw [← heq]
  exact A.union_mem T hT U hUF

/-- **Reaching the full state.** From any feasible state, a list of offers of skills it lacks reaches the full state. -/
theorem reach_univ {T : Finset X} (hT : T ∈ A.F) : ∃ w : List X, (∀ a ∈ w, a ∉ T) ∧ run A T w = univ := by
  suffices h : ∀ k (T : Finset X), T ∈ A.F → (univ \ T).card = k →
      ∃ w : List X, (∀ a ∈ w, a ∉ T) ∧ run A T w = univ from h _ T hT rfl
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro T hT hk
    by_cases hu : T = univ
    · exact ⟨[], by simp, by simp [run, hu]⟩
    obtain ⟨e, heT, heF⟩ := augment A hT hu
    have hlt : (univ \ insert e T).card < k := by
      rw [← hk]
      apply card_lt_card
      rw [ssubset_iff_of_subset (sdiff_subset_sdiff (subset_refl _) (subset_insert e T))]
      exact ⟨e, by simp [heT], by simp⟩
    obtain ⟨w, hw, hrun⟩ := ih _ hlt (insert e T) heF rfl
    refine ⟨e :: w, ?_, ?_⟩
    · intro a ha
      rcases List.mem_cons.mp ha with rfl | ha
      · exact heT
      · exact fun haT => hw a ha (mem_insert_of_mem haT)
    · simp only [run, step, heF, if_true]; exact hrun

/-- A map of states is exact for single-skill offers. -/
def Exact {β : Type*} (π : Finset X → β) : Prop :=
  ∀ S ∈ A.F, ∀ T ∈ A.F, π S = π T → ∀ a, π (step A S a) = π (step A T a)

theorem exact_run {β : Type*} {π : Finset X → β} (h : Exact A π) :
    ∀ (w : List X) {S T : Finset X}, S ∈ A.F → T ∈ A.F → π S = π T → π (run A S w) = π (run A T w)
  | [], _, _, _, _, he => he
  | a :: w, _, _, hS, hT, he => exact_run h w (step_mem A hS a) (step_mem A hT a) (h _ hS _ hT he a)

/-- One direction of the injectivity argument: a skill present in `T` and absent from `S`. -/
theorem exact_separates_aux {β : Type*} {π : Finset X → β} (h : Exact A π)
    (hfull : ∀ S ∈ A.F, π S = π univ → S = univ) {S T : Finset X} (hS : S ∈ A.F) (hT : T ∈ A.F)
    {e : X} (heT : e ∈ T) (heS : e ∉ S) : π S ≠ π T := by
  intro he
  obtain ⟨w, hw, hrun⟩ := reach_univ A hT
  have hew : e ∉ w := fun hm => hw e hm heT
  have h1 : π (run A S w) = π univ := by rw [exact_run A h w hS hT he, hrun]
  have h2 := hfull _ (run_mem A w hS) h1
  exact not_mem_run A w heS hew (h2 ▸ mem_univ e)

/-- **An exact map that shows the full state is one to one on feasible states.** -/
theorem exact_injective {β : Type*} {π : Finset X → β} (h : Exact A π)
    (hfull : ∀ S ∈ A.F, π S = π univ → S = univ) {S T : Finset X} (hS : S ∈ A.F) (hT : T ∈ A.F)
    (he : π S = π T) : S = T := by
  by_contra hne
  by_cases hTS : T ⊆ S
  · obtain ⟨e, heS, heT⟩ := not_subset.mp (fun hST => hne (subset_antisymm hST hTS))
    exact exact_separates_aux A h hfull hT hS heS heT he.symm
  · obtain ⟨e, heT, heS⟩ := not_subset.mp hTS
    exact exact_separates_aux A h hfull hS hT heT heS he

/-- The AND merge of skills `x` and `y`: the other skills as they are, and the merged skill mastered only when both
are. -/
def andMerge (x y : X) (S : Finset X) : Finset X × Bool := (S \ {x, y}, decide (x ∈ S ∧ y ∈ S))

/-- The AND merge shows whether the full state has been reached. -/
theorem andMerge_full (x y : X) {S : Finset X} (h : andMerge x y S = andMerge x y univ) : S = univ := by
  simp only [andMerge, Prod.mk.injEq] at h
  obtain ⟨h1, h2⟩ := h
  have hxy : x ∈ S ∧ y ∈ S := by simpa using h2
  apply eq_univ_of_forall
  intro z
  by_cases hz : z = x ∨ z = y
  · rcases hz with rfl | rfl
    · exact hxy.1
    · exact hxy.2
  · push_neg at hz
    have : z ∈ univ \ ({x, y} : Finset X) := by simp [hz.1, hz.2]
    rw [← h1] at this
    exact (mem_sdiff.mp this).1

/-- **An AND merge identifies two distinct feasible states**: the largest feasible state lacking both skills, and that
state with the one of them it can add next. -/
theorem and_merge_not_injective {x y : X} (hxy : x ≠ y) :
    ∃ S ∈ A.F, ∃ T ∈ A.F, S ≠ T ∧ andMerge x y S = andMerge x y T := by
  classical
  set G := A.F.filter (fun U => x ∉ U ∧ y ∉ U) with hG
  have h0 : (∅ : Finset X) ∈ G := by simp [hG, A.empty_mem]
  obtain ⟨S, hSG, hmax⟩ := G.exists_max_image card ⟨∅, h0⟩
  simp only [hG, mem_filter] at hSG
  obtain ⟨hSF, hxS, hyS⟩ := hSG
  have hSu : S ≠ univ := fun h => hxS (h ▸ mem_univ x)
  obtain ⟨e, heS, heF⟩ := augment A hSF hSu
  have hexy : e = x ∨ e = y := by
    by_contra hn
    push_neg at hn
    have hmem : insert e S ∈ G := by
      simp only [hG, mem_filter, mem_insert]
      exact ⟨heF, fun h => h.elim (fun h => hn.1 h.symm) hxS, fun h => h.elim (fun h => hn.2 h.symm) hyS⟩
    have := hmax _ hmem
    rw [card_insert_of_not_mem heS] at this
    omega
  refine ⟨S, hSF, insert e S, heF, fun h => heS (h ▸ mem_insert_self e S), ?_⟩
  simp only [andMerge, Prod.mk.injEq]
  constructor
  · ext z
    simp only [mem_sdiff, mem_insert, mem_singleton]
    constructor
    · rintro ⟨hz, hn⟩; exact ⟨Or.inr hz, hn⟩
    · rintro ⟨hz | hz, hn⟩
      · exact absurd (hz ▸ hexy) (by tauto)
      · exact ⟨hz, hn⟩
  · rcases hexy with rfl | rfl
    · simp [hxS, hyS, Ne.symm hxy]
    · simp [hxS, hyS, hxy]

/-- **An AND merge of two distinct skills is never exact for single-skill offers.** -/
theorem and_merge_not_exact {x y : X} (hxy : x ≠ y) : ¬ Exact A (andMerge x y) := by
  intro h
  obtain ⟨S, hS, T, hT, hne, he⟩ := and_merge_not_injective A hxy
  exact hne (exact_injective A h (fun S _ hS => andMerge_full x y hS) hS hT he)

end MergeExactness
