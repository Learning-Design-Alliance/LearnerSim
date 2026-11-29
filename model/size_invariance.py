"""
Size invariance: does the whole-model simulator's output depend on world size, and if so, why?
PRE-REGISTRATION (written 10 Nov 2026 before any run of this study). Nothing below has been computed by this script.
The file holds the docstring only until a cross-family review (PROCESS 47) has passed it. Code is added after the
review's fixes are taken as Amendment 1, and the rules are then frozen. A later change that alters what a verdict
means is an amendment with its own review (PROCESS 46).

Reads no corpus. Simulator seeds: spent seeds 0-4 only, no counted test. Never opened: out/ledger/, out/discrimination.json,
PREREGISTRATION.md, traces/. Only the fit rows below and mechanism-level quantities defined here are computed;
no held-out target statistic is computed, printed or stored (patterns.py output is read through rival_coupling_cc's
WHITELIST, and only P13_summer_loss and P2_achievement are kept).

0. What prompts it, and what the code reading found
---------------------------------------------------
The rival_coupling_cc refit compared 9 parameter settings at N 500 (seeds 0-2) and N 1,500 (seeds 0-4). Full size was
higher on several fit rows (mean shift in tolerance units, residual SD in brackets): P13 +2.41 (1.11), P2 +0.39 (0.97),
F3 +0.68 (0.87), F4 +1.83 (0.32), F5 +1.58 (0.50), F6 +1.35 (0.45); F4, F5, F6 and P13 higher in 9 of 9 pairs. Class size
is fixed at 25 (20 classes at N 500, 60 at N 1,500).

Code reading (every step from simulation to statistic whose result could depend on N or the number of classes):
  Statistics (harness).
  - rival_coupling_cc.py:721-725 calib_rows: F3 = top eigenvalue / 4 of the 4x4 correlation matrix of the four taught
    domains' day-359 40-item fixed-form scores; F4 mean; F5 mean per-domain SD (ddof 1); F6 mean gain. All are
    learner-level moments; none has a percentile cut, a fixed-count selection or a within-world normalisation. F3's
    top eigenvalue has a known finite-sample upward bias of order 1/N (small at a correlation near .88).
  - rival_coupling_cc.py:566-573 score/domain_tests: fixed forms 8300 + d; form items come from default_rng(form), so
    the four forms are the same items in every world, at every N and seed.
  - rival_coupling_cc.py:783-796 fitrun: se554 = SD over 200 subsamples of min(554, N) learners. At N 500 the "subsample"
    is the whole world (SE 0): the tolerance is max(SD_b, SE_554) at full size only, so this does not enter the shift.
  - patterns.py:2229-2236 P13_summer_loss = (mean before - mean after) / SD before, form 1301, day 180, on the main world.
    patterns.py:2324 P2_achievement = corr(end-of-year-2 maths, verbal), fresh items. Both learner-level moments.
  - patterns.py: every harness called on the main world before these rows works on a branch (W.branch), so no harness
    treats a fixed number of learners in the main world. No N_LEARNERS default is frozen at definition time in world.py,
    patterns.py or response.py (all read W.N_LEARNERS at call time).
  Dynamics (world.py), steps that see N or the number of classes:
  - world.py:881-883 home sorting: classes are consecutive blocks of 25 in the order of h + N(0, 1). The block width is
    25/N in quantiles, so with more classes the extreme classes are more extreme; the distribution of class-mean h
    changes only slightly (between-class share of the sort variable .959 at 10 classes, .983 at 20, .996 at 60, .998 at 120).
  - world.py:884, 976, 997, 1005, 1010, 1019, 1036: class-level draws (test and practice incentive, goal climate,
    teacher knows a misconception, affordance, teacher warmth, hide, error climate). Each is iid per class, so its
    expectation does not move with N, but the world mean of each has variance proportional to 1 / (number of classes).
    The incentive enters every practice attempt's effort (world.py:1535) and every test item's effort
    (world.py:2525), where effort below -1.8 sends the answer to the guessing floor (world.py:2550): a world-level
    random effect on level and spread that is three times larger in variance at N 500 than at N 1,500.
  - world.py:985-995 friend ties inside a class, weighted by |level difference| / world SD of level; world.py:2154-2158
    class-referenced weekly standing z (class of 25: invariant to the number of classes); world.py:2209-2212 class
    work-avoidance spread; world.py:2285-2286 the peer term z-scored over the world; world.py:1477 lesson size
    prep = L / world mean L; world.py:999 parent intrusiveness on level z-scored over the world; world.py:1323 prior_z.
    World-level means and SDs converge at rate 1/sqrt(N); none is a quantile or a fixed count.
  - world.py:1066 (V8E/V8E2 only, off in the base) and world.py:2402, 2421 (middle school and board, off in a two-year
    run) are not on the fit rows' path.
  - Draw order: build draws size-N vectors first, so the same seed gives unrelated worlds at different N (except that
    b[:N] is shared). Within one N and seed, every rival setting shares almost all draws (rival_coupling_cc's patch
    keeps the number and order of draws), so the 9 settings share seed-level luck.
  Found by the reading, from the committed aggregates (fit rows only; a descriptive re-read, not a new run):
  - The 9 pairs are not 9 replicates. All 9 settings used the same seeds at each size, and N 500 seed 1 is low on F4,
    F5 and F6 in every setting (base: F4 .348 against .378 and .375 for seeds 0 and 2). The 9/9 agreement is one draw of
    3 worlds against 5, seen through 9 near-identical settings. Excluding seed 1, the base F4 shift is about +.26 tol;
    in the 9 settings it ranges from +.2 to +1.4 tol. P13 stays higher at N 1,500 in 6 of 9 settings without seed 1.
  So the reading finds no artefact in the statistics. It leaves three live explanations, which this design separates:
  (a) a modelled effect of the number of classes (home sorting's tails, or a nonlinear response to world-mean class
  draws), (b) a small-sample property of a statistic (F3's eigenvalue bias, or anything the reading missed), and
  (c) no bias: a larger between-world variance at small N (class-level draws) plus shared seed luck.

1. Designs
----------
Design A (number of classes varied). CLASS_SIZE 25, N in {250, 500, 1,000, 1,500, 3,000} (10 to 120 classes), seeds 0-4
  at every N, both settings. Each world is one two-year run (rival_coupling_cc.advance) plus one patterns.py run.
Design B (class size varied, number of classes fixed). The world allows it: CLASS_SIZE is a module constant read at
  build (world.py:883) and nowhere else on the fit rows' path in a two-year run (world.py:2421 is the board, off).
  20 classes, CLASS_SIZE in {15, 25, 50, 75}, so N in {300, 500, 1,000, 1,500}; seeds 0-4; base setting only; runner
  rows only (section 2), no patterns.py. CLASS_SIZE 25 is Design A's N 500 runner run, reused. Class size also changes
  modelled quantities (friend pool, the standing reference group), so B is read beside A, not alone: a row that moves
  in A and not in B depends on the number of classes; a row that moves in both depends on N itself.

Settings.
  BASE: world.py defaults with patterns.HARNESS_1101=1, patterns.HARNESS_1101B=1 (the coupling base of
    rival_coupling_cc; install({}) at defaults is bit-identical to world.py, its check t1).
  RIVAL t2-r23: rival_coupling_cc tier-2 point r23 (out/rival-coupling-cc/t2confirm.json): GC 0, AE 1, GEN_B .05687,
    GEN_H .07075, K_EPS .59713, K_LEVEL .00806, RATE_B .51928, RATE_G_SD .07543, KC_HALF 183.0006 (full precision from
    runs/t2confirm/r23-fitrun-s0.json). Why this one: it is the point where size changed a decision. It passed every fit
    row at N 500 and missed level and spread (F4 +2.37, F5 +2.58 tol) at full size, and it is far from the base in the
    learner factor (K_EPS at the top of its box, RATE_B .52), so it tests whether a size effect is setting-specific.

2. What is computed per world
-----------------------------
The runner (one process per world): install(cfg) from rival_coupling_cc; build(seed); day-0 domain tests; advance to
day 180; P13m "before" test; advance to day 360 (summer by decay_to inside advance); day-360 domain tests; P2m tests.
  F3_gshare, F4_mean, F5_sd, F6_gain: rival_coupling_cc.calib_rows on the same calls as fitrun, so the four values must
    equal fitrun's bit for bit at the same N, seed and setting (identity check I1).
  P13m (mirror of P13 for subsampling): on a branch at the start of day 180, form 1301, 40 items, own stream; then a
    second branch decayed by decay_to(calendar(180)) and tested on form 1301 again, own stream;
    P13m = (mean before - mean after) / SD before. Branches only, so the run's own trajectory is untouched.
  P2m: corr of 40-item fresh-item maths and verbal tests at the end of year 2, on branches with own streams.
  Mechanism-level quantities (descriptive; no target): number of classes; between-class variance share (one-way ANOVA
    ICC) of h, of k_tilde's learner mean, and of the day-360 pooled score; SD of class means of the day-360 pooled score;
    world means of class incentive, affordance draw and teacher_knows; mean and SD of the top and bottom class's mean h.
  Planted statistic artefact T125 (a fixed-count selection, the shape hypothesis (b) names): mean day-360 pooled score
    of the 125 highest-scoring learners. It is not a fit row; it is a control for the attribution test (section 4).
  Subsamples (for every world with N > 500): 50 random sets of 20 whole classes (primary) and 50 random sets of 500
    learners (secondary), from default_rng([seed, N, 9100]); each row (F3-F6, P13m, P2m, T125) recomputed on each and
    averaged per world.
patterns.py (Design A only), via rival_coupling_cc.patt with a TAG unique to the world: P13_summer_loss, P2_achievement.

3. Per row: statistic, slope, invariance criterion
--------------------------------------------------
Rows: P13_summer_loss, P2_achievement (patterns.py), F3_gshare, F4_mean, F5_sd, F6_gain (runner); P13m and P2m are
mirrors and enter only the attribution test.
Tolerances: rival_coupling_cc.targets_from_base on Design A BASE at N 1,500, seeds 0-4 (tol = max(SD_b, SE_554); for
  P13 the seed SD, as row_score uses). This is the same code and the same worlds as confirm.json's targets, which they
  must equal (identity check I2). One set of tolerances is used for both settings.
Slope: OLS of the 25 per-world values on ln N, per setting; standard error HC3 (worlds are independent; the
  between-world SD falls with N, so the errors are heteroscedastic). Full-range change Delta = slope x ln(3000/250),
  in tolerance units; z = Delta / SE. Also reported: per-N means and SDs, and the N 500 to N 1,500 contrast (the
  finding's contrast) with a Welch SE.
Row verdict, per setting (pre-stated; sign recorded, never abs() alone):
  SIZE-DEPENDENT (<row>, Delta <+/-x> tol): |Delta| > 1 tol and |z| >= 2.
  SIZE-INVARIANT (<row>): |Delta| <= 1 tol and the 95% interval of Delta lies inside +/- 2 tol.
  UNRESOLVED (<row>): anything else.
  INSTRUMENT FAILED (<row>): the row fails its floor (section 5); its verdict is then not read.
Secondary, not counted: the same slope adjusted for three world-level class-draw means (incentive, affordance draw,
  teacher_knows), which are exogenous with mean zero shift in N; and the slope of ln(between-world SD) on ln N per row
  (-.5 if a class-level random effect dominates world-to-world variation).
Design B: the same slope over ln N in {300, ..., 1,500} (range ln 5); Delta_B is the change over that range. Read only
  beside A: "number of classes" if A's row is SIZE-DEPENDENT and B's |Delta_B| <= 1 tol; "N itself" if B's row is also
  > 1 tol with |z| >= 2 in the same direction; otherwise "not separated".

4. Decomposition
----------------
Attribution (statistic or dynamics), for each row that is SIZE-DEPENDENT in a setting. D = mean over Design A worlds at
  N 1,500 minus mean at N 500 (the finding's contrast). U = mean over N 1,500 worlds of (20-class subsample value minus
  full-world value), paired within world. If the dependence sits in the statistic, the subsample reproduces the N 500
  value and U is about -D; if it sits in the dynamics, U is about 0. Statistic share s = -U / D.
  STATISTIC: s >= .75. DYNAMICS: |U| <= .25 |D| and U's 95% interval inside +/- .5 |D|. MIXED: otherwise.
  For P13 and P2 the test runs on the mirrors P13m and P2m, and only if the mirror's own Design A Delta agrees with the
  patterns.py row's Delta within 1 tol (else "attribution not available: mirror mismatch").
Mechanism switches (run only for rows attributed DYNAMICS or MIXED; base setting unless only the rival moved). Each
  switch is run at N 250 and N 3,000, seeds 0-4, runner only. Existing constants, set in-process after install:
    S-PEER      PEER_SHARE 0, WA_SPREAD 0, BS_PEER 0 (help from friends, work-avoidance spread, peer appraisal)
    S-STANDING  RHO_SELF 0, KAPPA_SELF 0, KAPPA_NEAR 0, GOAL_FAIL 0, BS_REC 0, ID_REC 0 (every consumer of the
                class-referenced weekly standing z: self-concept, failure-driven goals, belonging, identity)
    S-CONTEXT   GOAL_CLIMATE 0, AFF_SD 0 (class goal climate, class affordance)
    S-TEACHER   BS_TEACH 0 (teacher warmth and support in appraisal)
  No constant exists for two class-level inputs, so they are switched by patching world.build's source in-process, as
  rival_coupling_cc does (one statement each, asserted to occur exactly once; draws unchanged in number and order;
  identity check I3: at switch value 1 every World array is bit-identical to the unpatched build):
    S-SORT      `order = np.argsort(h + rng.normal(scale=1.0, size=n))` -> `np.argsort(SI_SORT * h + ...)`, SI_SORT 0
                (classes no longer sorted by home)
    S-INCENT    `incentive = rng.normal(scale=0.3, size=cls.max() + 1)` -> `scale=0.3 * SI_INC`, SI_INC 0
                (no class incentive)
  Delta_sw = mean at N 3,000 minus mean at N 250 under the switch (Welch SE); Delta_0 the same contrast in Design A's
  runner rows. A switch REMOVES the dependence if |Delta_sw| <= 1 tol (rescaled to the full range: the N 250-3,000
  contrast is the full range) and (Delta_0 - Delta_sw) has Delta_0's sign with z >= 2. REDUCES if the second condition
  holds and not the first. If no switch removes or reduces it: "unattributed".

5. Detection floors (checked before any slope or verdict is read; the report computes them first)
--------------------------------------------------------------------------------------------------
FL1 (slope test power, per row and setting). 4,000 synthetic Design A data sets: per-world value = the row's grand mean
  + planted change x (ln N - ln 250) / ln 12 + Normal(0, s_N), s_N the observed between-world SD at that N in that
  setting. Pass: SIZE-DEPENDENT is returned in >= 80% at a planted full-range change of 2 tol (in the planted
  direction), and in <= 5% at 0. A row that fails is INSTRUMENT FAILED for that setting.
FL2 (planted dynamics dependence, attribution must say DYNAMICS). BASE with the learning rate multiplied by
  exp(.15 ln(N / 500)) (a wrapper on world.rate; 1 at N 500, 1.18 at N 1,500), runner at N 1,500 seeds 0-4; N 500 is
  the unplanted world by construction (checked on seed 0). Planted effect E = planted minus unplanted N 1,500, paired by
  seed, on F4. Pass: |E| >= 1 tol (else the plant is too small and FL2 fails), and the planted part of the subsample
  shift, |U_planted - U_unplanted|, is <= .25 |E|.
FL3 (planted statistic artefact, attribution must say STATISTIC). T125 in Design A BASE. Pass: T125's N 500 to 1,500
  contrast D is SIZE-DEPENDENT by section 3's rule against a tolerance of its own N 1,500 seed SD, and s >= .75.
If FL2 or FL3 fails, attribution is INSTRUMENT FAILED (attribution) and no row is attributed.
Identity checks (stop the study on failure): I1 runner F3-F6 equal out/rival-coupling-cc/runs/fit1/base-fitrun-s{0,1,2}
  (N 500) and runs/confirm/base-fitrun-s{0..4} (N 1,500) exactly; patterns rows from rival_coupling_cc.patt equal
  runs/fit1/base-patt-s0 exactly; I2 tolerances equal confirm.json's; I3 patched builds at switch value 1 are
  bit-identical (N 500, seed 0).

6. Verdict strings (exactly one; written by the report code)
-------------------------------------------------------------
  SIZE-DEPENDENT: <rows with setting, Delta in tol>; located in <STATISTIC | DYNAMICS | MIXED>; mechanism <switch |
    unattributed>; <number of classes | N itself | not separated>
  SIZE-INVARIANT: no fit row moves by more than 1 tol over N 250-3,000 (both settings)
  UNRESOLVED: <rows>   (no row SIZE-DEPENDENT, at least one neither dependent nor invariant)
  INSTRUMENT FAILED: <rows>   (when every row fails FL1)
What follows from each (stated now): STATISTIC -> a harness fix (compute the row at a fixed sample or with a
  size-invariant estimator). DYNAMICS -> a size-matched comparison rule (a model value is compared with a source only
  at the source's N, or a screen and its emulator are corrected by the measured size shift). SIZE-INVARIANT with
  between-world SD falling with N -> a variance rule only: a tolerance or residual SD is taken at the N being compared,
  and a small-world screen cannot use full-size SDs. Otherwise nothing.

7. Budget
---------
From rival_coupling_cc's timings (fitrun 26 s at N 500, 44 s at N 1,500; patterns.py 100 s and 165 s), scaled to N
250-3,000: Design A about 10,000 CPU-s (50 worlds, runner plus patterns.py), Design B about 600 CPU-s (15 new worlds),
FL2 about 300 CPU-s, decomposition at most 6 switches x 10 worlds about 3,200 CPU-s. About 14,000 CPU-s, about 2 h
on 2 cores. Cap: 2 workers, nice -n 15, OMP threads 1, at most 4 h wall in total; if the cap is reached, stop, report
what finished, and issue no verdict on unfinished rows. No other process is touched.

Amendment 1 (10 Nov 2026, before any run; from reviews/2026-11-10-adversary-size-invariance.md, openai/gpt-6-sol)
--------------------------------------------------------------------------------------------------------------------
Each objection, checked against the design, and what changes.
A1.1 (review 2: "SIZE-INVARIANT permits an interval of almost two tolerances"). Taken. The verdict is renamed
  SIZE-INVARIANT-2T (<row>): |Delta| <= 1 tol and the 95% interval inside +/- 2 tol. Its text says "no dependence of 2
  tol or more over N 250-3,000; invariance within 1 tol is not established". With seeds 0-4 only (the brief's limit),
  a 1-tol interval is not reachable at N 250; this is stated, not hidden. The study-level string becomes
  "SIZE-INVARIANT-2T: no fit row moves by 2 tol or more over N 250-3,000 (both settings)".
A1.2 (review 2: a straight line in ln N can cancel a threshold or U shape). Taken. A second, pre-stated route to
  SIZE-DEPENDENT per row: Welch one-way ANOVA of the per-world values across the five N levels, p < .01, and the largest
  |per-N mean - N 1,500 mean| > 1 tol (that departure, its N and sign are the reported effect). SIZE-INVARIANT-2T also
  requires the ANOVA's p >= .01.
A1.3 (review 3: FL1's Gaussian noise is a fitted model). Taken in part. FL1b is added: the planted change (2 tol over
  the full range, each direction) is added to the observed per-world values themselves, so the real residuals, their
  non-normality and their heteroscedasticity carry it; pass requires SIZE-DEPENDENT in the planted direction in both
  directions. FL1 (Gaussian, 4,000 sets) stays for the false-positive rate. A row must pass both.
A1.4 (review 3: FL2 is built in by where the plant is inserted). Agreed and stated: FL2 is a positive control for the
  attribution arithmetic only, not evidence about any real mechanism.
A1.5 (review 3: a subsample of a 60-class world is not a 20-class world). The point is the design's logic, not a flaw:
  the subsample keeps the 60-class world's dynamics and changes only the sample the statistic sees, so a dependence
  that survives subsampling cannot be a property of the statistic's sample size. It does not show which part of the
  dynamics carries it; that is the switches' job. Added: for F4_mean and F6_gain, which are means, the expectation of a
  subsample mean equals the full-world mean exactly, so the statistic cannot carry a size dependence; for these two
  rows a SIZE-DEPENDENT result is DYNAMICS by construction, and U is reported only as a check (it must be about 0).
A1.6 (review 4: paired generative intervention with coupled draws). Not taken: build draws size-N vectors from one
  stream (world.py:876-881), so coupling learner draws across sizes needs a change to world.py, which this study may
  not edit. Design B (classes fixed, N varied), the subsample test (sample varied, dynamics fixed) and the switches
  (one class-level input removed at a time) are the three independent interventions available.
A1.7 (review 5: can the rivals be told apart?). The predictions, written now, on the three readouts (A's Delta, B's
  Delta_B, U; plus the between-world SD slope):
    (a) class-count dynamics:  A != 0;  B about 0;            U about 0;   a switch removes or reduces it.
    (a') N itself in dynamics: A != 0;  B != 0, same sign;    U about 0.
    (b) statistic:             A != 0;  B != 0, as A per N;   U about -D.
    (c) no bias, variance only: A about 0 (SIZE-INVARIANT-2T); between-world SD slope about -.5; U about 0.
  Every pair differs in at least one readout. The readout most at risk is A itself at 5 seeds per N, which FL1 and
  FL1b test; U is paired within world and its SE is reported; (a) and (a') are told apart only as well as Design B's
  slope is measured, and Design B gets FL1's test too (same rule over its own four N). The (b) / (a') pair is told apart
  by U alone; U's floor is FL2 and FL3.
A1.8 (review 1: sorting is an assumption about schools). It is the model's assumption (world.py:881), and S-SORT is
  the switch that tests whether it carries a size effect. Nothing else changes.
A1.9 (review 2: tolerances from five base worlds at N 1,500). Kept, because they are the refit's own tolerances and the
  question is about the refit's comparison; the per-N between-world SDs are reported beside every Delta.
Second review of the amendment text (reviews/2026-11-10-adversary-size-invariance-a1.md, same model, PROCESS 46).
  Its fixes are taken as tightenings; none adds a route to a pass.
A1.10 Wording: a switch that REMOVES or REDUCES a dependence is reported as "consistent with <switch>", never as the
  cause, because opposite-signed mechanisms can cancel under a switch; each switch's level shift at N 250 and N 3,000
  is reported beside Delta_sw.
A1.11 SIZE-INVARIANT-2T is a bound, not evidence of zero: the text says "no dependence of 2 tol or more was found".
  ANOVA p >= .01 enters only as a condition that no non-monotone departure was detected.
A1.12 FL1b shows only that the realised noise does not mask a planted trend; FL1 (Gaussian) is the prospective power
  and false-positive check. Both are reported as such.
A1.13 Attribution needs precision: if U's 95% interval is wider than .5 |D|, the row's attribution is "not resolved".
  FL2 and FL3 validate the attribution arithmetic on a mean and a fixed-count statistic only; for F3, P13m and P2m the
  attribution is reported with that limit stated. On the review's (b) / (a') point: under N-dependent dynamics the
  subsample keeps the N 1,500 dynamics, so U is about 0, not -D; random 20 of 60 classes carry the full world's
  distribution of sorted class environments in expectation. A statistic whose bias depends on the world's
  distribution gives an intermediate s and is reported MIXED.
Deviation 1 (found in the run, 10 Nov 2026; disclosed, no rule changed). patterns.py fails at N 250 in every world:
  p5_p6_rich (patterns.py:1866) draws a fixed 400 learners without replacement, which cannot run below N 400. This is
  itself a fixed-count step of the kind hypothesis (b) names, though not on P13's or P2's path (both are computed
  before it). P13_summer_loss and P2_achievement from patterns.py are therefore tested over N 500-3,000 (range ln 6,
  20 worlds per setting) under the same rule; their mirrors P13m and P2m keep N 250-3,000. The container restarted
  once during Design A; the runner resumed, skipping completed and valid run files.
"""
# ======================================================================================================================
# Implementation (after Amendment 1). Reads no corpus. Seeds 0-4 only. Pinned files are not edited; switches are set
# in-process (constants) or by patching world.build's source text in this process only (S-SORT, S-INCENT).
#
#   python3 size_invariance.py checks          # I3 (patched builds at switch value 1 are bit-identical)
#   python3 size_invariance.py run <phase>     # A | B | FL2 | D   (resume-safe, 2 workers, nice 15)
#   python3 size_invariance.py report          # out/size-invariance/result.json (identity checks, floors, verdicts)
#   python3 size_invariance.py job '<json>'    # one world (used by run)
# ======================================================================================================================
import os  # noqa: E402

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import inspect  # noqa: E402
import itertools  # noqa: E402
import json  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "size-invariance"
RUNS = OUT / "runs"
RCC = HERE / "out" / "rival-coupling-cc"
sys.path.insert(0, str(HERE))
import rival_coupling_cc as R  # noqa: E402

