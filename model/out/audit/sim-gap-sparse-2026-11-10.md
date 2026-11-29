# The simulator gains E3's three known misses; the flown E3's recovery on them (Part M, 10 Nov 2026)

Items `finding-gap-term-simulator` and `e3-simulator-alignment` (OVERVIEW §10 candidate 15). Prior, switch designs,
sizes, sources and the per-feature rule, committed alone before any run: `out/ledger/prior-sim-gap-sparse.json`
. Code: `world.py` switches `GAP_DROP`, `SPARSE_ITEMS`, `SLOPE_HET` (each off by default, own streams);
`estimator_recovery.py` Part M paths (a world tag on cache, rows and job json when a switch is on); scorer
`estimator_recovery_partm.py`. Aggregate: `out/estimator/recovery-partm-2026-11-10.json`. Job json:
`out/estimator/partm/`. The world.py and harness code reached `main` in the main session's in an earlier commit, before the
prior commit and before any run.

## Verdicts (one per feature, by the registered rule, read literally)

| feature | verdict |
| --- | --- |
| session-start drop and short-gap forgetting (`GAP_DROP`) | **`BUILT, E3 MISSES (clipping: W0 seed 39 OBS 1, .1004 of answers)`** |
| sparse items (`SPARSE_ITEMS`) | **`BUILT, E3 MISSES (bias above truth and coverage, in W1)`** |
| item-by-learner slope heterogeneity (`SLOPE_HET`) | **`BUILT, E3 MISSES (bias above truth and coverage, in W1 and W2)`** |

How to read them:

- **`GAP_DROP`'s miss is on a technicality, and the drop it tests is a quarter of the sourced size.**
  - The only clause that fired is (d), clipping, and only in W0. W0 is E3's own generative world, where the drop does
    not act. Its .1004 sits beside Part L's flown W0 on the same seed (.0988) and Part J's base (.1007).
  - In W1 and W2, no coverage, bias or false-mastery clause fires.
  - The registered eta drop (step .17, dose .2) reaches the answers attenuated, by the known-state mixture, the
    guessing floor and noticing. On paired smoke worlds, a day-return first answer falls by −.08 logit, against a
    planted .30 at 1 day.
  - So the registered world tests a drop about a quarter of the size the e3-gap-term study measured on real answers.
    The build check as registered counts the eta drop, so it passed and could not see this.
  - A report-only arm at the eta scale that reproduces the sourced answer drop is in the last section.
- **`SPARSE_ITEMS` misses in W1, not W2.**
  - On W1's planted states, the flown E3 reads above truth by .11-.15 at 16+ answers, against Part L's .02-.06.
    Coverage at 80% falls by .05-.13.
  - In W2, bias at 16-31 rises by .06-.10 but stays under .10, and coverage holds.
  - Pooling is no longer inert: 71% of seen variants have fewer than 30 calibration rows. The widths barely move,
    though (tau_b .29-.33 against Part L's .31-.36).
- **`SLOPE_HET` misses in both worlds.**
  - W2 at 32+ answers reads +.22 / +.23 above truth (Part L +.05 / +.07), and coverage at 80% falls .07.
  - W1 is +.11-.14 at 16+.
  - The direction is over-estimation where practice is heaviest.

Every feature world also keeps Part L's own failure: Part L.3's string is `FLOWN E3 STILL OVER-CONFIDENT (flag holds)`
on all three.

## Checks first

- **Off is byte-identical** (smoke world, seed 0, OBS_2PL 0; the HEAD code before these edits against the new code, all
  switches off). The world cache pickle, both `--partj` job json (base, and the flown options) and both rows files
  (576 arrays each) are identical byte for byte.
- **Each switch ran on a smoke world** (seed 0, OBS 1) before the real runs (a code check, never reported).
- **Build checks (registered).**

  | switch | check | result |
  | --- | --- | --- |
  | `GAP_DROP` | share of short answers carrying the drop | .487; mean eta drop on them .370 (pass) |
  | `SPARSE_ITEMS` | share of calibration rows on variants with < 30 rows | .136 (needs .10) |
  | `SPARSE_ITEMS` | seen variants with 1-9 rows | .212 (needs .20) (pass) |
  | `SLOPE_HET` | realised SD of the log multiplier, pooled over seeds | .675 against .707 ± 10% (pass) |

  Read per seed, the slope check would fail: seed 1 draws a low component spread (.613). The prior states one
  realised SD, as the other two checks are pooled. The scorer's first draft read it per seed, and was corrected to the
  prior's text before the verdict was read. Both readings are in the aggregate.

## Numbers

Seeds 0, 1, 39, 40 pooled; 8,000 evaluation learners per setting. Flown arm (accept-+ item_pool eb 1 + gap_term
step+dose@all) against Part L's flown arm on the same seeds (rows from Part L's run). The worlds are not paired claim for
claim, so differences carry independent learner-bootstrap 95% intervals (200 resamples).

