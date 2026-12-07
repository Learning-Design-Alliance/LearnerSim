# Target-grading pilot: the 40 held-out targets (5 Nov 2026)

**Superseded by round 1, at the end of this file.** The pilot's single-grader grades are kept in each clause's
`superseded` list in targets.yaml; the sections below are the pilot's record as written.

Procedure: PLAYBOOK §4.4 (the main session's proposal, for David to amend). Rules and checks: `target_grades.py`,
enforced by `python3 target_registry.py --check`; worklist `--grade-worklist`. Records: `clauses:` under each held-out
entry in `targets.yaml`.

## What the grader saw, and what it did not

- **One grader, not two.** No sub-agent tool was available to this session, so the pilot is a single grade per
  clause, written by the grading agent itself. Every clause is therefore `status: pending-second-grade`: none is in
  force, and every target scores exactly as before until a second blind grader agrees.
- **Read before grading:** CLAUDE.md; PLAYBOOK §4.1-4.3; PROCESS 19b and 24-28; ledger rows (rules only:
  names some report-only roles but no model value); the K49 in an earlier commit (source readings of Rohrer et al.
  2015 and 2020); and, from `targets.yaml`, only each held-out entry's `source`, `estimand`, `uncertainty.source_se`,
  `uncertainty.reference_reliability`, `age_status`, `age_note` and `harness.statistic` (extracted by script so that
  `role_basis`, `staged`, `mapping_basis`, `assumptions` and `uncertainty.mc_se` were not displayed). Nothing under
  `out/` other than the two ledger rows, nothing in `traces/`, and no review was read before the grades were written
  to a scratch file.
- **Read after grading:** -, the blind review of -, `target_registry.py` and `targets.py`.
  No grade was changed after that reading.
- **The sources themselves were not re-read.** Grades rest on the records' locators and quoted numbers (their read
  levels: FULL 21, ABSTRACT 12, SECONDARY 7 of the 40). A second grader with the papers may differ, especially where
  the record is ABSTRACT or SECONDARY.
- **IL1_d1 is not blind.** The brief named the model's IL1 outcome (the model fails only the delay clause)
  before any grading, so its three clauses are recorded `blind: false`. The delay clause carries the K49 DI6 grade
  (2 Nov, blind, hazy) as its first grade and this pilot's as the second; it still needs a second **blind** grade under
  §4.4, although (David) already makes it report-only.
- **Timing.** Every held-out key had been scored by a registration before the registry existed, so every pilot grade
  postdates the target's first model read (no entry records `first_model_read`, and the checker reads an absent date
  that way). That is why §4.4 requires the second blind grade for all of them.

## Counts

65 clauses on 40 targets.

| | firm | soft | hazy | contested |
|---|---|---|---|---|
| clauses | 9 | 15 | 39 | 2 |
| targets (weakest clause) | 2 | 7 | 30 | 1 |

- **Firm targets (2):** AT4_r (sign; children r [sealed] [[sealed], [sealed]]), P8_pre_post ([sealed]-[sealed], grades 3-8, N 600k+).
- **Soft (7):** AT3_beta, AT3_quit, LA_diff, NWa_r, P1_gain_1101b, P1_share_1101b, RF1_d. In each the direction is
  firm (P1_share has only a size clause) and the size is a fit band.
- **Contested (1):** P4_novice. The pooled meta-analysis gives d [sealed] for high assistance among novices, and its
  primary-school stratum (2 studies) gives -.29: the sources disagree in sign at the model's ages, and the expertise
  reversal (the crossover) does not appear in that stratum.
- **Hazy (30):** AT1_d, AT5_d, B1_test, D1_interactivity, D1_trap, G2_partial, G3_pap, G4_map, G4_skip, G4_wa,
  H1_bottom_1101b, H1_top_1101b, IL1_d1, KPa_intuitive, KPg_gap, LA_r, LC_rho, LF_rt, M4_density, N2_bottom,
  P10_spurt, P10_var_ratio, P3_d10, P4_expert, P7_level_ratio, P8_pre_gain, TF_ratio, TG_routine, TK_trap,
  Z3_increase.

Of the 30 hazy targets, 9 still have a firm or soft direction clause and are hazy only on size or interaction: IL1_d1
(direction firm); AT1_d, AT5_d, B1_test, G2_partial, G4_skip, LF_rt, P4_expert, Z3_increase (direction soft). The
clause view is the one that counts; the target view is the headline.