SEEDS = (0, 1, 2, 3, 4)
NS = (250, 500, 1000, 1500, 3000)
CSB = (15, 25, 50, 75)  # Design B class sizes, 20 classes
RIVAL = {"GC": 0, "AE": 1, "GEN_B": 0.05686810848608213, "GEN_H": 0.07075244923840046, "K_EPS": 0.5971343345396358,
         "K_LEVEL": 0.008059692889689586, "RATE_B": 0.5192760397489391, "RATE_G_SD": 0.07543123730324254,
         "KC_HALF": 183.00062766472155}
SETTINGS = {"base": {}, "rival": RIVAL}
SWITCHES = {"S-PEER": {"PEER_SHARE": 0.0, "WA_SPREAD": 0.0, "BS_PEER": 0.0},
            "S-STANDING": {"RHO_SELF": 0.0, "KAPPA_SELF": 0.0, "KAPPA_NEAR": 0.0, "GOAL_FAIL": 0.0, "BS_REC": 0.0, "ID_REC": 0.0},
            "S-CONTEXT": {"GOAL_CLIMATE": 0.0, "AFF_SD": 0.0},
            "S-TEACHER": {"BS_TEACH": 0.0},
            "S-SORT": {"SI_SORT": 0.0},
            "S-INCENT": {"SI_INC": 0.0}}
