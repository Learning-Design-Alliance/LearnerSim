# The FATIGUE rival: per-learner test fatigue, expertise, training and breaks

The model's stamina term (`STAMINA`, S2) is the same for every learner. A test item's effort falls by 0.2 tau units
per 10 items of position, centred in the sitting, and resets at each sitting. This note covers the rival built
beside it. The rival ships **off by default** (`FATIGUE = 0`) and is not adopted.

It answers a question from the research programme's stamina work: what makes one learner tire faster than another,
and can that be trained? The programme's methods review weighed three accounts:
- a trait-like capacity, which predicts transfer across subjects;
- expertise, where the task costs less, which predicts no transfer;
- opportunity cost (`QUIT_CURVE`, K12), which stays the default frame.

The review ruled out a depleting resource as the default (K12 E2).

## The switch

`world.py`: `FATIGUE`, `FAT_SD`, `FAT_RHO`, `FAT_EXP`, `FAT_TRAIN`, `FAT_TRAIN_SCOPE`, `FAT_BREAK`, `FAT_RECOVER`;
`fatigue_z`, `fatigue_slope` and `fatigue_position`, read in `test_score` in place of S2's term.

- A learner's slope in subject d is `STAMINA` times a multiplier with mean one:
  - `exp(FAT_SD z_d - FAT_SD^2 / 2)`, where `z_d = sqrt(FAT_RHO) g + sqrt(1 - FAT_RHO) e_d`. `FAT_RHO` is the
    correlation of a learner's log slopes across subjects.
  - `exp(-FAT_EXP a)`, where `a` is the learner's standardised knowledge of the test's items (the expertise arm).
  - `exp(-FAT_TRAIN log(1 + days))`, where `days` counts practice days in the test's subject (`FAT_TRAIN_SCOPE`
    "domain") or in every subject ("general").
- `FAT_BREAK` splits a sitting into parts of that many items. Each part's position count restarts from
  `1 - FAT_RECOVER` of the fatigue built before the break.
- Every term is centred in the sitting, as S2's is.
- Draws come from their own stream, keyed on the seed alone (`[seed, 5353]`), so the world's stream is untouched.

**Checks** (`checks.py`, `Lemmas.test_fatigue_rival_switch`):
- On with every term at 0, a 20-item maths test is byte-identical to the base, in its scores and in the world's
  stream state.
- With terms set, the world's stream is still identical.
- The log multipliers correlate at `FAT_RHO` across subjects (0, .6, 1, within .08), and the multiplier has mean one
  (within .03).
- The break positions match the closed form.
- Off by default, so the fast tier is unchanged.

**Per-subject spread** (`FAT_SD_BY_SUBJECT`, `fatigue_sd`; added 12 Dec 2026). A tuple indexed by subject (`MATHS`,
`SCIENCE`, ...) that replaces `FAT_SD` for each subject it reaches; a subject past its end uses `FAT_SD`. The default
`()` is off. It was added because one `FAT_SD` sets both subjects' slope SD alike: on TIMSS-shaped booklets LearnerSim
read science-to-maths SD ratios of .78-1.02. The TIMSS 2019 ratio first set against these is withdrawn, because the split
halves it was read from inflated the slope variances. Each multiplier keeps mean one, and `FAT_RHO` stays the correlation of the log slopes. Its invariants
are property tests (`checks/test_fatigue_subject.py`, Hypothesis):
- off, or with every entry equal to `FAT_SD`, slopes, scores and the world's stream are byte-identical to `FAT_SD`
  alone;
- each subject's slope is `STAMINA exp(s_d z_d - s_d^2 / 2)` with its own spread, and changing one entry leaves every
  other subject bit for bit;
- the cross-subject correlation of log slopes does not depend on the spreads;
- the SD of a subject's log slope is proportional to its spread;
- the world's stream is untouched.

