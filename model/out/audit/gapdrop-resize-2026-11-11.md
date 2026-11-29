# The session-start drop re-sized at the answer level; the flown E3's recovery on it (11 Nov 2026)

Items `finding-gap-term-simulator` and `e3-simulator-alignment`. Asked by: Part M (`sim-gap-sparse-2026-11-10.md`)
planted `GAP_DROP` with step .17 and dose .2 in the world's eta. Those values reached the answers at about a quarter of
the sourced size, and its build check counted eta, so it could not see this.

- Prior, derivation, targets, tolerance and verdict rule: `out/ledger/prior-gapdrop-resize.json`, committed alone
  before any check or recovery run.
- Code: `estimator_recovery_gapresize.py`. It holds the answer-level measure and the scorer. The scorer
  calls `estimator_recovery_partm.feature` unchanged.
- Aggregate: `out/estimator/recovery-gapresize-2026-11-11.json`.
- Answer check: `out/estimator/gapresize/`.
- Job json: `out/estimator/partm/job*-wgapdrop-step0.15-*`.

No edit was made to world.py, estimator.py or E3. The new sizes went in through world.py's own `OVERRIDE`.

## Verdict (by the registered rule, read literally)

**`RESIZED, E3 MISSES ((a) coverage, (b) bias below truth, (d) clipping)`**

- (a) Coverage fired in all eight cells (W1-off and W2, both settings, 16-31 and 32+). cov80 fell by .04-.09, and every
  95% interval lies below 0.
- (b) Bias fired in W2 at 16-31: −.208 / −.213 below truth, against Part L's −.031 / −.030.
- (d) Clipping fired in W0 only, on seed 39 OBS 1, at .103. This is the same technicality as Part M (.1004 there;
  Part L .0988). Every other job stays under .10.
- (c) False mastery did not fire. It fell.

## The re-size (step 1)

**Target.** The sourced drop, read as a logit offset on the answer, is .17 + .2 × (log(1 + gap days) − log(1 + 1/24)).
That is assist17's all-rows step and Bridge 2006-07's dose (a separate study, Addenda 2 and 4). Averaged over
the day returns in each gap bin, the targets are:

| gap bin | target | share of returns |
| --- | --- | --- |
| 1 d | .300 | .61 |
| 2-3 d | .421 | .24 |
| 4-7 d | .515 | .11 |
| 8+ d | .719 | .04 |

**How the drop was measured on answers.**
- Each seed and setting gets two worlds: one with the drop off and one with it on. Neither draws anything extra, so
  they are paired draw for draw.
- Each logged short answer is classed the way world.attempt classes it. This is done by a wrapper on attempt that reads
  last_prac and draws nothing.
- The realised drop is logit(rate off) − logit(rate on) on day returns, minus the same contrast on the other short
  answers.
- That second contrast (+.07) is learning that the drop moved (fewer successes, earlier quits). A state estimator reads
  it as state, so it is taken out.

**Derivation** (seed 0, OBS 0 only; no estimator run). Realised drop at 1 / 2-3 / 4-7 / 8+ d:

| (step, dose) | 1 d | 2-3 d | 4-7 d | 8+ d |
| --- | --- | --- | --- | --- |
| .17, .2 (Part M) | +.090 | +.106 | +.080 | +.015 |
| .629, .74 (Part M's 3.7x) | +.306 | +.357 | +.273 | +.009 |
| .9, .5 | +.334 | +.356 | +.268 | −.004 |
| .3, 1.15 | +.290 | +.383 | +.313 | +.029 |
| .24, 1.27 | +.299 | +.408 | +.322 | +.012 |
| **.15, 1.45 (chosen)** | **+.304** | **+.420** | **+.339** | **+.010** |

How much of the eta drop reaches the answers depends on the gap:

| gap bin | share of the eta drop that reaches the answer |
| --- | --- |
| 1 d | about .28 |
| 2-3 d | about .21 |
| 4-7 d | about .13 |
| 8+ d | almost none |

Long-gap returns are to older components, and most of their answers come from the known state, which an eta offset
does not touch. Across the grid, 4-7 d saturates near .34 and 8+ d stays under .03.

**So this form plants the sourced step and the dose up to 3 days. Beyond that it under-plants:** about two thirds of the
target at 4-7 d, and about none at 8+ d. This was stated in the prior before the check.

**Answer-level build check (registered).** It ran on the eight verdict worlds, each paired with its off world. The rule:
pooled values in bins 1 and 2-3 d within max(.05, .15 × target), and the not-return contrast within .12 in every world.

| bin | realised (pooled) | target | tolerance | result |
| --- | --- | --- | --- | --- |
| 1 d | .299 (per world .288-.304) | .300 | .050 | pass |
| 2-3 d | .409 (per world .393-.432) | .420 | .063 | pass |
| 4-7 d | .327 | .515 | reported only | |
| 8+ d | .015 | .718 | reported only | |

- The not-return contrast is at most .074.
- The raw return contrast is 1 d .36-.38 and 2-3 d .47-.50.
- **PASS.**
- Part M's eta check also passes: .489 of short answers carry the drop, with a mean eta drop of 1.61 on them.
- Identity: in all eight worlds, the answer-check worlds' log hashes (on and off) equal the recovery caches' log hashes.
  So the check measured the worlds E3 was scored on.

## Recovery numbers (step 2)

Design:
- Flown arm: accept-, pool eb 1, gap term step+dose@all (preflight2.run_e3's options).
- Seeds 0, 1, 39, 40, pooled per OBS setting; 8,000 evaluation learners per setting.
- Reference: Part L's flown arm on the same seeds. Its rows were no longer on disk, so they were regenerated with the
  same harness on the plain world. All 12 regenerated job json (8 Part L flown, 4 Part J base) equal the committed
  files byte for byte.
- Differences carry independent learner-bootstrap 95% intervals (200 resamples).

**80% coverage at 16-31 / 32+** (Part L's value and the interval of the difference in brackets):

| world, OBS | 16-31 | 32+ |
| --- | --- | --- |
| W1-off, 0 | .643 (.703) [−.076, −.046] | .629 (.679) [−.065, −.037] |
| W1-off, 1 | .643 (.699) [−.072, −.041] | .624 (.670) [−.061, −.034] |
| W2, 0 | .561 (.654) [−.100, −.086] | .503 (.554) [−.059, −.045] |
| W2, 1 | .562 (.649) [−.094, −.081] | .500 (.544) [−.050, −.037] |

**Bias, claim minus truth, at 16-31 / 32+** (Part L's value and the interval of the difference in brackets):

| world, OBS | 16-31 | 32+ |
| --- | --- | --- |
| W1-off, 0 | +.020 (+.027) [−.031, +.020] | +.046 (+.060) [−.035, +.007] |
| W1-off, 1 | +.006 (+.017) [−.034, +.012] | +.024 (+.035) [−.030, +.010] |
| W2, 0 | **−.208** (−.031) [−.196, −.158] | +.023 (+.045) [−.046, +.003] |
| W2, 1 | **−.213** (−.030) [−.201, −.165] | +.044 (+.070) [−.048, −.002] |

**False mastery** at P ≥ .95, all claims:

| world | OBS 0 (Part L) | OBS 1 (Part L) |
| --- | --- | --- |
| W1-off | .300 (.294) | .306 (.300) |
| W2 | .100 (.133) | .115 (.143) |

**W0 and clipping.**
- W0 is RECOVERED on both settings (cov80 .77-.79).
- E3 clipped sites: W0 .068-.103, W1-off .050-.074, W2 .049-.067.

**The fitted gap term** (state units, 8 jobs):

| term | this run | Part M's 3.7x arm | Part L (no drop) |
| --- | --- | --- | --- |
| step | −.177 to −.195 | | |
| g(1 d) | .168-.186 | .18 | .03 |
| g(3 d) | .38-.42 | | |
| g(7 d) | .49-.56 | | |
| g(28 d) | .51-.58 | | |

- The realised 1-day drop on answers is about .30.
- So the term takes back about .15 of it, and the rest is read as a lower state.
- Pool width tau_b is .35-.41.
- Part L.3's string: `FLOWN E3 STILL OVER-CONFIDENT (flag holds)`.

**Base arm** (gap term and pool off; seeds 0-1; report only; against Part J's base):

| world, OBS | bias at 16-31 (Part J base) | bias at 32+ (Part J base) |
| --- | --- | --- |
| W2, 0 | −.235 (−.046) | −.136 (−.047) |
| W2, 1 | −.244 (−.047) | −.120 (−.027) |

- W1-off is within ±.03 of its base.
- At 16-31 the flown term takes back only about .03 of a −.19 shift.
- At 32+ it takes back most of the shift: the flown arm is +.02 / +.04, against the base's −.14 / −.12.

## What this means

- **With the drop planted at the sourced size, E3 reads a session-start drop as a lower state at moderate counts.**
  - In W2, claims at 16-31 answers sit .21 below truth (Part L .03).
  - 80% coverage falls .04-.09 everywhere.
  - E3 under-claims rather than over-claims, so false mastery falls.
  - The flown gap term helps at 32+ answers, where it takes back most of the shift.
  - At 16-31 it barely helps. Its fitted size (about .17 at 1 day) is under the realised answer drop (about .30).
- **The four-seed run confirms Part M's one-seed report-only arm.** That arm read −.24 / −.25 at 16-31 on seed 0.
- **For the second E3 trial (a57554d91e30e5165).** These worlds (`OVERRIDE=GAP_DROP=1,GAP_STEP=0.15,GAP_DOSE=1.45`,
  tag `-wgapdrop-step0.15`) are a test bed for a gap-dose change.
  - A gap-term variant should move W2 bias at 16-31 from −.21 toward Part L's −.03.
  - It should do so without raising clipping in W0, where seed 39 OBS 1 already sits at .103.
- **Limit of the world, not of E3.** The dose beyond 3 days is not planted: the realised drop at 8+ d is about 0,
  against a target of .72. This run cannot say whether E3 recovers a long-gap dose. A form that lowers the observed
  probability after the known-state mixture would be needed. That is proposed below, not built.

## Priors against outcomes

| prior | p | outcome |
| --- | --- | --- |
| answer-level check passes | .75 | yes |
| Part L's job json reproduced byte for byte | .90 | yes (12 of 12) |
| verdict MISSES / RECOVERS / STOPPED | .63 / .06 / .31 | MISSES |
| (a) coverage fires | .80 | yes |
| (b) bias fires | .85 | yes (W2 16-31, below) |
| (c) false mastery up | .03 | no (it fell) |
| (d) clipping over 10% | .25 | yes (W0 seed 39 OBS 1, .103) |
| W2 bias at 16-31 below −.15 on both settings | .65 | yes (−.208, −.213) |
| fitted g(1 d) ≥ .25 | .35 | no (.17-.19) |
| fitted g(14 d) ≥ .6 | .40 | no (.49-.56) |
| false mastery falls in W2, both settings | .75 | yes |
| base W2 bias at 16-31 below Part L base's by more than .10 | .60 | yes (−.19, −.20) |
| L.3 STILL OVER-CONFIDENT | .85 | yes |

## Run record

What ran:
- Derivation: 8 on-worlds and 2 off-worlds (seed 0 OBS 0).
- Answer check: 16 worlds.
- Recovery: 16 world caches, 16 flown jobs and 4 base jobs.
- Local only, spent seeds 0, 1, 39, 40, 06:26-10:50 UTC, nice 19, one thread each, at most 2 of mine at once.
- No machine was rented ($0). No corpus was read.

Memory kills:
- Six jobs were killed for memory (exit 137, memcg OOM). The memory group is shared with other agents, whose `/dev/shm`
  folders held 6-9 GB in that window. Their logs are kept (`killed*`).
- Each was rerun from a fresh cache once memory allowed. Units were then gated on 4.5-7 GB of memory being available
  before they started.
- A unit counts as done only on `exit 0`.

Where the rows went:
- Rows stayed in `/dev/shm/gapresize`, slimmed to the W0, W1-off and W2 keys of E3 (58 MB each).
- They were deleted at the end.
- The job json reached the worktree; the code ran from the worktree at an earlier commit.
