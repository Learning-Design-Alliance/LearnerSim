# Pre-registration: knowing a skill read against what is usual for the grade (KNOWN_REF 3)

- **Study id:** `fixed-reference`
- **Issue:** none: the candidate that `experiments/known-reference/exploratory-why-kr2.md` derived and did not build
- **Authors and coders:** a maintainer's agent wrote the plan, the switch and the runner, and runs it. No coded construct
  (every statistic is a simulator output)
- **Date written:** 2026-12-25
- **Committed alone**, before `KNOWN_REF 3` exists in `model/world.py` and before any world is run with it.

## 1. Question

With the known state read against `k_tilde[i, k] x c[k](grade-time)`, where c is a stored norm that no learner's skills
and nobody's practice can move: (a) is the membership contrast T of `experiments/coupling-membership-trial` no longer
negative, (b) does the group that did not practise the linked subject stay where its twin with no practice is, (c) does a
control skill with no member link stay at 0, and (d) does any registry target leave its band on the fast world?

It bears on `known-state` and `coupling` in `model/mechanisms.yaml`. It supports no rung and changes no default.

## 2. The form of c, decided before the fit

**In words.** A learner knows a skill to the degree that their level in it stands against their own limit for it,
scaled by how far a usual learner's limit has grown by that point of the grade. "Knowing read against what is usual for
the grade": the same level counts as less known in spring than in autumn, because by spring a usual learner can do more;
it does not count as less known because this learner, or a classmate, practised something else.

**Two forms compared.**

| | a stored table c[k, school day] (48 x 361 numbers) | a short function of grade-time for each skill |
|---|---|---|
| follows the release cohort's path | exactly, with its kinks at each 45-day unit and each seed's noise | to about 1% (below) |
| if the calendar changes (unit length, summer, a second cycle) | undefined or wrong: rows are days of one calendar | defined: it reads grade-time and whether the summer has passed |
| what it encodes | which unit the release cohort was on each day | where a usual learner starts, how fast the limit grows, what a summer costs |
| constants | 17,328, none with a meaning | 144 (three for each of 48 skills), each with a meaning |
| as a norm | a norm that jumps on the day a unit starts knows this class's timetable | grade norms in use are smooth in grade-time with a summer step |

**Chosen: the function.** For skill k, with t the school day in the two-grade cycle (`w.day`, 0 to 360) and s = 1 once
the learner's state has been taken through that cycle's summer break (`w.decay_cal >= calendar(SUMMER_AT)`), else 0:

    c[k](t, s) = NORM_START[k] + NORM_RISE[k] x t - NORM_SUMMER[k] x s
    reference[i, k] = k_tilde[i, k] x c[k](t, s)

Three constants a skill: the usual limit over the own limit at the start of the cycle, its rise per school day, and what
the summer takes off. Read on one fit seed before this was written (seed 14, 1,500 learners; a fit seed, never counted):
the cohort's summed L over summed k_tilde is close to a straight line in each year with a drop over the summer
(maths q0: 1.10 at day 0, 1.38 at day 180, 1.33 after the summer, 1.61 at day 360); a line with a summer step leaves a
mean absolute gap of 0.5% and a largest gap of 4.9% (at unit boundaries in maths and verbal). A quadratic term lowers
the mean gap to 0.3% and was not taken: one more constant a skill for 0.2%.

