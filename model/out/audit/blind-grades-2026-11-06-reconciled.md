# Blind grades of 6 Nov 2026, reconciled (98 previously ungraded targets)

Inputs: `reviews/2026-11-06-blind-grades-b{1,2,3,4}-{A,B}.yaml` (two graders per batch). Applied by `traces/blind_grades_1106.py --apply` into `targets.yaml` (`clauses:` under each entry); `python3 target_registry.py --check` passes (142 entries, 0 problems). Rules: PLAYBOOK §4.4 and (`target_grades.reconcile`); band adequacy is mechanical from the band (`target_grades.band_adequacy`); a clause is in force only when both graders graded it and both grades are blind. No earlier grades existed for these keys, so nothing is superseded. The decision that would ratify this is proposed, not logged.

## Agreement

- 200 clauses on 98 targets; 176 graded by both graders, 24 by one.
- Evidence grade: the two graders agree on **153 of 176 (87%)**; one step apart: the weaker 21, contested vs hazy: hazy (never credit) 2.
- Pairs: hazy/hazy 124, soft/soft 22, hazy/soft 12, firm/soft 9, firm/firm 7, contested/hazy 2.
- No pair was two steps apart (firm against hazy) and no contested reading survived: both contested grades (DC1_near.dir, DC3_near_ratio.dir, grader A of batch 1) met a hazy one and reconcile to hazy.
- Agreement on in-force clauses only (both blind): 88 of 94.

## Band adequacy

Band adequacy is computed from the band, and `--check` enforces that value. The graders' own readings are kept in each grade record (`band_adequacy_read`). They differ from each other on 10 of 176 clauses graded by both, and their reconciled reading (agree, else the weaker, admits-null) differs from the mechanical value on 7:

- H1_bottom.dir: graders admits-null (differ), band adequate; grade hazy
- H1_top.dir: graders admits-null (differ), band adequate; grade hazy
- LB_ratio.dir: graders admits-null (differ), band adequate; grade hazy
- LB_ratio.size: graders admits-null (differ), band adequate; grade hazy
- LB_ratio_k.dir: graders admits-null (differ), band adequate; grade hazy
- LB_ratio_k.size: graders admits-null (differ), band adequate; grade hazy
- LD_low.dir: graders null-clause (agree), band admits-null; grade hazy

None of these changes a role: every one is hazy evidence (report-only whatever the band). Two notes for `target_grades.NULL_VALUE`, which treats only TF_ratio and P10_var_ratio as ratio statistics: graders read a ratio's no-effect value as 1 (batch 4 A: "the band excludes the null ratio 1"). On that reading M2_ratio [0.6, 1.6] and NWi_wicked [1.0, 3.0] admit the null; LB_ratio and LB_ratio_k (floors 2 and 1.69) and KPc_ratio, M1_asymmetry and TG_ratio do not. All seven are hazy, so nothing moves now; the null value of each ratio key is a registry question, not settled here.

## Counts by grade and role

| | firm | soft | hazy | contested | acceptance | fit-band | report-only | carry-both |
|---|---|---|---|---|---|---|---|---|
| in force (94 clauses) | 3 | 16 | 75 | 0 | 3 | 16 | 75 | 0 |
| pending (106; recorded, scores as before) | 4 | 21 | 80 | 1 | 4 | 21 | 80 | 1 |
| all 200 | 7 | 37 | 155 | 1 | 7 | 37 | 155 | 1 |

Keys (the weakest in-force band clause; a key with no clause in force scores as before):

