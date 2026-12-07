# G1 realism fix 1: practice-log time structure

**Asked** (G1): the G1a check found the simulator's practice logs have the wrong time structure for
E3 and the rival benchmark: sessions of 1 row (real 49-59), within-hour repeats .08 (real .86-.94), same-day returns .41
(real .02-.04), 2,180 sessions per learner (real 8-21). Fix it with default-off switches, byte-identical when off, and
re-read realism with the same tool. GAP_STEP, GAP_DOSE and GAP_OBS_* untouched.

**Verdict:** `PARTIAL (session_median_rows 17.67/16/16.33 against [47.98, 60]; gap_share_lt1h 0.9577/0.9562/0.9578
against [0.8601, 0.9374]; same_day_share_of_returns 0.002204/0.001834/0.002499 against [0.01365, 0.0428])`.
The registered switched-on world (`fix1`) has 11 of 20 judged fingerprints inside (up from 8; slip_rare_minus_frequent
is not judged, undefined without rare items). sessions_per_learner_median is inside. Off, the code is byte-identical
(T1, 6 of 6). **Why the three stay out:** the world's quitting rule. `quit_chance` ends a learner's practice in a domain
for the day after a failure, at a rate written for 2-6 attempts a domain-day (Q0 -4, Q_RUN +.5 a consecutive error).
In a 50-row sitting it ends 86% of sittings early. Sittings then run 16-18 rows. A same-day second sitting is never
reached once the first one quits, so 2+ sitting days are .003 against the .029 set. With sittings that short and few
KCs, cross-sitting returns are rare, so within-hour repeats sit at .957, above every corpus.

Two report-only arms (Amendment 2, spent seed 0) show the schedule can reach the real structure without touching the
learning rules:
- `fix1_alldom`: a sitting covers the four taught domains, and quitting ends a block, not the sitting. It brings
  session length (48-51) and within-hour repeats (.886) inside, with 12 of 20 fingerprints inside. Same-day returns
  .008 are still out, because quitting still cancels the second sitting.
- `fix1_noquit`: quitting off, the P8 setting. It brings session length (49-51) and same-day returns (.016-.017)
  inside, with 15 of 20 inside. Within-hour repeats .97 are out.

No switch set has all four target fingerprints inside.

## Record

| step | file | commit |
|---|---|---|
| design (docstring) and prior | `fix1.py`, `../out/ledger/prior-realism-fix1.json` | |
| bootstrap fix (realism.py Amendment 2), before the comparison | `realism.py` | |
| switches, tests, setter statistics, fits, code check, amended real fingerprints | `../world.py`, `../estimator.py`, `../constants.yaml`, `fix1.py`, `../traces/realism_fix1_tests.py`, `out/fix1-setstats.json`, `out/fix1-fit.json`, `out/fix1-fit-alldom.json`, `out/fix1-tests.txt`, `out/fix1-codecheck.json`, `out/real-v2.json` | |
| comparison, arms, verdict | `out/result-fix1.json`, this file | this commit |
| Amendment 3, log compaction, code-check round 5 (re-applied after the 13 Nov container restart) | `fix1.py`, `../world.py`, tests | |
| knock-on on held-out targets (report only, N 500) | `out/fix1-knockon.json` | this commit |

Amendments, each written before the statistic it changed was read: (1) the setter statistics' day boundary, which sat
inside each corpus's active hours, so each clock is shifted to its quietest hour; (2) the length fit's stopping rule,
the two report-only arms, report-only arms on seed 0, and the sitting index used for timestamps. Both are in the
`fix1.py` docstring.

## Design (`../world.py`, default 0, byte-identical off, own streams [seed, 7920-7923])

- **SIT_TIME** (switch a). `world.logs()` adds `sec`, the time of day of each row, and `estimator.observe` uses it in
  place of the .95-day spread. A learner-day's rows form a sitting, or each recorded sitting under SIT_SCHED. The
  first sitting starts uniformly within a window; a second starts after a lognormal break. Rows inside a sitting are
  lognormal seconds apart.
