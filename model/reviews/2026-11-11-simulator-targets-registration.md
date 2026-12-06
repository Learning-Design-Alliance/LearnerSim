# Simulator target registration, 11 Nov 2026 (FINAL, before any counted run; amended under, section 11)

Decisions: (age as an input), (run at the sources' ages and adopt the staged evidence as one simulator
registration, separate from flight 2), (started after the credit reset). Prior, committed alone before this file:
`out/ledger/prior-targets-registration.json`. Nothing here is scored: this draft builds and registers; the
counted run waits for the review below (PROCESS 46, 48) and for flight 2's path to be clear. **Final:** the
review (reviews/2026-11-11-simulator-targets-registration-review.md) found two blocking text fixes and nine
conditions; section 11 adopts them word for word (PROCESS 46 addendum), and the sections it names are amended in place,
each amendment marked. Git keeps the draft's history (this file was `...-registration-DRAFT.md`).

**What does not change.** No live band, age status or grade in `targets.yaml` is written by this draft, and no past
verdict is re-read. Flight 2 keeps reading the reviewed targets frozen at an earlier commit (preflight2 reads `targets.yaml` from
git at that commit). Nothing here touches E3, flight 2's primary verdict, `flight2.PINNED`, or `estimator.py`.

## 1. The two parts

