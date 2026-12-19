# Band review: a delayed check ends the day of the last practice (evaluator day end)

Written 19 Dec 2026 for the pull request that makes the evaluator's and the IL pattern's delayed checks end the day of
the last practice before they jump forward. It changes no band, target, plant or check. It does regenerate the fast
tier's stored reference, because five release-base outputs move, so it is reviewed as a change that could move a target.

## The change

`world.school_day` ends each school day in a fixed order: helplessness decays (or resets under `HELP_DAY`), the
forgetting floor's `peak` takes the day's `theta`, chunks form where `pK` reached .5, and the two-store model runs its
`day_end`. `evaluate.run_arm` and `patterns.il_interleaving` branch the world after the last practice session and call
`decay_to` at once, so that day was never ended: its gain was missing from `peak`, so `decay_to` forgot toward a floor
that did not include it, and the day's helplessness, chunks and two-store update were not applied either.

The new `world.end_of_day(w)` applies exactly those deterministic updates, in `school_day`'s order, without moving the
clock and without drawing a random number. `run_arm` and `il_interleaving` call it on the branch before `decay_to`.
Practice-time readings (the immediate check) are unchanged.

## What the review checked

1. **That the new function is the school day's end.** `checks/test_end_of_day.py` (new, in CI): with `R_INTRINSIC` 0,
   `end_of_day` gives the same state as the end of `school_day` (E1); it draws no random number and moves neither the
   day, the decay calendar nor `theta` (E2, and a Hypothesis property over random states, E3); `run_arm`'s delayed
   checks and `il_interleaving`'s lags are each preceded by it (E4, E5); and the fix moves a delayed reading toward the
   floor, never below the unended one (E6). E4 to E6 fail on the code before the fix.
2. **The release base.** `fast_tier.py --update-reference`: BASE c6e49e9e1f3fa037 (unchanged), IDENTITY, PLANTS found,
   TARGETS 16 of 16. Five seed-0 scalars of the reference move, all from the IL pattern's delayed checks:

   | statistic | before | after |
   |---|---|---|
   | IL1_d1 | 0.41266 | 0.41325 |
   | IL1_d30 | 0.23421 | 0.25924 |
   | IL1_d30_minus_d1 | -0.17845 | -0.15401 |
   | IL3_high | 0.69343 | 0.69680 |
   | IL3_low | 0.25151 | 0.25009 |

   `checks/reference/release-base-n500-seed0.json` SHA-256 538c55b3d2899e190690beb2f2cce46fbb660e50bf472820fa2970a59075a1f0
   (was 41dff6536cd75c1dfce357576a4c1f4bba33c0c54c657c62fafd318236cce032). `checks/reference/base.json` is unchanged.
3. **Fast targets and their SDs.** None of the five is a fast target, so every fast target's value is unchanged and
   `checks/fast-targets-sd.json` needs no remeasure.
4. **Other checks.** Every test in `.github/workflows/ci.yml` was run locally and passes, including the mechanism map
   (`end_of_day` classified as a hub), the explorer and site builds, spec drift, the spec property tests and the
   evaluator's own tests.
5. **Held-out values.** No IL statistic is a sealed key. No sealed value was read. `check_sealed_values.py` and
   `seal_bands.py --check` pass.

## Verdict

A code defect is fixed: a delayed check now sees the day of the last practice ended, as a school day would end it. No
band is set or changed. The five moves are reported, not corrected toward any band. The fix goes out in 1.2.0.