- **SIT_SCHED** (switch b). Each learner has a practice-day probability (logit-normal) and a typical sitting length
  (lognormal). Each school day a learner sits or not, possibly sits a second time in the same domain, in one domain
  chosen uniformly. A sitting's rows are lambda x m x exp(within-learner noise), where m is the world's own count that
  day over its mean, so the mastery policy, skipping, optional practice and goals keep their effect on dose. Effort
  falls STAMINA/10 a row within a sitting; the old rate of .05 a slot would push answers to rapid guessing by row 36.
- **SIT_MASS** (switch c). The previous slot's KC is kept with probability 1 - 1/SIT_RUN.
- **SIT_DOMS** (Amendment 2, report-only). The number of taught domains one sitting covers: 1 or 4.

| constant | value | set on | statistic | check corpora |
|---|---|---|---|---|
| SIT_GAP_MED, SIT_GAP_LSD | 5.0 s, 1.374 | bridge06 | within-session gap between consecutive rows | half A 9 s / 1.315; assist17 12 s / 1.336 |
| SIT_START_LO, _HI | 6.42, 12.65 h | bridge06 | 10th / 90th percentile of first-session start (shifted clock) | half A 5.54 / 14.07; assist17 9.05 / 14.13 |
| SIT_P2 | .029 | assist17 | share of learner-days with 2+ sessions | bridge06 .044; half A .038 |
| SIT_BREAK_MED, _LSD | 2,679 s, .873 | assist17 | same-day gap between sessions | bridge06 5,227 / .907; half A 4,064 / .832 |
| SIT_P_MED | .0918 | bridge06 | fitted to 17 sessions per learner (spent seed 0) | half A 21, assist17 8 (range rule only) |
| SIT_P_LSD | .62 | bridge06 | robust SD of log sessions per learner, less the binomial part | half A .711; assist17 .373 |
| SIT_LEN_MED | 193.1 | assist17 | median session 52 rows: **not converged** (14 rows at 52, 17 at 193.1; the next step passed SIT_LEN_MAX) | bridge06 59, half A 49 |
| SIT_LEN_LSD, _WSD | .549, .826 | assist17 | between- and within-learner SD of log session length | bridge06 .508 / 1.095; half A .655 / 1.012 |
| SIT_LEN_MAX | 287 | assist17 | 99th percentile of session length | bridge06 350; half A 286 |
| SIT_RUN | 1.215 | half A | mean run of rows on one KC combination within a session | bridge06 1.474; assist17 3.511 |
| SIT_LEN_MED (alldom arm) | 100.7 | assist17 | the same fit with SIT_DOMS 4: converged, 51 rows | — |

On the check corpora: the realised sitting statistics land on their setters by construction. The realised within-session
gap is 5.0 s, the break 2,400-2,800 s and 2+ sitting days .003; this last one misses its setter .029 because quitting
cancels second sittings. `fix1`'s target fingerprints sit inside **no** check corpus's own CI. Session length 16-18 is
against bridge06 [57, 60] and half A [48, 52]. Sessions per learner 16-17 is against half A [19, 22] and assist17
[7, 8]. Only the three-corpus range holds them. **SIT_MASS moves runs away from its setter:** the simulator's natural
run is already 2.35 rows (sit_ab), above both KDD corpora (1.2-1.5). Keeping the KC adds persistence, giving 2.9.
Massing as designed should stay off.

## Tests (`../traces/realism_fix1_tests.py`; `out/fix1-tests.txt`; 22 of 22 pass)

- **T1 off identity.** sha256 over every World field equals origin/main's world.py at N 500 seeds 0 and 1 with
  discussion, the patterns flags (HARNESS_1101, 1101B), the c2 stack, and N 1500 seed 0 (200 days). `observe` on a default log equals the
  old observe column for column.
- **T2 each switch.**
  - SIT_TIME alone leaves the world byte-identical and changes only observe's t. Within a sitting, rows are 1-1799 s
    apart, in time order. No row passes midnight. The share of breaks cut below 31 min is 0.
  - SIT_SCHED and SIT_MASS each change the world.
  - SIT_DOMS 4 keeps time order within a sitting, and its sittings span domains.