**The fitting rule (registered with the constants).** The release base (world.py's defaults), 1,500 learners, seeds 14,
15, 17 and 18, no extra practice, 360 school days. At the start of each school day d = 0..360, r[d, k] = sum over
learners of L over sum of k_tilde, with s[d] = 1 for d > 180. The four seeds' r are averaged. For each skill, ordinary
least squares of r[:, k] on (1, d, -s[d]) gives NORM_START, NORM_RISE, NORM_SUMMER, stored to 6 significant digits.
`experiments/fixed-reference/fit_norm.py fit` does this and nothing else; `fit_norm.py gap` reports the gap between a
cohort's live ratio and the stored norm under any setting. The fit seeds are spent development seeds; none is counted
below (the trial counts 0 to 9, the targets 20 to 34).

**Where it is defined, and what is not checked.**

- **Summer.** The step keys on whether the learner's state has been through the break, not on the day number, so a
  sitting at the start of day 180 (before the break is applied) reads the pre-summer norm and the school day that
  applies the break reads the post-summer norm.
- **A second cycle.** t and s restart with `new_cycle` (`w.day` and `w.decay_cal` are reset there), so each two-grade
  cycle reads the same norm. A later cycle starts from carried attainment; whether its cohort ratio follows the
  cycle-0 norm is measured once (`fit_norm.py gap` after one `new_cycle`, 500 learners, a fit seed) and reported, not
  fitted.
- **Other cohort sizes.** The constants do not read N. The gap at 500 learners is reported (fit seed 14).
- **Settings that change growth** (learning rates, coupling strength, lesson settings, age switches): the norm is the
  release base's. It is then a fixed yardstick that no longer tracks the cohort: still sound in the sense of section 1
  (nothing a learner or a classmate does moves it), but the known share drifts as under KNOWN_REF 1. The rule: run
  `fit_norm.py gap` under the setting; a mean absolute gap above 2% means the norm is stale for that setting and the
  three vectors are to be refitted by the registered rule before any target is read. Without growth coupling
  (`ABL_GROWTH_COUP`) L is k_tilde and the right norm is 1: KNOWN_REF 3 is refused there (use 1).
- Not checked here: any setting but the release base; cycles after the second; the fast tier's portable settings
  beyond the gap at 500 learners.

At 0, 1 and 2 the code is byte-identical to the code before this value was added (`checks/test_known_reference.py`).

## 3. Already seen, before this file was written

1. Everything listed in `experiments/known-reference/preregistration.md` section 2 and its results: part A on seeds 0 to
   9 (T: BASE -.019, KR1 +.017, KR2 +.058; T_non -.008, +.004, +.021) and part B stage 1 on fast seeds 1 to 11 and 13 to
   16 (KR1 takes nine targets out of band; KR2 two, `P6_support` and `C4S_bottom`). Its stage 2 is running elsewhere
   and has not been read.
2. The exploratory run (`exploratory-why-kr2.md`), seeds 0 to 5, with a reference close to this one: k_tilde times the
   twin cohort's own path for that seed (a table, not the fitted function). There T was +.052 (.002), the treated
   group +.030 (.001) against its twin, the untreated +.005 (.001), T_non (q3) +.017. **So the trial's seeds 0 to 5 have
   in effect been seen under a near copy of this reference;** seeds 6 to 9 have not. What is new in part A is the fitted
   function in `world.py` in place of the seed's own table, the control that is not q3, and ten seeds.
3. The path of fit seed 14 (section 2), and M's entries (to choose the control, section 4).
4. No registry target has been read under this reference or the exploratory norm. In a cohort treated alike KR2 equals
   the exploratory norm to 1 part in the cohort size, so KR2's stage 1 reading (point 1) is a guide to part B: two
   targets left. Seeds 20 to 34 have not been run on the fast world under any KNOWN_REF.

## 4. Design

**Part A, the membership trial.** The trial's design, dose, groups, forms and draws (`trial.py`): 1,500 learners a
world, a random half with 8 extra maths attempts after each of school days 0 to 134, the other half with 8 in verbal;
sittings at the start of days 135 and 180. Seeds 0 to 9. Two worlds a seed under `KNOWN_REF=3`, sharing learners,
groups and test draws:

- **P**: the practice. **TWIN**: no extra practice at all.
- BASE is the trial's stored COUPLED runs (seeds 0 to 9), not run again except seed 0 as a check of the runner.

Statistics (share right; unit: seed; 95% interval, t on 9 degrees of freedom):

- **T** (primary): as the trial. Y = science-member score minus history-member score (q0-2, 60 items each) at day
  135; T = mean Y in the maths group minus the verbal group, in P. KR3 - BASE on T is paired by seed.
- **U, the untreated group against its twin**: at day 135, for the science members the verbal group and for the
  history members the maths group (the group whose practice was in the subject not linked to them): the learner's
  score in P minus the same learner's score in TWIN (same form, same draws), averaged over the two cells.
  **R**, the treated group against its twin, is the same for the other two cells. Reported beside them: the same
  differences in log theta of the member skills.
- **T_ctl, the control**: no skill in M is unlinked (every off-diagonal entry is at least .005, the background M0), so
  q3 is replaced by the skills that come closest: chess q0-2. Chess is not practised, not taught in these 180 days and
  holds no member skill; each chess skill is tied to every maths skill and every verbal skill by the same background
  .005 and to nothing more outside chess, so the two practices reach it alike and nothing in its own subject is
  treated. T_ctl = mean share right on 60 chess q0-2 items, maths group minus verbal group, at day 180 in P (and
  at day 135, reported). Each group's chess score against its twin is reported. Chess scores are low (nobody was
  taught it); if the mean is under .05 or over .95 the control is `UNREADABLE (floor)`.
- **T_non** (q3, day 180) is read as in the trial and reported with no verdict: it is known not to be clean.
- Not counted: T at day 180, B (the profile slope is not computed here), latent contrasts, the lead in the
  practised subject.

