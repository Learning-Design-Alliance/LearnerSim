# Clean blind re-grade of 6 Nov 2026, reconciled (41 targets first graded with model values seen)

Inputs: `reviews/2026-11-06-blind-regrade-r{1,2,3,4}-{A,B}.yaml` (two graders per batch, a different model from the first round, each given only `blind_excerpts/2026-11-06/<key>.md`, PLAYBOOK §4.4 and the primary papers; every clause blind: true), and `out/audit/target-source-recovery-2026-11-06.yaml`. Applied by `traces/blind_regrade_1106.py --apply` into `targets.yaml`; `python3 target_registry.py --check` passes. Rules: PLAYBOOK §4.4 and (`target_grades.reconcile`); the first round is (`out/audit/blind-grades-2026-11-06-reconciled.md`). The first-round grades of every re-graded clause are kept under `superseded` with their reason and the first round's reconciliation; nothing was deleted. The decision that would ratify this is proposed, not logged.

## Agreement

- 83 clauses on 41 targets, every one graded by both re-graders (the excerpt listed the clause ids, so the clause sets match exactly; no clause was added).
- Evidence grade: the re-graders agree on **69 of 83 (83%)**; one step apart: the weaker 14.
- Pairs: hazy/hazy 33, soft/soft 27, firm/firm 9, soft/hazy 8, firm/soft 6.
- No pair two steps apart, and no contested grade from either re-grader.
- Disagreements (one step apart, the weaker taken): DC3_near_ratio.dir (hazy/soft), RE4_coef.dir (soft/firm), RE4_coef.size (hazy/soft), V8E2_r_sc_pre.dir (firm/soft), V8E2_r_sc_pre.size (soft/hazy), V8E4_PF2_value_direct.dir (soft/hazy), V8E6_VS6_within_ar.dir (firm/soft), V8E6_VS6_within_ar.size (soft/hazy), V8E_stab_value.dir (firm/soft), V8E_stab_value.size (soft/hazy), V8F_TE1_r_effort_score.dir (firm/soft), V8F_TE1_r_effort_score.size (soft/hazy), V8F_TE3_effort_given_sc.dir (firm/soft), V8F_TE3_effort_given_sc.size (soft/hazy).

- By batch: r1 21/22, r2 22/22, r3 18/23, r4 8/16.

## Band adequacy

Reconciled separately from the evidence grade. The value in force is mechanical from the band (`target_grades.band_adequacy`; `--check` enforces it); the re-graders' readings are kept in each grade record and reconciled (agree -> that reading; differ -> the weaker, admits-null) into `band_adequacy_graders`. The re-graders differ from each other on 3 of 83 clauses, and their reconciled reading differs from the mechanical value on 2:

- V8F_TE3_effort_given_sc.dir: re-graders admits-null (differ: the weaker), band adequate; grade soft, role fit-band
- V8F_TE3_effort_given_sc.size: re-graders admits-null (differ: the weaker), band adequate; grade hazy, role report-only

1 of these would change a role if the graders' reading held (firm or soft on a band the graders read as admitting the null): V8F_TE3_effort_given_sc.dir. The mechanical value stands until a registry decision sets those keys' null values (as round 1 noted for the ratio keys in `target_grades.NULL_VALUE`).

## Counts by grade and role (the re-graded clauses, all now in force)

| | firm | soft | hazy | contested | acceptance | fit-band | report-only | carry-both |
|---|---|---|---|---|---|---|---|---|
| 83 re-graded clauses | 9 | 33 | 41 | 0 | 9 | 33 | 41 | 0 |

- registry role tuned: 45 clauses on 22 keys (acceptance 6, fit-band 25, report-only 14)
- registry role diagnostic: 38 clauses on 19 keys (report-only 27, acceptance 3, fit-band 8)

Keys (the weakest in-force band clause):