- **T3 isolation, showing the learning rules are unchanged:**
  - (i) SIT_* and the sit_/mass_ fields are read only in school_day, init_sittings, sit_mass, sitting_seconds, logs,
    build and attempt's log line.
  - (ii) attempt() on twin branches, on and off, gives identical answers and identical state, except the switches' own
    fields and log["sit"].
  - (iii) every other world.py function has an identical AST; estimator.py differs only in observe; module statements
    differ only in SIT_* assignments.

## Cross-family code check (`out/fix1-codecheck.json`; openai/gpt-6-sol via shared/llm.py, blind excerpts, $0.27)

Five rounds:

1. Two blocking findings, both fixed:
   - Rows a branch logs after the second sitting were timed inside the first.
   - A break could push a sitting past midnight.
2. Two blocking findings, both fixed:
   - opt_n and opt_wk counted the optional draw, not the optional slots actually scheduled.
   - A long sitting could still pass midnight; it is now compressed in order into the day.
3. One blocking finding, documented: the cap can cut a break below 31 minutes. The tests count it: 0 in the test world.
4. One blocking finding, accepted as designed: under SIT_DOMS 4, timestamps follow (sitting, log order). On days with a
   second sitting (2-3%), the world simulates sitting 1 of a domain before sitting 0 of the next domain, while the
   timestamps say otherwise. This affects only the report-only alldom arm. The registered fix1 runs one domain a day,
   so its log order equals time order (tested).

5. The log compaction alone: the two alldom-only properties again (the effort slope restarts at each subject block, and
   the order across sittings). Both are accepted for the report-only arm.

The default-off identity was confirmed in rounds 3 and 4. The compaction is memory only: logs() and every other World
field are identical to (a tested check).

## Fingerprints (spent seeds 0-2, mean per shape bridge06 / half A / assist17; real range from `out/real-v2.json`)

| fingerprint | default | in? | fix1 | in? | real range |
|---|---|---|---|---|---|
| item_share_lt10 | 0/0/0 | out | 0/0/0 | out | [.191, .956] |
| rows_share_items_lt30 | 0/0/0 | out | 0/0/0 | out | [.0068, .603] |
| learner_median_rows | 2246/2217/2230 | out | 484/441/453 | **in** | [417, 1442] |
| gap_share_lt1h | .079/.077/.080 | out | .958/.956/.958 | out (above) | [.860, .937] |
| gap_share_1to7d | .262/.263/.263 | out | .0070/.0073/.0069 | **in** | [.0027, .068] |
| gap_share_ge7d | .038/.039/.039 | in | .034/.036/.034 | in | [.014, .062] |
| session_median_rows | 1/1/1 | out | 17.7/16/16.3 | out | [48, 60] |
| sessions_per_learner_median | 2197/2171/2179 | out | 16.7/16.7/16 | **in** | [7, 22] |
| p_correct_opp0 | .331/.325/.329 | out | .303/.301/.296 | out | [.398, .655] |
| curve_rise | .064/.069/.065 | in | .112/.115/.119 | in | [-.058, .188] |
| slip_after_run3 | .244/.243/.239 | in | .175/.176/.173 | in | [.082, .362] |
| hint_share | .159/.161/.160 | in | .121/.117/.119 | in | [.041, .496] |
| multi_skill_share | .228/.228/.228 | in | .205/.201/.202 | in | [.0064, .471] |
| drop_1to7d | -.147/-.144/-.140 | in | -.139/-.138/-.138 | in | [-.150, .029] |
| drop_ge7d | -.291/-.288/-.292 | out | -.159/-.157/-.157 | **in** | [-.178, .064] |
| same_day_share_of_returns | .416/.413/.414 | out | .0022/.0018/.0025 | out (below) | [.0137, .0428] |
| slip_rare_minus_frequent | undefined | n/j | undefined | n/j | [-.055, .056] |
| freq_difficulty_gradient | .032/.059/.076 | in | .153/.191/.180 | **out** | [-.354, .121] |
| learner_kc_median_rows | 94/93/93 | out | 15/14/14 | out | [3, 10] |
| drop_next_after_return | -.012/-.011/-.004 | in | .022/.017/.028 | in | [-.049, .040] |
| learner_rows_p10 | 1899/1904/1896 | out | 108/110/108 | out (just) | [119, 509] |

