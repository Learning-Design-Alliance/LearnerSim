# D0056 Design contrasts at a run's own constants

Recorded 4 Dec 2026. Proposed and built by an agent for the maintainer, for the search programme's next wave, which
reads design contrasts beside each main run; adopted on the evidence under the maintainer's rule of 1 Dec 2026. A new
module beside the design evaluator; no existing file's behaviour changes.

**Why.** Almost every target constrains a level, not a difference between designs, so a setting can fit the targets
while separating designs badly. A design contrast compares two designs on the same learners: each arm runs on its own
branch of one warm world (`evaluate.run_component`), so the arms share learners, history and the random state at the
branch, and the paired difference has little seed noise. The search read four contrasts on the release base outside
this repository; to use them as wave outputs, they must run at each unit's constants and seed.

**What it adds.** `model/evaluator/design_contrast.py`:
- four designs, each in its base world and the ablation worlds read beside it: practice spacing (space_off,
  no_quitting), retrieval practice against restudy (no_retrieval_bonus), mastery-gated correctives with the share
  re-taught beside it (no_quitting), and worked examples against problem solving in the bottom tercile and the
  expertise reversal (no_load);
- `wave --seed S --out DIR`: every (design, world) in its own process with the caller's environment, so the unit's
  OVERRIDE applies when world.py is imported and an ablation's constants are set over it; each record is written as it
  finishes and a relaunch skips those on disk (a record is about 20 seconds at N 400);
- `dc-keys.json`: per contrast and world the paired standardised difference d (mean of X - Y over learners over the
  pooled SD), its raw difference and pooled SD, the arms' mean outputs, the share re-taught, and whether every arm
  started from one branch state.

The OVERRIDE constants are asserted to hold in the built world, except those an ablation (or the design's N) replaces;
the record names those.

**Refused.** The interleaving contrast's estimand and source are those of a held-out statistic (D0047), which only
stage 5 computes. The module has no spec for it and refuses it by name.

**What does not change.** `evaluate.py`, world.py, patterns.py and every statistic of a main run. No band, target, fast
target, plant or reference is edited: the bands for these contrasts and their reading across seeds are the search's.

**Test.** `checks/test_design_contrast.py`, 23 of 23: the refusal; the specs and worlds; the statistic against its
formula, signed; the keys; on real units, a rerun bit-identical, an OVERRIDE that draws nothing (QUIT_LOG 1)
bit-identical, an OVERRIDE that changes a constant changing the arms, a replaced OVERRIDE constant named, one branch
state per unit. At the release base on spent seeds 0-3 (N 400) the module reproduces the search's own reading of these
designs exactly: every per-seed d and raw difference and every arm mean of the 36 records (NaN equal to NaN), compared
by the agent without printing a value. Every main-run statistic bit-identical on a second spent seed (seed 3, N 500).