P_SORT = ("order = np.argsort(h + rng.normal(scale=1.0, size=n))", "order = np.argsort(SI_SORT * h + rng.normal(scale=1.0, size=n))")
P_INC = ("incentive = rng.normal(scale=0.3, size=cls.max() + 1)", "incentive = rng.normal(scale=0.3 * SI_INC, size=cls.max() + 1)")
PLANT = 0.15  # FL2: rate x exp(PLANT ln(N / 500))
FROWS = R.FROWS  # P13_summer_loss, P2_achievement, F3_gshare, F4_mean, F5_sd, F6_gain
RUNROWS = ("F3_gshare", "F4_mean", "F5_sd", "F6_gain", "P13m", "P2m", "T125")
MIRROR = {"P13_summer_loss": "P13m", "P2_achievement": "P2m"}


def setup(spec):
    """Install a setting (rival_coupling_cc.install), then class size, switch constants, build patches and the plant."""
    import world as W
    src0 = inspect.getsource(W.build)  # the file's own build, before install replaces it
    cfg = {**SETTINGS[spec["setting"]], "N": int(spec["N"])}
    W, cfg = R.install(cfg)
    W.CLASS_SIZE = int(spec.get("CS", 25))
    sw = dict(spec.get("sw", {}))
    patch = {k: sw.pop(k) for k in ("SI_SORT", "SI_INC") if k in sw}
    for k, v in sw.items():
        assert hasattr(W, k), k
        setattr(W, k, v)
    if patch or spec.get("patch_identity"):
        W.SI_SORT, W.SI_INC = float(patch.get("SI_SORT", 1.0)), float(patch.get("SI_INC", 1.0))
        src = src0
        for a, b in ((R.S_GEN, "general = GEN_B * b[:, None] + GEN_H * h[:, None]"),
                     (R.S_KT, "k_tilde = np.exp(K_LEVEL + general + K_EPS * rng.normal(size=(n, K)))"), P_SORT, P_INC):
            assert src.count(a) == 1, a
            src = src.replace(a, b)
        exec(compile(src, W.__file__, "exec"), W.__dict__)
        _b, sg = W.__dict__["build"], float(cfg["RATE_G_SD"])

        def build(seed=0):  # rival_coupling_cc.install's wrapper, unchanged
            w = _b(seed)
            z = np.random.default_rng([int(seed), 7741]).standard_normal(W.N_LEARNERS)
            w.rate_g = np.exp(sg * z - sg ** 2 / 2)
            return w
        W.build = build
    if spec.get("plant"):
        _rate, f = W.rate, float(np.exp(PLANT * np.log(W.N_LEARNERS / 500)))

        def rate(w, idx=None):
            r = _rate(w) * f
            return r if idx is None else r[idx]
        W.rate = rate
    return W


