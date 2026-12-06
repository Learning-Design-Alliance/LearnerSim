# D0066 Statistic changes from the wave-5 untrusted-emulator investigation: N1_low as a count, a larger sub-run for BF1_context

Recorded 6 Dec 2026. Proposed and tested by an agent for the maintainer, from the search programme's investigation of
the emulators its wave-5 reading could not trust (each untrusted row given a cause from the instrument ladder). Report-
only keys and a separate sub-run; no existing key, band or default output changes. Bands for the new keys are left to a
reader who has seen no simulated value of them (`model/reviews/2026-12-06-band-review-w5-statistic-changes.md`).

## 1. N1_low_takeovers: the low-C games as a count

**Why.** N1_low_mean (D0054) is the mean of 27 low-C final shares. In the search's design it sat at or under .005 at 95%
of design points (2,375 of 2,509 point means at the logit's clip), its within-point SD exceeded the spread of its point
means, and no scale gave its emulator a held-out R² above 0 (raw -.149, log -.064, logit -.555). The band asks whether a
committed minority at or below 20% overturns the convention, which a count answers directly.

**What changes.** `patterns.n1_low_mean` also returns `N1_low_takeovers`: the number of the same N1_low_games (27)
games in which the minority's practice took over, its final share among the uncommitted above `N1_TAKEOVER` = .5, the
source's success line (Centola et al. 2018; `target_grades.NULL_VALUE["N1_low"]`). Strictly above: a tied class has not
been overturned. An integer from 0 to 27, a binomial count; no new game is played, so no other key moves.

**What it does not do, stated so it is not oversold.** A takeover puts at least .5 / 27 (about .019) into the mean, so
wherever N1_low_mean is under that, the count is 0: at the points where the mean sat at the clip, the count is 0 too.
The count adds no signal there; it gives the emulator a statistic on its own scale (a binomial likelihood, or a
classifier for "any takeover"), with no clip and a variance fixed by its rate. Whether that is emulable in the region is
for the search to test.

**Rivals, not adopted** (each changes the estimand, so each would need its own band from the source):
- the peak share during a game (the source reports that converts below the threshold "eventually reverted", so the
  final share discards a transient the peak keeps);
- the tipping committed share: the smallest C at which a game is taken over, on a grid of C (a threshold estimand, the
  source's own headline, but a new readout with new games);
- a lower takeover line (for example .25): more nonzero games, but not the source's line.

N1_low_mean stays as it is, report-only (D0054, its band record D0059); N1_low and N1_high are unchanged.

## 2. BF1_context: more classes, in a separate sub-run (`model/precision_subrun.py`)

**Why.** BF1_context is a regression coefficient on class means (60 classes of 25 at 1,500 learners). Its seed share
(within-point variance over the spread of single-run design means) was .31 across the search's box, so a single run's
noise ceiling, 1 - seed share, was .69; its emulator read R² .59. More classes cut the noisy piece directly.

**Noise against learners, measured** (`model/traces/precision_noise_d0066.py`, aggregate in
`model/traces/precision_noise_d0066.json`; release base, spent seeds 0-11 at 500 and 1,500 learners, 0-7 at 3,000;
BF1_context as `explore_selfconcept` reads it, year 1, observed, reproduced exactly): its variance over seeds fell from
500 to 1,500 to 3,000 learners as 1 / learners (variance x learners 5.9, 4.6, 4.4; from 1,500 to 3,000 the exponent is
1.07). About a third of it at each size is the world's own test and observation draws, the rest the learner sample.

**The size.** With variance as 1 / learners and the box-wide seed share .31 at 1,500 learners, the share at k times the
learners is (.31 / k) / (.69 + .31 / k):

| learners (classes) | seed share | per-run ceiling (1 - share) | held-out ceiling, 4 runs |
|---|---|---|---|
| 1,500 (60), now | .31 | .69 | .90 |
| 3,000 (120) | .18 | .82 | .95 |
| **4,500 (180)** | **.13** | **.87** | **.96** |
| 6,000 (240) | .10 | .90 | .97 |

4,500 is the smallest multiple of the 1,500-learner world that takes the per-run ceiling to .85 or above. (The held-out
ceiling, which averages four runs, was already .88 in the search's reading; the per-run ceiling is the one that limits a
fit to single-run training points.) This removes noise only: the investigation found BF1_context's signal R² .66 with a
flat learning curve, so even at zero noise the emulator is expected near .70, not far above it.

**Cost per run, measured** (this container, one BLAS thread, spent seed 13, one run each beside other jobs on the
machine; the unit is a search run: `patterns.main` and `explore_selfconcept.main` at 1,500 learners, 270 s + 76 s =
346 s, matching the 348 s median of the search's 1,238 stage-3 units):

| option | what runs | seconds per run | change | peak memory | what else moves |
|---|---|---|---|---|---|
| now | patterns 1,500 + self-concept 1,500 | 346 | - | 1.5 GB | - |
| A. every run at 4,500 | patterns 4,500 + self-concept 4,500 | 786 (626 + 160) | +127% | 4.3 GB | every statistic's precision; the reference and fast tier are 500 learners, unchanged, but every fitted row's noise and stored values change |
| B. self-concept step at 4,500 | patterns 1,500 + self-concept 4,500 | 430 (270 + 160) | +24% | 1.7 GB | every self-concept fitting row changes precision and value |
| **C. sub-run at 4,500 (adopted)** | now + `precision_subrun.py` 4,500 | **407** | **+18%** | **1.5 GB (the sub-run 1.1 GB, run after)** | **nothing: new keys only** |
| C at 3,000 | now + sub-run 3,000 | 390 | +13% | 1.5 GB | ceiling .82: short of .85 |
| C at 6,000 | now + sub-run 6,000 | 433 | +25% | 1.5 GB | ceiling .90 |

The sub-run times (34, 44, 61 and 87 s at 1,500, 3,000, 4,500 and 6,000) stop at the summer wave, half the year, which
is all BF1_context reads.

**Rivals.**
- *B, the self-concept step at 4,500*: one world instead of two, and every self-concept row gains precision for six
  points more cost than C, but it changes the values of every fitted self-concept row (DC, DV1, RE and the BF rows),
  which the search has stored and fitted at 1,500, so it is a reading change for all of them, not only BF1. Not taken for that reason; it is the natural
  next step if the other self-concept rows turn out noise-limited too.
- *Re-drawing the wave's tests and observation noise R times on one world and averaging*: about a third of the variance
  is within-world, so R = 8 at 3,000 learners would reach about the same ceiling (.86) for less (the redraws cost about a
  second each); not taken, because the mean of R estimates is a new statistic needing its own band review, where the
  sub-run reads the registered one.
- *A*: more than doubles every run (and needs 4.3 GB a worker) for one row; rejected on cost.

**What changes.** `model/precision_subrun.py` builds one world at `SUB_LEARNERS` = 4,500 (OVERRIDE applies, so a
design point's settings reach it), runs it to the summer wave as `explore_selfconcept.main` does, and returns
`BF1_context_sub`, `BF_ind_sub` and `BF2_angle_sub` through the registered `explore_selfconcept.wave`, `stats` and
`observed` (never restated), with `subrun_learners` and `subrun_classes`. At the default size and the same seed it
reproduces `explore_selfconcept`'s year1.observed values exactly (`checks/test_precision_subrun.py`). BF2_angle's
components route (BF1_context and BF_ind) can then read both from the sub-run.

## 3. LD_high_paired: no affordable size reaches .85; it stays report-only

Seed share .89 in the search's box (within-point SD .0062 against a spread of point means of .0066). Even at 1 /
learners, a per-run ceiling of .85 needs the noise cut by a factor of about 46: about 69,000 learners a run. Measured at
the release base, its variance over seeds did not fall with learners (500 to 1,500 to 3,000), and its noise across fresh
branch streams on one world was as large as across seeds and heavy-tailed (a few seeds' streams vary ten times more than
others'). So more learners would not buy it, and re-running its branches on one world cannot reach .85 either (at most
the within-world share is removed). It stays report-only. `patterns.ld_paired` gains an optional `stream`, None by
default (the registered readout, unchanged: the fast tier's IDENTITY), used by the decomposition.

## 4. P7_item_excess and G1R_pap

- **P7_item_excess** has a one-sided band (excess <= 0, D0041), so it has no width and the band-relative trust test
  cannot apply to it. The band review asks the fitting-blind reader for a two-sided band or a recorded width; nothing is
  set here.
- **G1R_pap** stays report-only: its noise ceiling is .57 (seed share .73), and the only fix is more learners or seeds
  for a row nobody fits. No change.

## Checks

Fast tier, reference regenerated: one statistic added (`N1_low_takeovers`), none changed or removed; RULE, BASE,
IDENTITY, PLANTS, TARGETS pass. `checks/test_n1_low_mean.py` 9 of 9 (two new: the count's definition and its strict
line), `checks/test_precision_subrun.py` 5 of 5.