**Position drift** (`POS_DRIFT`, `POS_DRIFT_SD_BY_SUBJECT`, `POS_DRIFT_RHO`; `pos_drift_u`, `pos_drift`,
`pos_drift_eta`; added 15 Dec 2026; off by default). A per-learner drift of the response logit with item position in
a test sitting, outside effort and outside `FATIGUE`'s multiplier: a non-fatigue source of per-child position slopes
(warm-up, practice within the test, item-type order). Learner i's drift in subject d is `s_d u_id` logits per 10
items, where `s_d` is the tuple's entry (no drift past its end) and `u = sqrt(POS_DRIFT_RHO) g + sqrt(1 - POS_DRIFT_RHO)
e_d` is standard normal from its own stream (`[seed, 5454]`). The logit moves by `-drift (position - mean) / 10`, so
drifts are symmetric about 0 and each learner's mean logit over a sitting is unchanged. It was added because the
maths slope SD that the lognormal `FATIGUE` can give saturates near .53: the multiplier works through effort, whose
floor caps the late items. The TIMSS 2019 SD first set against that limit is withdrawn, as above. Its invariants
are tested in `checks/test_pos_drift.py` (identity against the pre-switch code, and Hypothesis):
- off, or on with every spread 0, the world's arrays, every sitting and the main stream are byte-identical to the
  code before it; on, the sittings change and the arrays and stream do not;
- the logit term is `-s_d u_d (pos - mean) / 10` exactly and sums to 0 over each learner's sitting;
- a subject's drift is `s_d u_d`, so changing another entry leaves it bit for bit;
- the cross-subject correlation of drifts does not depend on the spreads, and a positive drift lowers the logit of
  later items;
- the main stream is untouched.

## What each arm predicts (a pattern known in advance, not evidence)

`diag/fatigue_rival.py --seed 0` (default 40 sittings of 40 fresh items per subject per learner, 1,500 learners,
every component; `fatigue_rival_seed0.json`). A learner's slope is the least-squares slope of item correctness on
centred position, averaged over sittings. "Partial r" is the cross-subject correlation of slopes once both subjects'
scores (and their squares) are partialled out.

| arm | cross-subject r, disattenuated | partial r given both scores | science slope, maths-trained minus untrained |
|---|---|---|---|
| base (STAMINA only) | +0.52 | +0.011 | |
| trait (FAT_SD .6, FAT_RHO .9) | +0.71 | +0.217 | |
| unshared (FAT_SD .6, FAT_RHO 0) | +0.17 | −0.005 | |
| expertise (FAT_EXP .6) | +0.38 | +0.031 | |
| training, general (FAT_TRAIN .3) | +0.77 | +0.117 | +0.0025 |
| training, domain (FAT_TRAIN .3) | +0.37 | +0.021 | +0.0003 |

**The base arm shows why a data test must hold ability fixed.** The base arm has no per-learner stamina at all, yet
its accuracy-scale slopes correlate across subjects (+0.52 disattenuated). The reason is the response curve: on the
accuracy scale, a learner's slope depends on where that learner sits on the logistic curve, and ability is shared
across subjects. A test of trait-likeness that reads raw slopes would find a "trait" in a world without one. Once both
scores are partialled out, the base arm reads +0.011.

**Partial r separates the arms.** Trait reads +0.217; unshared, expertise and domain training read within .03 of 0.
General training also reads +0.117, because the learners trained in maths share a flatter slope in both subjects.
What tells general training from a trait is the contrast in the last column: practice in maths flattens the science
slope (a slope is negative, so a positive difference is less decline) only when the training term is general.

**Disattenuation is not usable at these reliabilities.** Once ability is partialled out, a learner's slope has a
split-half reliability of .01 to .35, even from 1,600 items a subject. Divided by a reliability near .01 (the
expertise arm), the correlation reads .95, which is noise. **A per-learner slope is not measurable from one test
booklet.** A data test (TIMSS, step 4) has to estimate the variance and the cross-subject correlation of slopes as
latent parameters, in a person-by-position IRT model on the logit scale. It must also show on synthetic booklets of
TIMSS's shape that it recovers a planted correlation, and that a world with no shared stamina (the base and unshared
arms here) reads near 0. These readouts are by construction (PROCESS rule 8); they plan that test and are not
evidence for any arm.
