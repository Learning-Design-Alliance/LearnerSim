# Fan ablation: which multiplier carries P8b's positive r(pre, gain)? (K21; exploration, seed 0, N=500)

Script `fan_ablation.py` monkeypatches world.py (no edits). Each arm runs from the registered pre-test (day 180) to the
post-test (day 360), so the pre world is the baseline's and only the year's gains change. Registered P8b is
`P8_pre_gain` from the in-process `patterns.main()`. "Matched" puts both tests on components 0–7 (p8_check.py), and
"normalised" is r(pre, g/(1−pre)) on 0–7. Post is the day-360 score (pool 0–7). θ r is r(mean θ 0–7 at pre, its
gain). Base reproduces stored `patterns-v7k-ee-wt500-base-seed0.json` (.362) exactly; restated `lessons()` is bit-identical.
## Multipliers (world.py) and how each was neutralised

| arm | where | what it does | neutralised as |
|---|---|---|---|
| rate | 985 `rate()` | exp(.3 b + .3 value + engage + drift) multiplies lesson (999), practice (1268) and task gains | population mean, every use |
| prep | 996 | lesson gain × L/mean L (gain = G r (L−θ)/L̄) | prep = 1 |
| anchor | 998–1000 (426) | encoded with p = .3 + .7 σ(8(A−.3)), else 1/8 of gain | p → its mean per component |
| anchorhalf | + 1008 | as anchor, and the half-life KC_HALF·e^(A−.3) uses the mean A | |
| limit | 646 `limit()` | L = k̃ + Mθ grows with coupled knowledge | Mθ → its population mean (tests keep true L) |
| intrinsic | 1399 | daily R_INTRINSIC·θ·(1−θ/L), ∝ θ | θ → population mean θ per component |
| all | | rate + prep + anchor + limit + intrinsic | |
| curric | 999 | K21 stage 1: lesson gain = G r max(0, 1−θ/T), T = mean L of the component; prep dropped | |
## Results (P8b band −.25 to .10; P8a band .40–.70)

| arm | P8b reg | matched 0–7 | normalised | P8a reg | mean post | SD post | θ r |
|---|---|---|---|---|---|---|---|
| base | **+.362** | +.549 | +.686 | .905 | .358 | .289 | .881 |
| rate | **+.140** | +.440 | +.621 | .894 | .368 | .257 | .810 |
| prep | +.336 | +.522 | +.668 | .897 | .371 | .289 | .864 |
| anchor | +.389 | +.571 | +.698 | .910 | .358 | .290 | .869 |
| anchorhalf | +.353 | +.539 | +.665 | .905 | .365 | .287 | .886 |
| limit | +.314 | +.527 | +.663 | .904 | .349 | .280 | .863 |
| intrinsic | +.362 | +.534 | +.677 | .906 | .372 | .287 | .871 |
| **all** | **−.029** | +.313 | +.495 | .866 | .348 | .242 | .575 |
| curric | +.335 | +.522 | +.673 | .906 | .371 | .283 | .853 |
| curric + rate | **+.013** | +.327 | +.537 | .863 | .372 | .249 | .748 |
| all + curric | +.012 | +.322 | +.535 | .860 | .377 | .250 | .575 |

Mean pre on 0–7 is .217 in every arm. No arm collapses learning: mean post stays .35–.38, and SD post falls by at most 16%.
**Where the true-θ fan comes from.** These are slopes of the year's θ gain on pre θ, from the main world's lesson
gains logged separately. In base, lessons give +4.44, everything else gives −3.03 (forgetting of lesson gains,
practice, intrinsic growth) and the total is +1.42. With all five neutralised, lessons give +.03, the rest +.23 and
the total +.26. With all + curric, lessons give −.05, the rest +.31 and the total +.26.
## Read

- **The fan is carried by the lesson gain, as a product of correlated multipliers.** Before forgetting, lessons fan
  hard (slope +4.4). The rate term r_i carries the most: it alone takes registered P8b from .36 to .14, because it
  scales practice as well as lessons. prep and limit each take off only .03–.05, since L/L̄ and the rate fan
  multiply each other. The anchor gate does not fan; neutralising it raises P8b slightly. Intrinsic growth has
  no effect.
- **With all five neutralised the registered P8b is −.03, inside the band.** The lesson fan is gone (slope ≈ 0), but
  matched-pool +.31 and normalised +.50 remain. True θ still fans (r .58, slope +.26), all from non-lesson gains.
  The untested candidates are practice volume and effort (tau, optional practice, overload against b-linked
  capacity), forgetting floors, and the floor of the proportion-correct scale on a 0–7 pre-test that is half untaught.
  P8a stays out of band (.87).
- **Curriculum-bound lessons.** Alone (r_i kept), they barely help (.335): the r_i fan survives. With r_i flattened
  as K21 stage 1 proposes (PG1 rate SD ≈ 2% of intercept SD), the result matches the all-arm: registered +.01,
  matched +.33, normalised +.54. So stage 1 would bring registered P8b into the band. It would not remove the fan
  on a matched pool, which comes from practice/effort and measurement rather than lessons. A stage-1 run should
  report matched-pool and θ P8b and ablate practice volume next.