- **acceptance** (1): V8E_r_value_beta
- **fit-band** (7): G1R_map, G1R_pap, G1R_pav, P1_gain, P1_share, P5_rich_pt, V8F_EY4_within_r
- **report-only** (41): DC1_near, DC2_far, DC2_gap, DC4_near_minus_far, G2_heavy, G2_share, G3_value, H1_bottom, H1_top, KPa_diff, KPc_l1, KPc_ratio, LD_high, LD_low, LE_d, M1_asymmetry, M1_neither_gain, M1_switch_rw, M2_ratio, M3_pairs, M3_right_hub, M3_wrong_hub, M4_downhill, M4_isolates, M4_reciprocity, N1_high, N1_low, N2_overall, NWc_gap_sd, NWi_wicked, P2_achievement, P5_item_repeat, PH_intrusive, PH_supportive, S1_harvesters, T1_dip_share, TG_ratio, V8E5_effort_on_value_given_sc, V8E_ach_to_value, Z1_answer_test, Z1_hint_test
- **carry-both** (0): none
- **nothing in force (scores as before)** (49): AT2_r, BF1_context, BF2_ratio, C4S_bottom, C4S_gap, C4S_top, C4_bottom, C4_gap, C4_top, DC3_far_ratio, DC3_near_ratio, DV1_r_maths_verbal, G1_map, G1_pap, G1_pav, KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPb_before, KPb_strong, KPb_weak_e, KPb_weak_n, LB_ratio, LB_ratio_k, P13_summer_loss, P2-SC, P2_self_concept, P6_support, P7_item_ratio, P9_testing, PS1_spin, PS2_quit, PS2_share, RE1, RE2, RE4_coef, RE4_r, SL1_err, T1_pass_share, V8E2_r_sc_pre, V8E4_PF2_value_direct, V8E6_VS6_within_ar, V8E_C2_class_support, V8E_r_P_value_within_a70, V8E_r_effort_pre, V8E_r_value_pre, V8E_stab_value, V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc

By registry role (clauses in force / pending):

- tuned: 78 clauses on 37 keys; in force 31 (report-only 20, fit-band 8, acceptance 3); pending 47
- diagnostic: 122 clauses on 61 keys; in force 63 (report-only 55, fit-band 8); pending 59

The one acceptance key, V8E_r_value_beta, is a tuned row (a fit chose a constant with it): the scorer already refuses to count a tuned row as evidence for the change it was fitted to, so its new role matters only for a change that did not fit it.

## Not blind: the targets and why

41 targets have at least one grade marked blind: false; 83 clauses are pending a blind re-grade for that reason. Both grades are recorded on each, the clause is `pending-second-grade` and the key scores as before. What each grader saw (its file header):

- batch 1, grader A (14): K14's build-order paragraph and section verdicts, and PREREGISTRATION.md rows (v8e2 results, the P13 correction, the PF2 row), quote model analytic predictions, base-run values or predicted ranges. Keys: BF1_context, BF2_ratio, DC3_far_ratio, DC3_near_ratio, DV1_r_maths_verbal, P13_summer_loss, P2-SC, P2_self_concept, RE1, RE2, RE4_coef, RE4_r, V8E2_r_sc_pre, V8E4_PF2_value_direct
- batch 1, grader B (4): K14 l.274-279 and K15 §1.9 quote model analytic or simulated values. Keys: BF2_ratio, DC3_far_ratio, DC3_near_ratio, P13_summer_loss
- batch 2, grader A (15): K25, K22 and K51 scope lines quote simulated values; K40 and K42 quote model constants and arithmetic derived from them. Keys: C4S_bottom, C4S_gap, C4S_top, C4_bottom, C4_gap, C4_top, G1_map, G1_pap, G1_pav, V8E6_VS6_within_ar, V8E_r_effort_pre, V8E_r_value_pre, V8E_stab_value, V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc
- batch 2, grader B (15): literature notes quote simulator constants, derived model values or model output (K25 scope, K40, K42, K41, K18, K22 scope lines). Keys: AT2_r, C4S_bottom, C4S_gap, C4S_top, C4_bottom, C4_gap, C4_top, V8E6_VS6_within_ar, V8E_C2_class_support, V8E_r_P_value_within_a70, V8E_r_effort_pre, V8E_r_value_pre, V8E_stab_value, V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc
- batch 3, grader A (9): PREREGISTRATION.md l.2080-2120 (cited by the KP-b record as 'restated') prints the model's values for KPbT_*, KPb_* and LB. Keys: KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPb_before, KPb_strong, KPb_weak_e, KPb_weak_n, LB_ratio, LB_ratio_k

Every one of these exposures came from the brief: the batch records cite literature-note lines (`K14…md:298`, `K40 VS6`, `K25`, `K42 TE1`) and PREREGISTRATION.md lines (`PR l.2080–2120`), and those files carry model values beside the source values. No grader opened out/, traces/ or a review.

## Single-graded clauses (pending a second grade)

