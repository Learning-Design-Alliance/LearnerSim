# V8E_value_to_ach on the source's estimand: latent, ability-controlled (2026-11-04; spent seeds 0-4; exploration, not counted)

Script: `traces/value_to_ach_latent.py` (patterns.main unchanged; in-memory hooks on world.build, world.school_day and
patterns.v8e_stats; effort and the extra observed tests are read on branches, so the main stream is not drawn). Arm:
c2 + GAME_HARD 2 + GAME_BASE -6.25 (`gb625`, as `value_pre_harness.md`). Every seed reproduces the stored
`V8E_value_to_ach` (.076 .088 .089 .068 .065) and `V8E_r_value_pre` exactly, and the day-180 snapshot equals patterns'
`value_y2` / `level_y2` (max |d| 0). 5 reruns of spent seeds, one core, ~4 min each. Per-learner arrays are synthetic and
stay in the working copy (`vta/`). Nothing under the programme's private research folder or `a separate study` was opened; no
world/score/targets/patterns edit.

**Source** (blind review 11-04, Part B): Garon-Carrier et al. 2016, latent CLPM, value -> later maths **-.01 (G1 -> G2),
.02 (G2 -> G4)**, ns, controlling prior maths and ability (Block Design). Proposed band (-.06, .07).
**Adversary** (11-04): the harness row (observed post | observed pre, latent value, no ability) is a different quantity;
pre-test error and omitted ability could make it positive with a zero latent path. This trace sizes both.

## Definitions

