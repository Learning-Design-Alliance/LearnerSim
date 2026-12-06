# Familiarity-recognition alone: the rig-1 isolation harness (flight 2 blocker, item familiarity-recognition-rig1)

Started 6 Nov 2026, a blocker-owner agent in an earlier session's branch. PLAYBOOK 1, 4.4, 5d, 5e (rig 1);
PROCESS 23, 26-28, 32, 34, 36-43. Driver: `familiarity_rig1.py` (this folder); outputs `floor.json`, `rig1.json` here.
Simulator seeds: spent only (0-31); no counted seed, no held-out corpus, no real data at all; nothing under the programme's private research folder;
`a separate study` untouched; no pinned file edited (the harness imports world.py and calls its
functions; it changes module constants only inside its own process).

## What the record already said (PROCESS 23)

The Agent tool was not available to this worker, so the repo-memory and data-expert agents could not be asked; the
record was read directly. Flight 2 (retention-weeks, `flight.yaml`) lists "validate familiarity-recognition alone (rig 1):
build an isolation harness" (state: isolated none, harness none), and its `fly_flagged` is empty, so the flag flight 1
accepts (`untested-familiarity-recognition`) does not cover flight 2. `traces/windtunnel_rig1.md` (4 Nov) found no
block holding all of the mechanism's units with a target of its own. Its null (`no_familiarity`, FAM_REC = 0) moved
none of flight 1's four proxies (`traces/untested_spread/familiarity-recognition.json`). In the whole model it moves
LA_diff, LB_ratio_k, LB_recognition and LC_rho at |z| >= 3 (`out/discrimination.json`). The whole model misses LA_diff
(STATUS.md: .833 against [.27, .77]). The current phase ledger (`out/ledger/subsystems-phase.json`) gives it five
single-unit blocks, none with a target judgeable alone: B13 (H refutation_lesson), B17 (H restudy), B28 (P1 lesson),
B38 (P3 attempt: response), B50 (P4 attempt: learning). No earlier familiarity harness exists (`traces/`, a working note not in this repository, the
items ledger). The shape copied is `traces/cogload_rig1/` (schedule mode, a merged block, rules and priors committed
before any run).

## The block and the target