- **acceptance** (0): none
- **fit-band** (13): BF1_context, DV1_r_maths_verbal, G1_map, G1_pap, G1_pav, P2-SC, P2_self_concept, RE1, RE2, RE4_r, V8E_r_P_value_within_a70, V8E_r_effort_pre, V8E_r_value_pre
- **report-only** (28): AT2_r, BF2_ratio, C4S_bottom, C4S_gap, C4S_top, C4_bottom, C4_gap, C4_top, DC3_far_ratio, DC3_near_ratio, KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPb_before, KPb_strong, KPb_weak_e, KPb_weak_n, LB_ratio, LB_ratio_k, P13_summer_loss, RE4_coef, V8E2_r_sc_pre, V8E4_PF2_value_direct, V8E6_VS6_within_ar, V8E_C2_class_support, V8E_stab_value, V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc
- **carry-both** (0): none

## Against the first round (whose grades were pending, never in force)

27 of 83 clauses (33%) reconcile to a different grade than the first round's pending reconciliation: 25 stronger, 2 weaker. A first-round grade was never in force, so a stronger re-grade is not an upgrade under §4.4 (no `upgrade_source` is needed or set); every stronger grade rests on the re-graders' own reading of the primary papers.

- BF1_context.dir: soft -> firm
- BF2_ratio.dir: hazy -> soft
- DC3_far_ratio.dir: hazy -> soft
- G1_map.dir: hazy -> firm
- G1_map.size: hazy -> soft
- G1_pap.dir: hazy -> firm
- G1_pap.size: hazy -> soft
- G1_pav.dir: hazy -> firm
- G1_pav.size: hazy -> soft
- KPbT_strong.dir: hazy -> soft
- KPbT_weak_e.dir: hazy -> soft
- KPbT_weak_n.dir: hazy -> soft
- KPb_before.dir: hazy -> soft
- LB_ratio.dir: hazy -> soft
- P13_summer_loss.dir: hazy -> soft
- RE1.dir: soft -> firm
- RE2.dir: soft -> firm
- RE4_coef.dir: hazy -> soft
- RE4_r.dir: hazy -> firm
- RE4_r.size: hazy -> soft
- V8E_C2_class_support.dir: hazy -> soft
- V8E_r_P_value_within_a70.dir: hazy -> soft
- V8E_r_P_value_within_a70.size: hazy -> soft
- V8F_TE1_r_effort_score.dir: hazy -> soft
- V8F_TE3_effort_given_sc.dir: hazy -> soft
- DV1_r_maths_verbal.dir: firm -> soft
- V8E_stab_value.dir: firm -> soft

Prior (`out/ledger/prior-blind-regrade-1106.json`, committed in an earlier commit before the comparison was computed; the raw re-grade pairs had been tabulated): P(>= 25% change) .60, P(stronger exceeds weaker) .60. Outcome: 33% changed; stronger 25 against weaker 2. The third component, P(`--check` passes on the first apply) .40, came out no: the first apply wrote a reason into `source.read_level` for the 12 internal and assumption-only targets, which the registry's closed set refuses; the reason moved to `read_level_note` and the second apply passed with 0 problems.

## Band re-derivation tasks created

Firm or soft evidence on a band that admits the null opens a task (PLAYBOOK §4.4). The re-grade opens 4, all live now (their clauses are in force):

- P2-SC.dir (soft, band admits the null)
- P2-SC.size (soft, band admits the null)
- P2_self_concept.dir (soft, band admits the null)
- P2_self_concept.size (soft, band admits the null)

Each needs a band from the source's printed interval, written by an agent who has read no model value for this target (a clean excerpt from blind_excerpts.py plus the primary paper), before any model value is read; it applies from the next registration, never to past verdicts. Until it applies the key is a fit band.

## What is in force now (all rounds: the held-out pilot and round 1 of 5 Nov, round of 6 Nov, and this re-grade)

- 142 of 142 registry entries carry clauses; 246 clauses in force, 23 pending.
- In-force clauses by grade: firm 20, soft 81, hazy 145, contested 0; by role: acceptance 19, fit-band 82, report-only 145, carry-both 0.
- Keys by role: acceptance 4, fit-band 39, report-only 91, carry-both 0; nothing in force (scores as before) 8.
- Keys that count as tests (acceptance): IAFM_delta_positive, IAFM_theta_below_mastery, P8_pre_post, V8E_r_value_beta.
- Open band re-derivations: P2-SC.dir, P2-SC.size, P2_self_concept.dir, P2_self_concept.size.

## Still pending: single-graded clauses awaiting a second grade