- DC1_near.no-effect: grader A only (the other wrote no such clause); contested
- H1_top.ordering: grader B only (the other wrote no such clause); hazy
- LD_high.interaction: grader B only (the other wrote no such clause); hazy
- LE_d.interaction: grader B only (the other wrote no such clause); soft
- N1_low.size: grader A only (the other wrote no such clause); hazy
- N1_low.no-effect: grader B only (the other wrote no such clause); hazy
- N2_overall.interaction: grader B only (the other wrote no such clause); hazy
- P6_support.dir: grader B only (the other declined: no source in the worklist); hazy
- P6_support.size: grader B only (the other wrote no such clause); hazy
- P7_item_ratio.dir: grader B only (the other declined: no source in the worklist); soft
- P7_item_ratio.size: grader B only (the other wrote no such clause); hazy
- P9_testing.dir: grader B only (the other declined: no source in the worklist); soft
- P9_testing.size: grader B only (the other wrote no such clause); hazy
- PS1_spin.dir: grader B only (the other declined: no source in the worklist); soft
- PS1_spin.size: grader B only (the other wrote no such clause); soft
- PS2_quit.dir: grader B only (the other declined: no source in the worklist); hazy
- PS2_quit.size: grader B only (the other wrote no such clause); hazy
- PS2_share.dir: grader B only (the other declined: no source in the worklist); hazy
- PS2_share.size: grader B only (the other wrote no such clause); hazy
- RE2.ordering: grader A only (the other wrote no such clause); soft
- SL1_err.dir: grader B only (the other declined: no source in the worklist); hazy
- SL1_err.size: grader B only (the other wrote no such clause); hazy
- T1_pass_share.dir: grader B only (the other declined: no source in the worklist); hazy
- T1_pass_share.size: grader B only (the other wrote no such clause); hazy

Clause sets were defined independently; aligned by id. Pairs whose texts read different estimands (both graded on the same key and id, so they are reconciled, but the re-grade should settle the clause):

- P5_item_repeat.dir: A: a repeat facet's share of latent variance; B: a same-item residual correlation 7+ days apart
- N2_overall.dir: A: Bursztyn & Jensen's public SAT-prep sign-up; B: a leaderboard lowering practice performance
- KPa_diff.dir: A graded with no source named; B from K16's Steinberg & Sabella row
- G1_map.dir: A graded with no source named; B as a goal-achievement r
- G1_pap.dir: as G1_map
- G1_pav.dir: as G1_map

## Unreadable or partly read sources

- Van Yperen et al. 2014 (PLoS ONE): tables are images (grader b1-B): G1R_map/pap/pav (graded from text values, no CI)
- Bao & Redish 2006, publisher copy (PRST-PER) (grader b3-A): KP-b keys (graded from the arXiv preprint)
- Crouch & Mazur 2001, Fig. 4 (image) (grader b3-A): M1_asymmetry, M1_switch_rw (wrong-to-right share unread)
- Schwartz et al. 2011, full text (host certificate error, 503) (grader b4-A): TG_ratio (abstract only)
- Kitchener et al. 1993: record only, no abstract (grader b4-B): P6_support (graded RECORD-ONLY)
- TIMSS 2019, Butler & Adams 2007, O'Neil 2004/2005: record or a review's account only (grader b2-A): V8E_r_value_pre, V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc
- Arens 2019, Lichtenfeld 2023, Vu 2024: second-hand (notes or search summary) (grader b2-A): V8E_stab_value and value rows
- Silvia 2008 (beyond the abstract); Moroni 2015 and Dumont 2012 (abstract only) (grader b4-B): NWi_wicked, PH_intrusive
- eight batch-4 records with no citation (P6_support, P7_item_ratio, P9_testing, PS1_spin, PS2_quit, PS2_share, SL1_err, T1_pass_share) (grader b4-A declined; b4-B took the source from the PREREGISTRATION.md pattern row): single-graded, pending
- variance-sources README: the same-item 7-day residual correlation P5_item_repeat names is not in it (grader b4-B): P5_item_repeat (QUAL)

## Band re-derivation tasks the rules create

Firm or soft evidence on a band that admits the null opens a task (PLAYBOOK §4.4). The rules create 5, and none is live: every one sits on a clause pending a blind re-grade, so `band_tasks()` (which reads in-force clauses only) lists none yet. Each becomes live if the blind re-grade keeps the clause firm or soft:

- P2-SC.dir (soft, band admits-null; pending)
- P2-SC.size (soft, band admits-null; pending)
- P2_self_concept.dir (soft, band admits-null; pending)
- P2_self_concept.size (soft, band admits-null; pending)
- P7_item_ratio.dir (soft, band admits-null; pending)

No in-force clause is firm or soft on a band admitting the null, so no task is open now.

## The clean-excerpt builder and the re-grade list

