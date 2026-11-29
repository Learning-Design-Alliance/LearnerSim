# G1a realism check: do simulator logs look like real practice logs?

**Asked** (G1; QUEUE EFFICIENCY PLAN 4, the first step of the rehearsal bank): is the simulator a fair testbed for
E3? This check compares the simulator's practice logs, in the form E3 reads them (`estimator.observe`), with three spent
corpora: Bridge to Algebra 2006-07 (bridge06), Algebra I 2006-07 half A, and assist17. It uses the log statistics an
evaluator learns from and names the settings that make the logs differ. Report only. Nothing in world.py or
estimator.py was changed.

**Verdict:** `REALISM READ EXCEPT (slip_rare_minus_frequent not judged: undefined on a corpus or the simulator; 8 of 20
judged fingerprints inside on all three corpora; worst: session_median_rows)`. `slip_rare_minus_frequent` cannot be
computed on the default world, because no item there has fewer than 30 rows. On the 15 fingerprints registered first,
6 are inside and the worst miss is the same one.

Memory read: no repo-memory agent could be reached from this sub-agent. The repository was searched by hand instead,
and nothing was rebuilt. What was found: the spent caches and their md5s (`flight1/`, `reflight/algebra0607-A/cache`,
`flight2/assist17/cache`; the benchmark's `bench_admitted.yaml` lists the first two). Also the structure counts in
`out/reflight-halfa-structure-*.json`, the e3null rehearsals (those use the real frames with planted answers, so they
compare no structure), and the G6 diagnoses. No earlier comparison of simulator logs with real logs
exists.

## Record

| step | file | commit |
|---|---|---|
| prior and the 15 fingerprints (before any real-log statistic) | `../out/ledger/prior-realism-check.json`, `realism.py` | |
| Amendment 1: E3 and benchmark needs, 21 fingerprints, tags, strata, worlds | `../out/ledger/prior-realism-check-amend1.json`, `realism.py` docstring | |
| detection floor (simulated logs only) | `out/floor.json` | |
| real fingerprints and strata (aggregates) | `out/real.json` | this commit |
| table, arms, strata, verdict | `out/result.json` | this commit |

Amendment 1 exists because the coordinator's brief change (wait for the E3 and benchmark needs files before committing
the definitions) arrived after the prior had been pushed. Both priors are scored as written.

## Floor

On the simulator's bridge06-shaped log (seed 0):

- **Halving gaps** is flagged on both predicted fingerprints: gap_share_ge7d falls from .038 to .011, and gap_share_lt1h
  rises from .080 to .388.
- **Merging item pairs** is flagged on the SPARSE_ITEMS log: item_share_lt10 falls from .478 to .087, and
  rows_share_items_lt30 from .156 to .090.
- **The same merge on the default log is invisible**, as predicted. Both fingerprints are already 0, so this instrument
  cannot see item-frequency changes in the default world.

## Fingerprints (default world: the mean over seeds 0-2 at each corpus shape; real values with per-learner bootstrap 95% CIs)

Signed miss = simulator minus the nearest end of the real range. Positive means the simulator is higher than every
corpus. The simulator's three shapes agree to within about .01 or 2%, except freq_difficulty_gradient (.03-.08).

| fingerprint | sim | bridge06 | half A | assist17 | in? | signed miss |
|---|---|---|---|---|---|---|
| item_share_lt10 | 0 | .718 [.651, .688]* | .956 [.928, .938]* | .203 [.143, .202] | out | −.143 |
| rows_share_items_lt30 | 0 | .386 [.363, .389] | .590 [.565, .602] | .008 [.007, .009] | out | −.007 |
| learner_median_rows | 2,230 | 1,371 [1,305, 1,450] | 1,169 [1,037, 1,266] | 440 [421, 471] | out | +767 to +796 |
| gap_share_lt1h | .079 | .931 [.929, .932] | .864 [.860, .869] | .935 [.933, .937] | out | −.781 to −.783 |
| gap_share_1to7d | .262 | .037 [.036, .038] | .065 [.063, .067] | .003 [.003, .003] | out | +.194 to +.196 |
| gap_share_ge7d | .039 | .014 [.014, .015] | .051 [.049, .052] | .060 [.058, .062] | in | 0 |
| session_median_rows | 1 | 59 [57, 60] | 49 [48, 51] | 52 [51, 54] | out | −47 |
| sessions_per_learner_median | 2,180 | 17 [16, 18] | 21 [19, 22] | 8 [7, 8] | out | +2,149 to +2,175 |
| p_correct_opp0 | .328 | .649 [.644, .656] | .618 [.608, .628] | .408 [.398, .417] | out | −.067 to −.073 |
| curve_rise | .066 | .168 [.162, .173] | .182 [.176, .187] | −.052 [−.058, −.045] | in | 0 |
| slip_after_run3 | .242 | .084 [.082, .086] | .111 [.108, .114] | .353 [.345, .362] | in | 0 |
| hint_share | .160 | .043 [.041, .045] | .085 [.080, .091] | .484 [.473, .495] | in | 0 |
| multi_skill_share | .228 | .007 [.006, .008] | .054 [.050, .058] | .467 [.464, .471] | in | 0 |
| drop_1to7d | −.144 (edge −.151) | −.104 [−.111, −.098] | −.143 [−.151, −.135] | −.006 [−.036, .016] | in | 0 |
| drop_ge7d | −.290 | −.154 [−.163, −.144] | −.169 [−.177, −.159] | +.055 [.045, .064] | out | −.111 to −.115 |
| same_day_share_of_returns | .414 | .036 [.028, .044] | .018 [.013, .022] | .023 [.018, .028] | out | +.369 to +.372 |
| slip_rare_minus_frequent | undefined | .007 [.004, .009] | −.052 [−.055, −.048] | .020 [−.017, .051] | not judged | — |
| freq_difficulty_gradient | .032 to .076 | .129 [.087, .123]* | −.038 [−.082, −.029] | −.341 [−.363, −.334] | in | 0 |
| learner_kc_median_rows | 93 | 10 [10, 10] | 7 [6, 7] | 3 [3, 3] | out | +83 to +84 |
| drop_next_after_return | −.009 | −.037 [−.041, −.034] | −.045 [−.050, −.041] | +.032 [.024, .038] | in | 0 |
| learner_rows_p10 | 1,900 | 392 [326, 496] | 151 [115, 181] | 141 [133, 149] | out | +1,400 to +1,408 |