def icc(x, cls):
    """One-way ANOVA ICC(1) for equal class sizes."""
    k = np.bincount(cls).mean()
    m = np.bincount(cls, weights=x) / np.bincount(cls)
    msb = k * ((m - x.mean()) ** 2).sum() / (len(m) - 1)
    msw = ((x - m[cls]) ** 2).sum() / (len(x) - len(m))
    return float((msb - msw) / (msb + (k - 1) * msw))


def rows_of(d0, d1, bef, aft, pm, pv):
    out = R.calib_rows(d0, d1)
    out["P13m"] = float((bef.mean() - aft.mean()) / bef.std(ddof=1))
    out["P2m"] = float(np.corrcoef(pm, pv)[0, 1])
    out["T125"] = float(np.sort(d1.mean(1))[-125:].mean()) if len(d1) >= 125 else float("nan")
    return out


def run_world(spec):
    W = setup(spec)
    seed = int(spec["seed"])
    assert seed in SEEDS
    w = W.build(seed)
    n, cls = W.N_LEARNERS, w.cls.copy()
    cm_h = np.bincount(cls, weights=w.h) / np.bincount(cls)
    mech = {"n_classes": int(cls.max() + 1), "icc_h": icc(w.h, cls), "icc_ktilde": icc(w.k_tilde.mean(1), cls),
            "class_mean_h_sd": float(cm_h.std(ddof=1)), "class_mean_h_top": float(cm_h.max()), "class_mean_h_bottom": float(cm_h.min()),
            "incentive_mean": float(w.incentive.mean()), "afford_mean": float(w.afford.mean()),
            "teacher_knows_mean": float(w.teacher_knows[:, list(w.mis_comps)].mean())}
    d0 = R.domain_tests(W, w, 1)
    R.advance(W, w, W.SUMMER_AT)
    bef = R.score(W, w, W.MATHS, 40, 1301, 31)
    b2 = W.branch(w)
    W.decay_to(b2, W.calendar(W.SUMMER_AT))
    aft = R.score(W, b2, W.MATHS, 40, 1301, 32)
    del b2
    R.advance(W, w, W.SCHOOL_DAYS)
    d1 = R.domain_tests(W, w, 2)
    pm, pv = R.score(W, w, W.MATHS, 40, None, 33), R.score(W, w, W.VERBAL, 40, None, 34)
    res = rows_of(d0, d1, bef, aft, pm, pv)
    g = np.random.default_rng([seed, 554])  # fitrun's SE_554, identical calls
    subs = [R.calib_rows(d0[i], d1[i]) for i in (g.choice(len(d0), min(554, len(d0)), replace=False) for _ in range(200))]
    res["se554"] = {k: float(np.std([s[k] for s in subs], ddof=1)) for k in ("F3_gshare", "F4_mean", "F5_sd", "F6_gain")}
    tot = d1.mean(1)
    cmt = np.bincount(cls, weights=tot) / np.bincount(cls)
    mech.update({"icc_score360": icc(tot, cls), "class_mean_score360_sd": float(cmt.std(ddof=1))})
    res["mech"] = mech
    gs = np.random.default_rng([seed, n, 9100])
    arrs = (d0, d1, bef, aft, pm, pv)
    if mech["n_classes"] > 20:
        sets = [np.flatnonzero(np.isin(cls, gs.choice(mech["n_classes"], 20, replace=False))) for _ in range(50)]
        res["sub_cls20"] = {k: float(np.mean(v)) for k, v in _stack([rows_of(*(a[i] for a in arrs)) for i in sets]).items()}
    if n > 500:
        sets = [gs.choice(n, 500, replace=False) for _ in range(50)]
        res["sub_n500"] = {k: float(np.mean(v)) for k, v in _stack([rows_of(*(a[i] for a in arrs)) for i in sets]).items()}
    return res