`blind_excerpts.py` (selftest: the 6 Nov breach lines, K25 l.5, K14 l.274-279 and PREREGISTRATION.md l.2080-2120's disclosures, and planted lines are all removed, clean source lines kept) built one excerpt per not-blind target in `blind_excerpts/2026-11-06/` (41 files and an INDEX), removals logged by location only in `out/audit/blind-excerpts-2026-11-06-removed.tsv`. PLAYBOOK §4.4 ("What a blind grader is given") and PROCESS 36 now say graders get those excerpts and the primary papers, never the notes or PREREGISTRATION.md.

Re-grade list (a second blind workflow, two graders, from the excerpts): AT2_r, BF1_context, BF2_ratio, C4S_bottom, C4S_gap, C4S_top, C4_bottom, C4_gap, C4_top, DC3_far_ratio, DC3_near_ratio, DV1_r_maths_verbal, G1_map, G1_pap, G1_pav, KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPb_before, KPb_strong, KPb_weak_e, KPb_weak_n, LB_ratio, LB_ratio_k, P13_summer_loss, P2-SC, P2_self_concept, RE1, RE2, RE4_coef, RE4_r, V8E2_r_sc_pre, V8E4_PF2_value_direct, V8E6_VS6_within_ar, V8E_C2_class_support, V8E_r_P_value_within_a70, V8E_r_effort_pre, V8E_r_value_pre, V8E_stab_value, V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc.
Also the single-graded clauses above that are blind (a second grade only): DC1_near.no-effect, H1_top.ordering, LD_high.interaction, LE_d.interaction, N1_low.no-effect, N1_low.size, N2_overall.interaction, P6_support.dir, P6_support.size, P7_item_ratio.dir, P7_item_ratio.size, P9_testing.dir, P9_testing.size, PS1_spin.dir, PS1_spin.size, PS2_quit.dir, PS2_quit.size, PS2_share.dir, PS2_share.size, SL1_err.dir, SL1_err.size, T1_pass_share.dir, T1_pass_share.size.

## Audit of the in-force clauses (prior first)

Prior (`out/ledger/prior-blind-grades-1106-audit.json`, committed in an earlier commit before the audit ran): P(at least one
in-force clause EXPOSED) .75; P(at least one DEMOTED) .30. `traces/blind_grades_1106_audit.py` ran
`blind_excerpts.py`'s filter over every literature-note passage either grader of an in-force clause cites.

- **EXPOSED: 17 of 94** in-force clauses cite a passage holding a line the broad filter removes (DC1_near dir and size;
  G3_value dir and size; LD_high, LE_d, M1_asymmetry, M2_ratio, M3_pairs, M4_downhill, P5_item_repeat dir, as citing
  a PREREGISTRATION.md line; NWc_gap_sd, NWi_wicked, PH_intrusive, PH_supportive, TG_ratio, V8E_ach_to_value dir).
- **DEMOTED: 0.** Read line by line (by the reconciling agent, which grades nothing), no removed line states a
  simulator, model, run or base value for the clause's target. They are VERDICT lines saying what the simulator lacks
  or needs (K14 l.103, K2 l.145, K3 l.177, J2 l.388-407, I2 l.188, K54 l.90), first-person quotations from the papers
  (I2 l.181), the DC1 target row itself (K14 l.293, flagged for its `SC_d` identifier), and false references (the
  audit's parser read "G1" and "G2" in Garon-Carrier's grade labels as the G1 and G2 notes; "et al. 2017" as a line
  number). The PREREGISTRATION.md lines batch 3 grader A and batch 4 grader B cite are pattern-table rows (l.122-124,
  l.182-183) holding bands and sources only, which the filter passes. So the 94 stand.
- The broad filter is right for building a grader's input and too broad to score blindness after the fact: 17
  exposures and 0 demotions. Blindness after the fact is a judgement of what a grader read, which is why the fix is the
  input, not a post-hoc scan.


## Proposed decision (not logged)

Apply the 6 Nov reconciliation under rules: 94 clauses on 49 targets in force (V8E_r_value_beta an acceptance key; G1R_map, G1R_pap, G1R_pav, P1_gain, P1_share, P5_rich_pt and V8F_EY4_within_r fit bands; 41 keys report-only); the other 106 clauses recorded and pending (blind re-grade from the clean excerpts for 41 targets, a second grade for the single-graded), scoring as before; and blind graders get clean excerpts plus the primary papers, never the literature notes or PREREGISTRATION.md (PLAYBOOK §4.4, PROCESS 36).