**Block B13 + B17 + B28 + B38 + B50 (merge), plus the familiarity lines of `decay_to`.** The merge holds every unit the
mechanism has. It drives the mechanism's own statements through world.py's own functions: build's init
`fam = clip(theta / limit)` on the planted theta; the lesson gain `fam += FAM_LESSON (1 - fam)` (`case_lesson`, which
the refutation lesson also calls); the exposure gain `fam += FAM_G (1 - fam)` (`restudy`, the same statement as the P4
attempt's "seeing the answer still builds familiarity"); forgetting at FAM_HALF_X x the component's half-life to its
floor (`decay_to`); and recognition on multiple choice, `P = c + (1 - c)(q + (1 - q) FAM_REC f (1 - lure))`
(`test_score` -> `response.observed`).

**Boundary inputs, held (schedule mode).**
- Knowledge state (bus), planted: on the eight maths components, frac = sigmoid(loc + 1.6 z_i + 0.4 e_ic), loc 0, z and e
  from a schedule stream seeded [seed, 7401], independent of the world; theta = frac x L0, the limit frozen at its build
  value (coupling held). Recall q is therefore held.
- Every state array except fam, fam_peak and last_prac (the exposure clock) is restored to its planted value after every
  call (theta, peak, span, half, value, state and the rest), so only familiarity moves. A held-state check asserts it at
  the end of every run; a run that breaks it stops.
- Schedule: component q is taught on school day 45 q (one lesson), then re-exposed six times at even spacing through its
  45 days; forgetting runs in calendar order on the model's calendar (the summer break included); the test sitting is on
  day 359 (year end, as `patterns.la_formats`).
- Observation (observation-measurement, option-elimination, discrimination, test effort) runs `test_score`'s own code with
  its inputs held at build values, so a pass moves familiarity-recognition's rung only.
- Statistic: `patterns.la_formats`'s: LA_diff = (mean MC - mean CR) / sqrt(mean of the two score variances) over learners,
  the same 40 form-6101 maths items in both formats; LA_r (split-half disattenuated) is report-only. N = 1,500 per seed.

**Target: LA_diff** (targets.yaml; held-out; Breuer et al. 2023): band **[[sealed], [sealed]]**, MC easier than CR; both clauses
**soft** under blind grades (fit-band role). Soft: direction and rough size only. LA_r and LB_ratio_k are
**hazy** (report-only) and are read descriptively, never as a verdict. LC_rho, KPa_intuitive and H1_bottom are not
judgeable on this block (they need misconceptions, transfer or ability routes the schedule holds).

**Separability first (PROCESS 26).** The null keeps the guessing floor: with chance .25 a learner who cannot recall still
scores .25 on MC, so a world with no recognition at all already makes MC easier than CR. Whether the null itself lands in
the band is the first thing rig 1 reads, and is a verdict of its own (below).

## Rules, verdict strings and priors, written before any run (6 Nov 2026)

A smoke run (seed 31, mechanics only: 1.6 s a run, held-state check passed) printed no statistic.

### Instrument checks (`--floor`, out `floor.json`); any failure gives `INSTRUMENT FAILED`

1. **Mirror check.** The world.py statements listed above (init, the two gains, the attempt's exposure gain, the response
   term, the forgetting lines, test_score's recognition call) and response.py's recognition product are found verbatim;
   if any is missing, `INSTRUMENT FAILED (mirror)`.
2. **Detection floor (planted effect).** World P_r: the null (FAM_REC = 0) through the whole schedule, then at the
   sitting every maths familiarity set to 1 and FAM_REC to r, so a learner who fails to recall recognises the keyed
   answer with a planted chance r (1 - lure); r in {0, [sealed], [sealed], [sealed], [sealed], [sealed]}. Truth per r: LA_diff on the pooled sample of
   seeds 20-31 (18,000 learners). Reading: the 10-seed mean over seeds 10-19. **Floor passes** if (a) for every r the
   reading is within max(2 SE, .02) of its truth; (b) **direction**: the truth rises strictly with r (a planted
   recognition share must raise LA_diff; a fall is `INSTRUMENT FAILED (direction)`); (c) the smallest planted shift
   truth_r - truth_0 that the reading separates from P_0 at z >= +3 (signed) is at most **.10** (a fifth of the band's
   width; per-seed SD of LA_diff is about [sealed], so a 3-SE separation of two 10-seed means needs about [sealed]).
   Priors: floor passes **.80**; (b) holds **.95**.

### Rig 1 (`--rig1`, out `rig1.json`), only if the floor passed (the driver refuses otherwise)

Worlds, seeds 0-9 (N = 1,500, the schedule above):
- **N0 base**: world.py's constants (the candidate is the current form).
- **N1 null**: FAM_REC = 0 (`no_familiarity`).
- **N2** FAM_HALF_X = 1 (familiarity forgets as fast as recall), descriptive.
- **N3** FAM_G = FAM_LESSON = 0 (recognition from the build's init only, no exposure gain), descriptive.
- **S1 sensitivity**: planted knowledge lower (loc -1), base constants; descriptive.
Each world also reads, descriptively, a second sitting 28 calendar days later with no exposure between (recall held,
familiarity forgetting on): LA_diff_gap, fam_mean_gap and known_over_recall_gap ((MC - .25)/.75 over CR, LB's shape;
LB_ratio_k is hazy, so this decides nothing). This is the retention-over-weeks view flight 2 asks about.

**Pass rule (soft grading), applied in this order.**
[sealed] `INSTRUMENT FAILED (sign: familiarity does not raise LA_diff)` if N0's 10-seed mean LA_diff is not above N1's.
2. `NULL PASSES: NOT DISCRIMINATING` if N1's mean lies inside [.27, .77] (whatever N0 does): the target cannot tell the
   mechanism from its absence at rig 1.
3. `PASSES RIG 1` if N0's mean lies inside the band (and N1 is outside).
[sealed] Otherwise `FAILS RIG 1 (LA_diff above|below band)`.
A world within one between-seed SD of a band edge is reported as `EDGE` beside the verdict and does not change it. No
constant is fitted here.
- What a pass may decide (5e): the block reproduces its own soft target with the null failing, so the isolated rung may
  move none -> C2 (`isolated: rig1-soft`) and the item to SCREENED. It does not settle the whole model's LA_diff miss.
- What NOT DISCRIMINATING means: LA_diff cannot validate this mechanism in isolation (the guessing floor alone reaches the
  band); the item is resolved as "no isolated test possible on its own soft target", and flight 2 can only carry the
  mechanism flagged (`untested-familiarity-recognition` added to flight 2's `fly_flagged`, the main session's call), or
  wait for a sourced recognition-specific target (guess-corrected recognition vs recall, LB) graded firm.
- What a fail means: the form, with everything around it held, misses its own soft target; the side goes to triage with
  a fresh-eyes level 1-4 audit first (PROCESS 28), and the mechanism keeps flying flagged where a flight accepts it.

Priors: N0 above N1 (sign) **.97**; N1 inside the band (NOT DISCRIMINATING) **.60** (at q about .5 the guessing floor adds
about .125 to the MC mean against a between-learner SD of about .2-.25, d about .5-.6); N0 inside the band **.35** (the
whole model reads .833, above); verdict PASSES **.15**, FAILS **.25**, NOT DISCRIMINATING **.60**; N2's LA_diff_gap
below N0's LA_diff_gap **[sealed]**; N3 LA_diff within [sealed] of N0's **[sealed]** (fam starts at frac, so exposure adds only on
learners whose fam is below 1).

### Results

(written after the runs, below this line)

**Floor run 1 (19:10 UTC, rules committed in an earlier commit at 19:07:43 UTC, before it; that commit was another session's
heartbeat, which took the two files this agent had staged, content exactly as written): `INSTRUMENT FAILED`, by
criteria (a) and (c).** Mirror anchors all found; direction holds (truth rises strictly with r: .760, .778, .795, .830,
.902, 1.049). (a) fails on every world by the same offset: each 10-seed reading sits .085 above its pooled truth (P_0
read .845, truth .760; SE .032). (c) fails: the smallest separated shift is .141 (r .4, z 3.1) against a limit of .10;
r .2 (shift .070) reads z 1.6. Kept as `floor-run1.json`.

Two defects, both of the floor's design rather than the instrument (harness level 2 and 3):
- (a) compared unlike quantities. The pooled d over 18,000 learners is not the quantity a seed mean of per-seed d
  estimates: pooling adds the between-seed spread of the world's build (item, ability and observation draws differ by
  seed) to the denominator, so the pooled d is smaller by a constant. The offset is the same in every world (.085-.087),
  which is the signature of a truth definition, not of a biased reading.
- (c)'s limit was sized on the whole model's per-seed SD of LA_diff ([sealed], targets.yaml mc_se); in this harness the
  per-seed SD is .100-.105, so three SE of a difference of two 10-seed means is about .135 and .10 could not be met.

Seen before this amendment, and disclosed: P_0 is the null world (FAM_REC = 0; familiarity forced to 1 does nothing
with FAM_REC 0), so its reading, **.845, is N1's value on seeds 10-19**, above the band's top edge (.77) by under one
per-seed SD. The rig-1 rule is not changed by it.

**Amendment 1 (written before floor run 2; worlds, seeds, the direction criterion and the rig-1 rule unchanged).**
- (a) Truth per r is the mean over seeds 20-31 of the per-seed LA_diff (the estimand the reading estimates); the reading
  is within when |read - truth| <= max(2 SE of the difference, .02).
- (c) The limit is **.15**, sized on the null's per-seed SD (.10, off-candidate, PROCESS 19b): three SE of a difference of
  two 10-seed means is .135, and .15 leaves the grid's r .4 point (planted shift about .14) as the test. The instrument's
  resolution is about [sealed] in LA_diff, and the verdict text reports it.
- Pooled truths are kept in the output beside the seed-mean truths, for the record.
Priors, restated after seeing P_0: floor run 2 passes **.85**. Rig 1: N1 inside the band **.25** (it read .845 on seeds
10-19; seeds 0-9 could land inside, at one SD of .10); N0 inside **.05**; verdict FAILS (above band) **.70**, NOT
DISCRIMINATING **.25**, PASSES **.05**. The first-written priors (.60 / .35 / .15) stand in the record as the
pre-run priors; these are the priors the rig-1 entry will carry, with the reason.