Default 8 of 20 judged; fix1 11 of 20. Gained: learner_median_rows, gap_share_1to7d, sessions_per_learner_median and
drop_ge7d. Lost: freq_difficulty_gradient, because fewer rows per item make frequent items look easier. With the
Amendment 2 bootstrap the default world still reads 8 of 20. The item-share intervals now contain their point values.
freq_difficulty_gradient's bridge06 point (.129) still lies above its interval [.081, .121]. That is a smaller,
remaining bias of the logit of resampled counts, and it is noted rather than fixed again.

## Report-only arms (k inside of the judged; the four target fingerprints)

| arm | seeds | k | session | sessions/learner | within-hour | same-day |
|---|---|---|---|---|---|---|
| default | 0-2 | 8/20 | 1 | 2,180 | .08 | .41 |
| sit_time (a alone) | 0-2 | 7/20 | 12 | 180 | .46 | 0 |
| sit_ab (a + b) | 0 | 11/20 | 14-17 | 16-17 | .955 | .003 |
| **fix1** (a + b + c) | 0-2 | **11/20** | 16-18 | 16-17 (in) | .957 | .002 |
| fix1_sparse (+ SPARSE_ITEMS) | 0 | 14/21 | 16-20 | 16-17 (in) | .959 | .003 |
| fix1_noquit (Q0 -50, lambda 52) | 0 | 15/20 | 49-51 (in) | 17 (in) | .972 | .016 (in) |
| fix1_alldom (SIT_DOMS 4, lambda 100.7) | 0 | 12/20 | 48-51 (in) | 17 (in) | .886 (in) | .008 |

- **fix1_sparse** brings the item fingerprints inside. Item share is .71-.87, rows on items under 30 is .22-.31, and
  slip_rare is judged and inside (+.016 to +.021). This is the rehearsal-bank direction named.
- **fix1_alldom** puts gap_share_ge7d out, just above the range (.063-.065 against .062). drop_next_after_return goes
  out too (+.07).
- **fix1_noquit** shows the drop contrasts fall toward 0: drop_1to7d is -.03 to -.05 and drop_ge7d -.05.

## What it means

- **For E3 trial 4's long-gap diagnosis.** In every switched world the gap mix is no longer inverted.
  Within-hour repeats are .89-.97, 1-7 d returns .004-.04 and same-day returns .002-.017, against .08 / .26 / .41
  before. LG2's "51% same-day" was the observe() spread; under SIT_TIME a day's rows form one sitting, so no same-day
  returns arise unless a second sitting is scheduled. The long-gap contrast drop_ge7d falls from -.29 to -.16 and is
  now inside. It falls to -.05 without quitting. Much of the old -.29 came from sub-hour repeats spread across a day,
  which carry MEM_FAST.
  - A gap-term reading on a SIT_* world is a reading on a realistic gap mix.
  - The remaining limits: within-hour share slightly high, same-day returns too few, and KCs revisited 14-15 rows per
    learner against 3-10.
  - Before trial 4's long-gap rows are re-read, the world to use is `fix1_alldom`, or `fix1_noquit` if quitting is
    not under test. `fix1` itself barely contains any day returns: 1-7 d is .7% of repeats.
- **For the benchmark's simulated slices.**
  - The delayed-day stratum falls from .26 of test rows to under .01 in fix1. Real values are .002-.064.
  - Cold-start rises from .05 to .11 of test rows (real .23-.50), because per-KC histories fall from 93 rows to
    14-15.
  - In fix1_alldom, delayed-day is .04 and delayed-week .06. In fix1_sparse, item-support-low is .25-.35 (real
    .01-.65).
  - HawkesKT and LPKT see realistic within-session intervals: a 5 s median, set on bridge06 (real 5-12 s).
  - q3c's own structure is unchanged; the benchmark builds it in bench_simworld, not through these switches.
  - Strata per arm are in `out/result-fix1.json` (`slices`).
