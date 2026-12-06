# Value-stack pilot: one maximin design over c_A, a_V, c_P and GOAL_SCALE (exploration, not counted)

Rule written 2026-11-05 (Denver), before any pilot run. **Nothing has been run.** `a working note not in this repository` is
written and **not started**. It refuses to start until two things are true: the v8h re-fit's read is written (the
"## Results" section of `traces/v8h_refit.md`, empty when this was written), and the main session sets
`PILOT_GO=1`. This keeps the pilot from steering that pre-stated fit. Source:
`reviews/2026-11-05-santner-computer-experiments.md` ("Recommended pilot"), decision.

## Hard rule: held-out targets are never read

**AT4_r and P8_pre_post are never read**, as in the v8h re-fit's hard rule. No objective, gate, index, emulator,
main-effect plot or side note opens either key. The pilot's read script, not yet written, must leave both keys out of
the statistics it loads. Spent seeds 0 and 1 only. Nothing is staged or registered from this pilot.

## Design

- **Box** (the re-fit's grids, `traces/v8h_refit.md` block V and block G): V8F_CA [0, .50], V8F_AV [.15, .60],
  V8F_CP [0, .50], GOAL_SCALE [.15, .80], uniform in each value. The rest of the stack is exactly `a working note not in this repository`'s
  (the same S and H strings as `a working note not in this repository`). holds a_V at .35 in the re-fit. The pilot still spans a_V,
  as names it.
- **Fit points**: 40, a maximin Latin hypercube (10d, d = 4), the best of 1,000 random LHDs by smallest pairwise
  distance (`history.maximin_lhd`), generator `numpy.random.default_rng([20261031, 134])`. Smallest distance in
  the unit cube is .239, against a median of .158 for one random LHD. Values are rounded to 4 decimals.
- **Held-out points**: 10, uniform over the box, drawn from the same generator after the LHD.
- **Runs**: every point on seeds 0 and 1, full size, patterns (`patterns.py` with the v8h harness flags) and
  self-concept (`explore_selfconcept.py`). That is 50 x 2 x 2 = 200 runs, tag `vlhs-<point>`, at most 3 cores.
  The review's "about 100 runs" counted points x seeds. The re-fit's `v8hrf-*` runs may join as extra training
  points (any design, Santner et al. p. 193). They never join the held-out set.
- **Rows**: V8E_r_value_pre_gc4 (on the union band, .098-.271), V8E_ach_to_value, r(effort, pre),
  r_P_value_within_a70, DV1_r_maths_verbal, G1R_map, G1R_pap, G1R_pav, G2_share, H1_bottom, H1_top, S1_harvesters.

## Success rule (from and the review, written before any pilot run)

0. **Floor.** The Sobol' code must pass its floor first (`traces/sobol_floor.md`). **As of this writing the floor
   FAILS** for hm_gp.py's ridge-mean GP and for the constant-mean variant at noise ratio .30. So the pilot's Sobol'
   step cannot run until a new floor rule, decided by the main session, has passed. The review's own step 0 (the same
   g-function test on this 50-point design, noise at each row's measured noise-to-signal ratio, analytic T within ±.10,
   order correct, dummy T < .05) is part of that.
