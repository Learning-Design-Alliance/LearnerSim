# Recovery test of the E3 that flies in flight 2: result (10 Nov 2026)

Item `e3-simulator-alignment`. Registration (Part L) and priors committed alone before any run, at an earlier commit:
`out/audit/flown-e3-recovery-registration-2026-11-10.md`, `out/ledger/prior-flown-e3-recovery.json`. Aggregate:
`out/estimator/recovery-flown-2026-11-10.json` (`python3 estimator_recovery_flown.py --jobs <dir>`); job json for the
flown, pool and gap arms in `out/estimator/partl/`. Code: `estimator_recovery.py --partj SEED OBS --item-pool eb:1
--gap-term step+dose@all` (both options default off).

## Verdict

**`FLOWN E3 STILL OVER-CONFIDENT (flag holds)`** (prior .82). By rule L.3: valid (every job ran, all 16 gap-term passes
converged, flown W0 RECOVERED on both settings); not BIASED; coverage below band in every bin with answers in W1
(practice term off) and W2 on both settings, and false mastery above .07 in every readable stratum.

**Known limit.** The simulator has no session-start drop and no short-gap forgetting (F-gap-term). This run tests
sparse-item pooling and whether the gap term does harm on a world without the drop. It does not test whether the gap
term recovers a real drop.

## Checks first

- **Off is byte-identical** (smoke world, seed 0, OBS_2PL 0): the `--partj` job json is identical byte for byte, the
  rows npz identical byte for byte (576 arrays), old code against new, both options off.
- **The base arm reproduces 5 Nov.** All 8 base job json files (seeds 0, 1, 39, 40, OBS_2PL 0 and 1) are byte-identical
  to Part J's committed `out/estimator/partj/job-seed*-obs*.json`, so every flown - base contrast below is paired on
  Part J's own claims.

## Numbers (seeds 0, 1, 39, 40 pooled; 8,000 evaluation learners per setting; 95% learner-bootstrap intervals)

| world, OBS_2PL | 80% coverage, bins 1 .. 32+ (flown) | flown - base, cov80 at 32+ | bias at 32+ flown (base) | flown - base, bias at 32+ | false mastery P>=.95 flown (base) |
| --- | --- | --- | --- | --- | --- |
| W0, 0 | .796 .803 .805 .795 .786 .773 | | +.011 (+.011) | | |
| W0, 1 | .794 .801 .802 .792 .787 .771 | | +.011 (+.012) | | |
| W1 off, 0 | .643 .666 .685 .699 .703 .679 [.668, .688] | −.002 [−.004, −.001] | +.060 [+.046, +.075] (+.064) | −.005 | .294 (.294) |
| W1 off, 1 | .637 .670 .682 .687 .699 .670 [.662, .681] | −.002 [−.004, −.001] | +.035 [+.022, +.050] (+.040) | −.005 | .300 (.302) |
| W2, 0 | .727 .710 .710 .701 .654 .554 [.550, .559] | +.004 [+.003, +.005] | +.045 [+.030, +.061] (−.042) | **+.087** [+.087, +.087] | .133 (.130) |
| W2, 1 | .706 .695 .701 .693 .649 .544 [.539, .548] | +.003 [+.002, +.004] | +.070 [+.057, +.087] (−.018) | **+.088** [+.088, +.088] | .143 (.139) |

W0 is RECOVERED for both arms on both settings. In W1 (term off) and W2, both arms read NOT RECOVERED. Slopes are the
same as the base's to two decimals (W1 1.14-1.44, W2 0.89-1.53). Worst false mastery is in the low-effort tercile
(W1 .51-.53). A.6.1 (ECE minus the oracle's) is +.051 to +.054 in W1 and +.029 to +.037 in W2.

**Against the 5 Nov runs (Part J, the same harness):** the flown E3 sits within .005 of the base's 80% coverage in
every cell, and its false mastery is within .004. The 4 Nov run (`out/estimator/recovery.json`, Part B) used the
shared-draw W1 harness, which Part F fixed. It is history, not a comparison: there W1's 80% coverage fell to .20 at 32+.
The handover calls `recovery.json` "the 5 Nov result". Its commit is 4 Nov. The 5 Nov results are Part I
and Part J.

**Attribution (seeds 0-1, report only).**
- Pooling does nothing measurable here. Coverage and bias at 32+ move by less than .001, and false mastery is unchanged.
  The simulator's items are dense (290-295 with 30+ rows), and the fitted pool widths are tau_b .31-.36 and
  tau_la .18-.22.
- The gap term carries the whole flown - base difference. It moves W2's bias at 32+ by +.086 to +.087, from slightly
  below truth to above it, and coverage by +.003 to +.004.
- The fitted gap term is a small negative step (−.029 to −.039 state units) and a dose of .03 at 1 day and .31-.38 at
  28 days. The fit absorbs the simulator's ordinary day-scale forgetting: there is no session-start drop for it to find.

## What this means for flight 2

- **The flag holds.** `state-estimator-overconfidence` stays as registered for the flown E3: the two options leave
  coverage and false mastery where Part J found them.
- **No registration change on this account.** The gap term's shift of the high-count W2 claim reaches +.07 (OBS 1)
  against a .10 limit. It is not BIASED by the registered rule. The term does shift the knowledge-state claim upward at
  32+ answers in a world without a session-start drop, and it flips the sign of the base's bias there. That is worth
  stating beside flight 2's gating claim.
- One base-arm reading (not part of the rule) is reported here: on seed 39, OBS_2PL 1, the base's W0 sites clip 10.07%
  of answers (19,273 of 191,354), just over C7's 10% line. The flown arm stays under it.

## Priors against outcomes

| prior | p | outcome |
| --- | --- | --- |
| verdict STILL OVER-CONFIDENT | .82 | yes |
| off path byte-identical | .95 | yes |
| base byte-identical to Part J | .60 | yes (8 of 8) |
| every gap pass converges | .85 | yes (16 of 16) |
| flown W0 RECOVERED both settings | .85 | yes |
| W2 cov80 at 16+ within .03 of base | .70 | yes (+.003 to +.004) |
| W2 cov80 at 32+ up by more than .03 | .10 | no |
| W1-off cov80 within .03 of base every bin | .75 | yes |
| false mastery within .03 of base | .75 | yes |
| |bias| at 16+ within .05 of base | .80 | **no**: W2 32+, OBS 1, +.052 (the gap term) |
| fitted |step| < .10 | .60 | yes (−.03 to −.04) |
| g(28 d) > .05 | .50 | yes (.31-.38) |
| a job within 2x Part J's time | .75 | yes (about 4.5 minutes) |

## Run

24 jobs plus 8 world caches, 05:06-06:18 UTC: 2 cores, nice 19, one thread each, about 2.4 core-hours. Spent seeds 0,
1, 39 and 40 only. The root disk had 0.7 GB free, so the world caches and the slimmed per-claim rows (about 33 MB per
job, 24 files) were written to RAM-backed `/dev/shm/flownrecovery`. They are reached from the working copy's
`flownrecovery/shm` and are not committed. Everything regenerates from the seeds. No corpus is read, and no new
environment variable is used (`EST_SCRATCH`, `W1_INDEP_SITTING` are registered).
