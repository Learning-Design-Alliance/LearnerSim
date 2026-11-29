# D0037 A switch for missed school days (ABSENT_DAYS; off)

Recorded 28 Nov 2026. Decided by the maintainer (David) on 27 Nov 2026: an attendance mechanism in which each missed
day costs learning, shipped switched off in V1 like D0036's, after checking the model's cost of a missed day against the
sourced value. A switch only: the release base (B1) does not change.

**Decision.** `model/world.py` gains `ABSENT_DAYS`, default 0 (school days a learner misses each school year; an
integer). When it is not 0:

- `build()` draws, on its own stream `[seed, 7940]`, `ABSENT_DAYS` days per learner in each school year (the year's
  days split at `SUMMER_AT`), without replacement, into `w.absent`; `w.makeup` holds each learner's lessons still to
  give.
- On an absent day the learner does no assigned and no optional practice: the skip draw and the optional draw are made
  as usual, so the main stream does not move, and then every assigned item is skipped and no optional item is set; the
  day is counted as neither assigned nor skipped. Forgetting, intrinsic growth, the weekly updates and everything else
  run as for anyone.
- A lesson given on an absent day leaves the absent learner out (every draw still made; the writes go to the present
  learners only) and is given on the learner's next present day through the lesson's targeted path, at the top of that
  school day, grouped by components.

No constant sets the cost of a day: it is what a day's practice and a delayed lesson cost the model. Not modelled: a
distribution of absence across learners (chronic absence is concentrated), a per-day dose to reach the sourced cost, and
classmates' absences.

**Why, and the check it rests on.** Fixed-effects and natural-experiment studies of individual students find a missed
day costs about .006 SD of a maths test (.004-.010), linear in days. A registered check of the model as it stood
(every learner missing 0, 10 or 20 of the first 150 school days, N 150, spent seeds 0-5, the lesson made up on return)
found .0035 SD of a state test (95% interval .0024-.0045; .0037 in true-score SD): UNRESOLVED, at the band's lower edge.
A grade-3 absence leaves almost nothing on the grade-4 test, the model's general property that a one-time difference
fades within a year (D0036's switch is the candidate for that).

**Checks.**

- Off is byte-identical: with D0036's switch, in `checks/test_v1_switches_identity.py` and the whole-run comparison
  recorded in D0036 (729 of 729 statistics identical on both configurations). A bad `ABSENT_DAYS` (negative, more days
  than a school year holds, not an integer) raises `ValueError`.
- Equivalence with the check's wrapper (`checks/v1_switch_equivalence.py --absence`): the native switch with each
  learner's days replaced by the check's own draw, k 10 and 20, N 150, seeds 0-5: .00309 in true-score SD (.00295 in a
  state test's SD) against the wrapper's .00367 (passes within .001, but not equal). The gap was traced: the wrapper
  undid an absent learner's lesson by restoring every per-learner array that existed before the call, and on the first
  lesson day (day 0) the component memory's arrays (G9) are created inside the lesson, so they were not restored: absent
  learners kept the memory's record of a lesson they missed, and were given it again on return. With those arrays
  created before day 0, the wrapper gives the native switch's snapshot exactly (seed 0, k 20, every number). So the
  native switch is the corrected form, and the check's own reading (.0035 [.0024, .0045] in state SD, UNRESOLVED) rests
  on the wrapper with that defect; its interval and verdict have not been recomputed here. The native draw itself
  (20 days over each school year, 16.6 of them before the grade-3 test on average) costs .0022 a day in true-score SD,
  reported, not checked.
- Registries: one structural entry in `constants.yaml`; an `attendance` entry in `mechanisms.yaml` (status proposed,
  rung none, tier insufficient; the per-day studies named as the cost target, not as the source of any constant).

**Next release.** Not yet recommended for adoption: the cost check is unresolved and the switch has no distribution of
absence across learners. Disclosed in `model/out/release/disclosures-draft.md` section 48.
