# Second blind grades of 6 Nov 2026, reconciled (the 23 single-graded clauses)

Inputs: `reviews/2026-11-06-blind-second-s{1,2}.yaml` (second graders given only the clean excerpts in `blind_excerpts/2026-11-06b/`, PLAYBOOK §4.4 and the primary papers; every grade blind: true; grader s2's first glob printed the DC1_near excerpt, a clean excerpt it did not grade). Each pending clause's existing blind grade (round) is reconciled with its second grade under (`target_grades.reconcile`) and put in force. Applied by `traces/blind_second_1106.py --apply`; `python3 target_registry.py --check` passes. Nothing is superseded: the existing grade is one of the two. The decision that would ratify this is proposed, not logged.

## Agreement

- 23 clauses on 14 targets; the two blind grades agree on **16 of 23 (70%)**; one step apart: the weaker 7.
- Pairs: hazy/hazy 13, soft/hazy 6, soft/soft 2, contested/contested 1, firm/soft 1.
- Disagreements: P7_item_ratio.dir (first soft, second hazy -> hazy), P9_testing.dir (first soft, second firm -> soft), P9_testing.size (first hazy, second soft -> hazy), PS1_spin.size (first soft, second hazy -> hazy), PS2_share.dir (first hazy, second soft -> hazy), PS2_share.size (first hazy, second soft -> hazy), T1_pass_share.dir (first hazy, second soft -> hazy).

## Band adequacy

Mechanical from the band (`--check` enforces it); the graders' readings are reconciled (agree, else the weaker, admits-null) into `band_adequacy_graders`. They differ from the mechanical value on 0:

- none

## Counts by grade and role (these clauses, now in force)

| | firm | soft | hazy | contested | acceptance | fit-band | report-only | carry-both |
|---|---|---|---|---|---|---|---|---|
| 23 clauses | 0 | 3 | 19 | 1 | 0 | 3 | 19 | 1 |

- DC1_near.no-effect: contested (agree), band null-clause, carry-both
- H1_top.ordering: hazy (agree), band no-band, report-only
- LD_high.interaction: hazy (agree), band no-band, report-only
- LE_d.interaction: soft (agree), band no-band, fit-band
- N1_low.size: hazy (agree), band admits-null, report-only
- N1_low.no-effect: hazy (agree), band null-clause, report-only
- N2_overall.interaction: hazy (agree), band no-band, report-only
- P6_support.dir: hazy (agree), band adequate, report-only
- P6_support.size: hazy (agree), band adequate, report-only
- P7_item_ratio.dir: hazy (one step apart: the weaker), band admits-null, report-only; source internal
- P7_item_ratio.size: hazy (agree), band admits-null, report-only; source internal
- P9_testing.dir: soft (one step apart: the weaker), band adequate, fit-band
- P9_testing.size: hazy (one step apart: the weaker), band adequate, report-only
- PS1_spin.dir: soft (agree), band adequate, fit-band
- PS1_spin.size: hazy (one step apart: the weaker), band adequate, report-only
- PS2_quit.dir: hazy (agree), band adequate, report-only
- PS2_quit.size: hazy (agree), band adequate, report-only
- PS2_share.dir: hazy (one step apart: the weaker), band adequate, report-only
- PS2_share.size: hazy (one step apart: the weaker), band adequate, report-only
- SL1_err.dir: hazy (agree), band adequate, report-only; source none
- SL1_err.size: hazy (agree), band adequate, report-only; source none
- T1_pass_share.dir: hazy (one step apart: the weaker), band adequate, report-only
- T1_pass_share.size: hazy (agree), band adequate, report-only

Keys touched (the weakest in-force band clause): DC1_near carry-both, H1_top report-only, LD_high report-only, LE_d report-only, N1_low report-only, N2_overall report-only, P6_support report-only, P7_item_ratio report-only, P9_testing report-only, PS1_spin report-only, PS2_quit report-only, PS2_share report-only, SL1_err report-only, T1_pass_share report-only.

The internal and assumption-only guards hold: P7_item_ratio (internal) and SL1_err (no source) reconcile to hazy and are report-only; `check_entry` refuses an acceptance role on an internal source and any role but report-only or carry-both on a target with none.

## Band re-derivation tasks

Firm or soft evidence on a band that admits the null opens a task: 0 opened.

## Third grades on clauses already in force

Grader s1 also graded 10 clauses already in force on two blind grades. reconciles two grades, so these do not change an in-force grade; each is kept as `extra_blind_grades` on its clause. Where it differs from the grade in force:

- DC1_near.dir: in force hazy (contested/hazy), third grade contested
- LE_d.dir: in force soft (soft/soft), third grade firm
- LE_d.size: in force hazy (hazy/soft), third grade soft
- N2_overall.dir: in force hazy (hazy/hazy), third grade soft
- N2_overall.size: in force hazy (hazy/hazy), third grade soft

5 agree with the grade in force. A third grade stronger than the in-force grade is not an upgrade (no new evidence); one weaker would be a reason to re-grade, not to demote.

## In force now (all rounds)

- 269 clauses in force, 0 pending.
- By grade: firm 20, soft 84, hazy 164, contested 1; by role: acceptance 19, fit-band 85, report-only 164, carry-both 1.
- Keys by role: acceptance 4, fit-band 39, report-only 98, carry-both 1; nothing in force 0.
- Acceptance keys: IAFM_delta_positive, IAFM_theta_below_mastery, P8_pre_post, V8E_r_value_beta.
- Open band re-derivations: P2-SC.dir, P2-SC.size, P2_self_concept.dir, P2_self_concept.size.

## Proposed decision (not logged)

Put the 23 single-graded clauses in force on their two blind grades under (16/23 agree; soft 3, hazy 19, contested 1), keep s1's third grades on in-force clauses as records only; every graded clause of the 142 targets is then in force.
