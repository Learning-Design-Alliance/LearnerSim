# Amendment 2: what the job stores, targets that cannot be read, the floor at eight seeds, and four statements

Written 2026-12-24 after an independent review of the plan and the runner, before any run of the study. Nothing has been
read with the switch on. This file is committed before the changes to `run.py` that it governs.

## What changes

1. **The member contrast over the arm's own reference is stored.** Section 6 promises, beside T, the member contrast in
   theta over the arm's own reference. The trial's job stores theta / L only. The runner's job now also stores
   `T_theta_over_ref`: at the start of day 135, before the sitting, the mean over the science members of
   theta / known_ref minus the same over the history members, maths group minus verbal group, with its standard error
   (`stats.arm_gap`). In BASE it equals the stored theta / L contrast. Reported, never counted.

2. **A target that the base can read and the rival cannot is `lost`, and a lost target unsettles the verdict.** A target
   is UNREAD for an arm when fewer than the least number of seeds (6 in stage 1, 5 in stage 2) give a number in both
   arms. If BASE alone gives a number on at least that many seeds, the target is `lost` for the arm. Part B's verdict
   rows become:

   | condition | verdict string |
   |---|---|
   | the floor fails | `FLOOR FAIL: the leave rule misses its plant` |
   | a target LEAVES | `<arm> TAKES TARGETS OUT OF BAND: refit the settings they depend on` |
   | no target LEAVES and at least one is lost | `<arm> NOT SETTLED: a target could not be read` |
   | otherwise | `<arm> KEEPS THE BAND SET: no registry target leaves its band` |

   The lost targets are listed by name. This is the rule the code-corrections study's reader is being given; the runner
   applies it itself if the reader it calls does not.

3. **The floor of part B is also run at eight seeds.** `study.py floor` plants its cases on 15 seeds, stage 1's count.
   Stage 2, where the verdict is judged, has 8. `run.py floor` now runs the same three plants (no change; one in-band
   target pushed 4 SE past its nearer edge; the same target out at the base and back in) on 8 synthetic seeds with the
   least count 5, and both must pass. A fourth plant is added at each size for point 2: a target the base reads on every
   seed and the rival on none must come back lost and not as kept.

4. **BASE's cached runs are copied from the code-corrections study.** Section 4 allowed it. `run.py targets copy-base
   1|2` copies them, refuses a file whose keys are not the registry targets this runner reads, and records which seeds
   were copied; the reading prints that list and writes it to the stage's result. Those runs were made by the same
   program on a world.py without the switch, which is byte-identical to this one with the switch off
   (`checks/test_known_reference.py`, off). A seed with no cached run is run here.

## What is stated, with no change to a rule

- **Under KR1 a share can pass 1.** theta is bounded by L, not by k_tilde. On the release world of section 2, theta is
  past k_tilde in .19 of taught skills at day 179 and .33 at day 360. Every reader takes such a share: the known state
  saturates, shares that the release clips at 1 stay clipped, and the elements a skill poses stop at none. But the
  release was never run with shares above 1 in the terms that are not clipped (how far a correction, a refutation or a
  discussion lands; who is asked; the reason a learner can give), so those act more strongly under KR1 than at any
  state the release reaches.
- **Under KR2 treating part of a cohort shifts the reference of the untreated.** In part A the maths group's practice
  raises the limits of the maths-linked science skills, and the reference of every learner for those skills is the
  other learners' mean, so the verbal group's reference rises too (and the maths group's by nearly as much: each learner
  is left out of their own reference only). The shift is close to common to the two groups, so T, a difference between
  groups, reads little of it; the level of each group's scores does move. KR2's T is therefore not a clean reading of
  "nothing but the learner's own skill", and a design that treats everyone would bring the release's sign back.
- **A T above 0 is not the growth route alone.** With the readout out of the way, T carries both the ceiling's effect on
  growth and the lesson anchor (`anchor_strength`: a lesson is encoded better when linked skills are high). The trial
  read ANCHOR_ONLY at +0.0049 [+0.0000, +0.0098] at day 135. No arm here separates the two; a positive T says only that
  the wrong-sign readout is gone.

Nothing else in the plan changes.