- **Not a default.** "Adoptable" would have meant a switch set for E3 and benchmark worlds, not the simulator's
  default. Under fix1, dose falls from about 2,230 to 450 rows a learner, so learning moves; see the knock-on below.

## Knock-on on held-out targets (report only; `out/fix1-knockon.json`)

Run at N 500, not full size (Amendment 3). A full-size fix1 patterns run needs about 2.5 GB and was killed by the
container's memory limit twice. The patterns flags are on; base and fix1 are paired on spent seeds 0-4; each band
is the staged view's (`target_uncertainty.record(staged=True)`). A shift at N 500 compared with a full-size band width is
a flag, not a re-read of the targets. No target, band or constant was changed.

**9 of the 34 finite-band held-out keys move by more than their band's width** (mean paired shift). In 6 the 95%
interval of the shift lies wholly beyond the width:

| key | band | base | fix1 | shift [95% CI] |
|---|---|---|---|---|
| B1_test | [[sealed], [sealed]] | [sealed] | [sealed] | [sealed] [[sealed], [sealed]] |
| D1_interactivity | [0, [sealed]] | [sealed] | [sealed] | [sealed] [[sealed], [sealed]] |
| G4_skip | [[sealed], [sealed]] | [sealed] | [sealed] | [sealed] [[sealed], [sealed]] |
| P1_gain_1101b | [[sealed], [sealed]] | [sealed] | [sealed] | [sealed] [[sealed], [sealed]] |
| P8_pre_gain | [[sealed], [sealed]] | [sealed] | [sealed] | [sealed] [[sealed], [sealed]] |
| P8_pre_post | [[sealed], [sealed]] | [sealed] | [sealed] | [sealed] [[sealed], [sealed]] |

The other three move beyond their width on the mean only:
- LA_diff: [sealed] [[sealed], [sealed]] against a width of [sealed].
- N2_bottom: [sealed] [[sealed], [sealed]].
- P1_share_1101b: [sealed] [[sealed], [sealed]].

N2_bottom and P1_share_1101b are noisy at N [sealed] P10_spurt crosses its sign edge ([sealed] to [sealed] against >= [sealed]).
P10_var_ratio is not computable.

The likely cause is dose and its timing, not a learning rule (the rules are unchanged; tests T3):
- fix1 practises about a fifth as many rows.
- Practice arrives in sittings on 9% of days.
- Year-2 maths practice is absent for some learners.
- Several simulator statistics read practice counts or effort (skipping, optional practice).

So the SIT_* switches are a testbed setting for E3 and benchmark worlds, not a candidate simulator default. Making them a
default would need its own registration, with the targets re-read at full size.

## Priors against outcomes (`../out/ledger/prior-realism-fix1.json`)

| prior | p | outcome |
|---|---|---|
| session_median_rows inside | .80 | no (16-18) |
| sessions_per_learner_median inside | .80 | yes |
| gap_share_lt1h inside | .55 | no (.957, above) |
| same_day_share_of_returns inside | .45 | no (.002) |
| all four inside | .25 | no |
| at least 14 of 21 inside | .15 | no (11 of 20 judged) |
| gap_share_ge7d goes out | .60 | no (.034, stays inside) |
| check corpora: session inside both own CIs | .10 | no |
| check corpora: sessions inside both own CIs | .05 | no |
| any held-out target moves beyond its band | .85 | yes (9 of 34 on the mean, 6 with the interval beyond; N 500) |
| T1 identity passes | .90 | yes |

    LDA_SCRATCH_DIR=<working copy> python3 realism/fix1.py --setstats | --fit | --fit-alldom | --sim | --report | --knockon | --knock-report | --codecheck
    python3 traces/realism_fix1_tests.py <origin/main world.py> <origin/main estimator.py, copied into model/>
