# Pilot parameter emulator (13-14 Nov 2026)

A process test. It builds the emulation pipeline for the holistic learning model end to end and records the bugs found
in it. Its numbers go stale when the model changes after flight 2, and the maintainer accepts that. It changes no
constant, target or pinned file, and it decides nothing about the model. The design, its three amendments and the
pass rules are in the docstring of `emulator.py`, which was committed before any simulator run.

## Asked

Can a Gaussian-process emulator of `world.py` be built over the 20 judgement constants that the judgement screen
detected (`out/judgement-screen/screen.json`, I >= 1)? The test has five parts:

- whether the pipeline recovers a planted function first;
- whether it predicts held-back runs better than seed noise;
- what its Sobol indices say against the screen's one-at-a-time ranking;
- whether history matching runs against the spent targets;
- what has to change before the run after flight 2.

## How

- **Frozen copy.** The script copied the 18 files that a patterns.py job and an evaluator job load or open (traced
  with an audit hook) into the working copy, using `git show` at the branch head. `out/freeze.json` records the commit
  and the SHA-256 of every copied file. Every job imported only the copy and asserted that it had. The hashes were
  checked before each of the 476 launches and never changed. `out/trace.json` lists every whole-model file the
  copy's jobs opened: none came from outside the copy. The copy's centre run on seed 0 matched the screen's own base
  run on seed 0 bit for bit: 37/37 patterns.py keys (23 numbers and 14 absent) and 13/13 evaluator comparisons.
- **Inputs.** The 20 constants over the screen's ranges, all varied at once. The scales were log (x0.5 to x2), logit
  (odds x0.5 to x2) and additive (±1 logit). The default model is the centre of the box.