**Part B, the registry targets, fast world only.** The rule, reader and code of `experiments/code-corrections/study.py`
(`one`, `judge`, `place`) and the marks and lost-target rule of the known-reference study's amendments 1 and 2, with
arms BASE and KR3 (`KNOWN_REF=3`), 500 learners, the fast tier's settings, seeds 20 to 34 (15 spent seeds), least 6.
There is **no full-size stage**: the verdict is of the fast world and says so. Runs go seed by seed, BASE then KR3.
**Stored BASE runs:** the known-reference runner has no code-hash rule; it copies a cached BASE run when its keys are
the registry targets, on the argument that world.py with the switch off is byte-identical. No cached fast-world BASE
run exists for seeds 20 to 34 (the cached 20 to 27 are full size, 1,500 learners), so BASE is run here on every seed.
**If the time allowed ends first** (06:45 UTC on the day of the run), the seeds complete in both arms, in order from
20, are read; with fewer than 6 the part is `NOT RUN TO ITS LEAST COUNT`. The number read is stated beside the verdict.

## 5. Floors

- `trial.py selfcheck` and `test_stats.py` pass; the leave rule's floor (`known-reference/run.py floor`) passes.
- The runner on the release (`KNOWN_REF=0`) with practice, seed 0, gives the trial's stored T and T_non for COUPLED
  seed 0 to every digit. If not: `FLOOR FAIL`.
- The twin is a fair twin: in TWIN, T is inside +-3 of its own SE in at least 9 of 10 seeds (no practice, no contrast).
- Manipulation: in every P world the practised subject's summed theta leads by at least .5 in both groups; if not,
  part A is `UNANSWERABLE`.
- U's floor is the seen case: under KR2 the same statistic read -.025 (.002) on six seeds, so a fall of that size is
  far outside what ten seeds leave uncertain (SE about .001 to .002).

## 6. Calls made now (chance each is right)

T's interval above 0 (.93; seeds 0 to 5 were in effect seen). T between +.040 and +.065 (.75). U's interval inside
+-.010 (.85) and its interval excluding 0 on the positive side (.7: the untreated group's own practice reaches the
members through the background links). T_ctl's interval includes 0 (.7), given it is readable (.8). Part B: at least
one target leaves (.75); `P6_support` leaves (.6); `C4S_bottom` leaves (.5); more than four leave (.25).

## 7. Verdicts (fixed now)

Part A, T:

| condition (signed) | verdict string |
|---|---|
| a floor of section 5 fails | `FLOOR FAIL: <which>` |
| the manipulation check fails in a P world | `UNANSWERABLE: the extra practice did not lead` |
| T's interval lies above 0 | `KR3: T POSITIVE` |
| T's interval includes 0 and KR3 - BASE's interval lies above 0 | `KR3: T NO LONGER NEGATIVE, NOT TOLD FROM 0` |
| T's interval lies below 0 and KR3 - BASE's interval lies above 0 | `KR3: T STILL NEGATIVE, LESS SO` |
| otherwise | `KR3: T UNCHANGED OR LOWER` |

Part A, U (the margin .010 is a third of the treated group's gain seen under the exploratory norm, +.030, and under
half of KR2's fall, .025; it was set knowing the +.005 of section 3, which it passes):

| condition | verdict string |
|---|---|
| U's interval lies inside (-.010, +.010) | `UNTREATED GROUP HOLDS: within .010 of its twin` |
| U's interval lies wholly at or beyond a margin | `UNTREATED GROUP MOVES (<sign>)` |
| otherwise | `UNTREATED GROUP NOT SETTLED` |

followed by `U AT 0` if U's interval includes 0, else `U NOT AT 0 (<sign>)`.

Part A, the control: `UNLINKED-AS-CAN-BE CONTROL AT 0` if T_ctl's interval includes 0; else
`UNLINKED-AS-CAN-BE CONTROL NOT AT 0 (<sign>)`; or `CONTROL UNREADABLE (floor)`.

Part B (fast world, seeds read stated):

| condition | verdict string |
|---|---|
| the floor fails | `FLOOR FAIL: the leave rule misses its plant` |
| fewer than 6 seeds complete in both arms | `NOT RUN TO ITS LEAST COUNT` |
| a target LEAVES | `KR3 TAKES TARGETS OUT OF BAND: refit the settings they depend on` |
| no target LEAVES and at least one is lost | `KR3 NOT SETTLED: a target could not be read` |
| otherwise | `KR3 KEEPS THE BAND SET: no registry target leaves its band` |

Targets that leave, enter and move are listed by name. No verdict changes a default, a band or a target. A fast-world
verdict of KEEPS is not a full-size one: D0023 gives full size the last word and it is not run here.

## 8. Compute, and what is returned

One thread, one process (two if the machine's load falls under 3). Part A: 20 worlds and 2 check worlds, about 1 to 2
minutes each on a shared machine. Part B: 30 fast runs, 2.5 minutes each on an idle machine, more when shared. The fit:
4 worlds of 360 days (run before the switch exists: the release only). About 2 hours in all. Each run is saved as it ends.

`out/norm-fit.json` (the constants, the gaps by seed, at 500 learners and after a new cycle), `out/trial.json`,
`out/targets.json`: aggregates only; no held-out key is stored or printed.

## 9. Ethics

Simulation only, no participants.
