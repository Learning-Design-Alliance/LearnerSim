import Lean

/-!
# Domain mastery needs the joint posterior, not the task-wise means

An exact four-state posterior over two tasks. The Fréchet bounds hold, and two posteriors with identical
95% task-wise predictive means give domain mastery masses of 95% and 90%, so no rule that reads only the
means can reproduce the domain decision.

Drafted with OpenAI's ChatGPT; ported to this project and checked by Claude Code.
-/

namespace MasteryDomainJointAudit

/-- An exact posterior over four latent learner states. Each state specifies
conditional success probabilities zero or one for two equally weighted
tasks at the same context and horizon. Mass is counted out of 100. -/
structure Posterior where
  both : Nat
  onlyA : Nat
  onlyB : Nat
  neither : Nat
  normalized : both + onlyA + onlyB + neither = 100

def taskA (p : Posterior) : Nat := p.both + p.onlyA
def taskB (p : Posterior) : Nat := p.both + p.onlyB

/-- Each state's domain score is the mean of its two task probabilities.
Only the both state has score at least 80%. -/
def masteryMass (p : Posterior) : Nat := p.both
def issue (p : Posterior) : Bool := decide (95 ≤ masteryMass p)

/-- The general (Fréchet) lower and upper bounds for two events with given
marginals, expressed without subtraction on natural numbers. -/
theorem marginal_bounds (p : Posterior) :
    taskA p + taskB p ≤ 100 + masteryMass p ∧
    masteryMass p ≤ taskA p ∧ masteryMass p ≤ taskB p := by
  have h := p.normalized
  unfold taskA taskB masteryMass
  omega

private def sharedFailure : Posterior := ⟨95, 0, 0, 5, by decide⟩
private def separateFailure : Posterior := ⟨90, 5, 5, 0, by decide⟩

/-- Same single-task posterior predictive means. The whole-domain posterior
mass at the cut is 95% versus 90%, and the issuance decisions differ. -/
theorem identical_task_means_different_claim :
    taskA sharedFailure = 95 ∧ taskB sharedFailure = 95 ∧
    taskA separateFailure = 95 ∧ taskB separateFailure = 95 ∧
    masteryMass sharedFailure = 95 ∧ masteryMass separateFailure = 90 ∧
    issue sharedFailure = true ∧ issue separateFailure = false := by
  decide

def marginals (p : Posterior) : Nat × Nat := (taskA p, taskB p)

/-- No decision function using only the two task prediction means can
reproduce this domain claim rule for every posterior in the class. -/
theorem marginals_cannot_determine_issuance (checker : Nat × Nat → Bool) :
    ¬ (∀ p, checker (marginals p) = issue p) := by
  intro correct
  have a : checker (95, 95) = true := correct sharedFailure
  have b : checker (95, 95) = false := correct separateFailure
  exact Bool.noConfusion (a.symm.trans b)


end MasteryDomainJointAudit