1. **Age runs (step 2).** The model run at the source's age for each of the 12 off-age held-out targets whose
   source names an age the age machinery can reach (11 sources: H1's two keys share one). `age_runs.py`.
2. **The staged evidence adopted.** The staged age matches (`age_match_staged`, 19 entries: 18 held-out and
   BF1_context), the off-age replications (`replication_staged`: G2_partial, G3_pap, KPa_intuitive, TK_trap), the KP-a
   re-source (`respecification_staged`, KPa_diff), the re-derived bands (`band_task` status re-derived: AT4_r, AT5_d,
   IL1_d1, M3_right_hub, N1_low, P2-SC, P2_self_concept), the reconciled grades carried by each, the widened P1 bands
   (P1_gain_1101b's `band_widened`, David 10 Nov), and `target_uncertainty.py`'s two tiers (UNCERTAINTY-DESIGN 7 and
   7.1, approved by David 10 Nov). `target_adoption.py` builds the adopted view from the source side of `targets.yaml`
   into `out/registration/targets-2026-11-11-adoption.json`; it never writes `targets.yaml`.

## 2. The model and the switch

- **Model (amended, B1).** pf2 + V8_ADOL=1: the bundle pre-flight's candidate stack
  (`preflight2.SIM_SWITCHES` and `SIM_HARNESS`, GO on seeds 77-81) with `world.V8_ADOL = 1`, the value stack in
  adolescence mode with teacher support counted once (part 3, built 10 Nov, NOT REGISTERED in world.py, default 0
  byte-identical off). Without V8_ADOL, world.py refuses the value stack in adolescence mode (section 10). The full
  override each counted job runs is `age_runs.registered_override(c)`: `preflight2.SIM_SWITCHES`, `V8_ADOL=1`,
  `AGE_CYCLES=c`, `preflight2.SIM_HARNESS`; `age_runs.py --check` asserts that string for every cycle and every job line,
  and `REGISTERED_MODEL` against `preflight2.py`'s text. Its three stated gaps (unvalidated): LOW_W's moderation
  of the support deviation is not carried; under V8F a cohort-wide age trend in value comes only through f_adol; at
  world defaults five year tallies carry across pre-cycles (the base diagnostic only, not the model). Smoke under it
  (spent seed 0): 12 of 12 age-run targets execute and read a finite statistic.
- **Switch.** `world.AGE_CYCLES` (default 0) and `world.AGE_MS` (default 1, read only at AGE_CYCLES >= 2), in
  `constants.yaml` and `code_anchors.yaml` (age-development, span `age_precycles`). AGE_CYCLES = c makes `build()` call
  `start_adolescence` and run c two-grade cycles of school days with `new_cycle` between them (as `adolescence.py`
  does), moving the cohort to a middle school at the start of grade 7 under AGE_MS 1. The year patterns.py then reads
  starts at age 8.5 + 2c with the cohort's own history. Year tallies a harness reads as one year's counts (`rapid_n`,
  `quit_days`, `prac_days`, `help_recv_year`, `help_given_year`, `f_summer`, `su_done`) are zeroed at the start of
  that year; `new_cycle` already resets logs, help edges, weekly agentic records and the knowledge state. **Corrected
  (C2):** that list was incomplete. `w.assigned`, `w.skipped` (read by G4_skip's skip share) and `w.attr_counts`
  (read by AT1_d, AT2_r and fail_ability_share) carried across the pre-cycles; none of the 12 age-run statistics or the
  descriptive reads uses them. They are now zeroed in `age_precycles` too (it runs only at AGE_CYCLES >= 1); under V8_ADOL
  the value stack's tallies (`opt_n`, `opt_wk`, `quit_day`, `prac_day`, `rapid_d`, `v8e2_le`, `v8e2_le_n`) are zeroed as
  well. No dynamics read the three logs. Identity of this change: section 11, C2.
- **Byte-identity off.** The committed `world.py` against the edited one at AGE_CYCLES 0: a SHA-256 over every array
  and scalar field of the World and the RNG state after `build(0)` and 60 school days, identical at the defaults and
  under the pf2 stack; the negative control (AGE_CYCLES 1) differs, so the check can see a change. Script and logs:
  working copy `tgreg/ident/` (`ident.py`, `def.log`, `pf2.log`, `neg.log`).

## 3. The age rule and the twelve age runs (fixed in the prior, before any run)

A harness reads its statistic in the second half of the patterns year (days 180-360): ages 9.5 + 2c to 10.5 + 2c,
centre 10 + 2c. A target goes to the cycle whose centre is nearest its source's age midpoint; a tie goes to the
younger cycle (nearer the ages the model was calibrated at). TK_trap's midpoint is weighted to grade 8 ([sealed] of its
students). Three configurations cover all twelve.

**The clock and partial-age matches (amended, C3, C4).** The rule's clock is the source's ages as recorded in
`age_runs.AGE_SPEC`, not the model's grades. The model's `world.age()` puts grade g at ages g + 5.5 to g + 6.5 and a
harness reads only the second year of each two-grade cycle, so the read year is model grade 6 (cycle 1), 8 (cycle 2)
or 10 (cycle 3), and grades 5, 7 and 9 are never read. Every reading is therefore a partial-age match, and each carries
two flags, reported beside its reading and never making it NOT READ (`age_runs.FLAGS`):

| Target | Partial-age flag | School-timing flag |
|---|---|---|
| G2_partial, G3_pap | reads [sealed]-[sealed] (grade 6), the youngest half-year of the source's 12-14 | middle-school pupils read in an elementary setting (AGE_MS is not read at AGE_CYCLES 1) |
| IL1_d1 | source grade 7, read at model grade 6 (ages overlap [sealed]-[sealed] only) | middle-school pupils read in an elementary setting |
| AT5_d | source grade 9, read at model grade 8 (overlap [sealed]-[sealed] only) | ninth graders who have just entered high school, which the model does not have |
| B1_test | grades 6/7-12 read at grade 8 only; by AGE_SPEC's ages (midpoint [sealed]) cycle 2, by the model's grade clock (grades 6.5-12, ages 12.0-18.5, midpoint 15.25) it would be cycle 3; the rule's clock is the ages, so cycle 2 | secondary-school sources read in the model's second middle-school year |
| H1_bottom_1101b, H1_top_1101b | UK Year 10, 14-15, read at [sealed]-[sealed] (overlap [sealed]-[sealed]) | read 1-2 years after the model's school move; the UK pupils are about 3 years past theirs |
| M4_density | [sealed]-[sealed] read at [sealed]-[sealed] (overlap [sealed]-[sealed]) | Dutch secondary years 1-2: the model's first two middle-school years match roughly |
| TG_routine, Z3_increase | grade 8 (13-14) read at grade 8, [sealed]-[sealed] (overlap [sealed]-[sealed]) | US grade 8, middle school: the model's second middle-school year |
| TK_trap | grades 7-8 ([sealed] grade 8) read at grade 8 (overlap [sealed]-[sealed]) | middle school: the model's second middle-school year |
| N2_bottom | grades 10-11 (15-17) read at grade 10, [sealed]-[sealed] | high-school pupils; the model has no high school (its cohort is in its third and fourth middle-school years) |

| Target | Source age | Cycle (reading ages) | Key role (live) | Discriminating (2 Nov base, default age) |
|---|---|---|---|---|
| G2_partial | 12-14 (Baker 2004) | 1 ([sealed]-[sealed]) | report-only | yes |
| G3_pap | 12-14 | 1 | report-only | no |
| IL1_d1 | grade 7 (Rohrer 2015) | 1 | fit-band | yes |
| AT5_d | grade 9 (Yeager) | 2 ([sealed]-[sealed]) | fit-band | no |
| B1_test | grades 6/7-12 | 2 | fit-band | yes |
| H1_bottom_1101b | 14-15 (Wood & Wood 1999) | 2 | report-only | yes |
| H1_top_1101b | 14-15 | 2 | report-only | yes |
| M4_density | M [sealed] | 2 | report-only | yes |
| TG_routine | grade 8 | 2 | report-only | no |
| TK_trap | grades 7-8 | 2 | report-only | yes |
| Z3_increase | grade 8 | 2 | report-only | yes |
| N2_bottom | grades 10-11 | 3 ([sealed]-[sealed]) | report-only | no |

Same-run descriptive reads (tuned or diagnostic targets whose source age the same runs reach; reported, never scored;
amended, C5): cycle 1 G2_share, G3_value; cycle 2 H1_bottom, H1_top, M4_isolates, TG_ratio,
V8E5_effort_on_value_given_sc; cycle 3 N2_overall, V8F_TE3_effort_given_sc, Z1_answer_test, Z1_hint_test (read as their
`_unit` keys under HARNESS_1104): 11. The six DC keys (motivating case) and RE4_coef / RE4_r are dropped: they
are explore_selfconcept.py statistics, which these patterns.py jobs do not produce.

**The value stack (amended, C5).** None of the 12 statistics reads value directly; value enters each through
skipping and optional work (world.py `school_day` under V8E2), so every one inherits V8_ADOL's gaps (one-line note
beside each reading). The three descriptive reads that read value itself, G3_value, V8E5_effort_on_value_given_sc and
V8F_TE3_effort_given_sc, carry a **value-stack gap** flag: V8_ADOL does not carry LOW_W's moderation of the support
deviation, and under V8F a cohort-wide age trend reaches value only through f_adol. A flag is not NOT READ.

**No age run** (`age_runs.NO_AGE_RUN`): adult sources KPa_intuitive, LC_rho, TF_ratio (no adult mode); P10_spurt and
P10_var_ratio (data ages 4-8, below the model's [sealed] start); KPg_gap (one interview sample, ages 5-16); pooled or
unrecorded sources AT3_quit, LA_r, LA_diff, P8_pre_gain, RF1_d, G4_wa and the four IAFM keys. These keep their pooled
evidence; `age_runs.py --check` fails if an off-age held-out target is in none of AGE_SPEC, NO_AGE_RUN or a staged on-age
match.

**What an age-run reading is.** The source's own band read at the source's age; no band is converted to another age.
It is **not** counted as age-matched in the headline funnel: the age machinery itself is unvalidated
(mechanisms.yaml age-development: validation none at every level, capacity growth with no recorded source), and 
part 3 (the value stack made compatible with adolescence mode) is not done, so a value-based statistic in an age run
inherits both. The headline gains a separate line, "read at the source's age by run", and discrimination at the run's
age is not claimed (the 2 Nov ablations ran at the default age). (Amended, B1: part 3 is now built as
V8_ADOL, and is unvalidated; the value-based statistic inherits that, as section 2 says.)

## 4. The adopted evidence (target_adoption.py; source side only)

30 staged items; 26 adopted as staged, 4 HELD (not adopted by this draft; the review and David decide). **Amended
(C1): three of the four are decided and one stays held; the registered view is in section 11.**

- **IL1_d1**: its staged verdict is NO-ON-AGE-ESTIMATE, yet `age_status_when_adopted` is ON (Taylor 2008, grade 5, n 24,
  is on-age but inside the meta-analysis, so N does not lift). Held until the review accepts or rejects the on-age study.
- **KPa_diff** (the KP-a re-source, band [.20, .45] -> size [0, .11]): harness owed. patterns.py answers the school item
  constructed-response and the everyday item multiple-choice on different item sets, so the model's KPa_diff carries the
  format contrast the new band excludes. The adopting registration must give both framings the same instrument first;
  patterns.py is being edited by the process-fixes agent (patterns-empty-es1), so this draft does not touch it.
- **N2_bottom** and **P4_novice**: a decision for David each (the on-age interval contains zero; adopt as a
  no-clear-effect band at this age, or keep the pooled band and record the key as not age-supported).

Notes the review reads (not held): LF_rt's dir band task was not derivable (its clause keeps the live band); four
staged age matches restate a clause (G4_map, LC_rho, P4_expert, TG_routine: the reconciled grades stay on the old clause
ids, all hazy, so no role changes); IL1_d1's re-derived dir band is not applied because a staged age match takes
precedence in `target_uncertainty._staged_band`; BF1_context's `grades_reconciled` writes the rule in `reconciled` and
the grade in `grade`; TG_routine's live reliability range [[sealed], [sealed]] is a Spearman-Brown projection from off-age
undergraduate data, not a printed value (work queue-2026-11-10-targets section 3).

**New acceptance clauses from the adopted grades** (firm on an adequate band): AT1_d dir, G4_skip dir, NWa_r dir,
P1_gain_1101b dir, P1_share_1101b size. P1_share_1101b becomes a firm on-age key (ladder T5). **Amended (C8,
N2):** NWa_r dir and P1_share_1101b size stay fit bands, flagged, until David rules (section 11), so the registered view
has three new acceptance clauses (AT1_d dir, G4_skip dir, P1_gain_1101b dir) and P1_share_1101b is not a T4/T5 key.

### Funnel (PLAYBOOK 4.3; `target_registry.headline` on each view)

| View | held-out | counted | credited | age-matched | discriminating | test-capable |
|---|---|---|---|---|---|---|
| live | 44 | 40 | 40 | 4 | 4 (AT4_r, D1_interactivity, D1_trap, P8_pre_post) | 2 |
| as staged | 44 | 40 | 40 | 21 | 15 | 3 (AT4_r, P1_gain_1101b, P8_pre_post) |
| held items kept live | 44 | 40 | 40 | 18 | 14 (IL1_d1 out) | 3 |
| **registered (amended, section 11)** | 44 | 40 | 40 | 18 | 14 (as held kept live) | 3 (AT4_r, P1_gain_1101b, P8_pre_post) |

As staged, the 15 are AT3_beta, AT4_r, B1_test, D1_interactivity, D1_trap, G4_map, G4_skip, IL1_d1, LC_rho, LF_rt,
NWa_r, P1_gain_1101b, P4_expert, P7_level_ratio, P8_pre_post. Read at the source's age by run (separate line, section 3):
12, of which 8 discriminate at the default age.

### Target ladder (OVERVIEW 5.9; all targets / held-out)

| Rung | live | as staged | held kept live |
|---|---|---|---|
| T0 sourced | 148/44 | 148/44 | 148/44 |
| T1 estimand stated | 56/22 | 56/22 | 56/22 |
| T2 graded | 56/22 | 56/22 | 56/22 |
| T3 mapped | 54/22 | 54/22 | 54/22 |
| T4 firm | 3/3 | 4/4 | 4/4 |
| T5 on-age | 1/1 | 2/2 | 2/2 |

Registered view (amended, section 11): T0-T3 as above, T4 3/3, T5 1/1, T6 1/1 (P1_share_1101b's size stays a fit band,
C8, so it does not reach T4).
| T6 discriminating | 1/1 | 1/1 | 1/1 |

### The two tiers (UNCERTAINTY-DESIGN 7.1; `target_uncertainty.py --staged`)

Validation core: candidates AT4_r, P8_pre_post, P1_gain_1101b, G4_skip, NWa_r; **none admitted** (each needs a refitted
rival separation, out/audit/core-candidates-2026-11-10.md). As staged, four of the five are interval targets (G4_skip
stays direction: its size is contested). Everything else is descriptive: it informs calibration and the forecast and is
never cited as validation. Held-out forms live: 1 interval, 40 direction, 1 contested, 2 not-scored; as staged: 17
interval, 24 direction, 1 contested, 2 not-scored.

## 5. Seeds

- Smoke: spent seed 0 only (holdout.yaml range 0-31, spent). It shows that each age run executes and carries its
  target's statistic as a finite number; no value is printed, written or read (`age_runs.py --smoke`).
- Counted: **102, 103, 104, 105, 106** (holdout.yaml's free range from 102: 92-96 spent by the wide-box confirmation,
  97-101 reserved for the benchmark under). **Reserved (amended, C9):** holdout.yaml's row
  `102-106 reserved` (ref) is added in the commit that makes this registration final, before any job is queued;
  free from 107. No output on them exists (the review's search). `age_runs.COUNTED_SEEDS` names them, and
  `age_runs.py --smoke <dir>` on the counted run requires all five seeds per cycle (a missing seed fails the target).
- One run per (cycle, seed): 3 x 5 = 15 patterns.py runs (about 15-20 core-minutes each), local or rented (`rent.py`).

## 6. Pass rules and verdict strings (stated before any run)

Per age-run target (12), on its cycle's runs over seeds 102-106:
- **reading**: the pooled mean and the five per-seed values of its statistic; the per-seed SD as Monte Carlo error.
- **band verdict**: IN BAND when the pooled mean lies in the band below (amended, B2; `age_runs.AGE_BAND`) and
  at least 4 of 5 seeds do; OUT OF BAND otherwise; for a sign-type key (TK_trap) the sign rule (sign held on at least 4 of 5). An ordering key (H1) also
  reports top > bottom on the pooled means and on at least 4 of 5 seeds. NOT READ if the statistic is absent or not
  finite on any seed.
- **what it may decide**: nothing is counted. No age-run key is an acceptance key (table, section 3): fit-band keys
  (IL1_d1, AT5_d, B1_test) are reported as fit rows, report-only keys print their counterfactual (PLAYBOOK 4.4). No
  past verdict and no calibration is re-read from them. (Amended, C1: in the registered view IL1_d1's clauses
  are all report-only, and B1_test's dir is a fit band, its size report-only; AT5_d stays fit-band. Rows follow the
  registered view's roles; still nothing is counted.)
- **uncertainty**: `target_uncertainty.implausibility` against the source band at the source's age, read as a 95%
  interval widened over any declared reliability range; reported beside the band verdict, cut 3, never deciding.
  **Amended (C6):** the record is `target_uncertainty.record(key, entry with its AGE_BAND band, staged=False)`
  (`age_runs.readout_record`): the live record, with AT5_d's band replaced by its re-derived one. For all twelve, being
  off-age held-out keys, that record is **direction-only** (UNCERTAINTY 7.2): implausibility is 0 (sign kept) or
  infinity (sign broken), reported as "direction-only", not as an interval; `age_runs.py --check` fails if any of the
  twelve records is not direction-only. The per-seed SD does **not** enter `model_var` (`model_var = 0`,
  `age_runs.MODEL_VAR`); it is reported beside the readout as Monte Carlo error (for a direction-only record it could not
  change the readout).
- **failed seed (amended, C6)**: a counted job that fails partway (an exception, a kill, a missing or non-finite
  output) is rerun once from the start on the same seed with the same code and override (the run is deterministic, so
  the rerun cannot select a value). If it fails again, the string is `AGE RUNS NOT READ (cycle <c>, seed <s>: <reason>)`.
  No seed is substituted and no partial output is read.
- **flags**: each reading carries its partial-age and school-timing flags (section 3), the value note, and for the
  three value descriptive reads the value-stack gap flag; flags never make a reading NOT READ.

**The band each verdict reads (amended, B2).** The original source's band at the source's age, never a band
adopted from on-age evidence at another age; the [[sealed], [sealed]] reliability range stays with TG_routine's live band (C7).

| Target | Band read | View | Source of the band | Clause |
|---|---|---|---|---|
| G2_partial | [[sealed], [sealed]] | live | Baker, Corbett, Koedinger & Wagner 2004 ([sealed] CI of the partial r) | size |
| G3_pap | [[sealed], [sealed]] | live | Baker et al. 2008 | no-effect |
| IL1_d1 | [[sealed], [sealed]] | live | Rohrer, Dedrick & Stershic 2015, with Brunmair & Richter 2019 | size |
| AT5_d | [[sealed], [sealed]] | re-derived | Sisk et al. 2018 MA2, d [sealed] [[sealed], [sealed]]: the same source as the live [-0.02, 0.15], re-read (band task re-derived 5 Nov, applies from this registration) | size (one band serves dir and size) |
| B1_test | [[sealed], [sealed]] | live | Korpershoek et al. 2020, secondary education (not Seol & Jung 2013's [0.20, 0.43], Korean grade 5, about age 10) | size |
| H1_bottom_1101b | [[sealed], [sealed]] | live | Wood & Wood 1999 | size (and the ordering rule) |
| H1_top_1101b | [[sealed], [sealed]] | live | Wood & Wood 1999 | size (and the ordering rule) |
| M4_density | [[sealed], [sealed]] | live | van Rijsewijk et al. 2018 | size |
| TG_routine | [[sealed], [sealed]] | live | Schwartz, Chase, Oppezzo & Chin 2011, grade 8 (not Ashman et al. 2020's [-0.33, -0.08], Year 5, about age 10) | no-effect |
| TK_trap | (0, inf) | live | Sadler et al. 2013 | dir (the sign rule) |
| Z3_increase | [[sealed], [sealed]] | live | Feng, Heffernan & Koedinger 2009 | size |
| N2_bottom | [[sealed], inf) | live | Bursztyn & Jensen 2015 (the pooled band, kept by) | dir |

`age_runs.py --check` holds each band against targets.yaml (live: the entry's band; re-derived: the clause's band
task) and each clause against the entry's clauses.

The counted run ends with ONE string:
- `AGE RUNS READ (<k> of 12 in band at the source's age; <r> not read; adoption: <a> adopted, <h> held)`
- `AGE RUNS NOT READ (<reason>)` if a configuration fails on any counted seed, or the switch's identity check fails
  on the counted code.

The adopted view applies at that run only for items not held; held items keep their live state until decided.
**Amended (B2, C1):** the age-run verdicts read the bands in the table above, not the adopted view; the adopted
view that applies is the registered view (section 11), and its decisions all predate the counted run.

## 7. What the draft's own run (smoke, spent seed 0) must show

All three configurations execute and every one of the 12 statistics (and the descriptive reads) is present and finite.
The verdict of this worker run: `REGISTRATION DRAFTED (...)` if so and nothing is held; `REGISTRATION DRAFTED WITH
GAPS (<list>)` if any age run fails or any staged item is held; `STOPPED (<reason>)` if the switch is not byte-identical
off or a registry check fails. With 4 items held, this run's best outcome is WITH GAPS.

## 8. What the cross-family review must check (PROCESS 46 and 48; one reviewer of a different model family)

1. The age rule and each cycle assignment against the source ages (section 3); whether a nearest-centre rule with a
   younger tie-break is defensible for B1_test (grades 6/7-12) and G2_partial/G3_pap (12-14 ties).
2. The switch: byte-identity off (rerun `ident.py`), the completeness of the year-tally reset (any tally a harness reads
   as one year's count that `age_precycles` misses), and the middle-school timing (grade 7 in the model; UK and Dutch
   sources change school at 11-12).
3. The model stack: pf2 (the bundle pre-flight candidate) rather than the world defaults plus HARNESS_1101/1101B
   (STATUS.md's former base, used by rival_coupling_cc.py).
4. The value stack under adolescence mode (part 3 not done): which value-based statistics among the 12 and the
   descriptive reads should be NOT READ until it is. (Amended, B1: part 3 is built as V8_ADOL, and
   is the registered model; the review's answer, C5, is flags, not NOT READ: section 3.)
5. The decision not to count age-run readings as age-matched (section 3).
[sealed] The four held items (section 4) and the five new acceptance clauses; P1_share_1101b's move to a firm on-age key.
[sealed] P1_gain_1101b's widened band rule (estimate +- max(stratum half-width, between-corpus SD)), and TG_routine's
   projected reliability range.
8. That `target_adoption.py` reads only the source side and its adopted view matches `targets.yaml`'s staged blocks
   (`--check`), and that the funnel lines equal `target_registry.py --summary`'s staged line.
9. Seeds 102-106 are free and unread at the time of the review.

## 9. Files

`world.py` (AGE_CYCLES, AGE_MS, `age_precycles`), `constants.yaml` (two entries; lines re-synced), `code_anchors.yaml`
(age-development span), `age_runs.py`, `target_adoption.py`, `out/registration/targets-2026-11-11-adoption.json`,
`out/ledger/prior-targets-registration.json`, this file.

## 10. Smoke result (spent seed 0; added after the run; sections 1-9 unchanged until section 11's amendment)

**Amended (B1).** What follows is the draft's smoke under pf2 alone, before. The registered model is pf2 +
V8_ADOL=1, under which smoke on spent seed 0 has **12 of 12** age-run targets executing and reading a finite
statistic and 11 of the 19 descriptive reads then listed reading one (the eight not produced are the DC and RE4 keys,
now dropped: 11 of 11). The "0 of 12" below is the pre-state and does not describe the registered model.

Record: `out/registration/targets-2026-11-11-smoke.json` (presence and finiteness only; no value read).

- **Under the model (pf2 stack): 0 of 12 age runs execute.** All three configurations stop in the first week of the
  first pre-cycle, in `world.value_update`: `ValueError: V8E with adolescence counts support twice (TV_W): out of scope`.
  This is world.py's own refusal of the V8E / V8E2 value stack with adolescence on, i.e. part 3 (the value stack
  made compatible with adolescence mode) not done. It is reported, not routed around: no guard was edited.
- **Diagnostic, world.py defaults (`age_runs.py --stack base`; never stands in for the model): 12 of 12 execute and read
  their statistic** as a finite number in all three configurations, and 11 of the 19 descriptive reads do (corrected,
  C5: the draft said 13; its own smoke record reads 11). The six DC
  keys and RE4_coef / RE4_r are not patterns.py statistics (they come from explore_selfconcept.py), so the age-run jobs
  as built do not produce them: a gap in the descriptive reads, not in the twelve.
- So the refusal is the only thing found between the age machinery and its statistics under the model. The counted
  run in section 6 cannot run as registered until either (a) part 3 is built (the V8E2 / V8F value updates made
  compatible with weekly_adolescence's teacher-support term, a model change with its own registration), or (b) David
  or the review chooses a different stack for the age runs. This draft recommends (a); (b) would test a model that is
  not the one in force.
- Verdict of this worker run: **REGISTRATION DRAFTED WITH GAPS** (age runs blocked under the model by the V8E-with-
  adolescence refusal; 4 staged items held: IL1_d1, KPa_diff, N2_bottom, P4_novice; DC and RE4 descriptive reads need
  explore_selfconcept age jobs).

## 11. Amendment adopting the review, 11 Nov 2026

**Plan, committed before any edit** (one line per item; the review's conditions are taken word for word, PROCESS 46
addendum):
- B1: sections 2, 3, 8.4 and 10 name the counted model as pf2 + V8_ADOL=1; `age_runs.py --check` asserts the
  full override string per cycle against a registered literal.
- B2: a table of all 12 age-run targets, each with the band its verdict reads, that band's source and its clause:
  B1_test and TG_routine read their original source band, AT5_d reads its re-derived band (same source); section 6
  refers to the table.
- C1: IL1_d1's ON status rejected, its blind grades adopted alone; KPa_diff kept held, with the reason; the firewall
  sentence; `target_adoption.py` gains the registered view (and the choices below applied).
- C2: section 2's year-tally sentence corrected; `w.assigned`, `w.skipped`, `w.attr_counts` zeroed in
  `age_precycles` (runs only at AGE_CYCLES >= 1), identity off rerun.
- C3, C4: one partial-age flag and one school-timing flag per target in section 3 and in `age_runs.py`; the clock the
  rule uses stated (B1_test).
- C5: value-gap flags on G3_value, V8E5_effort_on_value_given_sc, V8F_TE3_effort_given_sc and a note on the 12; the DC
  and RE4 keys dropped from `DESCRIPTIVE`; section 10's count corrected to 11 of 19.
- C6: the uncertainty readout per key named (record view, model_var), direction-only readouts called that; a
  failed-seed rule.
- C7: the adopted TG_routine entry takes the restated clause and no reliability range; [[sealed], [sealed]] stays with the live
  band the age run reads.
- C8: P1_share_1101b's size stays a fit band unless David confirms the widened rule before this amendment is committed.
- C9: 102-106 reserved in holdout.yaml in the final commit; `--smoke` requires all five seeds per cycle.
- N2 (NWa_r): its dir clause stays a fit band, flagged, until David rules on the fallback.
- Headline: the funnel under and these choices; the file renamed without -DRAFT in the final commit; the review
  calc folder's LLM cache ignored.

**What was adopted, item by item** (the condition's own words, then the change; code in `age_runs.py`,
`target_adoption.py`, `world.py`, `holdout.yaml`).

- **B1** ("sections 2, 3, 8.4 and 10 name the model as pf2 + V8_ADOL=1 with its three stated gaps and the
  12-of-12 smoke; `--check` asserts the full override string per cycle"). Sections 2, 3, 8.4 and 10 amended in place.
  `age_runs.REGISTERED_MODEL` is the literal pf2 + `V8_ADOL=1`; `--check` fails unless it equals
  `preflight2.SIM_SWITCHES + ",V8_ADOL=1"`, and unless every cycle's `override()` and every job line equal
  `registered_override(c)` (pf2, V8_ADOL=1, AGE_CYCLES=c, pf2 harness). Mutation-tested: setting REGISTERED_MODEL back
  to the pf2 string alone gives seven problems.
- **B2** ("a per-target column in section 6 naming the band (value and view) each of the 12 verdicts and their
  uncertainty readouts read"). Section 6's table and `age_runs.AGE_BAND`: B1_test and TG_routine read their original
  source band ([0.05, 0.30], Korpershoek 2020; [[sealed], [sealed]], Schwartz 2011), not the adopted age-10 bands; AT5_d reads
  its re-derived band [0.02, 0.14] (Sisk MA2: the same source as its live band, re-read, so it is the source's band at
  the source's age; the choice the review left open). `--check` holds each band and clause against targets.yaml.
- **C1** ("decide IL1_d1 and KPa_diff before any counted job (or exclude them from the counted outputs until decided),
  and add a sentence that the age-run readings of held-out keys may not inform any change to V8_ADOL, AGE_CYCLES /
  AGE_MS, an age-dependent constant, or a band, grade or age-status decision, with the counted outputs kept outside
  `out/` paths any calibration reads"):
  - **IL1_d1: ON rejected** (as the review recommends: its own record reads NO-ON-AGE-ESTIMATE, and Taylor 2008 is
    inside the meta-analysis and from Rohrer's lab, so N does not lift). Its live band [0.20, 0.70] and age status OFF
    stay. Its fresh blind reconciled grades are adopted separately: dir firm -> hazy, size soft -> hazy, interaction
    hazy, all report-only, so the live dir acceptance clause is no longer in force in the registered view. Its
    re-derived dir band [0.07, 0.77] (review N3) is not applied: the band stays live with the age status.
  - **KPa_diff: kept HELD.** Reason: the same-instrument fix is a harness change (both framings on one instrument,
    the everyday read moved to its own branch so that KPa_intuitive and every other statistic stay byte-identical),
    which is a mechanism of its own under the PROCESS 46 addendum and would need its own review; KPa_diff has no age
    run and no counted read in this registration, so holding it costs the age runs nothing. Its live state (band
    [0.20, 0.45], grades) stays; the re-sourced band [0.00, 0.11] waits for that fix. Its value in the age-run outputs
    (patterns.py writes every statistic) is not read, reported or used, and the fix may not consult it (the firewall below, applied to this key too).
  - **N2_bottom, P4_novice** (David 11 Nov): pooled bands kept, recorded not age-supported
    (`age_supported: false` in the registered view), off the held list. left P4_novice's blind reconciled grades
    open (review); this amendment adopts them as C1 adopts IL1_d1's (dir soft -> hazy, interaction soft -> hazy:
    fit-band -> report-only). N2_bottom's is hazy either way.
  - **Firewall.** The age-run readings of held-out keys (and any other held-out statistic the counted outputs carry)
    may not inform any change to V8_ADOL, AGE_CYCLES / AGE_MS, an age-dependent constant, or a band, grade or
    age-status decision. The counted outputs are written to a directory outside `out/` (`age_runs.py --jobs --out
    <dir>` moves each file out of `out/` as soon as patterns.py writes it), and no calibration reads that directory.
    The tuned descriptive reads share those files; they are reported, never scored, and no calibration reads them
    from these outputs either.
- **C2** ("correct section 2's sentence and either zero the three arrays in `age_precycles` (a code change needing its
  own identity check) or mark those statistics cumulative under AGE_CYCLES"). Section 2 corrected; `w.assigned`,
  `w.skipped`, `w.attr_counts` zeroed in `age_precycles` (world.py; it runs only at AGE_CYCLES >= 1). Identity
  (`reviews/tgreg-amend-calc/`: the review's whole-state hash with an exclusion option, `ident-log.txt`): defaults, pf2,
  and pf2 + V8_ADOL=1 at AGE_CYCLES 0, 60 days, amended against the pre-amendment world.py: IDENTICAL (hashes equal to
  the review's T1 and T2); the counted configuration (pf2 + V8_ADOL=1 + AGE_CYCLES=1), 5 days, every field: DIFFERENT
  (the three logs; the old side's hash is the review's DET hash), and every field but those three: IDENTICAL. So the
  change reaches only the three logs, which none of the 12 or the 11 descriptive reads uses.
- **C3** ("say in section 3 that each reading is a partial-age match and name the overlap per target; read B1_test at
  both cycles 2 and 3 (one counted, one descriptive, said which before the run), or state the clock the rule uses").
  Section 3's flag table and `age_runs.FLAGS`; the clock is stated (the source's ages in AGE_SPEC), so B1_test stays
  at cycle 2, flagged that the grade clock would give cycle 3.
- **C4** ("one flag per target in section 3, reported beside each reading; not NOT READ"). Section 3's table.
- **C5** ("a 'value-stack gap' flag on those three and a one-line note on the 12; no NOT READ ... remove them from
  `DESCRIPTIVE` or declare them not produced; and section 10's '13 of the 19 descriptive reads' is 11 of 19").
  Section 3; `age_runs.VALUE_GAP`, `VALUE_NOTE_12`; the DC and RE4 keys removed from `DESCRIPTIVE` (11 descriptive
  reads; `--check` fails if one returns); section 10 reads 11 of 19.
- **C6** ("name the record view and the variance input per key, call direction-only readouts that, and state the
  rerun rule"). Section 6: the live record on the AGE_BAND band, direction-only for all twelve (checked), `model_var`
  0, the per-seed SD reported as Monte Carlo error; the failed-seed rule (one rerun on the same seed, then AGE RUNS NOT
  READ).
- **C7** ("the adopted TG_routine entry takes Ashman's reliability (unspecified, or a class default) and the restated
  clause; the [.59, [sealed]] range stays with the live band the age run reads"). In the registered view TG_routine's
  no-effect clause is restated (not in force) and the restated clause (dir, age 8-11, Ashman et al. 2020, [-0.33,
  -0.08], hazy, report-only) is in force, with Ashman's reliability unspecified, so no widening: its uncertainty
  record is the interval [-0.33, -0.08] unwidened (it was [-0.4296, -0.08]). The age run reads the live band with its
  range ([-0.104, 0.104] widened). `target_adoption.py --check` fails if the registered view widens Ashman's band.
- **C8** ("David confirms the rule knowing the coverage, or P1_share size stays a fit band until a
  prediction-interval form ... is adopted"). David has not confirmed it at this commit: **P1_share_1101b size stays a
  fit band** (`target_adoption.ROLE_CAP`; its grade stays firm, the role is capped, flagged). P1_gain_1101b's size is a
  fit band already and its dir acceptance clause holds at any width. The minor record mismatch (P1_share `printed`
  "1.000 [0.989, 1.010]" against `bands_as_printed` [0.988, 1.01]) is left in targets.yaml, which this registration
  does not write; neither enters the adopted band [0.96, 1.04] or any counted read.
- **C9** ("Reserve 102-106 in holdout.yaml in the commit that makes the registration final, before any job is queued
  ...; `--smoke` on the counted run requires all five seeds per cycle; `--check` per B1"). holdout.yaml: 102-106
  reserved (ref), free from 107; `shared/holdout.py --check` passes. `age_runs.smoke` takes the seeds
  (default `COUNTED_SEEDS`) and fails a target whose cycle lacks any of them. Checked on the smoke outputs
  (spent seed 0; presence only): `--seeds 0` 12 of 12, the default 0 of 12 (no counted output exists).
- **N2, NWa_r** ("whether the fallback should admit an acceptance clause is for David"). Until David says otherwise,
  NWa_r dir does not become an acceptance clause on the fallback alone: it stays a fit band, flagged (`ROLE_CAP`). Its
  age status ON and its place in the funnel stay (the age-match rule was applied as registered).
- **N1.** `target_adoption.py`'s docstring now says what it reads besides targets.yaml (out/discrimination.json through
  the headline, out/harm-reference.json's Monte Carlo SDs through target_uncertainty; no value compared with a band).

**The registered view** (`target_adoption.registered`, in `out/registration/targets-2026-11-11-adoption.json` under
`registered`; source side only). Of the 30 staged items, 26 adopted as staged, 3 decided (IL1_d1, N2_bottom, P4_novice:
grades only, live band and age status), 1 held (KPa_diff). Acceptance clauses: new AT1_d dir, G4_skip dir,
P1_gain_1101b dir (NWa_r dir and P1_share_1101b size capped); no longer in force as acceptance, by the adopted blind
grades, B1_test dir, BF1_context dir, G4_map dir, IL1_d1 dir. Held-out uncertainty forms: 14 interval, 27 direction,
1 contested, 2 not-scored (the as-staged 17 / 24 less IL1_d1, N2_bottom and P4_novice); core candidates still none
admitted.

**Headline funnel (and these choices; PLAYBOOK 4.3).** 44 held-out -> 40 counted -> 40 credited -> **18
age-matched -> 14 discriminating** (AT3_beta, AT4_r, B1_test, D1_interactivity, D1_trap, G4_map, G4_skip, LC_rho, LF_rt,
NWa_r, P1_gain_1101b, P4_expert, P7_level_ratio, P8_pre_post); test-capable 3 (AT4_r, P1_gain_1101b, P8_pre_post);
ladder held-out T4 3/3, T5 1/1, T6 1/[sealed] This equals the review's 18 -> 14 (IL1_d1 rejected ON and KPa_diff held do not
move it); T4 / T5 are one lower than the review's 4/4, 2/2 because C8 keeps P1_share_1101b's size a fit band. Read at
the source's age by run (separate line, not counted as age-matched): 12, of which 8 discriminate at the default age.

**Verdict of this amendment:** REGISTRATION FINAL. The counted age runs (3 cycles x seeds 102-106, section 6) may start
once flight 2's path is clear; this file is not edited after that, except to add the counted result below a
new heading.
