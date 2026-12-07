import LearnerSimSupports

/-! The axiom audit for the supports package: every theorem in the library, checked by `check_axioms.py` in CI. -/

#print axioms DomainMonotone.logistic_strictMono
#print axioms DomainMonotone.weighted_sum_strictMono
#print axioms DomainMonotone.itemCurve_strictMono
#print axioms DomainMonotone.domainCurve_strictMono
#print axioms DomainMonotone.domainCurve4PL_strictMono
#print axioms DomainMonotone.logistic_add_logistic_neg
#print axioms DomainMonotone.negative_discrimination_breaks_strictMono
#print axioms ReviewBand.computed_mass_close
#print axioms ReviewBand.computed_decision_eq_exact
#print axioms ReviewBand.read_sound
#print axioms ReviewBand.review_only_near_cut
#print axioms NoisyProbe.joint_total_and_marginal
#print axioms NoisyProbe.recover_of_ne
#print axioms NoisyProbe.recover
#print axioms NoisyProbe.passRate_injective
#print axioms NoisyProbe.uninformative
#print axioms NoisyProbe.uninformative_pair
#print axioms CalibrationTransfer.event_shift_le_tv
#print axioms CalibrationTransfer.mass_split
#print axioms CalibrationTransfer.claimed_true_mass_transfer
#print axioms CalibrationTransfer.precision_transfer
#print axioms CalibrationTransfer.precision_transfer_coverage
#print axioms CalibrationTransfer.false_claim_mass_transfer
#print axioms CalibrationTransfer.ex_inter
#print axioms CalibrationTransfer.ex_facts
#print axioms CalibrationTransfer.precision_transfer_attained
#print axioms CalibrationTransfer.naive_bound_fails
#print axioms ClaimImplication.mean_meets_cut
#print axioms ClaimImplication.mean_meets_cut_converse_fails
#print axioms ClaimImplication.raise_threshold_subset
#print axioms ClaimImplication.claim_true_earlier
#print axioms ClaimImplication.claim_true_earlier_converse_fails