def _stack(lst):
    return {k: [d[k] for d in lst] for k in lst[0]}


def run_patt(spec):
    setup_cfg = {**SETTINGS[spec["setting"]], "N": int(spec["N"])}
    return R.patt({"cfg": setup_cfg, "seed": int(spec["seed"]), "name": "si-" + spec["name"]})


def job(spec):
    t0 = time.time()
    res = run_patt(spec) if spec["type"] == "patt" else run_world(spec)
    res["spec"], res["seconds"] = spec, round(time.time() - t0, 1)
    out = RUNS / spec["phase"] / f"{spec['name']}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=float) + "\n")


def specs(phase):
    sp = []
    if phase == "A":
        for st, N, s in itertools.product(SETTINGS, NS, SEEDS):
            for t in ("run", "patt"):
                sp.append({"phase": "A", "type": t, "setting": st, "N": N, "seed": s, "name": f"{st}-N{N}-s{s}-{t}"})
        sp.sort(key=lambda x: -x["N"])  # long jobs first
    elif phase == "B":
        sp = [{"phase": "B", "type": "run", "setting": "base", "N": 20 * cs, "CS": cs, "seed": s, "name": f"base-CS{cs}-s{s}-run"}
              for cs in CSB if cs != 25 for s in SEEDS]
    elif phase == "FL2":
        sp = [{"phase": "FL2", "type": "run", "setting": "base", "N": 1500, "seed": s, "plant": 1, "name": f"plant-N1500-s{s}-run"} for s in SEEDS]
        sp.append({"phase": "FL2", "type": "run", "setting": "base", "N": 500, "seed": 0, "plant": 1, "name": "plant-N500-s0-run"})
    elif phase == "D":
        st = json.loads((OUT / "decomp-trigger.json").read_text())["setting"]
        sp = [{"phase": "D", "type": "run", "setting": st, "N": N, "seed": s, "sw": SWITCHES[k], "name": f"{k}-N{N}-s{s}-run"}
              for k in SWITCHES for N in (3000, 250) for s in SEEDS]
    return sp


def run_jobs(sp, workers=2):
    todo = [s for s in sp if not (RUNS / s["phase"] / f"{s['name']}.json").exists()]
    print(f"{len(sp)} jobs, {len(todo)} to run", flush=True)
    live = []
    while todo or live:
        while todo and len(live) < workers:
            s = todo.pop(0)
            lg = RUNS / s["phase"] / f"{s['name']}.log"
            lg.parent.mkdir(parents=True, exist_ok=True)
            p = subprocess.Popen(["nice", "-n", "15", sys.executable, __file__, "job", json.dumps(s)],
                                 stdout=open(lg, "w"), stderr=subprocess.STDOUT, cwd=HERE)
            live.append((p, s))
        time.sleep(5)
        for p, s in list(live):
            if p.poll() is not None:
                live.remove((p, s))
                print(f"{'ok ' if p.returncode == 0 else 'ERR'} {s['phase']}/{s['name']}", flush=True)


