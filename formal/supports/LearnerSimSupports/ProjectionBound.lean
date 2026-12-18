import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Order.ConditionallyCompleteLattice.Basic
import Mathlib.Tactic

/-!
# What a `k`-ary map costs a planner: the `n − k` bound

A family `F` of feasible knowledge states on `n` skills is summarised by its projections onto every set of `k` skills.
A state is in the **join** of those projections (`InJoin`) when, on every `k`-set, it agrees with some feasible state.
A planner that reads only the projections may use any family `H` between `F` and the join. The cost of a single skill
`g` from state `S` is the fewest skills added to reach a state of the family that contains `g` (`cost`: unit-cost
single-skill offers with persistent mastery, where a feasible superset is reachable, as in an antimatroid).

* `cost_le_of_subset`: the planner's family, being larger, never costs more.
* `gap_witness`, `cost_gap_le`: if `F` is closed under union, its cost exceeds the planner's by at most `n − k`
  (`1 ≤ k ≤ n`).
* `sharp_mem_iff`, `sharp_union_mem`, `sharp_access`, `sharp_inJoin`, `sharp_cost`, `full_cost`: the bound is attained.
  In the learning space where `g` needs any `n − k` other skills, every state is in the join of the `k`-ary
  projections, so the planner's cost from the empty state is 1, while the true cost is `n − k + 1`.

So a pairwise map (`k = 2`) can underestimate a goal's cost by `n − 2`. The bound is about deterministic single-skill
offers and exact projections; it says nothing about noisy estimates of the projections or about stochastic gates.
-/

namespace ProjectionBound

open Finset

variable {X : Type*} [Fintype X] [DecidableEq X]

/-- `T` agrees on every `k`-set of skills with some member of `F`. -/
def InJoin (F : Finset (Finset X)) (k : ℕ) (T : Finset X) : Prop :=
  ∀ K : Finset X, K.card = k → ∃ W ∈ F, W ∩ K = T ∩ K

/-- The cost of skill `g` from `S` in family `G`: the fewest skills added to reach a member containing `g`. -/
noncomputable def cost (G : Finset (Finset X)) (S : Finset X) (g : X) : ℕ :=
  sInf {c | ∃ U ∈ G, S ⊆ U ∧ g ∈ U ∧ (U \ S).card = c}

omit [Fintype X] in
theorem cost_le {G : Finset (Finset X)} {S U : Finset X} {g : X} (hU : U ∈ G) (hSU : S ⊆ U) (hg : g ∈ U) :
    cost G S g ≤ (U \ S).card :=
  Nat.sInf_le ⟨U, hU, hSU, hg, rfl⟩

omit [Fintype X] in
theorem cost_spec {G : Finset (Finset X)} {S : Finset X} {g : X} (h : ∃ U ∈ G, S ⊆ U ∧ g ∈ U) :
    ∃ U ∈ G, S ⊆ U ∧ g ∈ U ∧ (U \ S).card = cost G S g := by
  obtain ⟨U, hU, hSU, hg⟩ := h
  exact Nat.sInf_mem (s := {c | ∃ U ∈ G, S ⊆ U ∧ g ∈ U ∧ (U \ S).card = c}) ⟨_, U, hU, hSU, hg, rfl⟩

omit [Fintype X] in
/-- A larger family never costs more. -/
theorem cost_le_of_subset {F H : Finset (Finset X)} (hFH : F ⊆ H) {S : Finset X} {g : X}
    (h : ∃ U ∈ F, S ⊆ U ∧ g ∈ U) : cost H S g ≤ cost F S g := by
  obtain ⟨U, hU, hSU, hg, hc⟩ := cost_spec h
  rw [← hc]; exact cost_le (hFH hU) hSU hg