**80% coverage at 16-31 / 32+ answers** (Part L in brackets; interval of the difference):

| world, OBS | GAP_DROP | SPARSE_ITEMS | SLOPE_HET |
| --- | --- | --- | --- |
| W1-off, 0 | .686 (.703) [−.035, −.003] / .666 (.679) [−.027, +.001] | .612 [−.107, −.078] / .548 [−.144, −.118] | .623 [−.095, −.067] / .606 [−.089, −.060] |
| W1-off, 1 | .684 (.699) [−.030, −.002] / .667 (.670) [−.018, +.009] | .649 [−.063, −.035] / .606 [−.078, −.049] | .619 [−.093, −.068] / .610 [−.075, −.049] |
| W2, 0 | .634 (.654) [−.027, −.013] / .540 (.554) [−.021, −.008] | .655 [−.006, +.006] / .530 [−.032, −.018] | .611 [−.049, −.038] / .485 [−.076, −.064] |
| W2, 1 | .633 (.649) [−.024, −.010] / .535 (.544) [−.015, −.002] | .664 [+.009, +.021] / .549 [−.002, +.011] | .609 [−.045, −.034] / .479 [−.071, −.059] |

**Bias (claim minus truth, state units) at 16-31 / 32+** (Part L flown: W1-off .027 / .060 and .017 / .035; W2 −.031 /
+.045 and −.030 / +.070):

| world, OBS | GAP_DROP | SPARSE_ITEMS | SLOPE_HET |
| --- | --- | --- | --- |
| W1-off, 0 | +.022 / +.051 | **+.119 / +.147** | **+.137 / +.138** |
| W1-off, 1 | +.004 / +.027 | **+.114 / +.135** | **+.107 / +.115** |
| W2, 0 | −.081 / +.038 | +.066 / +.062 | −.007 / **+.221** |
| W2, 1 | −.095 / +.046 | +.033 / +.068 | −.013 / **+.233** |

