# D0085 Six base values move into their sources' ranges, and ZETA's range reaches 1.7

Recorded 23 Dec 2026. Built by an agent; the maintainer merges it. It ships with the release after 1.2.0; `main` keeps the
earlier values until then.

**What changes.** Six defaults in `model/world.py` were judgement values that lay outside the ranges their sources give
(`model/constants.yaml`, `value_outside: true`). Each moves to the nearest edge of its range, the smallest step that puts it
inside:

| constant | what it sets | before | after | range | source |
|---|---|---|---|---|---|
| `GAMMA_R` | the cost of holding more interacting parts than the learner can | .5 | .7 | .7 to 2.7 | Halford et al. 2005 |
| `G_STAB` | how much a success adds to an item's stability | 3 | 9 | 9 to 41 | Ye et al. 2022; Su et al. 2023 |
| `PROF0` | accuracy of the chunked route at first use | .6 | .8 | .8 to 1 | Siegler & Stern 1998 |
| `TAKEOVER` | how fast the chunked route takes over | .12 | .08 | .03 to .08 | Siegler & Stern 1998 |
| `SOC_SD` | how far pupils differ in how many friends they name | .7 | .5 | .35 to .5 | Scharenberg et al. 2020 |
| `STATE_SD` | the day-to-day swing in effort | .45 | .3 | .07 to .3 | Martin et al. 2015; Martin et al. 2020 |

The six join the release base's settings (`model/release_base.py`), so its digest changes and a study's stored runs on the
earlier base are recognised as such.

**`ZETA`'s range** is .2 to 1.7 on a log scale (was .2 to .8, on judgement). Its value stays .4. The top is a published
swing divided by the model's own: children's working-memory accuracy moves from day to day with an SD of .31 to .51
log-odds (Dirk & Schmiedek 2016, Tables 2 and 3), and `STATE_SD` is now .3, which gives 1.03 to 1.69. The top holds only
while `STATE_SD` is .3.

**Evidence.** The case for each value is its source's range. The model's own fit was used only to check for harm:

- *At full size.* On four spent seeds of 1,500 learners, each move alone and all six together took none of the 45 scored statistics
  out of its band, and none could have left within the seeds' noise. Three statistics moved in a single arm, all toward their
  targets: `M4N_isolates` and `PS_rel_stop_hard` under `GAMMA_R`, `V8E5_effort_on_value_given_sc` under `STATE_SD`.
  `PS_rel_stop_easy` was already out of its band and did not move. The adoption rule and the noise check were fixed before
  the runs.
- *In the fast world.* See "What moved" below.
- No held-out statistic was used to choose a value or to accept one.

**What moved.** A second check at full size read all 60 fitted statistics that carry a band, not only the
scored ones, on four spent seeds (0 to 3), by a rule fixed before it ran. 39 are inside their bands before and after. **Four are
worse with the six moved together:**

| statistic | band | before | after | paired SE |
|---|---|---|---|---|
| `G1R_pav` | -.29 to .02 | -.291 | -.312 | .010 |
| `C4S_bottom` | .23 to .44 | .437 | .441 | .005 |
| `M4_reciprocity` | .3 to .6 | .845 | .878 | .016 |
| `M1_asymmetry` | at least 5 | 3.17 | 3.00 | .060 |

`C4S_bottom` leaves its band by less than its own noise; the other three were outside already and move about two to three
standard errors further out.

A third check ran all six moves, none, and each set of five on sixteen spent seeds (0 to 15), by a rule fixed before any single-move run was
read. On seeds 4 to 15, which had no part in picking the four statistics, none of the four shifts is confirmed. A fourth check, by a rule
fixed before it ran, compared the six earlier values with the six new ones at `FAM_HALF_X` 1 (D0087), the base this ships on, on sixteen
spent seeds. **Three of 60 statistics are worse once the number read is allowed for, and these costs are accepted:** `G1R_pav` (-.283 to -.308,
past its band's edge of -.29), `G1_pav` (-.373 to -.391) and `T1_dip_share` (.187 to .177, band .6 to .9). The last two were far outside their bands
already. The shifts are .32, .23 and .13 of the target's SD. `PS2_share` also slips past its edge of .063 (.0634 to .0619), within its noise. Inside
their bands: 42 of 60 before, 40 after. `GAMMA_R` is the source of the two gap costs: with it back at .5 both go. But
going back also loses the gains of `M2_ratio`, `M3_pairs` and `M4N_isolates` (gains first looked at after the check above) and leaves `LB_ratio` worse than with all six, and .5 is
outside the published range. `T1_dip_share`'s cost comes from another of the six, not identified. Each value comes from a published range and is not undone
for these. The check would miss shifts below about a quarter of a target's SD on half the statistics.

**Rivals, not adopted.** *Keep the earlier values and declare them outside their ranges*, as now: every search of the
parameter space then starts from a base its own ranges exclude. *Move each to its range's centre*: a larger step than the
evidence here was tested on. *For `ZETA`, a top of 1.2*, which counts weekly engagement as part of the daily swing: a
search range should hold every sourced reading.

**Limits.** The sources of `GAMMA_R` and `G_STAB` are adults or users of a vocabulary app, not the model's ages. Constants
fitted while the earlier values were in place (D0064) were not refitted. A value at the edge of a range is the least change
that agrees with a source, not its best estimate.

**Tests.** `checks/test_base_six_values.py` (new): each default is inside its registered range, and the update that reads
`G_STAB` never lowers stability after a success anywhere in the range. The four identity tests that compare with code from
before this change set the six back first (`checks/earlier_defaults.py`, `BEFORE_D0085`), as D0076 did.

Band review: `model/reviews/2026-12-23-band-review-d0085-d0086.md`.