def check_i3():
    """Patched build at switch value 1 is bit-identical to install's build (N 500, seed 0, both settings)."""
    out = {}
    for st in SETTINGS:
        for pid in (0, 1):
            r = subprocess.run([sys.executable, "-c",
                                "import json,sys,numpy as np\nimport size_invariance as S\n"
                                f"W=S.setup({{'setting':'{st}','N':500,'patch_identity':{pid}}})\n"
                                "w=W.build(0)\n"
                                "f={k:v for k,v in vars(w).items() if isinstance(v,np.ndarray)}\n"
                                "np.savez(sys.argv[1],**f)", str(OUT / f"_i3_{st}_{pid}.npz")], cwd=HERE, capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
        a, b = np.load(OUT / f"_i3_{st}_0.npz"), np.load(OUT / f"_i3_{st}_1.npz")
        bad = [k for k in a.files if not np.array_equal(a[k], b[k], equal_nan=True)]
        out[st] = {"pass": not bad and set(a.files) == set(b.files), "differ": bad, "n_arrays": len(a.files)}
        for p in (0, 1):
            (OUT / f"_i3_{st}_{p}.npz").unlink()
    return out


# ---------------------------------------------------------------- report ----------------------------------------------
def load(phase):
    d = RUNS / phase
    return {f.stem: json.loads(f.read_text()) for f in sorted(d.glob("*.json"))} if d.exists() else {}


def hc3(x, y):
    X = np.column_stack([np.ones_like(x), x])
    XtXi = np.linalg.inv(X.T @ X)
    b = XtXi @ X.T @ y
    e = y - X @ b
    h = np.einsum("ij,jk,ik->i", X, XtXi, X)
    V = XtXi @ (X.T * (e / (1 - h)) ** 2) @ X @ XtXi
    return float(b[1]), float(np.sqrt(V[1, 1]))


def welch_anova(groups):
    from scipy import stats
    k = len(groups)
    n = np.array([len(g) for g in groups], float)
    m = np.array([np.mean(g) for g in groups])
    v = np.array([np.var(g, ddof=1) for g in groups])
    wt = n / v
    mw = (wt * m).sum() / wt.sum()
    a = (wt * (m - mw) ** 2).sum() / (k - 1)
    lam = ((1 - wt / wt.sum()) ** 2 / (n - 1)).sum()
    F = a / (1 + 2 * (k - 2) / (k ** 2 - 1) * lam)
    df2 = (k ** 2 - 1) / (3 * lam)
    return float(stats.f.sf(F, k - 1, df2))


def row_test(Nv, y, tol, ref_N=1500):
    """Section 3 rule (A1.1, A1.2) on per-world values y at sizes Nv; returns the verdict and its numbers."""
    Nv, y = np.asarray(Nv, float), np.asarray(y, float)
    lnN = np.log(Nv)
    rng_ = np.log(Nv.max() / Nv.min())
    b, se = hc3(lnN, y)
    delta, sed = b * rng_ / tol, se * rng_ / tol
    z = delta / sed if sed > 0 else 0.0
    levels = sorted(set(Nv))
    groups = [y[Nv == L] for L in levels]
    p = welch_anova(groups)
    ref = y[Nv == ref_N].mean() if ref_N in levels else y[Nv == max(levels)].mean()
    dep = [(float((g.mean() - ref) / tol), int(L)) for g, L in zip(groups, levels)]
    big = max(dep, key=lambda t: abs(t[0]))
    slope_dep = abs(delta) > 1 and abs(z) >= 2
    anova_dep = p < 0.01 and abs(big[0]) > 1
    if slope_dep or anova_dep:
        v = "SIZE-DEPENDENT"
    elif abs(delta) <= 1 and abs(delta) + 1.96 * sed < 2 and p >= 0.01:
        v = "SIZE-INVARIANT-2T"
    else:
        v = "UNRESOLVED"
    return {"verdict": v, "delta_tol": float(delta), "se_tol": float(sed), "z": float(z), "anova_p": p,
            "largest_departure_tol": big[0], "largest_departure_N": big[1], "route": ("slope" if slope_dep else "") + ("+anova" if anova_dep else ""),
            "means": {int(L): float(g.mean()) for g, L in zip(groups, levels)}, "sds": {int(L): float(g.std(ddof=1)) for g, L in zip(groups, levels)}}


def floor_fl1(Nv, y, tol, reps=4000, seed=0):
    Nv, y = np.asarray(Nv, float), np.asarray(y, float)
    levels = sorted(set(Nv))
    sN = np.array([y[Nv == L].std(ddof=1) for L in levels])[np.searchsorted(levels, Nv)]
    x = (np.log(Nv) - np.log(Nv.min())) / np.log(Nv.max() / Nv.min())
    g = np.random.default_rng([seed, 7])
    out = {}
    for plant in (0.0, 2.0, -2.0):
        hits = 0
        for _ in range(reps):
            t = row_test(Nv, y.mean() + plant * tol * x + g.normal(size=len(y)) * sN, tol)
            hits += t["verdict"] == "SIZE-DEPENDENT" and (plant == 0 or np.sign(t["delta_tol"]) == np.sign(plant))
        out[str(plant)] = hits / reps
    return {"rate": out, "pass": out["0.0"] <= 0.05 and min(out["2.0"], out["-2.0"]) >= 0.8}


def floor_fl1b(Nv, y, tol):
    Nv, y = np.asarray(Nv, float), np.asarray(y, float)
    levels = sorted(set(Nv))
    res = y.copy()
    for L in levels:  # real residuals around the per-N means, rescaled for the lost degree of freedom
        m = Nv == L
        res[m] = (y[m] - y[m].mean()) * np.sqrt(m.sum() / (m.sum() - 1))
    x = (np.log(Nv) - np.log(Nv.min())) / np.log(Nv.max() / Nv.min())
    out = {}
    for plant in (2.0, -2.0):
        t = row_test(Nv, y.mean() + res + plant * tol * x, tol)
        out[str(plant)] = t["verdict"] == "SIZE-DEPENDENT" and np.sign(t["delta_tol"]) == np.sign(plant)
    return {"detected": out, "pass": all(out.values())}


def tstat_ci(v):
    from scipy import stats
    v = np.asarray(v, float)
    m, se = v.mean(), v.std(ddof=1) / np.sqrt(len(v))
    q = stats.t.ppf(0.975, len(v) - 1)
    return float(m), float(se), (float(m - q * se), float(m + q * se))


def attribution(runs_N1500, runs_N500, key, sub="sub_cls20"):
    full = np.array([r[key] for r in runs_N1500])
    D = float(full.mean() - np.mean([r[key] for r in runs_N500]))
    U, seU, ci = tstat_ci([r[sub][key] - r[key] for r in runs_N1500])
    s = -U / D if D else float("nan")
    if ci[1] - ci[0] > 0.5 * abs(D):
        lab = "not resolved"
    elif s >= 0.75:
        lab = "STATISTIC"
    elif abs(U) <= 0.25 * abs(D) and ci[0] >= -0.5 * abs(D) and ci[1] <= 0.5 * abs(D):
        lab = "DYNAMICS"
    else:
        lab = "MIXED"
    return {"D": D, "U": U, "U_se": seU, "U_ci": ci, "share_statistic": float(s), "label": lab}


def report():
    A, B, F2, Dd = load("A"), load("B"), load("FL2"), load("D")
    res = {"checks": {}}
    chk = json.loads((OUT / "checks.json").read_text()) if (OUT / "checks.json").exists() else {}
    res["checks"]["I3"] = chk.get("I3")
    # I1: runner F rows against rival_coupling_cc's fitrun; patterns rows against fit1's base patt seed 0
    i1 = {}
    for ph, N, seeds in (("fit1", 500, (0, 1, 2)), ("confirm", 1500, SEEDS)):
        for s in seeds:
            ref = json.loads((RCC / "runs" / ph / f"base-fitrun-s{s}.json").read_text())
            mine = A.get(f"base-N{N}-s{s}-run")
            if mine:
                i1[f"N{N}-s{s}"] = all(mine[k] == ref[k] for k in ("F3_gshare", "F4_mean", "F5_sd", "F6_gain")) and \
                    all(mine["se554"][k] == ref["se554"][k] for k in ref["se554"])
    refp = json.loads((RCC / "runs" / "fit1" / "base-patt-s0.json").read_text())
    mp = A.get("base-N500-s0-patt")
    if mp:
        i1["patt-N500-s0"] = all(mp[k] == refp[k] for k in ("P13_summer_loss", "P2_achievement"))
    res["checks"]["I1"] = {"pass": bool(i1) and all(i1.values()), "detail": i1}

    def world(st, N, s):
        r, p = A.get(f"{st}-N{N}-s{s}-run"), A.get(f"{st}-N{N}-s{s}-patt")
        if r is None:
            return None
        pr = {k: p[k] for k in ("P13_summer_loss", "P2_achievement")} if p else {}  # Deviation 1: none at N 250
        return {**{k: r[k] for k in RUNROWS}, **pr, "run": r}
    Wd = {st: {(N, s): world(st, N, s) for N in NS for s in SEEDS} for st in SETTINGS}
    Wd = {st: {k: v for k, v in d.items() if v is not None} for st, d in Wd.items()}
    base1500 = {s: {**{k: Wd["base"][(1500, s)][k] for k in FROWS}, "se554": Wd["base"][(1500, s)]["run"]["se554"]} for s in SEEDS}
    tg = R.targets_from_base(base1500)
    tol = {k: (tg[k]["sd"] if k == "P13_summer_loss" else tg[k]["tol"]) for k in FROWS}
    tol["P13m"], tol["P2m"] = tol["P13_summer_loss"], tol["P2_achievement"]
    conf = json.loads((RCC / "confirm.json").read_text())["targets"]
    res["checks"]["I2"] = {"pass": all(abs(conf[k].get("tol", conf[k].get("sd")) - (tg[k].get("tol", tg[k].get("sd")))) < 1e-12 for k in FROWS)}
    res["tolerances"] = tol
    res["identity_pass"] = bool(res["checks"]["I1"]["pass"] and res["checks"]["I2"]["pass"] and chk.get("I3") and all(v["pass"] for v in chk["I3"].values()))

    def vec(st, key, d=None):
        d = Wd[st] if d is None else d
        ks = [q for q in sorted(d) if key in d[q]]
        return np.array([k[0] for k in ks], float), np.array([d[k][key] for k in ks], float)
    # floors first (section 5)
    fl = {}
    for st in SETTINGS:
        for k in FROWS + ("P13m", "P2m"):
            Nv, y = vec(st, k)
            fl[f"{st}:{k}"] = {"FL1": floor_fl1(Nv, y, tol[k], reps=4000, seed=len(k)), "FL1b": floor_fl1b(Nv, y, tol[k])}
            fl[f"{st}:{k}"]["pass"] = fl[f"{st}:{k}"]["FL1"]["pass"] and fl[f"{st}:{k}"]["FL1b"]["pass"]
    # FL3: planted statistic artefact (T125, base)
    Nv, y = vec("base", "T125")
    t125_tol = float(np.std(y[Nv == 1500], ddof=1))
    runs_1500 = [Wd["base"][(1500, s)]["run"] for s in SEEDS]
    r500 = [Wd["base"][(500, s)]["run"] for s in SEEDS]
    t125 = row_test(Nv, y, t125_tol)
    a3 = attribution(runs_1500, r500, "T125")
    fl["FL3"] = {"row": t125, "tol": t125_tol, "attribution": a3, "pass": t125["verdict"] == "SIZE-DEPENDENT" and a3["share_statistic"] >= 0.75}
    # FL2: planted dynamics dependence
    if F2:
        E = [F2[f"plant-N1500-s{s}-run"]["F4_mean"] - Wd["base"][(1500, s)]["F4_mean"] for s in SEEDS]
        Up = [F2[f"plant-N1500-s{s}-run"]["sub_cls20"]["F4_mean"] - F2[f"plant-N1500-s{s}-run"]["F4_mean"] for s in SEEDS]
        U0 = [r["sub_cls20"]["F4_mean"] - r["F4_mean"] for r in runs_1500]
        Em = float(np.mean(E))
        same500 = all(F2["plant-N500-s0-run"][k] == Wd["base"][(500, 0)][k] for k in RUNROWS[:4])
        fl["FL2"] = {"E_F4_tol": Em / tol["F4_mean"], "U_planted_minus_unplanted": float(np.mean(Up) - np.mean(U0)),
                     "N500_identical": same500,
                     "pass": bool(abs(Em) >= tol["F4_mean"] and abs(np.mean(Up) - np.mean(U0)) <= 0.25 * abs(Em) and same500)}
    else:
        fl["FL2"] = {"pass": False, "note": "not run"}
    res["floors"] = fl
    attr_ok = fl["FL2"]["pass"] and fl["FL3"]["pass"]
    # row verdicts
    rows = {}
    for st in SETTINGS:
        for k in FROWS + ("P13m", "P2m"):
            Nv, y = vec(st, k)
            t = row_test(Nv, y, tol[k])
            a5, a15 = y[Nv == 500], y[Nv == 1500]
            t["contrast_500_1500_tol"] = float((a15.mean() - a5.mean()) / tol[k])
            t["contrast_se_tol"] = float(np.sqrt(a5.var(ddof=1) / len(a5) + a15.var(ddof=1) / len(a15)) / tol[k])
            Ls = sorted(t["sds"])
            t["sd_slope_lnN"] = float(np.polyfit(np.log(Ls), np.log([t["sds"][L] for L in Ls]), 1)[0])
            # secondary: adjusted for class-draw world means
            cov = np.array([[Wd[st][kk]["run"]["mech"][c] for c in ("incentive_mean", "afford_mean", "teacher_knows_mean")]
                            for kk in sorted(Wd[st]) if k in Wd[st][kk]])
            X = np.column_stack([np.ones(len(y)), np.log(Nv), cov - cov.mean(0)])
            bb = np.linalg.lstsq(X, y, rcond=None)[0]
            t["adjusted_delta_tol"] = float(bb[1] * np.log(Nv.max() / Nv.min()) / tol[k])
            t["N_range"] = [int(Nv.min()), int(Nv.max())]
            t["adjusted_coef_incentive_tol"] = float(bb[2] / tol[k])
            if not fl[f"{st}:{k}"]["pass"]:
                t["verdict"] = "INSTRUMENT FAILED"
            rows[f"{st}:{k}"] = t
    res["rows"] = rows
    # mirror agreement
    for st in SETTINGS:
        for k, m in MIRROR.items():
            rows[f"{st}:{k}"]["mirror_delta_diff_tol"] = rows[f"{st}:{m}"]["delta_tol"] - rows[f"{st}:{k}"]["delta_tol"]
    # attribution of dependent rows
    att = {}
    for st in SETTINGS:
        r15 = [Wd[st][(1500, s)]["run"] for s in SEEDS]
        r5 = [Wd[st][(500, s)]["run"] for s in SEEDS]
        for k in FROWS:
            if rows[f"{st}:{k}"]["verdict"] != "SIZE-DEPENDENT":
                continue
            key = MIRROR.get(k, k)
            if k in MIRROR and abs(rows[f"{st}:{k}"]["mirror_delta_diff_tol"]) > 1:
                att[f"{st}:{k}"] = {"label": "attribution not available: mirror mismatch"}
                continue
            a = attribution(r15, r5, key)
            a["secondary_n500"] = attribution(r15, r5, key, "sub_n500")
            if k in ("F4_mean", "F6_gain"):
                a["by_construction"] = "DYNAMICS (a mean: A1.5)"
            if not attr_ok:
                a["label"] = "INSTRUMENT FAILED (attribution)"
            att[f"{st}:{k}"] = a
    res["attribution"] = att
    trig = {st: [k.split(":")[1] for k, a in att.items() if k.startswith(st + ":")
                 and (a.get("label") in ("DYNAMICS", "MIXED") or "by_construction" in a)] for st in SETTINGS}
    if any(trig.values()) and not (OUT / "decomp-trigger.json").exists():
        st = "base" if trig["base"] else "rival"
        (OUT / "decomp-trigger.json").write_text(json.dumps({"setting": st, "rows": trig[st], "all": trig}) + "\n")
    res["decomp_trigger"] = trig
    # Design B
    if B:
        dB = {(20 * cs, s): (B[f"base-CS{cs}-s{s}-run"] if cs != 25 else Wd["base"][(500, s)]["run"]) for cs in CSB for s in SEEDS
              if cs == 25 or f"base-CS{cs}-s{s}-run" in B}
        rb = {}
        for k in ("F3_gshare", "F4_mean", "F5_sd", "F6_gain", "P13m", "P2m"):
            ks = sorted(dB)
            Nv, y = np.array([q[0] for q in ks], float), np.array([dB[q][k] for q in ks])
            t = row_test(Nv, y, tol[k], ref_N=1500)
            t["FL1"] = floor_fl1(Nv, y, tol[k], reps=2000, seed=len(k) + 50)
            t["mech_icc_score360"] = {int(L): float(np.mean([dB[q]["mech"]["icc_score360"] for q in ks if q[0] == L])) for L in sorted(set(Nv))}
            rb[k] = t
        res["designB"] = rb
    # mechanism-level descriptives by N (base)
    res["mechanism_by_N"] = {st: {int(N): {m: float(np.mean([Wd[st][(N, s)]["run"]["mech"][m] for s in SEEDS]))
                                       for m in Wd[st][(N, 0)]["run"]["mech"]} for N in NS} for st in SETTINGS}
    # decomposition
    if Dd:
        trig = json.loads((OUT / "decomp-trigger.json").read_text())
        st = trig["setting"]
        dec = {}
        for k in trig["rows"]:
            key = MIRROR.get(k, k)
            g0a, g0b = [Wd[st][(3000, s)]["run"][key] for s in SEEDS], [Wd[st][(250, s)]["run"][key] for s in SEEDS]
            d0 = (np.mean(g0a) - np.mean(g0b)) / tol[k]
            v0 = (np.var(g0a, ddof=1) + np.var(g0b, ddof=1)) / 5 / tol[k] ** 2
            dec[k] = {"Delta_0_tol": float(d0)}
            for sw in SWITCHES:
                ga = [Dd[f"{sw}-N3000-s{s}-run"][key] for s in SEEDS if f"{sw}-N3000-s{s}-run" in Dd]
                gb = [Dd[f"{sw}-N250-s{s}-run"][key] for s in SEEDS if f"{sw}-N250-s{s}-run" in Dd]
                if len(ga) < 5 or len(gb) < 5:
                    continue
                dsw = (np.mean(ga) - np.mean(gb)) / tol[k]
                vsw = (np.var(ga, ddof=1) + np.var(gb, ddof=1)) / 5 / tol[k] ** 2
                z = (d0 - dsw) / np.sqrt(v0 + vsw) * np.sign(d0)
                lab = "REMOVES" if abs(dsw) <= 1 and z >= 2 else ("REDUCES" if z >= 2 else "no")
                dec[k][sw] = {"Delta_sw_tol": float(dsw), "se_tol": float(np.sqrt(vsw)), "z_reduction": float(z), "label": lab,
                              "level_shift_N3000_tol": float((np.mean(ga) - np.mean(g0a)) / tol[k]),
                              "level_shift_N250_tol": float((np.mean(gb) - np.mean(g0b)) / tol[k])}
        res["decomposition"] = dec
    res["verdict"] = verdict(res)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["verdict"])
    return res


