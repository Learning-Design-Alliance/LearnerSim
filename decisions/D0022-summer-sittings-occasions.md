# D0022 The two summer sittings are two occasions

Recorded 24 Nov 2026. A fix: it changes the release base's summer-loss readout, not its settings.

**Decision.** `test_score` in `model/world.py` gains `occ_cal`, the calendar day a sitting's occasion draw is taken
for (None: the world's current day, as before). The summer-loss statistic's before sitting, in `model/patterns.py` and
`model/emulator/emulator_v2.py`, now passes the last school day before the break (calendar day 249); the after sitting
keeps the first school day after it (day 336).

**Why.** Both sittings were taken at the same simulated school day, one before the break's forgetting and one after,
so with the occasion state on (`OCC_SD` .32 in the release base, D0007) they shared one occasion draw. The sources
compare a spring and a fall sitting months apart: two occasions. With one shared draw the change from before to after
carried no occasion variance, which biased the report-only correlation of spring gain with summer change
(`SU5_obs_r`). With `OCC_SD` 0 nothing is drawn, so the fix changes nothing there.

**Checks.** In the programme's own repository, against the commit before it: bit for bit with `OCC_SD` 0 (the 33
targets, the known-answer battery, the spacing replica and the full trajectory, 14 of 14); the instrument saw the
shared draw before (correlation 1 between the two sittings' occasion values) and none after (|r| < .10, eight seeds);
on the release base over eight seeds the summer loss is unchanged in expectation (.278 -> .277, SE .004), `SU5_obs_r`
is more negative (-.445 -> -.463, SE .003), and every other statistic is bit-identical. Here the fast tier's reference
was regenerated in the same commit: on the fast world exactly two statistics change, `P13_summer_loss` (.2327 ->
.2346, a fast target, still in band) and `SU5_obs_r` (-.466 -> -.454 on this one seed); `checks/EQUIVALENCE.md`
section 8.
