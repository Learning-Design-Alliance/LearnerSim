# D0079 A delayed check ends the day of the last practice

Recorded 19 Dec 2026. A code defect found while correcting the research release before it is published; the maintainer
asked for 1.2.0 to be corrected (19 Dec 2026: "Correct 1.2.0 and reaudit."). Made by an agent under the programme's
rule for an agent's own pull request. It ships in release 1.2.0 (D0076's rule: a correction found before a release goes
into that release). Numbered D0079 because `dev` already holds D0077 and D0078.

**What changes.** `world.school_day` ends each school day in a fixed order: helplessness decays (or resets under
`HELP_DAY`), the forgetting floor's `peak` takes the day's `theta`, chunks form where `pK` reached .5, and the two-store
model runs `day_end`. `evaluate.run_arm` and `patterns.il_interleaving` branched the world after the last practice
session and jumped with `decay_to` at once, so that day was never ended: its gain was not in `peak`, so the jump forgot
toward a floor that left it out, and the day's helplessness, chunk and two-store updates were skipped. The new
`world.end_of_day` applies those updates in `school_day`'s order, without moving the clock and without drawing a random
number; both callers now run it before `decay_to`. Immediate checks are unchanged.

**Why it is a release-base change.** The release base's switch set does not change (digest c6e49e9e1f3fa037), but its
delayed readings do. The fast tier's reference is regenerated in the same commit; the band review is
`model/reviews/2026-12-19-band-review-evaluator-dayend.md`.

**What moved.** On the reference (seed 0, n 500), five scalars change, all from the IL pattern's delayed checks: IL1_d1
.41266 to .41325, IL1_d30 .23421 to .25924, IL1_d30_minus_d1 -.17845 to -.15401, IL3_high .69343 to .69680, IL3_low
.25151 to .25009. No fast target, band, plant or seed SD changes.

**Tests.** `checks/test_end_of_day.py` (in CI) shows that `end_of_day` equals the end of `school_day`, draws nothing,
and runs before every delayed check of both callers; three of its tests fail on the code before the fix.
