import Lean

/-!
# Claim policy: completion, scoped mastery and forecasts as three decisions (PROPOSED)

A proposed issuer policy, not an adopted one. The estimator is unchanged by it. Course completion,
mastery within a defined task domain, and a retention or transfer forecast are decided independently, and
a forecast is publishable only with a validation record for exactly its source and target scope, model
and outcome. Validation flags are inputs: nothing here proves an assessment or a forecast is valid.
An example record is `formal/examples/claim-policy-record.json`.

Drafted with OpenAI's ChatGPT; ported to this project and checked by Claude Code.
-/

namespace ClaimPolicy

/-- Versioned identifiers denote the eligible task pool, scoring rule,
conditions and intended population. The horizon is relative to the anchor. -/
structure Scope where
  competencyVersion : String
  taskDomainVersion : String
  context : String
  conditionsVersion : String
  criterionVersion : String
  population : String
  anchor : String
  horizonDays : Nat
  deriving DecidableEq

structure CompletionEvidence where
  courseRequirementsMet : Bool

structure MasteryEvidence where
  scope : Scope
  observedCriterionMet : Bool
  assessmentValidationPassed : Bool

structure ForecastKey where
  source : Scope
  target : Scope
  modelVersion : String
  outcomeVersion : String
  deriving DecidableEq

structure ForecastEvidence where
  key : ForecastKey
  estimateAndUncertaintyReviewed : Bool

structure ForecastValidation where
  key : ForecastKey
  validationPassed : Bool

def completionEligible (e : CompletionEvidence) : Bool :=
  e.courseRequirementsMet

def masteryEligible (target : Scope) (e : MasteryEvidence) : Bool :=
  decide (target = e.scope) && e.observedCriterionMet && e.assessmentValidationPassed

/-- This is an eligibility rule for publishing a qualified estimate.
A threshold for predicted proficiency would be an additional decision. -/
def forecastEligible (e : ForecastEvidence) (validation : Option ForecastValidation) : Bool :=
  match validation with
  | none => false
  | some v => decide (e.key = v.key) && e.estimateAndUncertaintyReviewed && v.validationPassed

def evaluate (completion : CompletionEvidence) (target : Scope) (mastery : MasteryEvidence)
    (forecast : ForecastEvidence) (validation : Option ForecastValidation) : Bool × Bool × Bool :=
  (completionEligible completion, masteryEligible target mastery, forecastEligible forecast validation)

theorem completion_and_mastery_independent_of_forecast
    (completion : CompletionEvidence) (target : Scope) (mastery : MasteryEvidence)
    (f₁ f₂ : ForecastEvidence) (v₁ v₂ : Option ForecastValidation) :
    ((evaluate completion target mastery f₁ v₁).1, (evaluate completion target mastery f₁ v₁).2.1) =
    ((evaluate completion target mastery f₂ v₂).1, (evaluate completion target mastery f₂ v₂).2.1) := rfl

theorem forecast_requires_matching_validation {e : ForecastEvidence} {v : ForecastValidation} :
    forecastEligible e (some v) = true ↔
      e.key = v.key ∧ e.estimateAndUncertaintyReviewed = true ∧ v.validationPassed = true := by
  simp [forecastEligible, and_assoc]

theorem forecast_without_validation_withheld (e : ForecastEvidence) :
    forecastEligible e none = false := rfl

private def courseScope : Scope :=
  ⟨"spreadsheet-v1", "course-task-pool-v1", "course", "independent-v1",
   "rubric-v1", "pilot-cohort", "assessment", 0⟩
private def retentionKey : ForecastKey :=
  ⟨courseScope, { courseScope with horizonDays := 30 }, "estimator-v1", "domain-score-v1"⟩
private def completion : CompletionEvidence := ⟨true⟩
private def mastery : MasteryEvidence := ⟨courseScope, true, true⟩
private def retention : ForecastEvidence := ⟨retentionKey, true⟩
private def delayValidation : ForecastValidation := ⟨retentionKey, true⟩

theorem completion_can_issue_without_either_additional_statement :
    evaluate completion courseScope { mastery with assessmentValidationPassed := false }
      retention none = (true, false, false) := by decide

theorem scoped_mastery_can_issue_without_forecast :
    evaluate completion courseScope mastery retention none = (true, true, false) := by decide

theorem eligible_retention_does_not_license_transfer :
    forecastEligible retention (some delayValidation) = true ∧
    forecastEligible ⟨{ retentionKey with
      target := { retentionKey.target with context := "workplace" } }, true⟩
      (some delayValidation) = false ∧
    forecastEligible ⟨{ retentionKey with
      target := { retentionKey.target with taskDomainVersion := "new-domain-v1" } }, true⟩
      (some delayValidation) = false ∧
    forecastEligible ⟨{ retentionKey with
      target := { retentionKey.target with horizonDays := 60 } }, true⟩
      (some delayValidation) = false := by decide

theorem new_estimator_cannot_reuse_old_validation_by_default :
    forecastEligible ⟨{ retentionKey with modelVersion := "estimator-v2" }, true⟩
      (some delayValidation) = false := by decide


end ClaimPolicy