- **Runs.** A maximin Latin hypercube of 200 points, an independent maximin set of 30 validation points, and 8 runs of
  the default on seeds 0-7. Each point ran one patterns.py job (N 500, the screen's simulator-statistic overrides HARNESS_1101, 1101B and IAFM) and one evaluator job
  (5 designs, N 400). All design and validation points used spent seed 0. In total 476 jobs ran with 0 failures, at a
  median of 132 s (patterns.py) plus 52 s (evaluator) per point, with 3 workers at nice 10. The run took 4 h 10 min.
- **Outputs (36).**
  - 23 tuned (spent) target statistics. The script kept no held-out value and printed none: each job kept only the
    tuned keys from patterns.py's output file and then deleted the file.
  - The screen's 13 evaluator comparisons E1-E13.
  - Excluded and listed in `out/emulator.json` `excluded`:
    - 14 tuned rows that patterns.py does not compute under these overrides (BF1/BF2, DC1-DC4, DV1, P2-SC, RE1/RE2/RE4);
    - all 67 diagnostic rows, because they are not spent on fitting and their status for this purpose is unclear.
- **Emulator.** One GP per output, written in numpy and scipy (scikit-learn and SALib are not installed). It uses a
  linear mean, an ARD squared-exponential kernel and a fitted nugget, with hyperparameters chosen by maximising the
  restricted likelihood.

## What came back

**Detection floor: PASS** (`out/floor.json`). The planted function was additive with one interaction (x1 x6), had 13
inert inputs, used the same 200 + 30 inputs and had noise of 0.3 sd(f).

| Check | Result |
|---|---|
| Largest error, first-order and total indices | .022 |
| Interaction pair | (x1, x6) ranked first |
| S_16 | .125 (planted .116) |
| Largest total index of an inert input | .005 |
| History-matching plumbing | x* kept; false exclusion .003; the emulator rules out 70% where the truth rules out 84% |

At a noise of 0.6 sd(f), which decided nothing, an inert input reached a total index of .043 and the emulator lost
most of its power to rule points out.

**Validation against seed noise.** sigma_seed is the SD over the 8 centre seeds.

| Measure | All 36 outputs | 23 tuned statistics | 13 evaluator comparisons |
|---|---|---|---|
| Median RMSE_val / sigma_seed | .78 | .80 | .64 |
| Outputs with RMSE_val below sigma_seed | 24 | | |
| EMULATED (RMSE below sigma_seed and R² >= .5) | 19 | 11 | 8 |

- The 95% intervals covered a median of .90 of the validation points, and the SD of the standardised residuals was
  1.19 (slightly over-confident).
- Not emulated (17 outputs):
  - most value-stack (V8E/V8F) correlations;
  - E2 (spacing with quitting off);
  - E6-E9 (worked examples and leaderboard);
  - G1R_pap;
  - S1_harvesters.
- V8E_r_value_beta and V8E_stab_value fail on error alone: their R² is .7-.8, but their error is 1.1-1.9 sigma_seed.
- On 11 outputs, all of them weak-signal, the linear baseline beats the GP.
- The secondary emulator with a bounded nugget (Amendment 2) emulated 18 outputs, so it changed almost nothing.

**Registered verdict: the pipeline works** (floor passed, 476/476 jobs, hashes unchanged, 19/36 = 53% emulated). The
pass is narrow, and it rests partly on a gap in the rule. Ten outputs are TRIVIAL: their SD over the whole box is below
sigma_seed. Three of those count as emulated (V8E_r_P_value_within_a70, E11, E12), because common random numbers on
seed 0 make even a tiny response predictable. Without them, 16/36 = 44% are emulated, below the half the rule asked
for. The next run should count a trivial output as not emulated (see below).

**Sensitivity (a).** Sobol indices on the 19 emulated outputs, with 90% Monte Carlo intervals in the JSON:
- The response is close to additive. 1 - sum S is .00-.10 on 17 of the 19 outputs.
- Interactions matter on two outputs, and both involve E_INNER x G_PRACTICE:
  - V8E_r_value_pre: interaction share .11, S_ij .10;
  - V8E_r_effort_pre: interaction share .15, S_ij .06.
- Next largest are E_INNER x MIS_K (.02) and E_INNER x G_LESSON (.01).
- Eight inputs carry nearly all the variance. Each output's main movers:

| Inputs | Outputs they move |
|---|---|
| G_STAB and S0 | E10 only (the out-of-range fact design (d)) |
| HELP_PROP | H1_bottom and H1_top, S .78 and .59 |
| Q_RUN and Q0 | completion (E4, E5, E13), G2_share |
| G_PRACTICE and E_INNER | most other outputs |
| RATE_B | P2_self_concept and V8E_r_value_pre |
| G_LESSON | the single pack's levels (E11, E12) |

**Against the screen.** The emulator's absolute effect for an input is its largest total-effect SD across outputs, in
units of sigma_seed. The two rankings, with that effect after each emulator entry:

| Rank | Emulator | Screen |
|---:|---|---|
| 1 | G_STAB 11.6 | G_STAB |
| 2 | S0 9.8 | S0 |
| 3 | HELP_PROP 8.5 | E_INNER |
| 4 | E_INNER 3.6 | G_PRACTICE |
| 5 | Q_RUN 3.3 | NOTICE_K |
| 6 | Q0 2.8 | Q_RUN |
| 7 | G_PRACTICE 2.2 | REFUTE |
| 8 | RATE_B 1.4 | SKIP_PAV |

The other 12 inputs have an effect below 1 sigma_seed. Spearman rho with the screen's I is .34 over all 20 inputs, and
.53 between the evaluator outputs alone and the screen's E score.

- **Where they agree.** Both put G_STAB and S0 on top, both through design (d).
- **HELP_PROP** jumps from 19th to 3rd. It moves the tuned H1 statistics, which the screen did not score.
- **Bottom of the ranking:** REFUTE, SKIP_PAV, IDIO_SD, PK0, ANSWER_AI_P, NOTICE_K, MIS_K and SC_MAX.
  - The first five were E-only detections between 3.2 and 4.5 SDs. The screen's own report already called that band
    "near noise".
  - NOTICE_K, MIS_K and SC_MAX act on held-out statistics (TF_ratio, KP*), which this output set leaves out by rule.

So the two rankings disagree in the ways that their different outputs and the screen's stated noise predict.

**History-matching plumbing (b). A process reading, not a calibration.**

| Reading | Share of the box ruled out |
|---|---|
| Max I_k over the 23 tuned keys | 100% |
| Second-largest I_k | 100% |
| Max I_k after dropping the 5 keys unreachable anywhere in the box | 99.88% |

- The 5 keys that are unreachable anywhere in the box: V8E2_r_sc_pre, V8E6_VS6_within_ar, V8E_r_value_pre,
  V8F_TE1_r_effort_score and V8F_TE3_effort_given_sc.
- With almost nothing left, the per-input driver spreads are near 0 and cannot be read.
- Keys that rule out part of the box, with the input that drives each:

| Key | Share ruled out | Main input |
|---|---:|---|
| G1R_pav | 65% | G_PRACTICE |
| G1R_map | 44% | E_INNER |
| P2_self_concept | 43% | RATE_B |
| H1_bottom | 24% | HELP_PROP |

The cause is bug 6 below, not the emulator.

## Target conflict map (Amendment 4): exploratory, decides nothing

The maintainer asked for this after the first report. It asks how much of the near-empty not-ruled-out set points to
holes in the model rather than to settings that are simply mis-set. It reuses the fitted emulators, which reproduce the
report exactly, on the same 100,000 points, so it needed no new simulator run. Output: `out/conflict-map.json`.

A conflict here is a pointer for where to look, not a diagnosis. The usual caveats apply: the targets are spent, the
copy is frozen with the bugs listed below, and only 20 of 149 constants were varied, over the screen's ranges.

**Primary set: the 13 tuned keys within 3 implausibility units of their band at the default.** Its map is too weak to
mean anything, so the analysis stops there.

- 11 of the 13 are never ruled out: each key's own not-ruled-out share is .98 or more. Most of these either never
  move beyond seed noise across the box or are not emulated. Only 6 of the 13 are emulated and not trivial.
- Only H1_bottom (.76) and P2_self_concept (.57) rule anything out.
- Their joint share is the product of their own shares (ratio .96-1.0), so they are compatible.
- Across all 78 primary pairs and the 175 pairs that involve a secondary key, there are 0 conflicts.
- No group of 3 or 4 keys conflicts.

These targets carry no evidence either way about holes in the model.

**Secondary set: likely configuration mismatch (bug 6), not evidence about the model.** It holds 10 keys:

- G1R_map and G1R_pav, each with I_k just above 3 at the default;
- 8 V8E/V8E2/V8F rows.

The not-ruled-out set is near empty because several of these targets are narrow or out of reach one at a time, not
because targets conflict:

- Own shares: V8E_r_value_beta .054, V8E_stab_value .121, V8E_r_effort_pre .007, and 0 for the 5 unreachable keys.
- With all 17 keys that have an own share of .01 or more, the joint share is 1.1%. That is more than the product of
  their own shares, because the constraints are positively correlated.

**The 5 unreachable keys.** All 5 are switch-dependent rows (V8E/V8E2/V8F), so each reads as a configuration mismatch
first and a structural question second. All 5 miss too high.

| Key | Band | Nearest point in the box: mu (min I) | Binding inputs (rise in I if moved to the centre) |
|---|---|---|---|
| V8E6_VS6_within_ar | .17-.76 | 1.80 (8.3) | E_INNER at its upper bound (1.9), G_PRACTICE at its lower bound (0.8) |
| V8E_r_value_pre | .12-.30 | .54 (6.4) | E_INNER upper (1.7), G_PRACTICE lower (1.3), RATE_B lower (.6), G_LESSON lower (.5) |
| V8F_TE1_r_effort_score | .05-.30 | .55 (5.7) | E_INNER upper (1.5), G_PRACTICE lower (1.2), RATE_B lower (.6) |
| V8F_TE3_effort_given_sc | .015-.21 | .30 (2.4) | E_INNER LOWER (.7), G_LESSON lower (.6), RATE_B lower (.3) |
| V8E2_r_sc_pre | .27-.44 | .41 (1.0) | E_INNER upper (2.9), G_PRACTICE lower (2.5), G_LESSON lower (1.1), RATE_B lower (1.1) |

- **V8E6, value_pre and TE1** stay 5.7-8.3 units away even at their best corner. In this configuration, widening the
  ranges of E_INNER and G_PRACTICE is not likely to be enough.
- **V8F_TE3 and V8E2_r_sc_pre** come within the cutoff, but only at a corner of the box. Every sampled point stays at 3
  or above. The emulator is extrapolating at such a corner, so this is weak evidence. If those two keys were real
  constraints, their pinned inputs would make them "range too narrow" candidates.
- **The one directional conflict worth a look.** Four of the keys pull E_INNER to its upper bound, and V8F_TE3 pulls
  it to its lower bound. G_PRACTICE is pulled low by the same four.

How this run reads a pinned input (Amendment 4b): the minimiser drove 12-20 of the 20 inputs to a bound, most of them
inert, because the GP's linear mean gives every input a small slope. Only inputs whose centring raises I_k by .25 or
more are called binding.

**What this says for the post-flight-2 run.** Build the map again in the configuration where the targets were fitted
(bug 6). Until then, this run cannot tell a model hole from a mis-set switch.

## Bugs found in the process

1. **The floor's history-matching check (F4) was mis-specified.** It asked the emulator to rule out the same share as
   the noise-free truth. An honest emulator carries its own variance and must rule out less. The check failed as
   registered. It was replaced before any simulator output was read (Amendment 1): x* kept, false exclusion at most
   .01, and at least half the truth's power.
2. **The copy check flagged its own script.** It refused any module loaded from the repository, including
   `__main__`. Narrowed to the whole-model tree before the runs.
3. **Two scratch-path problems.**
   - the programme board's repo_checks.py (not in this repository) refused the hard-coded working copy path.
   - `shared/paths.scratch_root()` gives the wrong place here. Its `SESSION_SCRATCH` constant names another session,
     so it falls back to `<repo>/external`.

   Worked around with `EMU_SCRATCH`, set by hand. The three `EMU_*` variables had to be listed under `not_data`.
4. **The free nugget collapses.** On 24 of 36 outputs the fitted nugget share is below .01, and most length scales sit
   at the upper bound. With every point on seed 0, the noise is a deterministic function of the inputs, so it cannot
   be told apart from signal, and the GP interpolates it. The damage was small this time: coverage was .90 and the
   bounded-nugget emulator B gave 18 emulated against 19. But the GP is worse than a linear fit on 11 weak-signal
   outputs.
5. **The Saltelli first-order and second-order estimators were not centred.** The first full report gave negative S
   and negative interaction shares (V8E_r_value_pre: RATE_B S .79 above its T .38). The planted floor has mean 0, so it
   could not show this. Fixed by centring (Amendment 3). With an offset of 10 sd(f) the floor's error in S is .19
   uncentred and .022 centred. The first report is kept in `out/emulator-uncentred.json`.
6. **The tuned targets were not fitted in this configuration.** The V8E2/V8E/V8F rows were fitted on registration
   stacks with `V8E2`, `V8E` and `V8F` switched on (v8f-r7, v8g-c1/c2). GOAL_SCALE was re-fitted on the c2 stack. The
   screen's configuration, reused here, runs world.py's defaults, where those switches are 0.
   - 14 tuned rows are not computed at all.
   - 10 of the 23 that are computed have I_k > 3 at the default, up to 11.7.
   - `targets.yaml` does not record the configuration in which a tuned row was fitted, so nothing caught this until
     history matching ruled out the whole box.
7. **The EMULATED rule has a gap.** It counts trivial outputs: three outputs whose SD over the box is below
   sigma_seed counted as emulated. Common random numbers also mean that validation on seed 0 is easier than predicting
   a fresh seed. Comparing RMSE with the unpaired sigma_seed therefore flatters the emulator.
8. **The interaction trigger misses cases.** Pairs are computed only when 1 - sum S > .10. P2_self_concept has
   E_INNER at T - S = .11 with a share of .09, so its pairs were never computed.
9. **Most of the compute is wasted.** patterns.py computes all 414 statistics to give 23 of them. At about 190 s per
   point the run took 4 h 10 min, against the 2-4 h planned.
10. **A dry run read partial results.** It ran on 45 points, before the full report. It led to Amendment 2, which was
    recorded before the full report ran and decided nothing.
11. **The minimiser pins inert inputs to bounds.** The conflict map's nearest-point search drove most inputs to a
    bound through the GP's linear mean. A binding test now separates them (Amendment 4b).

## What to change before the run after flight 2

- **Configuration and targets.**
  - Run the emulator in the configuration where the targets were fitted, or in the adopted stack.
  - Have `targets.yaml` record the fit configuration of each tuned row, and check it (bug 6).
  - Until then, history matching against tuned bands at the defaults means nothing.
- **Seeds and noise.**
  - Give each design point its own spent seed, or replicate a subset across seeds, so that the nugget is
    identifiable (bug 4).
  - Compare validation error with the noise a fresh seed would carry (bug 7).
- **Pass rules.**
  - Count a TRIVIAL output as not emulated.
  - Trigger the pair indices on max(T_i - S_i) > .05 (bug 8).
  - Keep centring, and give the floor a non-zero mean and a noise share as large as the real outputs' (bug 5).
- **Uncertainty.** Add emulator-uncertainty bands to the Sobol indices, from posterior draws as `sobol_gp.py` does.
  The current intervals are Monte Carlo error only.
- **Design (d).** Report G_STAB and S0 apart from it, or drop it from the aggregate ranking. It is out of range and
  dominates.
- **Compute.** Run only the patterns that the kept outputs need, which cuts the run several-fold (bug 9). Fix
  `shared/paths.SESSION_SCRATCH` (bug 3).
- **Inputs.** Consider dropping the eight inputs below 0.3 sigma_seed and widening the ranges of the eight that
  matter. Nearly all the variance sits in eight inputs, so a 10-per-input design spends most of its points on inert
  axes.

## Run 2: the pilot's process bugs fixed (14 Nov)

The maintainer asked for this after the pilot. `emulator_v2.py` holds the pre-registration, committed before any
simulator run, and its Amendment 1. Outputs are in `out/v2/`. The 20 constants and their ranges are the pilot's.
Caveats as before: spent targets, a frozen copy (re-frozen at an earlier commit, hashes unchanged over 910 launches), and 20
of 149 constants varied. A conflict is a pointer, not a diagnosis.

### What changed

| Pilot bug | Fix in run 2 |
|---|---|
| 6, configuration | Each tuned target runs in the configuration it was last fitted and checked in: the v8g c2 stack (R5, plus HARNESS_1101/1101B/1104 for the patterns.py statistics). Evidence per row is in `out/v2/target-config.json`: `out/v8g-c2-RESULT.json` has all 25 calibration rows in band on that stack, and GOAL_SCALE was re-fitted on it. One configuration covers 33 keys: the pilot's 23 patterns.py keys and 10 self-concept rows from `explore_selfconcept.py`. Excluded because their configuration is not established: DC2_far, DC2_gap, DC3_far_ratio and DC3_near_ratio (c2 dropped them from its calibration). |
| 4, seeds | Two different spent seeds per point. The fitted nugget now matches the seed noise: median nugget SD / sigma_seed is 1.07 (pilot: below .01 on 24 of 36 outputs). |
| 9, cost | A narrow entry point in `emulator_v2.py` imports the frozen patterns.py and world.py and computes only the kept keys. On the centre run it matched the full patterns.py to the bit on 23 of 23 keys, and took 29 s against 93 s. The self-concept job takes 26 s. 200 x 2 + 24 x 2 + 8 runs (910 jobs, 0 failures) took 2 h 23 min, against 4 h 10 min for the pilot's 476 jobs. The evaluator designs were not run: they are not targets and do not depend on the configuration. |
| 7, 8 and 11 | EMULATED now needs the spread across the box to exceed seed noise. T - S is reported for every input, with pairs computed when max(T - S) > .05. The binding test is kept. |

### Results

**Floor: PASS.** The planted function was moved to a mean of 10 and run with two seeds. Largest errors: .039 in S and
.035 in T. The pair (x1, x6) ranks first, with S_16 .081 against .116 planted. The largest inert T is .002. False
exclusion is .003. The fitted nugget SD is .25 against .29 planted.

**Validation: the registered verdict is NOT met (6 of 33 emulated).** Median validation RMSE is .83 sigma_seed, and
95% coverage is .96.

- 17 of the 33 keys never move beyond seed noise across the box (spread below sigma_seed). This covers most of the
  V8E/V8F rows and the self-concept rows.
- 10 keys move but are not predicted well: G1R_pap, G1R_pav, G2_share, P2_self_concept, V8E2_r_sc_pre, V8E4_PF2,
  V8E_r_value_pre, RE1, RE4_r and P2-SC.
- Emulated: G1R_map, H1_bottom, H1_top, P13_summer_loss, V8E_r_effort_pre and RE2.

The pilot's 19 emulated outputs owed much to its single shared seed, which made noise look like signal.

**The result.** In their fitted configuration, at N 500, these 20 constants barely move most tuned statistics. The
tuned rows are governed by their own fitted constants (V8F_*, V8E2_*, GOAL_SCALE, KC_HALF), none of which is among the
20.

**Sobol (6 emulated keys).** All are close to additive: 1 - sum S is .02-.07, and max T - S is .01-.06. The one pair
of note is E_INNER x G_PRACTICE on RE2, at .03. For H1_bottom, H1_top and P13_summer_loss the top three inputs match
the pilot's exactly. G1R_map and V8E_r_effort_pre keep the same top two.

Absolute effects over the six keys, with spread in units of sigma_seed:

| Input | Effect |
|---|---:|
| HELP_PROP | 8.5 |
| E_INNER | 3.0 |
| G_PRACTICE | 2.1 |
| RATE_B | .85 |
| Each of the other 16 inputs | .7 or less |

Spearman rho is .46 with the pilot and .03 with the screen. G_STAB and S0 fall to the bottom because they act only
through evaluator design (d), which was not run.

**History matching (plumbing): 17.5% of the box is not ruled out.** The pilot left 0%, or .12% without its
unreachable keys. No key is unreachable.

| Key | Share not ruled out | Main input |
|---|---:|---|
| DC4_near_minus_far | .40 | (not emulated) |
| H1_bottom | .68 | HELP_PROP |
| G1R_pav | .76 | (not emulated) |
| G1R_map | .95 | G_PRACTICE |
| P13_summer_loss | .97 | E_INNER |

Every other key is never ruled out, mostly because it does not move beyond noise.

**The pilot's five unreachable keys are all in reach now, at the default too.**

| Key | I at the default |
|---|---:|
| V8E2_r_sc_pre | .36 |
| V8E6_VS6_within_ar | 1.58 |
| V8E_r_value_pre | 1.87 |
| V8F_TE1_r_effort_score | .88 |
| V8F_TE3_effort_given_sc | .12 |

Their unreachability in the pilot was the configuration mismatch, not a structural hole.

**Conflict map (`out/v2/conflict-map.json`): no conflicts.**

- 32 of 33 keys are primary, meaning in reach at the default.
- 0 of 528 pairs conflict. The lowest joint/product ratio among primary pairs is .94.
- No group of 3-4 keys conflicts.
- The only secondary key is DC4_near_minus_far (I at the default 3.02). That is a registry problem, not a model
  finding: targets.yaml bands it [.15, .55], while the c2 registration scored it on the band restated in,
  [-.05, .15], where the c2 run's mean of .034 sits.

**So, with these 20 constants and this noise, the spent targets show no hole in the model.** That is weak evidence:
most targets are not informative about these inputs at all.

### New process bugs (run 2)

12. **The narrow entry point asserted HARNESS_STAMINA off.** It is on by default and acts on the run's world before
    the post tests. The first centre job failed. Fixed to call it as main does, before the bit check passed.
13. **The GP was too slow with replicated points.** It took minutes per key on 400 observations. Replaced, before any
    report output, by the exact point-mean and within-pair factorisation (Amendment 1), which reproduces the floor to
    4-5 digits.
14. **Registry bands disagree with the registration's bands.** For DC1_near, DC4_near_minus_far and V8E_r_value_pre,
    targets.yaml holds a different band from the one the c2 registration scored. For DC4 the two do not overlap.
    **Settled 20 Nov:** the registry now holds the bands for DC1 and DC4 (equal to c2's), and
    V8E_r_value_pre's band is (.168, .271) on `V8E_r_value_pre_gc4`, the key v8h and flight 1 scored.
    `fit-config.json` carries it with `readout_key`. **Every V8E_r_value_pre reading in runs 3 and 4 is on the wrong
    key and cannot be re-read:** both runs recorded only the plain key and scored it on c2's (.06, .32), a band no
    registration has used since 4 Nov, and neither recorded `_gc4`. Their verdicts for this row (its reach, the
    conflict map's V8E lines, run 4's world reads) do not stand on the decided band. `emulator_v3/v4/v5` now refuse
    the row, `clone_lab.fit_config_bands` keys its band by `_gc4` and warns, and `diag/joint_fit.py` refuses. Re-reading
    it on `_gc4` is queued for the next emulator run (work queue row 259).
15. **The box is the wrong box for the targets.** The 20 inputs came from a screen of held-out statistics and
    evaluator designs. The tuned rows are fitted by other constants, so in their own configuration they mostly do not
    respond to these 20.

### Proposed for the fix queue (targets.yaml is not edited)

- Give every tuned row a `fit_config` field: the override string, the statistic source and the readout. Fill it from
  `out/v2/target-config.json`, and have `target_registry.py --check` refuse a tuned row without one.
- Reconcile the registry bands with the restated bands of the last registration (DC1_near, DC4_near_minus_far,
  V8E_r_value_pre).
- For the next emulator run:
  - add each tuned row's own fitted constants to the inputs (or emulate them in their own box);
  - run at N 1500, or with more seeds, so that sigma_seed falls below the band widths;
  - keep the narrow entry point and the replicate factorisation.

## Run 3: each target's own fitted constants added (14 Nov)

David approved this after run 2. `emulator_v3.py` holds the pre-registration, committed before any run, and its
Amendment 1. The inputs come from `fit-config.json`, committed before any run 3 job. Outputs are in `out/v3/`.
Caveats as before: spent targets, a frozen copy (hashes unchanged), and 38 of the model's constants varied.
A conflict is a pointer, not a diagnosis.

### What changed from run 2

- **Configuration and bands.** Each row's fitting configuration (override string, statistic source, readout) is
  carried in `fit-config.json`. Every row is scored on the band of its last registration, and both bands are
  recorded. Three bands differ: DC1_near, DC4_near_minus_far and V8E_r_value_pre. Registry changes went to the fix
  queue (work queue section 0, rows 32 and 33).
- **Inputs (38).** The 20 judgement constants, plus 18 fitted constants of the kept rows. The bounds are the grids
  their fit records searched, never wider (sources in the docstring).
  - GOAL_SCALE and the V8E2_* constants: PHI, SIGMA, TAU, LAM, A, PSI.
  - V8E4_ES.
  - The V8F_* constants: BV, AV, PHI_S, WC, CA, CP, WT, CS, HS, BI.

  Not varied, with reasons:
  - 12 constants the c2 stack does not read;
  - KC_HALF and V8F_H, which have no fit grid;
  - GAME_BASE, whose grid comes from the flight stack's re-fit and excludes C2's value.
- **N and seeds.** N 1500, the registration's N. Run 2's sigma_seed scaled by 1/sqrt 3 puts seed noise below the band
  half-width on all 33 keys (worst .94). Each design point runs one spent seed; each validation point runs two.
- **Cost.** The narrow entry point matched the full patterns.py to the bit at N 1500 (23 of 23 keys), in 57 s against
  203 s. A run took 115 s against the 180 s estimated.
  - The 8-hour, 2-worker budget allowed 370 design points, so the design was cut from 380 (9.7 per input instead of
    10).
  - The run took about 7 h 20 min, with 0 failures after Amendment 1.
- **Amendment 1, a deviation after outputs existed.** 88 of the first 256 jobs (41 points) failed in world.build:
  world.py requires V8F_HS + CS^2 + CP^2 + CA^2 <= 1 and WT^2 + WC^2 <= 1, and the box broke both. The box is now
  constrained by a one-to-one conditional map (details in the docstring).
  - 261 points kept their values, so their finished runs stand.
  - 133 points were re-mapped and run under new ids. Their failed runs are dropped, not imputed.
  - Before resuming: no other varied constant appears in a raise in world.py or patterns.py; 578 builds were clean
    (the corners, each input's two bounds, and 500 random points); and two N 300 narrow jobs at the corners were
    clean.

### Results

**Floor: PASS.** Largest errors: .024 in S and .031 in T. The pair (x1, x6) ranks first, with S_16 .115 against .116
planted. The largest inert T is .001. The fitted nugget SD is .26 against .29 planted. The analytic gradient matches
finite differences to 1e-5 (relative error).

**Validation: the registered verdict is NOT met (13 of 33 emulated, against 6 in run 2).** The targets now move: 32 of
33 spread beyond seed noise across the box, by 2 to 17 sigma_seed. Median validation R^2 is .96 (24 keys at .9 or
above). Coverage is .92.

Still, 18 keys fail on the absolute bar alone: R^2 is .5 or more, but RMSE is above sigma_seed. Median RMSE is 1.13
sigma_seed, which is .24 of each key's spread. With 370 points in 38 dimensions across a box this wide, the emulator
captures the shape but not to within seed noise. Bug 16: the free nugget collapses again on 8 keys.

**Sobol (13 emulated keys).** What moves the targets is now mostly their own fitted constants:

| Key | Share of variance from the 18 fitted constants (total index) |
|---|---:|
| DC1_near, G2_share, V8E_r_P_value_within_a70 | 1.00 |
| V8E_C2_class_support | .99 |
| V8E2_r_sc_pre | .98 |
| P2_self_concept, P2-SC, DV1_r_maths_verbal | .96-.97 |
| V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc, S1_harvesters | .93-.95 |
| G1R_pav | .13 (the judgement constants: .91) |
| P13_summer_loss | .24 (the judgement constants: .79) |

- The main inputs: V8E2_PHI for P2, P2-SC and DV1; V8E2_PSI for DC1; GOAL_SCALE for G2 and S1; V8E4_ES for
  V8E2_r_sc_pre; V8F_BV for TE1 and TE3; V8F_CP and V8F_WC for the value-support rows. G_PRACTICE and E_INNER lead for
  G1R_pav and P13.
- Interactions are modest: 1 - sum S is .02-.13 and max(T - S) is at most .10. The largest pairs are V8E2_SIGMA x
  V8E2_A and V8E2_PHI x V8E2_SIGMA on the self-concept rows (.03-.04), and V8E2_SIGMA x V8E2_PSI on DC1 (.03).

**History matching (plumbing, last-registration bands): 0.022% of the box is not ruled out** (run 2: 17.5%; 0.04% on
the registry bands).

- No key is unreachable anywhere in the box.
- The keys that rule out most, with the share each leaves:

| Key | Share not ruled out |
|---|---:|
| V8E2_r_sc_pre | .13 |
| G1R_pav | .40 |
| DC4_near_minus_far | .42 |
| V8E_r_value_pre | .45 |
| G2_share | .50 |
| P2_self_concept and P2-SC | .51 |

- The C2 default point is in reach for every key except G1R_pav, which is 3.63 from its band at the default. That is
  the GOAL_SCALE limitation already in the fix queue (row 23).

**The pilot's five unreachable keys are all in reach** (share of the box not ruled out):

| Key | Share |
|---|---:|
| V8E2_r_sc_pre | .13 |
| V8E6_VS6_within_ar | .88 |
| V8E_r_value_pre | .45 |
| V8F_TE1_r_effort_score | .73 |
| V8F_TE3_effort_given_sc | .96 |

**Conflict map (`out/v3/conflict-map.json`): no conflicts.**

- 32 of 33 keys are primary. The only secondary key is G1R_pav.
- 0 of 528 pairs conflict. The lowest joint/product ratio is .69 (V8E_r_value_beta with V8E_r_value_pre).
- No group of 3-4 keys conflicts.
- All 32 primary keys hold together on 0.033% of the box, about 6 times the product of their own shares, so the
  constraints are positively related, not opposed.

**The reading.** The small plausible region comes from 33 targets each pinning a different direction of a 38-input
box: the calibration being identified, not targets contradicting each other. The one point of tension is G1R_pav
(goal reports), which the default misses and only the judgement constants G_PRACTICE and E_INNER move. That matches
the known GOAL_SCALE limitation. In this configuration and box, the spent targets show no hole in the model beyond it.
The evidence is stronger than run 2's, because the targets now respond to the inputs, but the RMSE shortfall means
every reading carries the emulator's own uncertainty.

### Against run 2

| | Run 2 | Run 3 |
|---|---|---|
| Inputs | 20 | 38 (18 fitted constants added) |
| N, seeds | 500, 2 per point | 1500, 1 per point (2 per validation point) |
| Keys moving beyond noise | 16 of 33 | 32 of 33 |
| EMULATED | 6 of 33 | 13 of 33 |
| Median validation R^2 | about 0 | .96 |
| Not ruled out | 17.5% | 0.022% |
| Unreachable keys | 0 | 0 |
| Conflicts | 0 | 0 |
| Secondary keys | DC4 (registry band) | G1R_pav (scored on last-registration bands) |

Run 2's large surviving share came from targets that did not respond to the 20 inputs. With their own constants
varied, the targets constrain the box hard, and they still do not conflict.

### New process bugs (run 3)

16. **The free nugget still collapses on some keys.** It hits its lower bound on 8 keys (one seed per point; a
    38-dimensional box with 370 points). Next time: two seeds on a subset of design points, or a nugget floor fixed
    from the centre replicates.
17. **The box ignored a world.py constraint.** The independent box broke world.py's V8F share constraint. Fixed with
    a constrained map after outputs existed (Amendment 1). A fit-config entry should carry each constant's joint
    constraints.
18. **The EMULATED bar does not scale with the spread.** RMSE < sigma_seed is absolute, so a key spanning 16
    sigma_seed fails it at R^2 .99. Consider RMSE relative to spread, or more points per input.
19. **Commits from another agent race the pre-commit hook.** It takes about a minute, and twice another agent's
    commit took HEAD first ("cannot lock ref"). Retry by explicit path; never sweep the other agent's staged files.

## Run 4: the first world-ensemble pilot (15 Nov)

David asked for this after run 3: work out the ensemble process (WORLD-ENSEMBLE-DESIGN.md) on spent targets, so the
main session can run real rival ensembles after flight 2 with no new building. A process check on spent targets, not
evidence about the model. `emulator_v4.py` holds the pre-registration, committed before any simulator run,
with `target-switch-config.json` (each target's tuned-under switch values) and the `joint_constraints` field of
`fit-config.json`. Outputs go to `out/v4/`.

- **Worlds.** The three clean switches (`no_item_memory`, `no_lesson_attachment`, `no_chunks`) as categorical inputs,
  so 8 configurations, beside 26 of run 3's 38 constants (the ones that move a target, by a rule stated in the
  docstring).
- **One design.** A sliced Latin hypercube (each configuration a slice) and one GP per target over all 29 inputs, the
  switches on an exchangeable categorical kernel.
- **Process fixes.** Replicated seeds on a quarter of the points (bugs 4 and 16), the scaled EMULATED bar (18), T - S
  for every input (8), the joint constraints read from `fit-config.json` (17), and targets read only in configurations
  that compute them (6).
- **Floor first.** A planted switch with an interaction must be recovered, a planted-wrong configuration ruled out
  and a planted-right one kept, before anything real is read.

### What ran

- **Copy and checks.** The frozen copy was taken at an earlier commit and its hashes were unchanged at every launch.
  The narrow entry point matched the full patterns.py bit for bit at c000 and at c111 (23 of 23 keys each). The
  closure trace was clean for the target and evaluator jobs. The constraint map built from `fit-config.json` equals
  run 3's to 2e-16, and 254 builds were clean.
- **Design.** 296 points, 37 per configuration (10.2 per input; not cut), 10 of them on two seeds in each
  configuration. 24 validation points (3 per configuration) on two seeds, and 4 centre seeds per configuration.
  912 target jobs and 64 evaluator jobs ran, with 0 failures.
- **Time.** A target job took a median of 45 s (narrow patterns.py) plus 45 s (self-concept), the same in every
  configuration (44-46 s); an evaluator job took 55 s. One configuration costs 57 target runs, about 1.4
  worker-hours, or about 30 minutes at 3 workers. The whole run took about 4 h 50 min of wall time (planned 4.9 h):
  3 h 55 min of target jobs, 20 minutes of evaluator jobs, and about 35 minutes for check, floor, matching and report.

### Results (a process check on spent targets, not evidence:)

**Floor: FLOOR PASS, after Amendment 2.** As first specified it failed on FL4 alone (`out/v4/floor-first-run-failed.json`).
The search for a surviving point in a configuration with none in the sample found points in corners where the
emulator's own variance is large. There the emulated implausibility is 2.2-2.8, but the planted truth is 7-10. So all
four planted-wrong configurations were kept. Amendment 2, recorded before any real output was read, makes such a
point a candidate that a second wave of runs must confirm. At noise .3, after the amendment:

| Check | Result |
|---|---|
| FL1, indices on f1 | errors at most .013 in S and .020 in T |
| FL2, pairs | the two planted pairs ranked first: switch x Q_RUN (.025 against .033 true), G_PRACTICE x RATE_B (.025 against .032) |
| FL3, inert inputs and switches | T at most .0005; the null switch's mean difference .027 (limit .09) |
| FL4, history matching | the 4 wrong configurations ruled out (by f1, never by f2); the 4 right ones kept, each at .042-.051 of the box against .047 true; the target not computed when s3 = 1 not read there |
| FL5, nugget | SD .25 against .29 planted |
| FL6, gradient | relative error 4e-6 |
| FL7, step-6 classifier | the planted sign flip named `no_lesson_attachment`; the planted positive read ROBUST (+) |

- On the null comparison, the classifier calls "depends on the world" in 13% of 200 draws (bug 22 below).
- At noise .6, which decided nothing, FL2 fails: the G_PRACTICE x RATE_B pair is lost.
- The per-configuration alternative (8 separate GPs) predicts f1 with an error of 1.32, against .17 for the joint GP,
  which supports the choice of one joint emulator.

**Pipeline: PIPELINE WORKS, narrowly.** 17 of 33 keys are EMULATED on the scaled bar (.515, against the .5 rule), 10
on the old absolute bar. Median validation R² is .93 and coverage .875. Every key is computed in all 8 configurations
(`out/v4/computed-in.json`), so the configuration-aware reading excluded nothing this time.

- **Bugs 4 and 16 fixed.** The replicated points identify the nugget: median nugget SD / sigma_seed .96, lowest .42,
  and none collapsed (run 3: 8 keys at the floor).
- **Coverage is low on some keys.** Seven keys sit at .75-.83 (V8E_stab_value, V8E6_VS6_within_ar,
  V8E_r_value_beta, P2_self_concept, P2-SC, H1_bottom, DV1_r_maths_verbal), so the emulator is somewhat
  over-confident there (bug 23).

**History matching per configuration (step 5).**

| Configuration | Share of the box not ruled out | Verdict |
|---|---:|---|
| c000 (the current model) | .00119 | SURVIVES |
| c001 (no_chunks) | .00111 | SURVIVES |
| c010 (no_lesson_attachment) | .00099 | SURVIVES |
| c011 | .00106 | SURVIVES |
| c100 (no_item_memory) | .00123 | SURVIVES |
| c101 | .00108 | SURVIVES |
| c110 | .00107 | SURVIVES |
| c111 (all three removed) | .00111 | SURVIVES |

- All 8 configurations survive, each on about 0.1% of the box, and all were kept in the sample, so no confirmation
  wave was needed. With sigma_disc 0 the shares are .00018-.00028, and with .5 x half-width .010-.012. No
  configuration is ruled out at either reading.
- **No target rules any configuration out.** No target in reach in c000 is out of reach anywhere else.
- **OUT OF REACH IN EVERY CONFIGURATION: none.**
- The tightest target everywhere is V8E2_r_sc_pre (own share .16). C2's own constants are not kept in any
  configuration, because G1R_pav sits at I 3.1-3.6, which is run 3's tension and fix-queue row 23.

**Why nothing separates them.** The three switches barely touch these targets.
- At the centre, each switch moves only H1_bottom, H1_top, P13_summer_loss and G1R_map beyond about 2 standard errors
  of the centre difference (largest: no_chunks raises H1_top, z 6.3; no_lesson_attachment lowers H1_bottom, z -6.0).
- The switches' group total index is at most .041 on any emulated key (G1R_pav; P13_summer_loss .033), and 0-.006 on
  the rest.
- The varied constants absorb what the switches do move. HELP_PROP carries H1, and E_INNER and G_PRACTICE carry P13.

These rivals are equifinal on these 33 targets, so all stay in the ensemble (design rules). This matches
`discrimination_clean.py`, which found that the three switches move few statistics. Separating them needs targets
that see them: fix-queue rows 28 and 35.

**Evaluator comparisons across the ensemble (step 6).** 4 worlds per configuration, each on 2 seeds, at N 400:

| Comparison (arm - reference) | Verdict | Range of configuration means |
|---|---|---|
| E1 spaced retrieval - massed practice, 30 d | ROBUST (+) | +.007 to +.016 |
| E3 massed restudy - massed practice, 30 d | ROBUST (+) | +.052 to +.098 |
| E8 leaderboard - none, curriculum attempts | ROBUST (-) | -1.02 to -1.56 |
| E10 game-based mastery - one-session drill, 30 d | ROBUST (+) | +.035 to +.036 with item memory; +.172 to +.174 without |
| E2 spacing with quitting off | UNSETTLED | -.001 to +.004; one configuration clear |
| E6 worked-then-faded - problem solving, immediate | UNSETTLED | -.006 to 0; two configurations clear (-) |
| E7 the same, top third | UNSETTLED | -.011 to 0; four configurations clear (-), none (+) |
| E9 leaderboard, immediate | UNSETTLED | -.001 to +.003 |

- **No comparison DEPENDS ON THE WORLD,** so no switch is named for row 28.
- **E10's sign is robust, but its size follows no_item_memory** (about 5 times larger without item memory). That is
  a magnitude dependence, which the pre-registered sign rule does not classify.
- **E3 is the known-answer failure (row 30): restudy beats retrieval practice at 30 days.** It is robust across all
  8 configurations. So removing item memory, lesson attachment or chunking does not remove it. The cause lies
  elsewhere, as row 30 already suspects: restudy has no time cost and no quitting.
- Worlds within one configuration disagree on sign for E2, E6, E7 and E9 ("depends on theta within c"), which are the
  near-zero comparisons.
- The 12 dropped constants, including G_STAB and S0, are fixed in every world. So E10's spread across worlds comes from
  the switches and the 26 varied constants only.

### Process bugs (run 4)

20. **The search rescued configurations through emulator variance.** Fixed by Amendment 2: a search point is a
    candidate, confirmed by a second wave of runs. The floor caught it.
21. **A switch-held key broke the linear mean.** A key fitted only in the configurations that compute it has a
    constant switch column, which made the universal-kriging basis singular. Fixed before the floor ran: constant
    columns are dropped from the mean basis.
22. **The step-6 classifier calls a null "depends on the world" 13% of the time.** With 8 configurations, each judged
    at 2 SE, two of them clear on opposite sides by chance often enough. The fix should be pre-registered in the next
    run. Options are a stricter per-configuration threshold (a Bonferroni over configurations, about 3 SE for 8) or
    more seeds per world. This run named no switch, so it is unaffected.
23. **The emulator is over-confident on seven keys** (coverage .75-.83). A second wave, or more points in the
    directions those keys pin, would fix it.
24. **The pickled models name `__main__.GPS`.** `report` must run as the script, not be imported. This is cosmetic.
25. **The kernel handles only two-level switches.** A rival with three or more forms needs a categorical kernel with
    one correlation per pair of levels, or a one-hot code with a shared length scale. Not built.

Open from earlier runs: bug 3 (`shared/paths.py`; EMU_SCRATCH again) and bug 14 (registry bands, row 33; run 4
scored the last-registration bands, as run 3 did).

How to run the next ensemble: WORLD-ENSEMBLE-DESIGN.md, "How to run an ensemble after flight 2".

## Discriminating designs for the clean switches (16 Nov; fix-queue rows 28, 37, 38)

Run 4 left all 8 switch configurations standing because the spent targets barely see the switches. `discriminate_v1.py`
asks the reverse question: which measurements would separate `no_item_memory`, `no_lesson_attachment` and `no_chunks`?
A modest gradient-free search over practice schedules and pack designs, read through 11 design statistics and 4
statistics of the ordinary curriculum's log. Simulator only: no corpus was read. Development evidence, not a
flight result. The pre-registration is the script's docstring, with two amendments recorded there before
the outputs they touch were read. Outputs are in `out/discriminate-v1/`.

**How.**
- **The copy.** Jobs run on a frozen copy of run 4's file list, taken at an earlier commit; its hashes were checked at every
  launch. Pool control and the planted switch are installed in the job's own process; no file was edited.
- **The design engine.** Each design runs on a warm world at year 2, day 181, at N 400, with two target components
  ahead of the curriculum. It has two arms: a lesson alone, and the same lesson after a review of the anchors. Then
  come S sessions, g days apart. Each session has A attempts per target drawn from a learner's own pool of P items, plus
  c composite attempts. Checks run at the end and after L more school days; at the later point there are also probes
  on practised and on unpractised items.
- **The score.** A switch separates through a (design, statistic) when four things hold:
  - the centre difference is at least 4 seed SEs;
  - the region difference is at least 2 SDs of the spread over run 4's four surviving worlds per configuration;
  - the centre and the region agree in sign;
  - all 4 configuration pairs have that sign.
  It holds across the surviving region when every pair's world values do not overlap.
- **The search.** Stage 1 ran 32 Latin-hypercube designs plus three hand designs. Stage 2 ran 40 coordinate
  neighbours of each switch's two best designs. Stage 3 confirmed the three best per switch, with the hand designs, on
  fresh seeds. Verdicts are read only from stage 3.

**Floor: FLOOR PASS, after Amendment 1.** The plant is a learning boost that acts only when a target is practised
again after 7 or more days, so only designs with S >= 2 and g >= 5 can show it.
- The first plant (3 times the attempt's own gain) moved the check by about .02-.05. The spread over the four worlds
  is .03-.04, so the plant was too small to be seen at all; it was not missed by the search.
- Enlarged (each qualifying attempt moves 10% of the way to the limit), it was named through 13 (design, statistic)
  pairs on 10 designs. All 10 are among the 16 designs where it can act; none is where it cannot. Its best reading is
  the delayed check, with a positive sign.
- The inert switch (one extra draw, no effect) was named nowhere among 360 cells. Its largest |z| was 2.7 and its
  largest |r| 1.6, so the threshold of 4 is not loose. (`floor.json`; the first run is in
  `floor-first-run-failed.json`.)

**What separates each switch (stage 3, fresh seeds).** "Learners" is the indicative number a real study needs for the
two configurations' predicted values to sit 3 SE apart. P(tell apart) is the chance that one study of N learners,
in a world drawn from either configuration's surviving region, lands nearer its own configuration (PLAYBOOK 12.5;
reported, deciding nothing).

| Switch | Design / statistic | On minus off [95% interval] | r_world | z_seed | Holds in every world | P(tell apart), N 100 / 400 / 2000 |
|---|---|---|---:|---:|:-:|---|
| no_item_memory | R10_L18 / S2 same-session repeat minus first meeting | -.111 [-.118, -.104] | -11.2 | -25.0 | yes | region only: 1.00 |
| no_item_memory | curriculum log / O4 same-day repeat of an item | -.078 [-.088, -.069] | -5.8 | -29.7 | yes | region only: 1.00 |
| no_item_memory | H1 (#29) / S1 practised minus unpractised items, next day | -.038 [-.044, -.032] | -4.3 | -6.9 | yes | .80 / .92 / .97 (267 learners) |
| no_lesson_attachment | H1 / S6 check level after a lesson | +.099 [+.079, +.119] | +3.4 | +5.8 | yes | .93 / .95 / .96 (27 learners) |
| no_lesson_attachment | R37_L15 / S4 anchor review before the lesson, at lag | -.013 [-.017, -.009] | -2.5 | -5.1 | no | .69 / .80 / .87 (about 735 learners) |
| no_lesson_attachment | R37_L15 / S3 the same, at the end | -.012 [-.015, -.008] | -2.4 | -4.8 | no | .68 / .78 / .85 (about 930) |
| no_chunks | R17_L22 / S11 composite RT over single-step RT | +.42 [+.28, +.56] | +2.0 | +42.7 | no | region only: .85 |

- **Verdicts:**
  - `no_item_memory`: SEPARATED: R10_L18 / S2_rep_first (holds across the surviving region).
  - `no_lesson_attachment`: SEPARATED: H1 / S6_check_lag (holds across the surviving region).
  - `no_chunks`: SEPARATED AT THE CENTRE AND ON AVERAGE OVER THE REGION, NOT IN EVERY WORLD: R17_L22 / S11_comp_rt.
- **Direction.** Every discriminating result with a stated prediction agrees in sign with its mechanism. Every row is
  specific: |r_world| < 1 for the other two switches.
- **Item memory is the easy one.** Any repeat of the same item within a day separates it, by about .08-.11 in
  accuracy, in every world. It needs only repeats inside a session (A attempts drawn from a pool of P), and it holds
  across S, g, L and the review. The between-day probe (#29's design) separates it too, but more weakly (-.038).
- **Lesson attachment: two readings, and only one is a signature.**
  - S6 is a level: with attachment removed every lesson is encoded, and the check is about .10 higher. It held in
    every world, but run 4's region held G_LESSON and G_UNANCHORED fixed (dropped inputs). So a refit of the lesson
    gain would probably absorb it, and it should not be used alone.
  - The signature is the review effect (S3, S4). A review of the prerequisites just before a lesson adds about 1.2
    points with attachment and nothing without it. It is discriminating, but not disjoint in every world, and it needs
    about 700-900 learners. Those counts are for a within-learner contrast; between learners, roughly double them.
- **Chunking is separated only on average.** The composite-to-single RT ratio rises by .42 without chunks (z 43), but
  the worlds' own RT constants (E_INNER moves time per element) spread it about as widely. The c000-c001 pair
  overlaps (difference .30), so it needs the RT constants pinned by another target first. The curriculum log's
  version (O2, O3) stays below r 2.
- **Row 35's statistic (O1, raw T2b) separates nothing.** |r| < 1 for every switch. It is negative in the simulator in
  every configuration (about -.05 to -.14), against +.20 on both spent corpora. That is consistent with section 15: no
  current mechanism carries an item teaching value, and none of these three switches stands in for one.

**Row 37: CLASSIFIER FIX PASS (k = 3)** (`classifier.json`).
- On run 4's FL7 draws, 1,000 null draws, the false "depends on the world" rate was .111 at 2 SE and .009 at 3 SE.
  The fallback t-Bonferroni (3.86) gave 0.
- The planted flip was named `no_lesson_attachment` in 100%, and the planted positive read ROBUST (+) in 100%.
- The graded reading (PLAYBOOK 12.5) puts the probability of a positive sign at .50 for the null and the flip, and
  1.00 for the positive.
- The cost, from an exploratory check that decides nothing: a flip of .3 (about one run's noise SD) is named 96% of
  the time at 2 SE and 64% at 3 SE. At .5 both name it every time. More seeds per world buy the power back.
- `emulator_v4.per_config_sign` takes `k` (run 4's 2 is unchanged as the default); `SIGN_K_NEXT = 3.0` is the rule for
  the next ensemble. `sign_probability` reports the graded sign beside each label.

**Run time.**
- Two workers at nice 10, about 6.5 worker-hours: stage 1 56 jobs at about 2 min, the floor 21, stage 2 56 at about
  3 min, stage 3 88 at 49 s.
- The wall time was about 3.5 h, including the floor rerun and a restarted stage 2 (Amendment 2: its cap of 40 had been
  filled in switch order, leaving no_chunks no neighbours).
- Raw records were deleted after collation.

## Files

- `emulator.py`: the script. The docstring holds the design and Amendments 1-3. Commands: freeze, trace, plan, floor,
  run, report.
- `out/freeze.json`: the commit and the SHA-256 of each file in the frozen copy.
- `out/trace.json`: the closure check.
- `out/design.json`: the inputs, ranges and points.
- `out/floor.json`: the floor, including the offset check.
- `out/runs.json`: per-run outputs (spent statistics and evaluator comparisons only).
- `out/emulator.json`: the aggregate (validation, Sobol, comparison with the screen, history matching, verdict).
- `out/emulator-uncentred.json`: the first report, before Amendment 3.
- `out/conflict-map.json`: the target conflict map (Amendment 4; exploratory, decides nothing).

Raw job records stay in the working copy (`$EMU_RUNS`). No corpus and nothing under the programme's private research folder was read.
the programme board's history.json (not in this repository) was not touched.
- `emulator_v2.py` and `out/v2/`: run 2. The folder holds:
  - `freeze.json`, `trace.json` and `check.json` (the narrow entry point's bit check and timings);
  - `target-config.json`, `design.json`, and `floor.json` (with `floor-all-observations.json`);
  - `runs.json`, `emulator.json` and `conflict-map.json`.
- `fit-config.json`, `emulator_v3.py` and `out/v3/`: run 3. The folder holds:
  - `freeze.json` and `check.json`;
  - `design.json` (after Amendment 1), `design-original.json` and `corners.json`;
  - `floor.json`, `runs.json`, `emulator.json` and `conflict-map.json`.
- `emulator_v4.py`, `target-switch-config.json` (each target's tuned-under switch values), the `joint_constraints`
  field of `fit-config.json`, and `out/v4/`: run 4. The folder holds:
  - `freeze.json`, `check.json`, `trace.json` and `corners.json`;
  - `design.json`, and `floor.json` (with `floor-first-run-failed.json`, the floor before Amendment 2);
  - `runs.json`, `computed-in.json`, `match.json`, `worlds.json` and `emulator.json` (verdicts, keys, Sobol, step 6).
- `discriminate_v1.py` and `out/discriminate-v1/` (rows 28, 37, 38). The folder holds:
  - `freeze.json`, the designs for each stage (`designs-1.json` to `designs-3.json`) and the scores for each stage
    (`scores-1.json` to `scores-3.json`, every switch x design x statistic);
  - `floor.json` and `floor-first-run-failed.json`;
  - `result.json` (stage-3 verdicts, intervals and P(tell apart)) and `classifier.json` (row 37).

## Run 6: row 31's ensemble re-run on the final base B1 (27-28 Nov)

A process check on spent targets and spent seeds, not evidence. `emulator_v6.py` repeats run 5 (`emulator_v5.py`, base
Vbc, 20 Nov) on B1, the base the final calibration kept (D0029-D0031). Its docstring is the registration, committed
before any run, with four amendments, each committed before the result it governs. The changes from run 5 are forced
by the base or by later decisions:

- B1 is world.py's defaults, so no base string is set, and every job asserts the release base.
- Q_RUN is centred on .74.
- G_STAB and S0 are varied again, and FACT_G_STAB enters for E10.
- G9_R102's storage rates are the G9 dials, with the AS range widened one octave so that B1 lies inside it.
- E10 is read as advice.

Amendments 1-3 exempt two path helpers that the emulator itself imports (`layout.py`, `targets_files.py`) from the
frozen-copy checks. Amendment 4 drops V8E_r_value_pre, whose band is read on a key this run does not record. Run 5 read
it on the plain key with c2's band.

**Run.** Local, 3 workers. 1,024 target runs and 64 evaluator runs, none failed, in about 10.5 hours. The placement
table is in `out/v6/placement.json`. FLOOR PASS (FL1-FL7 at noise .3 and .6). PIPELINE WORKS (18 of 33 keys emulated
at c000). check: 24/24 bit-identical.

**Survival (33 keys).** All 8 configurations SURVIVE (NROY share .0011-.0016), and none is out of reach. The B1 point
is kept in every configuration. The G9_R102 off point (run 5's Vbc point) is RULED OUT in every configuration, on
P13_summer_loss (I 3.2-3.6). The largest I at B1 is G1R_pav, 2.2-2.7.

**Advice** (unweighted; ROBUST only if every survivor has the same clear sign at 3 SE):

| comparison | run 5 (Vbc) | run 6 (B1) |
|---|---|---|
| E1 | ROBUST (+) | ROBUST (+) |
| E2 | ROBUST (+) | ROBUST (+) |
| E3 | ROBUST (-) | **UNSETTLED** (every mean negative; c010, c101 and c111 have no clear sign) |
| E6 | UNSETTLED | UNSETTLED (every mean positive; c000 and c001 have no clear sign) |
| E7 | UNSETTLED | UNSETTLED (every mean positive; 3 of 8 have a clear sign) |
| E8 | ROBUST (-) | ROBUST (-) |
| E9 | UNSETTLED | UNSETTLED (all near 0) |
| E10 | ROBUST (+) | ROBUST (+) (g .22-.24 without item memory, .46-.48 with it) |

E3's change is a result of the re-run, not something to fix. Per-configuration means and signs are in
`out/v6/summary.json` and `emulator.json` (step6). The other outputs in `out/v6/`:

- `design.json`, `floor.json`, `match.json` and `worlds.json`.
- `runs.json`, compacted: its design rows carry no `u`, which is in `design.json`.
- `check.json`, `corners.json`, `trace.json` and `freeze.json`, with scratch paths replaced.

**The frozen copy, from this repository (30 Nov).** `freeze` now copies the 22 files from this repository's own
working tree and records their SHA-256 and the HEAD commit; nothing in run 6 reads git history. The run took its copy
with `git show` at B1's commit in the history it was first run in, which this repository does not carry, and
`out/v6/freeze.json` is that record. The two copies are equivalent. 18 files are byte-identical. `world.py` here only
adds switches whose defaults are off (byte-identical when off). `evaluator/compile.py` and `levers.yaml` read the
evidence levels from `evaluator/levels.yaml` instead of the programme's board file, with the same 35 id -> level
pairs, so `levels.yaml` takes the board file's place in the copy. Both copies were built and `freeze`, `check`,
`trace`, `corners` and single jobs run from each gave the same outputs.