- Caveats: seed 0 only; arms switch on at day 180 (year 1 untouched); rate arm also flattens practice/task gains.

## Step 0b: what carries the fan left after the five lesson multipliers (arms on top of `all`)
Lines are world.py at an earlier commit (step-0 lines 2–5 lower). All runs predate the COMPOSITE_CR flip (step 3 default 0); `all` re-run with OVERRIDE COMPOSITE_CR=0 on an earlier commit (INSTR_2C=1) is identical. "new" pool = components 4–7 (untaught at
pre, taught in year 2); "old" = 0–3 (taught in year 1). r att = r(pre θ, year-2 attempts).
(a) vol: each day's own-practice count (1362, which adds 2 extra for low accuracy) and optional count (1373) are
permuted across learners, and quit_chance (1774) is set to its mean. vol2 is the same with no quitting.
(b) effort: `effort()` (1050: value, π, incentive, goals, state, engage, helplessness) permuted across learners per
call. testeffort: the test's effort term (1825: .5 value + .4 π + incentive) at population means, pre and post.
(c) nodecay: no θ forgetting in year 2. halfmean: half-life (anchoring 1010, spaced success 912) at its population
mean. floorpeak: floor (977) = .5·peak. floor0: floor = θ0.

| arm | P8b reg | matched | norm | P8a | post mean | SD | θ r | r att | new r / norm | old r / norm |
|---|---|---|---|---|---|---|---|---|---|---|
| unablated | +.362 | +.549 | +.686 | .905 | .358 | .289 | +.88 | −.17 | +.349 / +.451 | +.189 / +.244 |
| all | −.029 | +.313 | +.495 | .866 | .348 | .242 | +.58 | −.09 | +.190 / +.331 | −.101 / −.160 |
| + vol | −.012 | +.317 | +.498 | .879 | .352 | .241 | +.68 | +.58 | +.193 / +.331 | −.033 / −.053 |
| + vol2 | +.007 | +.348 | +.536 | .878 | .350 | .244 | +.66 | −.01 | +.205 / +.352 | −.036 / −.126 |
| + effort | −.485 | −.067 | +.173 | .852 | .343 | .187 | −.32 | −.07 | −.114 / +.058 | −.338 / −.348 |
| + testeffort | −.217 | +.158 | +.352 | .834 | .345 | .200 | +.58 | −.09 | −.109 / +.016 | −.235 / −.254 |
| + halfmean | −.265 | +.124 | +.383 | .826 | .383 | .217 | −.45 | −.04 | +.090 / +.249 | −.276 / −.262 |
| + nodecay | −.266 | −.006 | +.420 | .687 | .577 | .240 | +.60 | −.11 | −.016 / +.225 | −.280 / +.128 |
| + floorpeak | −.042 | +.324 | +.524 | .868 | .351 | .240 | +.61 | −.11 | +.173 / +.303 | +.019 / +.053 |
| + floor0 | −.519 | −.123 | −.124 | .824 | .186 | .183 | −.39 | −.04 | +.093 / +.161 | −.538 / −.536 |
| + vol2, effort, halfmean, testeffort | −.718 | −.440 | −.252 | .740 | .363 | .133 | −.85 | +.01 | −.522 / −.395 | −.567 / −.504 |
- **Practice volume does not carry it.** vol2 decouples volume (r att −.01) and the fan stays (+.35); so does vol (+.58).
- **Effort carries the remaining true-θ fan.** Permuting tau in practice takes θ r from +.58 to −.32 and matched from
  +.31 to −.07. Underneath it, the lesson gap (1−θ/L) and forgetting ∝ (θ − floor) close the fan; effort-linked
  practice gains offset them.
- **The forgetting half-life is a second carrier.** High-prior learners forget more slowly (anchoring, spaced
  success); equalising it takes θ r to −.45. Floors are not carriers: dropping θ0 changes nothing; floor0 halves
  attainment (post .19), so it is no valid neutralisation; nodecay keeps the θ fan (+.60), observed falls only via scale.
- **Part of the observed fan is measurement.** With test effort at its mean, θ is unchanged but the observed fan
  falls by .15–.30 on every pool. Prior-linked test effort moves post scores more than near-floor pre scores.
- Not additive: effort or half-life alone reaches ≈ 0; with test effort they overshoot to fan-close (−.72).
- **Pools.** Simonsmeier's design (pre and post on the intervention's content, normalised gain) corresponds to the
  **new** pool. There the fan is +.35 raw / +.45 normalised unablated, and +.19 / +.33 after the five lesson
  multipliers, against ≈ −.06. Its pre-test sits near the floor (mean .125, SD .09, r(pre, post) .56–.62), so pre
  mostly indexes aptitude-linked starting θ. Taught-at-pre (old) components are already parallel or fan-close
  after the five (−.10 / −.16).
