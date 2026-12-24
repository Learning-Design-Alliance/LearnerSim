import LearnerSimAudit

/-! The axiom audit: every theorem in the library (26), checked by `check_axioms.py` in CI. -/

#print axioms ScopedMasteryClaim.scoped_mastery_claim
#print axioms ScopedMasteryClaim.reader_is_claim_rule
#print axioms ScopedMasteryClaim.latent_eq_domain
#print axioms ScopedMasteryClaim.decision_ignores_late_answer
#print axioms ScopedMasteryClaim.needs_P0
#print axioms ScopedMasteryClaim.needs_P1
#print axioms ScopedMasteryClaim.needs_P2
#print axioms ScopedMasteryClaim.needs_P3
#print axioms ScopedMasteryClaim.needs_P4
#print axioms ScopedMasteryClaim.needs_P5
#print axioms ClaimQuantile.claim_via_lower_quantile
#print axioms LearnerModelStress.log_only_cannot_recover_durable
#print axioms LearnerModelStress.baseline_does_not_identify_delay_or_transfer
#print axioms LearnerModelStress.task_mix_can_reverse_verdict
#print axioms LearnerModelStress.mean_cut_can_hide_critical_failure
#print axioms LearnerModelStress.domain_tail_via_cut
#print axioms LearnerModelStress.clamping_low_cut_loses_eligible_states
#print axioms LearnerModelStress.claim_time_answer_is_excluded
#print axioms LearnerModelStress.readiness_requires_scope
#print axioms LearnerModelStress.valid_narrow_claim_cannot_license_broader_readiness
#print axioms MasteryDomainJointAudit.marginal_bounds
#print axioms MasteryDomainJointAudit.identical_task_means_different_claim
#print axioms MasteryDomainJointAudit.marginals_cannot_determine_issuance
#print axioms Example.lesson_never_lowers
#print axioms Example.lesson_stays_under_limit
#print axioms Example.two_lessons_are_one