## Why so many are hazy (the most common codes)

- **NULL (9 clauses):** four null bands (G3_pap, LC_rho, P3_d10, TG_routine) that a world with no effect passes by
  construction; bands containing zero (AT5_d, D1_interactivity, N2_bottom, P8_pre_gain size); and P8_pre_gain's
  direction, which regression to the mean produces alone (found the same independently, by a closed form).
- **AGE (OFF) with one study:** H1 (one study, n 42, ages 14-15), KPa (one item, N 28, university), M4 (one school),
  TF (one experiment, undergraduates), TK, Z3, LC.
- **QUAL / no quantity:** KPg_gap, LA_r, P10 (two), LF_rt's size, N2_bottom.
- **ID:** D1_interactivity and D1_trap rest on features coded by two model families with no human reference; under
  CLAUDE.md's coded-construct rule they cannot gate anything until validated. TK_trap is correlational (teacher
  knowledge observed, not assigned) standing in for a causal clause.
- **CI0 at the model's ages:** G4_map (primary stratum [sealed] [[sealed], [sealed]]; PI includes zero), G4_wa (k 3, PI
  includes zero), IL1's delay interaction (p = .09).

## Agreement with earlier rulings (not used to grade)

The pilot reached report-only on all four rows had already made report-only (G4_map, P3_d10, KPa_intuitive,
LA_r), on P8_pre_gain (by a null check), and on IL1's delay clause (K49 DI6). It is stricter than the
registry today: 30 held-out targets would leave the count on their weakest clause, 9 clauses would stay acceptance
tests. The counterfactual print (what each hazy clause's verdict would be if counted) is flagged on every hazy and
contested clause; the scorer does not yet print it (open: wire `counterfactual_print` and the clause roles into
`score.py` and `flight_readiness.py` at the next registration, after David rules on §4.4).

## Next

1. A second blind grader for all 65 clauses (`--grade-worklist` lists them), given only each target's record and its
   source papers. Where the two differ, the clause becomes contested.
[sealed] IL1_d1: a blind grader for its direction and size clauses; a second blind grade for the delay clause.
3. Then the 98 ungraded tuned and diagnostic targets.

## Round 1: two blind graders, reconciled (5 Nov)

Graders A and B (`reviews/2026-11-05-blind-grades-A.yaml`, `-B.yaml`) graded all 65 clauses from a grade-free list and
the sources, with no model output. They agree on 48 of 65 (74%); 16 of the 17 disagreements are one step apart. Applied
by: agreement in force; one step apart, the weaker; contested vs hazy (P3_d10 no-effect), hazy. Both graders
had graded clauses hazy for NULL alone where the source itself was strong, so split each clause into its
evidence grade and its band adequacy (PLAYBOOK §4.4 rewritten to match). Two clauses carry an `evidence_override` for
that reason, each quoting both graders: AT4_r.dir firm (B: "counterfactual: firm"; A: "the source itself is strong for
children") and AT5_d.size soft (the same numbers as AT5_d.dir, which both graded soft).

All 65 clauses are in force (two blind grades each).

| | firm | soft | hazy | contested |
|---|---|---|---|---|
| clauses, evidence grade | 6 | 30 | 29 | 0 |

| | acceptance | fit band | report-only | carry-both |
|---|---|---|---|---|
| clauses, role | 5 | 31 | 29 | 0 |
| keys (weakest band clause) | 1 | 17 | 22 | 0 |

- **Real tests (acceptance keys):** P8_pre_post only. Firm, adequate clauses also sit on B1_test, G4_map, IL1_d1 and
  RF1_d (their `dir`), but each key's size clause is soft, so the key's band is a fit band.
- **Fit bands (17):** AT1_d, AT3_beta, AT3_quit, AT4_r, AT5_d, B1_test, G4_map, G4_skip, IL1_d1, LA_diff, NWa_r,
  P1_gain_1101b, P1_share_1101b, P4_expert, P4_novice, RF1_d, Z3_increase.
- **Report-only (22):** D1_interactivity, D1_trap, G2_partial, G3_pap, G4_wa, H1_bottom_1101b, H1_top_1101b,
  KPa_intuitive, KPg_gap, LA_r, LC_rho, LF_rt, M4_density, N2_bottom, P10_spurt, P10_var_ratio, P3_d10, P7_level_ratio,
  P8_pre_gain, TF_ratio, TG_routine, TK_trap.
- **Pilot vs round 1.** The pilot was stricter, mostly on size: 30 targets hazy against 22 report-only now. Eight pilot
  hazy targets are fit bands in round 1 (AT1_d, AT5_d, B1_test, G4_map, G4_skip, IL1_d1, P4_expert, Z3_increase). The
  pilot called P4_novice contested; both blind graders graded it soft. G4_map's direction is firm in round 1 (both
  graders), hazy in the pilot.

### Band re-derivations (firm or soft evidence on a band that admits the null)

Written from the source's printed interval by the agent applying, which had read no model value for these
targets; staged in each clause's `band_task`, applied from the next registration, not to past verdicts:

- **AT4_r.dir:** [[sealed], [sealed]], Sisk et al. 2018 children r [sealed] (both graders quote it). Unconverted: the harness's latent
  mindset would disattenuate it to about [.18, .27] at scale reliability .70-.80; that is a mapping decision.
  Once applied, AT4_r is an acceptance test (firm evidence on an adequate band).
- **AT5_d.dir and .size:** [[sealed], [sealed]], Sisk MA2 d [sealed] (both graders quote it), the band targets.STAGED_ESTIMAND_1
  already holds. Soft evidence: a fit band either way.

Listed for a blind re-deriver (`--grade-worklist` shows them), because the agent applying had read these targets'
model values: **IL1_d1.dir** (STAGED_MAPPING_1 makes the key sign-only, which admits the null; intervals Rohrer 2015
[[sealed], [sealed]], Brunmair & Richter maths [[sealed], [sealed]]) and **LF_rt.dir** (likewise direction-only; the sources print no
interval for the stretch, so a band may not be derivable).

### Wiring

- `score.apply_target_registry` (registrations with `target_registry` on; none yet): a counted test on a graded key
  that is not an acceptance test is reported, not counted, and its counterfactual (the counted rule's reading) is
  printed and stored under `graded_counterfactual`.
- `flight_readiness.py` (flight.yaml revision 5): a graded non-test target neither blocks nor credits criteria (a)
  and (d); `held_out_not_tests` per subsystem, `d_vacuous` where (d) is met with no test.
- Flight 1 after the change: 0 of 7 needed subsystems ready (unchanged), 22 blockers (from 25: LF_rt, LC_rho and
  IL1_d1 no longer block), distance months; shortest path estimand-audit -> il3-null -> state-estimator ->
  value-harness -> w1-shared-probe-u. Criterion (d) is met by 6 subsystems (from 1), four of them vacuously
  (answering, help, misconceptions, motivation): their held-out targets are none of them tests.
- Not wired: the standing pattern verdicts (`score.passes`, STATUS.md) still read every band as before; the no-harm
  rule still carries patterns whose keys are now fit bands. Moving those is a change to the registered scoring rule and
  is David's call (PROCESS 15).

## IL1_d1 band and (5 Nov)

- **IL1_d1.dir band** re-derived blind (`reviews/2026-11-05-blind-bands-IL1-LF.yaml`; a sub-agent that read no model
  value): d [0.07, 0.77], Rohrer et al. 2015's printed 1-day CI (FULL, ERIC). The d form, because
  `patterns.il_interleaving` computes Cohen's d (arm difference over the SD of all learners); the percentage-point form
  [[sealed], [sealed]] is not used. Staged with AT4_r and AT5_d for the next registration, in place of STAGED_MAPPING_1's
  sign-only d > [sealed] IL1_d1 stays a fit band (its size clause is soft), so the band is a fit band too.
- **LF_rt.dir:** no band derivable (abstract only, no printed quantity); stays as it is, a fit band.
- **wired, gated:** `score.Spec.graded_scoring` (no-harm: patterns not counted under the rule are harmed in the
  report but never veto; the old harmed set prints beside the new) and `status.py --graded` (both headlines).
  - Flag off reproduces the old outputs: `status.py --out` against the previous `status.py` on the same base is byte
    identical; `score_v8g_c3.SPEC` re-run (write=False) gives the registered verdict (NOT ADOPTED), harmed set (G2) and
    counted results. Selftest: two new mutants (flag ignored; rule never applied), both caught.
  - Flag on, dry run only (past verdicts unchanged): STATUS headline 24 carried / 28 failing under the old rule, 13
    carried / 11 failing under, 28 patterns printed not counted; v8g-c3's harmed set would be empty (G2 is
    report-only), verdict still NOT ADOPTED.