Bold: clause (b) fires (|bias| > .10 and more than Part L's by .05). In GAP_DROP's W2 at 16-31, bias moves down by .05
to .065 (intervals [−.067, −.033] and [−.083, −.047]): toward under-estimation, as a drop read as a lower state would.
It stays under .10.

**False mastery at P >= .95, all claims** (Part L): W1-off GAP .293 / .304 (.294 / .300), SPARSE .315 / .323, SLOPE
.289 / .316; W2 GAP .124 / .141 (.133 / .143), SPARSE .145 / .154, SLOPE .126 / .142. Clause (c) (+.03) fires nowhere.

**E3 clipped sites, mean (max) over the 8 jobs**:

| world | Part L | GAP | SPARSE | SLOPE |
| --- | --- | --- | --- | --- |
| W0 | .078 (.099) | .080 (**.1004**) | .077 (.092) | .080 (.097) |
| W2 | .045 (.052) | .048 (.056) | .049 (.056) | .048 (.056) |

**The fitted gap term on the drop world** (state units, 8 jobs): step −.071 to −.076, g(1 d) .065-.077, g(14 d)
.34-.41. Part L (no drop): step −.03 to −.04, g(1 d) .03, g(28 d) .31-.38. So the term moved by about +.04 at 1 day,
against a realised answer drop of about .08 logit there. On the other two worlds it sits where Part L's does.

**Base arm on the drop world** (both options off, seeds 0-1; report only), against Part L's base:
- W2 bias at 16-31 is −.109 / −.118 (Part L base −.046 / −.047). Intervals of the difference: [−.093, −.037] and
  [−.095, −.046].
- At 32+ it is −.082 / −.067 (−.047 / −.027).
- So without the gap term the drop pulls the claim further below truth: by −.06 at 16-31 and −.035 / −.040 at 32+.
- With the flown term, the shift is −.05 / −.065 at 16-31 (little taken back) and −.007 / −.024 at 32+ (most of it
  taken back).

## What this means

- **The simulator can now test E3's three known misses, and E3 shows two of them clearly.**
  - Sparse items with a real-scaled frequency gradient move W1's claims above truth by about .1.
  - Slope heterogeneity of the G6 size moves W2's high-count claims above truth by about .2, and widens the
    over-confidence Part L found. On the G6 worlds E3 also recovered only about 40% of the heterogeneity.
- **Likely seats, not tested here.**
  - Sparse: E3's reference and pool centre come from the frequent, easy variants, while truth and the criterion are
    centred on the unweighted item pool. The bias appears where most variants are unseen (W1's probes) and not where
    claims ride on the frequent ones (W2).
  - Slopes: one practice slope beta per model, against per-combination and per-learner slopes.
- **The drop needs a re-size before it can judge the gap term.** At the registered eta size E3's gap term barely
  responds (+.04 at 1 day), and the miss is the W0 clipping technicality. The sourced size has to be planted at the
  answer level, which is about 3.7 times the eta.
- **For the E3 fix trial (`e3_variants.py`, another agent's).** Its log-frequency item centre and pooled per-combination
  slope can now be judged on worlds that carry the phenomena, sparse and slopes respectively.
  - Its note that the frequency centre "is unidentified on the simulator" was true of the plain simulator. It is not
    true with `SPARSE_ITEMS` on.
  - The gap-term variants should wait for the re-sized drop.

## Report only: the drop at the sourced answer size

Added after the smoke diagnostic. It was not in the prior and decides nothing. `OVERRIDE=GAP_DROP=1,GAP_STEP=0.629,
GAP_DOSE=0.74`: the eta scale (3.7 times) that gives −.33 logit on day-return first answers at a 1-day gap on the
paired smoke worlds. Seed 0, OBS 0 and 1, flown arm. Tag `-wgapdrop-step0.629`. Result:
`gap_drop_real_size_report_only` in the aggregate.

**On one seed (weak), the feature rule would read `BUILT, E3 MISSES (bias below truth, coverage)`.**

- W2 at 16-31 answers reads −.236 / −.254 below truth, against Part L's −.091 / −.089 on the same seed. Intervals of
  the difference: [−.180, −.111] and [−.196, −.134].
- 80% coverage there is .561 / .568 (Part L .647 / .649).
- At 32+, bias is −.055 / −.038 (−.039 / −.016) and coverage is down .04-.05.
- W1-off coverage falls .03-.06, with bias unchanged.
- False mastery falls (W2 .114 / .130 against .140 / .165): the drop makes E3 under-claim.
- The flown gap term now responds: step −.17, g(1 d) .18, g(14 d) .46. That is about +.15 at 1 day over Part L's,
  against a realised answer drop of about .33.
- Clipping stays under .10 (W0 .07 / .08).

So at the sourced size, E3's gap term takes back under half of a session-start drop. The remainder is read as a lower
state at moderate counts. This is a single seed, read after a diagnostic, and decides nothing. A registered rerun at
this size on the four seeds is what can decide it.

## Priors against outcomes

| prior | p | outcome |
| --- | --- | --- |
| off path byte-identical | .93 | yes |
| GAP_DROP: E3 RECOVERS / MISSES / NOT BUILT | .50 / .45 / .05 | MISSES (W0 clipping only) |
| GAP: fitted step >= +.08 | .55 | no (−.07) |
| GAP: g(14 d) >= Part L's + .2 | .60 | no (about +.03) |
| GAP: W2 bias at 32+ down by more than .03 | .35 | no (−.007, −.024) |
| GAP: base W2 bias at 16+ more negative than Part L base's by more than .03 | .65 | yes (−.06 to −.07 at 16-31; −.035, −.040 at 32+) |
| SPARSE: RECOVERS / MISSES / NOT BUILT | .55 / .35 / .10 | MISSES |
| SPARSE: build check passes | .80 | yes (narrowly: .136, .212) |
| SPARSE: W2 clipped share up by more than .01 | .45 | no (+.004) |
| SPARSE: tau_b changes by more than .05 | .50 | no (.29-.33) |
| SLOPE: RECOVERS / MISSES / NOT BUILT | .50 / .45 / .05 | MISSES |
| SLOPE: W2 cov80 at 32+ down by more than .03 | .40 | yes (−.065 to −.070) |
| SLOPE: W2 bias at 32+ up by more than .05 | .30 | yes (+.16 to +.18) |
| every feature world STILL OVER-CONFIDENT by L.3 | .85 | yes |
| all 24 verdict jobs finish within the 5-hour limit | .65 | yes, after reruns (below) |

## Run record

- 24 world caches and 28 jobs:
  - 24 flown jobs;
  - 4 base jobs on the drop world;
  - 2 report-only.
- Spent seeds 0, 1, 39 and 40 only, 11:02-14:55 UTC, 2 cores, nice 19, one thread each. One exception: for about
  2.5 minutes at 13:59 a stray waiter of mine started the report-only arm, which put 4 of my processes on the machine.
  It was killed and restarted in turn.
- **Six jobs were killed for memory** (exit 137, 12:48-13:45). The unslimmed rows files (388 MB each) built up in
  `/dev/shm/simgap` to 7.9 GB, the failure the brief warned of.
  - My first check counted a log ending in `exit 137` as finished, so the kills went unseen for an hour.
  - All six were rerun from fresh caches, and every rows file was slimmed to the 76 keys the scorer reads (33 MB).
- No machine was rented ($0). No corpus was read. No new environment variable: switches go through world.py's own
  `OVERRIDE`, and rows through `EST_SCRATCH`, both registered. Per-row outputs stayed in `/dev/shm/simgap` and were
  deleted at the end. Part L's rows in `/dev/shm/flownrecovery` were read and left in place.