def verdict(res):
    if not res["identity_pass"]:
        return "STOPPED: identity check failed"
    rows = {k: v for k, v in res["rows"].items() if k.split(":")[1] in FROWS}
    dep = {k: v for k, v in rows.items() if v["verdict"] == "SIZE-DEPENDENT"}
    if all(v["verdict"] == "INSTRUMENT FAILED" for v in rows.values()):
        return "INSTRUMENT FAILED: " + ", ".join(rows)
    if dep:
        parts, locs, mechs = [], set(), set()
        for k, v in dep.items():
            d = v["delta_tol"] if "slope" in v["route"] else v["largest_departure_tol"]
            parts.append(f"{k} {d:+.2f} tol")
            locs.add(res["attribution"].get(k, {}).get("label", "?"))
        dec = res.get("decomposition", {})
        for k, d in dec.items():
            for sw, x in d.items():
                if isinstance(x, dict) and x["label"] in ("REMOVES", "REDUCES"):
                    mechs.add(f"consistent with {sw} ({x['label']}, {k})")
        sep = []
        for k in dep:
            row = k.split(":")[1]
            b = res.get("designB", {}).get(MIRROR.get(row, row))
            if b:
                sep.append(f"{row}: " + ("number of classes" if abs(b["delta_tol"]) <= 1 else
                                         "N itself" if b["verdict"] == "SIZE-DEPENDENT" else "not separated"))
        return (f"SIZE-DEPENDENT: {'; '.join(parts)}; located in {' / '.join(sorted(locs))}; mechanism "
                f"{', '.join(sorted(mechs)) or 'unattributed'}; {'; '.join(sep) or 'B not read'}")
    unres = [k for k, v in rows.items() if v["verdict"] in ("UNRESOLVED", "INSTRUMENT FAILED")]
    if unres:
        return "UNRESOLVED: " + ", ".join(unres)
    return "SIZE-INVARIANT-2T: no fit row moves by 2 tol or more over N 250-3,000 (both settings)"


def main():
    cmd = sys.argv[1]
    OUT.mkdir(parents=True, exist_ok=True)
    if cmd == "job":
        job(json.loads(sys.argv[2]))
    elif cmd == "checks":
        f = OUT / "checks.json"
        cur = json.loads(f.read_text()) if f.exists() else {}
        cur["I3"] = check_i3()
        f.write_text(json.dumps(cur, indent=1) + "\n")
        print(cur)
    elif cmd == "run":
        run_jobs(specs(sys.argv[2]))
    elif cmd == "report":
        report()


if __name__ == "__main__":
    main()