23 clauses on 14 targets, all from round and blind, each graded by one grader (the other wrote no such clause, or declined for lack of a source). Sources are now recovered for 10 of those targets (the 8 batch-4 records that had no citation among them), so a second blind grader can be given a clean excerpt that names the source; DC1_near, H1_top, N1_low, N2_overall already named theirs:

- DC1_near.no-effect: contested (one grade); source not in the recovery
- H1_top.ordering: hazy (one grade); source not in the recovery
- LD_high.interaction: hazy (one grade); source external-judgement
- LE_d.interaction: soft (one grade); source external-derived
- N1_low.no-effect: hazy (one grade); source not in the recovery
- N1_low.size: hazy (one grade); source not in the recovery
- N2_overall.interaction: hazy (one grade); source not in the recovery
- P6_support.dir: hazy (one grade); source external-judgement
- P6_support.size: hazy (one grade); source external-judgement
- P7_item_ratio.dir: soft (one grade); source internal
- P7_item_ratio.size: hazy (one grade); source internal
- P9_testing.dir: soft (one grade); source external-judgement
- P9_testing.size: hazy (one grade); source external-judgement
- PS1_spin.dir: soft (one grade); source external-derived
- PS1_spin.size: soft (one grade); source external-derived
- PS2_quit.dir: hazy (one grade); source external-derived
- PS2_quit.size: hazy (one grade); source external-derived
- PS2_share.dir: hazy (one grade); source external-direct
- PS2_share.size: hazy (one grade); source external-direct
- SL1_err.dir: hazy (one grade); source none
- SL1_err.size: hazy (one grade); source none
- T1_pass_share.dir: hazy (one grade); source external-direct
- T1_pass_share.size: hazy (one grade); source external-direct

## Source recovery applied

42 `source` blocks updated from the recovery: external-borrowed 1, external-derived 8, external-direct 14, external-judgement 7, internal 10, none 2. Each now carries citation, locator, doi, class, internal, derivation and the recovery's confidence and trail; the old pointer is kept as `citation_pointer_before`. read_level is set where known: 30 of 42 (from the recovery's own statement or the strongest blind grade record on the key, named in `read_level_basis`); the rest stay `unspecified` with the reason.

A target whose only source is internal or none is not a test of the model, and `source.test_status` says so:

- **internal** (10): C4S_bottom (report-only), C4S_gap (report-only), C4S_top (report-only), C4_bottom (report-only), C4_gap (report-only), C4_top (report-only), P1_gain (fit-band), P1_share (fit-band), P5_item_repeat (report-only), P7_item_ratio (nothing in force)
  - role: not a test of the model (PLAYBOOK §4.2, §4.4): the band rests on this programme's own analysis, so the target is a calibration to that analysis: a fit band at most, never an acceptance test; it counts as a test only once an external source for the estimand is found and graded.
- **none** (2): M4_downhill (report-only), SL1_err (nothing in force)
  - role: not a test of the model (PLAYBOOK §4.4): no source; the band encodes a modelling assumption, so the target is report-only whatever its grade: printed, never counted, never blocks or credits.

`target_grades.check_entry` now refuses an acceptance clause on a target whose `source.class` is internal or none, and any role but report-only or carry-both on one whose class is none, so neither can become a test by a later grade. None is an acceptance key today: the internal C4 and C4S keys are report-only (hazy), P1_share and P1_gain fit bands, P5_item_repeat report-only, P7_item_ratio pending; M4_downhill is report-only and SL1_err pending.

Other notes from the recovery: AT2_r's .35 is borrowed from a different construct (Goetz 2007's academic emotions, not attributions; external-borrowed); 7 targets are external-judgement (the source sets a direction or a point and the band width was chosen), 8 external-derived; 3 carry medium or low confidence in the recovered provenance (M1_asymmetry, P5_item_repeat, P9_testing).

## Proposed decision (not logged)

Apply the clean blind re-grade of 2026-11-06 under rules: 83 clauses on 41 targets go in force (69/83 agree; firm 9, soft 33, hazy 41), the first-round grades superseded with their reason; 4 band re-derivation tasks open; the 42 recovered sources written to the registry, the 10 internal and 2 assumption-only targets marked not tests of the model.