\* **Instrument defect, found at the run:** the per-learner bootstrap biases statistics built on item counts. A learner
drawn twice doubles the counts of every item they saw, so the interval can exclude the point value (marked \*). This
narrows the real range's top for item_share_lt10 and freq_difficulty_gradient. It does not change any reading here,
because the simulator's values are far from those ends. A later version should resample with item counts held at the
point value, or use a cluster bootstrap that keeps duplicates distinct.

"Inside" is weak on curve, slip, hint, task mix and the drops. The three corpora differ so much (KDD against assist17)
that the range spans most plausible values. The simulator matches no single corpus on those fingerprints.

## Report-only arms (k inside of the judged)

| arm | inside / judged (original 15) | what changed |
|---|---|---|
| default | 8 / 20 (6 / 15) | — |
| sparse (SPARSE_ITEMS) | 11 / 21 (8 / 15) | item_share_lt10 .29-.70 and rows_share_items_lt30 .12-.21 come inside; slip_rare becomes definable (+.03, inside). Its gradient is −.15, although SPARSE_GRAD plants frequent items as easier. |
| gapobs (lg2), lg1, gapdrop_h5 | 7 / 20 (5 / 15) | drop_1to7d moves to about −.20 / −.21 / −.16, and drop_ge7d to −.34 / −.35 / −.30. Both drops go outside, more negative than every corpus. The default world already has a −.14 drop. |
| slopehet | 7 / 20 | curve_rise .058 (still inside) |
| obs2pl | 8 / 20 | p_correct_opp0 .317 (still out) |
| maths (maths rows only) | 9 / 20 | learner_median_rows 560 and learner_rows_p10 470 come inside; sessions and gaps stay out |
| packed (one sitting a day, 30 s apart) | 7 / 20 | session_median_rows 12.5, sessions_per_learner_median 180, gap_share_lt1h .46: all still out |
| e3size (N 4,000) | 8 / 20 | the same as default |
| bench_sim (the benchmark's q3c structure) | 1 / 12 structure fingerprints | only learner_median_rows (667) is inside; no rare items, no multi-skill rows, 60 sessions of 11 rows |

## Benchmark strata (fold 0 test learners: bridge06 226, half A 127, assist17 342; share of test rows)

| stratum | bridge06 | half A | assist17 | sim default | sim sparse | bench_sim |
|---|---|---|---|---|---|---|
| item-support-low | .447 | .648 | .011 | 0 | .189 | 0 |
| cold-start | .228 | .248 | .496 | .053 | .053 | .059 |
| multi-skill | .007 | .050 | .465 | .228 | .229 | 0 |
| after-help | .044 | .087 | .482 | .157 | .147 | .119 |
| delayed-day | .036 | .064 | .002 | .259 | .262 | .153 |
| delayed-week | .013 | .047 | .049 | .038 | .039 | .004 |

The intervals and P(correct) per stratum are in `out/result.json` (`slices`). The benchmark has no task-type slice.

## Where each miss comes from (PLAYBOOK §1, one level down)

- **Session structure, within-hour gaps and same-day returns** (session_median_rows, sessions_per_learner_median,
  gap_share_lt1h, same_day_share_of_returns). **Harness first.** `estimator.observe` spreads every learner's rows of a
  school day over 0.95 of the day in log order, so one learner's consecutive rows land about 1-2 h apart. Packing a
  day into one sitting does not close the gap. In the world itself (`school_day`), every learner practises every school
  day: 2 assigned attempts, plus 2 more after a weak day (both hard-coded in `school_day`), plus Poisson optional ones
  (`V8E5_R0` / `OPT0`). These are spread over 4 TAUGHT domains. That gives 180 short sessions, where the real corpora
  show 8-21 long ones (49-59 rows). No mechanism or constant sets attendance or session length.
- **Gaps of 1-7 days** (gap_share_1to7d .26 against .003-.065). The world practises the newest component every day for
  `DAYS_PER_COMP` 45 days (`choose`: newest share .7, review .3; both are function defaults, not registered constants).
  Real tutors mass a KC inside one session and rarely come back to it the next day.
- **Item frequency** (item_share_lt10, rows_share_items_lt30, and slip_rare undefined). The cause is `ITEMS_PER_COMP` 20
  with `SPARSE_ITEMS` 0 by default. SPARSE_ITEMS (`SPARSE_V` 3000, `SPARSE_S` 1.0) brings both fingerprints inside.
  It sits at half A's low end, though: .21 against .59 of rows on items under 30 rows.
- **History length per learner and per KC** (learner_median_rows, learner_rows_p10, learner_kc_median_rows). The first
  part is a mapping question: the corpora are single-subject, and the maths-only rows come inside. Beyond that, the
  world has no between-learner variation in attendance, so p10/median is .85 against .12-.32. Its skills are also few
  and long-lived (`PER_DOMAIN` 8, `DAYS_PER_COMP` 45, `ITEMS_PER_COMP` 20), against real KC combinations (411-1,238)
  with 3-10 rows each.
- **First-encounter accuracy** (p_correct_opp0 .33 against .41-.65). Overall accuracy is .51, against .37-.83. The
  likely cause is the response at a component's first practice: the overload terms `GAMMA_R` and `E_INNER`, and item
  difficulty against ability. A statistic-level part is possible too: a real "first attempt on a KC combination" often
  follows practice on related KCs. Not separated here.
- **Long-gap drop** (drop_ge7d −.29 against −.17 to +.06). This contrast sets returns after 7+ days against repeats
  under an hour. In the world, sub-hour and same-day repeats carry the fast item trace (`MEM_FAST` 1.2 logits, e-folding
  over `MEM_FAST_DAYS` 1.2), so the contrast is large before any planted drop. The planted drops (`GAP_DROP`,
  `GAP_DROP_OBS`) add to it and push drop_1to7d out as well.

## What it means for E3 as a testbed

- **E3's gap term and decay chain are trained on an inverted gap mix.** In the simulator 8% of repeats fall within an
  hour and 26% after 1-7 days. In the real corpora it is 86-94% and 0.3-6.5%. Returns under 12 h are 41% in the
  simulator (LG2's 51% is the same artefact) against 2-4% real. E3's gap-term readings on simulator worlds (LG2's
  long-gap under-read included) come from a regime real logs barely contain.
- **The session-start drop.** The default world already shows a real-sized drop at 1-7 d (−.14, inside), and the
  planted drops overshoot every corpus. The real drop persists only slightly to the next answer (−.04 on both KDD
  corpora, +.03 on assist17), so it is mostly transient.
- **Item calibration** (EB pool, d3/s30h1/k30h1, clipping) is exercised only in SPARSE_ITEMS worlds. Those match
  assist17-to-bridge06 sparsity but not half A's.
- **The rivals.** HawkesKT and LPKT read gaps; BKT, PFA and Best-LR read per-KC history, which is 93 rows in the
  simulator against 3-10 real. The benchmark's cold-start (5% against 23-50%) and item-support-low (0% against 45-65%
  on KDD) strata hold almost no simulated rows.

## Priors against outcomes

| prior | p | outcome |
|---|---|---|
| at least 8 of 15 inside | .15 | no (6) |
| worst miss is gap structure | .45 | no |
| worst miss is item frequency | .20 | no |
| worst miss is session structure | .25 | **yes** (session_median_rows) |
| floor: D1 flagged on both | .70 | yes |
| floor: D2 invisible on default | .90 | yes |
| floor: D2 flagged on sparse | .75 | yes |
| A1: at least 10 of 21 inside | .15 | no (8 of 20 judged) |
| A1: worst of 21 gap / item / session | .40 / .20 / .25 | session |
| A1: sparse item_share_lt10 inside | .55 | yes |
| A1: sparse rows_share_items_lt30 inside | .60 | yes |
| A1: real drop transient (CI covers 0 on 2+ corpora) | .40 | no (no corpus covers 0) |
| A1: packed adds 3+ inside | .50 | no (7 against 8) |
| A1: gapobs drop_1to7d inside | .40 | no |
| A1: bench_sim 6+ of 12 inside | .30 | no (1) |

    LDA_SCRATCH_DIR=<working copy> python3 realism.py --sim | --floor | --real | --report | --bench-check