- Latent maths = mean theta over the maths components (patterns' `level_y2`). Latent value = `w.value[:, MATHS]`.
- Ability = `w.b` (world.build: learning rate `RATE_B * b`, capacity `0.8 b`, ceiling `exp(.25 b + .15 h)`). `h` (home)
  is the other input to the ceiling and to theta0; "+ b + h" is reported as the fuller "general ability" control.
- Standardised OLS (all variables z-scored), coefficient on value. Mean over 5 seeds, SE = SD/sqrt 5.
- Lags. The run is two school years of 180 days with the summer at day 180. **Value at day 0 is the initial draw** (no
  feedback history; r(value, b) .00), so the waves with formed value are day 85 (VS6 wave) and day 180 (`value_y2`).
  Source-like lags: **day 85 -> 255** (one calendar year, across the summer; G1 -> G2) and **day 180 -> end** (one school
  year; the harness's own window). Two-year analogue (G2 -> G4): day 0 -> end.

## 1. The source's estimand (latent outcome | latent prior + ability)

| lag | + b (source's control) | no ability control (a) | + b + h | r(value, b) |
|---|---|---|---|---|
| day 85 -> 255 (~1 yr incl. summer) | **+.041** (.004) [.042 .052 .047 .035 .031] | +.034 (.004) | +.021 (.003) | .19 |
| day 180 -> end (school yr 2) | **+.028** (.004) [.041 .035 .022 .023 .017] | +.023 (.005) | +.013 (.003) | .21 |
| day 85 -> end (~1.5 yrs) | +.044 (.005) | +.035 (.005) | +.017 (.002) | .19 |
| day 0 -> 180 (initial draw) | +.068 (.004) | +.075 (.006) | +.067 (.004) | .00 |
| day 0 -> end (2 yrs; initial draw) | +.068 (.006) | +.077 (.010) | +.067 (.006) | .00 |

- At the source-like lags with formed value the path is **+.03 to +.04**: inside about ±.05 of the source's points and
  inside the proposed band (-.06, .07), but 7-10 SE above zero and .01-.05 above both source points. Small and positive,
  not null.
- **b is not a confounder here; it is a mild suppressor.** Adding b raises the path (.034 -> .041; .023 -> .028),
  although value correlates .19-.21 with b. The confound the adversary named sits in `h`: + b + h takes the path to
  **+.013 to +.021**, on the source's .02. So "ability control" in the model depends on which parameter is read as the
  source's Block Design; b alone does not remove it.
- Day-0 value (an exogenous draw that sets the fixed interest e) gives +.07 at both lags: value's learning effect with
  no achievement feedback inside it. It is the model's "pure" value -> achievement path, at the band's ceiling.

## 2. (b) Observed pre-test as the prior control (measurement-error part)

| lag | latent outcome, latent prior + b | latent outcome, **observed** prior + b | observed prior, no b | observed post, observed prior (harness form) | observed post, observed prior + b |
|---|---|---|---|---|---|
| day 180 -> end | +.028 | **+.069** (.005) | +.050 | **+.077** (stored row) | +.094 |
| day 85 -> 255 | +.041 | +.065 (.009) | +.013 | | |
| day 85 -> end | +.044 | +.070 (.009) | +.016 | +.008 | +.050 |

(Day 85 and day 0 prior tests are a default maths test on a branch; at day 85 it covers only the components taught so far,
so the without-b readings at that wave are poorly comparable. Day 180 uses the harness pre-test itself.)

Sizing the harness row for the source's window (day 180 -> end), in steps:

| step | path | change |
|---|---|---|
| harness: observed post, observed pre, value, no ability | +.077 | |
| + b | +.094 | +.017 (b suppresses; does not deconfound) |
| latent post instead of observed post | +.069 | -.025 |
| latent prior instead of observed pre (**measurement error in the pre-test**) | **+.028** | **-.041** |
| + h | +.013 | -.015 |

So of the harness's .077, about **.04 is pre-test measurement error** (the adversary's mechanism; the blind review's
illustrative +.03 was close), about .02-.03 sits on the post-test side, and the remainder on the source's estimand is
+.03 (b) / +.01 (b + h). The harness row overstates the source's quantity by roughly 2.5x to 6x.

## 3. Mediation (product of coefficients, latent outcome | latent prior + b)

Mediators over the lag: mean practice effort tau (maths, read on a branch every 15 days) and maths retrievals
(`prac_n` change).

| lag | total | indirect via effort | direct given effort | indirect via retrievals | direct given retrievals |
|---|---|---|---|---|---|
| day 85 -> 255 | +.041 | +.091 (.005) | -.049 (.005) | +.030 (.003) | +.012 (.005) |
| day 180 -> end | +.028 | +.069 (.005) | -.041 (.005) | +.022 (.002) | +.006 (.005) |

- The positive path runs **through practice**: through retrievals it is +.02-.03 of a +.03-.04 total, leaving a direct
  path of ~.01 (ns in 2 of 5 seeds at yr 2).
- The effort index "explains" more than the total, leaving a negative direct path (-.04 to -.05). Effort tau contains
  value itself (V8F_AV .35) plus pi, state, goals and identity; the negative remainder is a route not traced here
  (candidate: value's link to accuracy-based f_bach, so that at equal latent level higher value marks learners whose
  accuracy ran ahead of their level). Read the effort split as an upper bound on the effort route, not as a clean
  decomposition. For scale: `value_pre_harness.md` §5 found V8F_AV = 0 takes the harness row .077 -> .055.

## Verdict

**On the source's estimand at a source-like lag, the model's value -> later maths path is near 0 in the sense the
question set: +.041 (SE .004) over one calendar year and +.028 (SE .004) over school year 2, with b as the ability
control. That is inside ±.05 of Garon-Carrier's -.01 / .02 and inside the proposed band (-.06, .07).** It is reliably
positive (not zero) and sits .01-.05 above the source points; with h added it is +.01-.02, on the source. The harness
row's .077 is mostly harness: pre-test measurement error (~.04) and the post-test side (~.02-.03). The adversary's
objection is confirmed in size: a band on the latent estimand must not be applied to the harness row as computed.
The one reading at the band's ceiling is value at day 0 (+.07), the initial draw with no feedback in it.

## Rivals and limits

1. **Which parameter is "ability".** b alone suppresses; b + h deconfounds. Block Design is a test, not a parameter, so a
   matched control would be a noisy ability readout (as `V8E_ach_to_value_ab` uses `readout(b, .85)`), which would
   leave part of the confound in. Not run here.
2. **Lag mismatch.** The model has two school years; the source's G2 -> G4 is two years with formed value at both ends.
   The model's only two-year lag starts from the initial draw, so the two-year row is not comparable.
3. **Latent maths = mean theta**, not the expected test score (K15's definition for SU5). Other latent summaries could
   move these by a few hundredths; not checked.
4. 5 spent seeds; exploration, not counted. Rule 10b: ledger entry needed (`discovery_ledger.py --add`, measurement
   check, 5 runs).