/-- **The witness.** If `F` is closed under union, `S ∈ F`, and `T` contains `g` and is in the join of `F`'s
`k`-ary projections, some member of `F` containing `S` and `g` adds at most `n − k` skills more than `T` does. -/
theorem gap_witness {F : Finset (Finset X)} (hU : ∀ S ∈ F, ∀ T ∈ F, S ∪ T ∈ F) {k : ℕ} (hk1 : 1 ≤ k)
    (hkn : k ≤ Fintype.card X) {S T : Finset X} {g : X} (hS : S ∈ F) (hT : InJoin F k T)
    (hg : g ∈ T) : ∃ W ∈ F, S ⊆ W ∧ g ∈ W ∧ (W \ S).card ≤ (T \ S).card + (Fintype.card X - k) := by
  obtain ⟨K, hgK, -, hK⟩ := exists_subsuperset_card_eq (subset_univ ({g} : Finset X))
    (by simpa using hk1) (by simpa using hkn)
  have hgK' : g ∈ K := hgK (mem_singleton_self g)
  obtain ⟨W0, hW0, hW0K⟩ := hT K hK
  have hgW0 : g ∈ W0 := (mem_inter.mp (hW0K ▸ mem_inter.mpr ⟨hg, hgK'⟩ : g ∈ W0 ∩ K)).1
  refine ⟨S ∪ W0, hU S hS W0 hW0, subset_union_left, mem_union_right _ hgW0, ?_⟩
  have hsub : (S ∪ W0) \ S ⊆ (T \ S) ∪ Kᶜ := by
    intro z hz
    simp only [mem_sdiff, mem_union] at hz
    obtain ⟨hz1, hzS⟩ := hz
    have hzW : z ∈ W0 := hz1.resolve_left hzS
    by_cases hzK : z ∈ K
    · have : z ∈ T ∩ K := hW0K ▸ mem_inter.mpr ⟨hzW, hzK⟩
      exact mem_union_left _ (mem_sdiff.mpr ⟨(mem_inter.mp this).1, hzS⟩)
    · exact mem_union_right _ (mem_compl.mpr hzK)
  calc ((S ∪ W0) \ S).card ≤ ((T \ S) ∪ Kᶜ).card := card_le_card hsub
    _ ≤ (T \ S).card + Kᶜ.card := card_union_le _ _
    _ = (T \ S).card + (Fintype.card X - k) := by rw [card_compl, hK]

/-- **The `n − k` bound.** For any family `H` inside the join, `F`'s cost exceeds `H`'s by at most `n − k`. -/
theorem cost_gap_le {F H : Finset (Finset X)} (hU : ∀ S ∈ F, ∀ T ∈ F, S ∪ T ∈ F) {k : ℕ} (hk1 : 1 ≤ k)
    (hkn : k ≤ Fintype.card X) (hH : ∀ T ∈ H, InJoin F k T) {S : Finset X} {g : X} (hS : S ∈ F)
    (h : ∃ U ∈ H, S ⊆ U ∧ g ∈ U) : cost F S g ≤ cost H S g + (Fintype.card X - k) := by
  obtain ⟨U, hUH, hSU, hgU, hc⟩ := cost_spec h
  obtain ⟨W, hW, hSW, hgW, hle⟩ := gap_witness hU hk1 hkn hS (hH U hUH) hgU
  calc cost F S g ≤ (W \ S).card := cost_le hW hSW hgW
    _ ≤ _ := by rw [← hc]; exact hle

/-! ## Sharpness -/

/-- The learning space where `g` needs any `n − k` other skills. -/
def sharp (g : X) (k : ℕ) : Finset (Finset X) :=
  univ.filter (fun S => g ∈ S → Fintype.card X - k ≤ (S.erase g).card)

theorem sharp_mem_iff {g : X} {k : ℕ} {S : Finset X} :
    S ∈ sharp g k ↔ (g ∈ S → Fintype.card X - k ≤ (S.erase g).card) := by
  simp [sharp]

theorem sharp_union_mem {g : X} {k : ℕ} {S T : Finset X} (hS : S ∈ sharp g k) (hT : T ∈ sharp g k) :
    S ∪ T ∈ sharp g k := by
  rw [sharp_mem_iff] at *
  intro hg
  rcases mem_union.mp hg with h | h
  · exact (hS h).trans (card_le_card (erase_subset_erase g subset_union_left))
  · exact (hT h).trans (card_le_card (erase_subset_erase g subset_union_right))

theorem sharp_access {g : X} {k : ℕ} {S : Finset X} (hne : S ≠ ∅) :
    ∃ a ∈ S, S.erase a ∈ sharp g k := by
  by_cases hgS : g ∈ S
  · by_cases hlt : Fintype.card X - k < (S.erase g).card
    · obtain ⟨a, ha⟩ := card_pos.mp (lt_of_le_of_lt (Nat.zero_le _) hlt)
      have hag : a ≠ g := ne_of_mem_erase ha
      refine ⟨a, mem_of_mem_erase ha, sharp_mem_iff.mpr fun _ => ?_⟩
      rw [erase_right_comm, card_erase_of_mem (mem_erase.mpr ⟨hag, mem_of_mem_erase ha⟩)]
      omega
    · exact ⟨g, hgS, sharp_mem_iff.mpr fun h => absurd h (not_mem_erase g S)⟩
  · obtain ⟨a, ha⟩ := nonempty_iff_ne_empty.mpr hne
    exact ⟨a, ha, sharp_mem_iff.mpr fun h => absurd (mem_of_mem_erase h) hgS⟩

theorem sharp_empty_mem (g : X) (k : ℕ) : (∅ : Finset X) ∈ sharp g k := by simp [sharp]

theorem sharp_univ_mem (g : X) {k : ℕ} (hk1 : 1 ≤ k) : (univ : Finset X) ∈ sharp g k := by
  rw [sharp_mem_iff]; intro _
  rw [card_erase_of_mem (mem_univ g), card_univ]; omega

/-- Every state is in the join of the sharp family's `k`-ary projections (`1 ≤ k ≤ n`). -/
theorem sharp_inJoin {g : X} {k : ℕ} (T : Finset X) : InJoin (sharp g k) k T := by
  intro K hK
  by_cases hg : g ∈ T ∩ K
  · refine ⟨(T ∩ K) ∪ Kᶜ, sharp_mem_iff.mpr fun _ => ?_, ?_⟩
    · have hsub : Kᶜ ⊆ ((T ∩ K) ∪ Kᶜ).erase g := by
        intro z hz
        have hzg : z ≠ g := fun h => (mem_compl.mp hz) (h ▸ (mem_inter.mp hg).2)
        exact mem_erase.mpr ⟨hzg, mem_union_right _ hz⟩
      calc Fintype.card X - k = Kᶜ.card := by rw [card_compl, hK]
        _ ≤ _ := card_le_card hsub
    · ext z; by_cases hz : z ∈ K <;> simp [hz]
  · refine ⟨T ∩ K, sharp_mem_iff.mpr fun h => absurd h hg, ?_⟩
    ext z; simp

/-- In the sharp family, `g` costs `n − k + 1` from the empty state (`1 ≤ k ≤ n`). -/
theorem sharp_cost {g : X} {k : ℕ} (hk1 : 1 ≤ k) (hkn : k ≤ Fintype.card X) :
    cost (sharp g k) ∅ g = Fintype.card X - k + 1 := by
  apply le_antisymm
  · obtain ⟨U, hgU, -, hU⟩ := exists_subsuperset_card_eq (subset_univ ({g} : Finset X))
      (show ({g} : Finset X).card ≤ Fintype.card X - k + 1 by simp)
      (show Fintype.card X - k + 1 ≤ (univ : Finset X).card by rw [card_univ]; omega)
    have hg : g ∈ U := hgU (mem_singleton_self g)
    have hmem : U ∈ sharp g k := by
      rw [sharp_mem_iff]; intro _; rw [card_erase_of_mem hg, hU]; omega
    calc cost (sharp g k) ∅ g ≤ (U \ ∅).card := cost_le hmem (empty_subset _) hg
      _ = _ := by simp [hU]
  · obtain ⟨U, hU, -, hg, hc⟩ := cost_spec (G := sharp g k) (S := ∅) (g := g)
      ⟨univ, sharp_univ_mem g hk1, empty_subset _, mem_univ g⟩
    rw [← hc, sdiff_empty]
    have h1 := (sharp_mem_iff.mp hU) hg
    rw [card_erase_of_mem hg] at h1
    have h2 : 1 ≤ U.card := card_pos.mpr ⟨g, hg⟩
    omega

/-- A planner allowed every state (the whole join) reaches `g` from the empty state in one offer. -/
theorem full_cost (g : X) : cost (univ : Finset (Finset X)) ∅ g = 1 := by
  apply le_antisymm
  · calc cost (univ : Finset (Finset X)) ∅ g ≤ ({g} \ ∅ : Finset X).card :=
          cost_le (mem_univ _) (empty_subset _) (mem_singleton_self g)
      _ = 1 := by simp
  · obtain ⟨U, -, -, hg, hc⟩ := cost_spec (G := (univ : Finset (Finset X))) (S := ∅) (g := g)
      ⟨univ, mem_univ _, empty_subset _, mem_univ g⟩
    rw [← hc, sdiff_empty]; exact card_pos.mpr ⟨g, hg⟩

end ProjectionBound
