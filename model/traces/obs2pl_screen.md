# OBS_2PL screen (PROCESS §19b, PLAYBOOK §3 SCREENED and §6; spent seeds 0-4; exploration, not counted)

Rule written 2026-11-04, after the switch was built and checked (byte-identical off) and before any OBS_2PL-on run.

## The switch (world.py, response.py)

carries the observation-model study's sourced constants (the observation-model study,
`out/timss_item_params.json`, `out/eedi_1pl_2pl.json`) into the simulator behind `OBS_2PL` (default 0):

1. **Item difficulty.** Total SD of delta = `OBS_B_RATIO` (.61, TIMSS 2019 G4 SD b / SD theta, scale-free) x
   `OBS_ABILITY_SD` (the simulator's ability SD, below). The component term keeps its .3 (`OBS_COMP_SD`); the item term
   becomes sqrt((.61 x 1.28)^2 - .3^2) = **0.72** (was .6), so the total is **0.78** (was 0.67). A composite item has no
   component term, so its single term becomes 0.78 (was .5). `test_score`'s fresh items get the same .3 + .72. The
   draws are the same main-stream normals, rescaled, so no draw is added or moved.
2. **Discrimination.** Each item gets a = exp(N(0, .31)) (`OBS_LOGA_SD`; all-format TIMSS value, used for
   multiple choice) or exp(N(0, .25)) for constructed response (`OBS_LOGA_SD_CR`; TIMSS CR 1-point). The simulator
   distinguishes formats per item (`w.item_mc`); composite items are CR under `COMPOSITE_CR`. a multiplies ability minus
   difficulty only (`world.item_eta`): `attempt`, `answer_short`, `answer_kind`, `test_score` and the P12 harness's
   answers. Memory, idio, effort, the v8e4 term, overload, assist and boosts stay outside it. log a has mean 0 (median
   a 1; mean a 1.05). Streams: `[seed, 2201]` (world items), `[seed, 2202]` (`test_score` fresh items, per learner),
   `[form, 2203]` (a fixed form's items, the same when the form is given again).
3. **MC guessing.** The response model already has an MC guessing branch: `response.observed` returns
   c + (1 - c)(q + recognition) with c = keyed/options, i.e. **.25 on the default four options, one keyed**. Under
   OBS_2PL, c on four options with one keyed is `OBS_C_MC` = **.18** (TIMSS 3PL median),
   via `response.GUESS`, which `world.build` sets. Other instruments (FCI five-option, M2 three-option, MC5) keep
   keyed/options: the source speaks to four-option items. A disengaged guess (`response.floor`) stays a uniform pick
   at .25, and the harness correction (p - .25)/.75 in patterns.py keeps its source's formula.
4. **Not touched.** IDIO_SD stays .35 (a bounded judgement in [0, .35]; the study's bound is < .35). SLIP, KN_K,
   the rater SD and the learner's confidence logits (patterns.py HC1 and EE harnesses, a judged chance, not an answer)
   are unchanged.

### The ability SD and the conversion

The README's 0.98 logits assumed an ability SD of 1.6. The 1.6 in `ability(theta) = 1.6 log(theta / .6)` is a scale
coefficient, not the spread. The spread TIMSS's ratio refers to is the SD of ability across learners facing one item,
so it is read as the SD across learners of ability(theta) within a component, RMS over the components taught so far
in the four taught domains, on the base arm (below), spent seed 0, N 1500, OBS_2PL off (`traces/obs2pl_ability_sd.py`;
the school-day loop only, without patterns.py's harness branches):

| day | 0 | 90 | 180 | 270 | 360 |
|---|---|---|---|---|---|
| SD (mean of 4 domains) | 0.76 | 1.20 | **1.27** | 1.23 | **1.29** |

`OBS_ABILITY_SD` = 1.28, the mean of the two year-end reads (days 180 and 360). Before the first component is taught,
the spread is the start spread (0.76); from day 180 it is stable within .06. Registered as `structural`
(model-derived), not sourced.

## Byte-identity (before any screen run)

With OBS_2PL unset, `patterns.py --seed 0` on the base arm reproduces the stored `c2-gh2-gb-6.25` seed 0 output
statistic for statistic (every key but run time and version), as does the pre-change code; `OBS_2PL=0` explicit,
seed 1, likewise. `checks.py` class `Obs2PL` holds it (`test_off_reproduces_base_arm`, plus world-level tests).

## Screen rule

- **Base arm.** The c2 stack + GAME_HARD 2 + GAME_BASE -6.25 (`a working note not in this repository` `vpre`'s C2), existing
  runs `c2-gh2-gb-6.25` (patterns) and `c2gb625-h42.0` (self-concept, `explore_selfconcept.py`; H 42 is the default).
- **Arm.** The same + `OBS_2PL=1`: tags `c2-gb625-obs2pl` (patterns) and `c2gb625-obs2pl` (self-concept).
  `a working note not in this repository obs2pl`. Seeds 0-4 (spent). At most 3 cores.
- **No constant is re-fitted in this screen.** If a calibration row leaves its band, that is reported; any re-fit is a
  separate step whose rule is written before its runs.
- **Harm.** Every live pattern under the gated harm rule (`score.judge(base, arm, pids, seeds, mode="gated",
  ref=REF)`, pooled reference `out/harm-reference.json`), as in `out/audit/gbase-refit.txt`'s script
  (`traces/value_pre_screen.py`): judged against the base arm (the decision) and, for information, against the
  reference c2 run `r7psi0-ca0.30-bi0.40`. Pattern pass counts (of 5) are reported for every live pattern, base and arm.
- **Calibration rows.** Every row of `score_v8g_c2.SPEC.calibration` (V8F_CALIB from patterns; the self-concept rows
  on their registered readouts), 5-seed means, base and arm, in band or out. A row out of band on the arm and in band
  on the base is "left its band".
- **Every banded row**, held-out and tuned kept apart by their `targets.yaml` role (tuned / held-out / diagnostic):
  5-seed means, base and arm, the paired difference and its SE (SD of the five per-seed differences / sqrt 5), in band
  or out on each. A row **moved** when |difference| > 2 SE of the paired difference. Among held-out rows, "better" means
  in band on the arm and out on the base, or, out on both, nearer its band (distance to the nearest edge) by more than
  2 SE; "worse" the reverse. Tuned rows are never read as evidence for the switch: they are the calibration
  guard. Diagnostic rows are listed only.
- **Verdict strings, written first.** `OBS_2PL SCREEN: NO GATED HARM; CALIBRATION HELD` when no pattern is harmed
  against the base and no calibration row leaves its band; otherwise `OBS_2PL SCREEN: GATED HARM ON <patterns>` and/or
  `OBS_2PL SCREEN: CALIBRATION OUT <rows>`. Either way this is a screen, not a registration: no verdict here adopts
  anything, and the seeds are spent.

- **Prior, recorded before any arm run was read** (for the discovery ledger): P(no gated harm and calibration held) = .35.
  The item-term change is modest (total SD .67 -> .78), but the discrimination spread and the MC asymptote move every
  MC accuracy and every harness that reads a format contrast (LA, P5, KP-b), and V8F_CALIB holds several rows near
  their edges.

## Result

Filled after the runs, below this line, by `traces/obs2pl_screen.py` (output `out/audit/obs2pl-screen.txt`).

**Verdict (pre-stated string): `OBS_2PL SCREEN: NO GATED HARM; CALIBRATION HELD`** (4 Nov 2026; full output
`out/audit/obs2pl-screen.txt`; ability-SD read reproduced in `out/audit/obs2pl-ability-sd.txt`).

- **Byte-identity:** confirmed before the screen (pre-change code, OBS_2PL unset, and OBS_2PL=0 seed 1 all equal the
  stored `c2-gh2-gb-6.25` outputs, 421 statistics and every other key).
- **Gated harm:** none against the base, none against the reference c2 run. Pass counts that changed (of 5): B1 2->3,
  KP-b 2->4, W1 0->1, **N2 5->3** (N2_bottom [sealed] -> [sealed] against >= [sealed]; paired difference [sealed], SE [sealed], under the
  2 SE "moved" line and not gated harm; a watch item, the one live pattern that lost passes).
- **Calibration (score_v8g_c2 rows):** none left its band. V8E_r_value_pre entered (.309 -> .298, band .12-.30; it
  now sits at the upper edge). Nearest edges on the arm: V8E_ach_to_value .099 (lower .09), V8E5_effort_on_value_given_sc
  .273 (lower .25). BF1/BF2 moved inside their bands (-.161 -> -.186, -.388 -> -.442).
- **Held-out rows (40):** 8 moved > 2 SE; in band 26 -> [sealed] Better (all still out of band): LA_diff [sealed] -> [sealed] (band
  [sealed]-[sealed]), LC_rho [sealed] -> [sealed] ([sealed]-[sealed]), D1_interactivity [sealed] -> [sealed], H1_top_1101b [sealed] -> [sealed]. Worse: none. In-band
  movers: IL1_d1 [sealed], AT3_beta [sealed], D1_trap [sealed], M4_density [sealed].
- **Tuned rows (37; 4 not read by the patterns or self-concept files):** G1R_pap left its band (.022 -> .011, band
  .02-.18; not a score_v8g_c2 calibration row). BF1, BF2, P2_self_concept moved inside their bands.
- **Diagnostic rows (61):** 22 moved; in band 31 -> 31 (PH_intrusive entered, PS1_spin and G1_pap left; LB_ratio fell
  1.72 -> 1.61, further from >= 2). Reported only.
- No constant was re-fitted. Not a registration: the seeds are spent, and nothing is adopted.