1. **Gate.** For each row: held-out R² ≥ .7 and 2-SD coverage between .80 and 1.0 on the 10 held-out points
   (`hm_gp.py`'s measures, nugget fixed at the replicate seed variance). A row that fails is listed, and none of
   its indices are read.
2. **Verdict.** The method earns a place in the calibration process (a standing step before any multi-knob re-fit,
   logged under 19b) if, for gated value rows, either of these holds:
   (a) It settles a form sign that the one-at-a-time re-fit could not. That means one of: a knob the fit block
   assigns to a row has T_i < .05 with its main-effect range under one between-seed SD (the knob does not move the
   row); or two rows have S_cA ≥ .7 each and main-effect functions in c_A correlated ≥ .95 (fixed ratio confirmed);
   or the reverse of either (the sign does not hold where stepping suggested it did).
   (b) The emulator predicts an interior point, not evaluated by the re-fit, with every gated calibration row at
   least one predictive SD inside its band, and that point, run on all five spent seeds, lands within two predictive
   SDs of the prediction on every gated row.
   **It fails** if the gate fails on more than half of the value rows, or if (b)'s confirmation misses on any row. It
   then stays an exploration tool, and the process ledger records the use as `no-effect` with its cost.
3. Either way, the result is compared with the re-fit's own conclusion and both are reported side by side. If they
   disagree, neither overrides the other; the disagreement goes to the next fresh-eyes audit.

## The design (point, c_A, a_V, c_P, GOAL_SCALE)

| point | V8F_CA | V8F_AV | V8F_CP | GOAL_SCALE |
|---|---|---|---|---|
| fit00 | 0.1159 | 0.4783 | 0.3919 | 0.3235 |
| fit01 | 0.0147 | 0.4687 | 0.2853 | 0.5507 |
| fit02 | 0.3242 | 0.5169 | 0.2556 | 0.4327 |
| fit03 | 0.4158 | 0.2759 | 0.4916 | 0.6079 |
| fit04 | 0.4344 | 0.2166 | 0.1919 | 0.4103 |
| fit05 | 0.4802 | 0.2647 | 0.4536 | 0.2500 |
| fit06 | 0.4998 | 0.5096 | 0.4811 | 0.6550 |
| fit07 | 0.1473 | 0.5619 | 0.0926 | 0.7171 |
| fit08 | 0.0038 | 0.4150 | 0.1379 | 0.5866 |
| fit09 | 0.0583 | 0.5498 | 0.4150 | 0.6776 |
| fit10 | 0.3060 | 0.2310 | 0.3755 | 0.5663 |
| fit11 | 0.1812 | 0.4934 | 0.1768 | 0.2819 |
| fit12 | 0.2985 | 0.3176 | 0.2451 | 0.2212 |
| fit13 | 0.3690 | 0.5769 | 0.3285 | 0.1529 |
| fit14 | 0.4576 | 0.2468 | 0.0101 | 0.7831 |
| fit15 | 0.2105 | 0.3531 | 0.3161 | 0.2712 |
| fit16 | 0.2601 | 0.4480 | 0.2312 | 0.3481 |
| fit17 | 0.4403 | 0.5329 | 0.0605 | 0.6994 |
| fit18 | 0.1520 | 0.2602 | 0.1270 | 0.7959 |
| fit19 | 0.3792 | 0.4233 | 0.2163 | 0.7267 |
| fit20 | 0.1054 | 0.3441 | 0.3492 | 0.7377 |
| fit21 | 0.1956 | 0.4331 | 0.3685 | 0.6388 |
| fit22 | 0.0797 | 0.3359 | 0.0363 | 0.5226 |
| fit23 | 0.0735 | 0.4052 | 0.0809 | 0.3867 |
| fit24 | 0.1699 | 0.1873 | 0.1200 | 0.1838 |
| fit25 | 0.3878 | 0.5999 | 0.4033 | 0.3958 |
| fit26 | 0.1348 | 0.3070 | 0.2070 | 0.4899 |
| fit27 | 0.0971 | 0.4584 | 0.4443 | 0.4663 |
| fit28 | 0.3434 | 0.1759 | 0.4721 | 0.3308 |
| fit29 | 0.2362 | 0.3938 | 0.1577 | 0.6330 |
| fit30 | 0.3556 | 0.3681 | 0.0700 | 0.6049 |
| fit31 | 0.2758 | 0.1975 | 0.1698 | 0.4546 |
| fit32 | 0.2430 | 0.3212 | 0.2969 | 0.7515 |
| fit33 | 0.4674 | 0.3856 | 0.2700 | 0.2969 |
| fit34 | 0.3355 | 0.5273 | 0.0213 | 0.5255 |
| fit35 | 0.4002 | 0.1546 | 0.1033 | 0.5057 |
| fit36 | 0.0269 | 0.1690 | 0.3119 | 0.2035 |
| fit37 | 0.2746 | 0.5827 | 0.4280 | 0.3641 |
| fit38 | 0.0399 | 0.2930 | 0.0469 | 0.1816 |
| fit39 | 0.2186 | 0.2187 | 0.3503 | 0.2318 |
| held00 | 0.0342 | 0.2676 | 0.2377 | 0.7398 |
| held01 | 0.3967 | 0.4064 | 0.3188 | 0.7832 |
| held02 | 0.3076 | 0.1673 | 0.3375 | 0.6798 |
| held03 | 0.1955 | 0.2224 | 0.3732 | 0.7000 |
| held04 | 0.0173 | 0.4314 | 0.0260 | 0.7710 |
| held05 | 0.4802 | 0.1831 | 0.4357 | 0.2032 |
| held06 | 0.1092 | 0.3691 | 0.0436 | 0.1706 |
| held07 | 0.4779 | 0.5979 | 0.0571 | 0.7714 |
| held08 | 0.0762 | 0.2355 | 0.2859 | 0.6063 |
| held09 | 0.1957 | 0.5894 | 0.4257 | 0.5792 |

## Amendment 1 (written 2026-11-04 Denver, 21:58, after the job started and before any run finished; main session's brief of the same evening)

The v8h re-fit's read is written (`traces/v8h_refit.md` "## Results"): c_A pushes r(value, pre) gc4 (needs c_A <= ~.22)
and VS6 (needs c_A >= ~.23) to opposite edges. The pilot is now the designed test of whether any (c_A, a_V, c_P,
GOAL_SCALE) holds both, or whether the conflict is structural (history-matching logic). Under the emulator is
rig 2e: it screens and never decides. These clarifications are fixed before any pilot output is read:

1. **Rows.** Rule 2 (b) speaks of "every gated calibration row", so the emulated rows are the design's list above
   **plus every other calibration row of `score_v8h.SPEC`** (V8E_r_value_beta, V8E_stab_value, V8E_C2_class_support,
   V8F_EY4_within_r, V8E6_VS6_within_ar, V8E2_r_sc_pre, V8F_TE1, V8F_TE3, V8E4_PF2 and the self-concept rows), the
   report-only rows (V8E5_effort_on_value_given_sc, P2-SC) left out, and r(value, pre) on the union band
   ([sealed], [sealed]). AT4_r and P8_pre_post are deleted from every loaded file before anything else reads it.
   The G rows (G1R_*, G2_share, H1_*, S1) are emulated and reported but, having no calibration band, enter no screen.
2. **Emulator.** `sobol_gp.Emulator` (hm_gp.py's ridge-quadratic mean plus ARD GP) on the unit cube of the box, the
   nugget fixed at the pooled within-point seed variance of the pilot's fit points (GP_NOISE=replicates). The re-fit's
   `v8hrf-*` arms and `v8h` join the training set (all their seeds, k per point); they never join the held-out set.
   Gate per row as rule 1: held-out R² >= .7 and coverage of the 2-SD interval (f variance plus the held-out point's
   own two-seed noise) in [.80, 1.0].
3. **No Sobol, no Morris.**: no Sobol index is computed. Rule 2 (a) is written in Sobol terms, so (a) is not
   read. No Morris run is part of this rule. Only 2 (b) and the structural reading below apply.
4. **Screen.** 200,000 uniform points in the box. A point is **joint-feasible** when every gated calibration row's
   emulator mean is inside its band by at least (its between-seed SD, the margin, from the pooled seed
   variance) + 1 predictive SD (sqrt(f variance + seed variance / 5): a five-seed mean). Rows that fail their gate are
   not screened and are listed. If some point is joint-feasible, the pick is the one maximising the smallest
   (margin / required margin) over gated rows; it must not be an evaluated point. If none is, the same screen is run
   on r(value, pre) and VS6 alone: **no point holding those two, with both emulators gated, records the conflict as
   structural** (form triage, audit on record). If those two can be held but other rows block, that is reported
   as what it is, with the blocking rows named.
5. **Rig 3 decides.** The pick is run at full size on spent seeds 0-4 (patterns and self-concept, `vlhsc-pick` tag)
   and judged as the re-fit's step 3 qualification (every non-report-only row >= 1 between-seed SD inside, no gated
   harm vs base-v8h or v8h, AT4 and P8 excluded). The confirmation part of 2 (b) (every gated row within 2 predictive
   SDs of the prediction) is read from the same run. Only that run's result counts.

## Amendment 2 (written after the job finished, before any output was read or any emulator fitted)

fit06 (c_A .4998, c_P .4811) did not run on either seed, patterns or self-concept: `world.build` refuses it ("V8F
shares exceed 1": V8F_HS + V8F_CS² + V8F_CP² + V8F_CA² must be <= 1, with HS .50 and CS .20, so c_A² + c_P² <= .46).
The box has an infeasible corner. fit06 is dropped (39 fit points); no held-out point is affected. The screen samples
only the feasible part of the box (c_A² + c_P² <= .46). 196 of the 200 runs exist.

## Results

(Read 2026-11-05 Denver by `python3 traces/value_lhs_pilot.py` after amendments 1 and 2; `out/value-lhs-pilot.json`.
196 runs (fit06 infeasible), 39 fit points + 11 re-fit arms for training, 10 held-out points. AT4_r and P8_pre_post
were deleted from every file on load and never read. No Sobol index, no Morris, no direct comparison of pilot runs.)

### Gate (rule 1): held-out R² >= .7 and 2-SD coverage .80-1.0

| row | band | R² | coverage | z-SD | seed SD | gate |
|---|---|---|---|---|---|---|
| V8E_r_value_pre (union) | (.098, .271) | .99 | 1.00 | 0.54 | .017 | pass |
| **V8E6_VS6_within_ar** | (.17, .76) | .97 | **.70** | **2.13** | .011 | **FAILS** (overconfident: the intervals are too narrow) |
| V8E_r_value_beta | (.59, .85) | .99 | 1.00 | 0.33 | .020 | pass |
| V8F_EY4_within_r | (.33, .77) | .98 | 1.00 | 0.78 | .014 | pass |
| V8E_stab_value | (.43, .80) | 1.00 | 1.00 | 0.26 | .015 | pass |
| V8E_r_P_value_within_a70 | (.18, .29) | .99 | 1.00 | 0.56 | .031 | pass |
| V8E4_PF2_value_direct | (-.10, .06) | .92 | 1.00 | 0.67 | .014 | pass |
| V8E_ach_to_value | (.035, .094) | .50 | .90 | 1.22 | .012 | FAILS |
| V8E_r_effort_pre | (.25, .35) | .88 | .90 | 1.18 | .020 | pass |
| V8E_C2_class_support | (.16, .76) | .90 | 1.00 | 0.08 | **.233** | pass |
| DV1, DC4, RE1, RE2, RE4_coef, RE4_r | | .80-.96 | .90-1.00 | | | pass |
| V8E2_r_sc_pre, TE1, TE3, BF1, BF2, DC1 | | -1.9 to .33 | 1.00 | | | FAIL (rows the box barely moves) |
| G rows (no band, report only) | | G1R_map .92, G2 1.00, H1_bottom .99 pass; G1R_pap .48, G1R_pav, H1_top, S1 fail | | | | |

Value rows (r(value, pre), VS6, r_value_beta, EY4, stab, r_P_value, PF2, ach -> value): 2 of 8 fail the gate, so the
method does not fail on rule 2's "more than half" clause.

### Screen (amendment 1, 4): no joint-feasible point

On 200,000 feasible points, **no point** has every one of the 14 gated calibration rows inside by (seed SD + 1
predictive SD). This is degenerate in one row: V8E_C2_class_support's pooled two-seed SD (.233) is close to its band's
half-width (.30), so it fails that margin at every point; without C2, 3 points of 200,000 pass. Reported, not used:
under rule 2 (b)'s own wording (1 predictive SD) 8,617 points pass, and under the margin alone (1 seed SD) 826;
r_P_value_within_a70 is the row that removes most of the box under every criterion.

**The pair test cannot be read.** VS6's emulator fails its gate (coverage .70, z-SD 2.13), so under PLAYBOOK 5e it is
not used: the emulator neither finds nor rules out a region holding r(value, pre) and VS6 together. Amendment 1 (4)'s
structural reading needs both emulators gated, so **the conflict is not recorded as structural by this pilot**, and
with no joint-feasible pick there is **no rig 3 run** (amendment 1 (5)). The re-fit's form sign (c_A pushes the two rows
to opposite edges, read from simulator runs) stands as it was, at form triage, neither confirmed nor overturned.

### Verdict (rule 2)

(a) is not read (no Sobol). (b) has no candidate. Neither earns the method a standing step, and it did not fail
by the gate clause: **the pilot is not adopted; the emulator stays an exploration tool** (process ledger `no-effect`).
Side by side with the re-fit (rule 3): the re-fit says no c_A holds both rows at a_V .35, c_P .30, GOAL_SCALE .30; the
pilot can say nothing about VS6 across the other three knobs. No disagreement, so nothing goes to the audit.
What would let it answer: a VS6 emulator that passes (its nugget at the two-seed replicate variance looks too small
for its held-out error, or VS6 needs more seeds), and a margin rule that does not make C2 impossible. Both are a new
pre-stated rule for the main session, not an amendment here.

## Amendment 3 (written and committed before any direct comparison of pilot runs)

The emulator screen did not decide. Under, with no emulator:

1. **Data.** The 196 completed pilot runs (49 points: fit00-fit39 except fit06, and held00-held09), 2-seed means
   (seeds 0-1). AT4_r and P8_pre_post are deleted on load, as before.
2. **Eligible.** A point is eligible when its 2-seed mean of r(value, pre) gc4 is inside the union band (.098, .271)
   and its VS6 (V8E6_VS6_within_ar) is inside (.17, .76).
3. **Pick.** Among eligible points, the largest minimum standardised margin over the 14 emulator-gated calibration
   rows of the Results above (r_value_beta, stab_value, C2, r_P_value_within_a70, EY4, r(value, pre), r(effort, pre),
   PF2, DV1, DC4, RE1, RE4_coef, RE4_r, RE2). A row's margin is (distance inside its band) / (its between-seed SD),
   the SD being the pooled within-point seed SD of the pilot (`seed_sd` in `out/value-lhs-pilot.json`). Ties (equal to
   3 decimals) go to the smallest Euclidean distance, in unit-box coordinates, to the current values (c_A .30, a_V .35,
   c_P .30, GOAL_SCALE .30).
4. **Rig 3.** The pick runs at full size on spent seeds 0-4, patterns and self-concept, tag `vlhsc-pick`
   (`a working note not in this repository`, resume-safe, at most 3 cores).
5. **Pass** only if every one of the 14 rows has its 5-seed mean at least one 5-seed between-seed SD (ddof 1) inside its
   band (`score.edge_rows`). The other calibration rows and harm are reported, not gated, and the harm judge is
   not run (it would load AT4_r and P8_pre_post).
6. **No eligible point, or a rig 3 failure,** records the r(value, pre)/VS6 conflict as structural on this box, and
   value-ach-to-value-row and value-form go to form triage (audit `traces/audit_value_rows.md` on record).

### Amendment 3 results (`python3 traces/value_lhs_direct.py`, `out/value-lhs-direct.json`)

**Direct comparison (seeds 0-1, no emulator).** 8 of 49 points are eligible. The pick is **fit15** (c_A .2105, a_V .3531,
c_P .3161, GOAL_SCALE .2712), with a minimum margin of +0.77 SD (r_P_value_within_a70) and VS6 at .171 on two seeds. The
next is fit32 at +0.72. Prior written before the run: `out/ledger/prior-value-lhs-confirm.json` (p pass .12).

**Rig 3 (`vlhsc-pick`, full size, spent seeds 0-4, `a working note not in this repository`): FAILS.** 13 of the 14 gated rows are
at least 1 SD inside. **r_P_value_within_a70 is .268 in (.18, .29), +0.72 SD.** r(value, pre) is .236 (+1.30 SD).
VS6 (not gated) is .187 (+0.83 SD): inside its band, but under the margin. ach -> value (not gated) is .085
([sealed] SD). Harm was not judged (amendment 3 (5)). AT4_r and P8_pre_post were not read.

**Under the conflict is recorded as structural on the pilot's box.** Holding r(value, pre) and VS6 together
pushes another value row (here the P-value link) to its edge, and VS6 itself stays within 1 SD of its floor.
value-ach-to-value-row and value-form go to form triage (audit `traces/audit_value_rows.md`). This is stated
narrowly: one pick on 49 points failed, on a row that is not one of the pair.
