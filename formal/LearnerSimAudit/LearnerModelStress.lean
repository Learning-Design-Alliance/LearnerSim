import Lean

/-!
# Learner model to mastery claim: exact limits at each connection

Finite counterexamples and small lemmas for the whole-model connection audit (`formal/AUDIT.md`):
a logged score cannot recover durable skill; a baseline does not identify delay or transfer; the task mix
and a mean cut change a domain verdict; a latent cut is a valid stand-in for a domain cut when the two
events agree pointwise; clamping a crossing to a grid's end loses eligible states; the claim-time answer is
not evidence; and an exact-match scope rule cannot license a broader readiness decision.

Drafted with OpenAI's ChatGPT; ported to this project and checked by Claude Code.
-/

namespace LearnerModelStress

/-- The logged channel sums three sources. In this toy only durable skill
survives the fresh, independent, unsupported observation channel. -/
structure Learner where
  durable : Nat
  itemMemory : Nat
  help : Nat

def logged (s : Learner) : Nat := s.durable + s.itemMemory + s.help
def freshIndependent (s : Learner) : Nat := s.durable

theorem log_only_cannot_recover_durable (read : Nat → Nat) :
    ¬ (∀ s, logged s ≤ 100 → read (logged s) = freshIndependent s) := by
  intro correct
  have a : read 90 = 90 := correct ⟨90, 0, 0⟩ (by decide)
  have b : read 90 = 60 := correct ⟨60, 20, 10⟩ (by decide)
  exact (by decide : (90 : Nat) ≠ 60) (a.symm.trans b)

/-- Two worlds agree at the only validated context and time. One differs
after a delay, and the other differs in the unvalidated context. -/
def score (world workplace : Bool) (days : Nat) : Nat :=
  if world && (workplace || decide (days > 0)) then 60 else 90

theorem baseline_does_not_identify_delay_or_transfer :
    score true false 0 = score false false 0 ∧
    score true false 30 ≠ score false false 30 ∧
    score true true 0 ≠ score false true 0 := by decide

/-- Weighted score comparison with the denominator 100 retained exactly. -/
def weightedScore (weightA scoreA scoreB : Nat) : Nat :=
  weightA * scoreA + (100 - weightA) * scoreB

theorem task_mix_can_reverse_verdict :
    8000 ≤ weightedScore 75 95 65 ∧ weightedScore 25 95 65 < 8000 := by decide

theorem mean_cut_can_hide_critical_failure :
    8000 ≤ weightedScore 90 100 0 ∧ (0 : Nat) < 80 := by decide

/-- Pointwise equivalence of the events suffices to use a latent cut
for posterior mass, with arbitrary finite support and repeated draws. -/
theorem domain_tail_via_cut {α : Type} (draws : List α)
    (state : α → Nat) (domain : Nat → Nat)
    (cut threshold : Nat) (bridge : ∀ s, threshold ≤ domain s ↔ cut ≤ s) :
    (draws.filter fun w => decide (threshold ≤ domain (state w))) =
      (draws.filter fun w => decide (cut ≤ state w)) := by
  have same : (fun w => decide (threshold ≤ domain (state w))) =
      (fun w => decide (cut ≤ state w)) := by
    funext w
    simp only [bridge (state w)]
  rw [same]

/-- Replacing a crossing below the grid by the grid's lower endpoint
removes all posterior draws between the real crossing and that endpoint. -/
theorem clamping_low_cut_loses_eligible_states {crossing firstState gridLow : Nat}
    (inBand : crossing ≤ firstState) (belowGrid : firstState < gridLow) :
    decide (crossing ≤ firstState) = true ∧ decide (gridLow ≤ firstState) = false := by
  simp [inBand, Nat.not_le.mpr belowGrid]

/-- Qualifying evidence has a strict cutoff even when it is reweighted
for a date after the claim. -/
def evidencePrefix (claimTime : Nat) (log : List (Nat × Bool)) : List (Nat × Bool) :=
  log.filter fun event => decide (event.1 < claimTime)

theorem claim_time_answer_is_excluded {claimTime answerTime : Nat}
    (log : List (Nat × Bool)) (answer : Bool) (late : claimTime ≤ answerTime) :
    evidencePrefix claimTime (log ++ [(answerTime, answer)]) = evidencePrefix claimTime log := by
  simp [evidencePrefix, List.filter_append, Nat.not_lt.mpr late]

structure Scope where
  tasks : List Nat
  context : Nat
  horizon : Nat
  deriving DecidableEq

/-- This prototype uses exact context and horizon matching. The policy
would need an explicit, independently justified transport rule to generalize. -/
def supports (claim requirement : Scope) : Bool :=
  decide (claim.context = requirement.context) &&
    decide (claim.horizon = requirement.horizon) &&
    requirement.tasks.all (fun task => claim.tasks.contains task)

theorem readiness_requires_scope {claim requirement : Scope}
    (ok : supports claim requirement = true) :
    claim.context = requirement.context ∧ claim.horizon = requirement.horizon ∧
    ∀ task ∈ requirement.tasks, task ∈ claim.tasks := by
  simp [supports, List.all_eq_true, and_assoc] at ok
  exact ok

theorem valid_narrow_claim_cannot_license_broader_readiness :
    supports ⟨[1, 2], 0, 30⟩ ⟨[1, 2], 0, 30⟩ = true ∧
    supports ⟨[1, 2], 0, 30⟩ ⟨[1, 2, 3], 0, 30⟩ = false ∧
    supports ⟨[1, 2], 0, 30⟩ ⟨[1, 2], 1, 30⟩ = false ∧
    supports ⟨[1, 2], 0, 30⟩ ⟨[1, 2], 0, 60⟩ = false := by decide


end LearnerModelStress
