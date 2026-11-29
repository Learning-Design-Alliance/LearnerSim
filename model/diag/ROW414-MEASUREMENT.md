# Row 414: Simonsmeier et al. (2022)'s measurement in the model, beside the model's own setting (24 Nov 2026)

Development evidence on 20 spent seeds (0-11, 13-20). No model constant changed: every job ran the release base as it
stands (G_UNANCHORED 1/8). Script and registration: `diag/row414_measurement.py` (docstring; committed alone before any
run; no amendment was needed). Source reading: `diag/SOURCE-CHECKS.md`, "Row 414". Aggregates: `diag/out/row414/`
(`floor.json`, `report.json`, `report.md`).

The paper is a reference point, not a target (David): its measurement is replicated in the model, and the difference
from the model's own setting is read as information.

## What the source says about its measurement

- **Value:** rNG -.059 [-.150, .034], 69 studies, 697 effects, I2 96.94 (Table 2; Table S1).
- **Gain:** NG = (post - pre) / (scale maximum - pre) (p. 34). **Prior:** an objective domain knowledge test (p. 36).
- **Pooling (p. 39):** Fisher z; robust variance estimation with random effects and weighted least squares (robumeta).
  Corrected for unreliability only where a study printed reliabilities. A dichotomised prior was corrected for the lost
  variance. Group designs: NG from the group means, Cohen's d, converted to r (pp. 38-39). The equations are in SM3,
  which was not available (the publisher refused the request).
- **Same or different test (Table S1):** same test -.094 [-.195, .010] (j 61); different test .067 [-.037, .169]
  (j 19). The difference is -.161; as a moderator it is not significant.
- **Sample size: not readable.** Table S1 has no n column. The article gives only the whole database: 126,050
  participants in 685 samples, a mean of 184 (p. 39). So the primary n is David's 20, with n 50 and n 184 as
  sensitivities.
- **Reliability: not printed.** The range .65-.90 (primary .80) is justified from the source as follows. The same-test
  rP+ .642 [.614, .668] bounds a reliability from below under classical test theory. The authors argue in words that
  their measures were reliable (p. 48). The .90 upper end is a convention.

## Configuration

A study is about 20 learners from one of the model's lesson events: a test of the taught component just before its
lesson, and again at the end of its 45-day block, on the same form. The setup:

- 16 events a seed and 75 studies an event, so 1,200 studies a seed.
- Reliability is set by the number of 20-item sittings sat on one day. Each event takes the length whose parallel-form
  reliability is nearest .80, which gives a mean of .802 (range .737-.861; 2 or 4 sittings).
- NG is taken against the test maximum.
- Each study's r is pooled per seed by DerSimonian-Laird random effects on Fisher z, uncorrected.

The error-free test score (T_EF) is the mean of 64 sittings, each with its own occasion draw. It removes both the item
error and the day's transient state. The model's native 20-item single sitting has a same-day reliability of .61
(.45-.74).

## Floor: FLOOR PASS

| check | result |
|---|---|
| FS1: the error-free pipeline recovers the plant | r_true +.302 / -.001 / -.061 / -.300 read +.306 / -.001 / -.062 / -.304 |
| FS2: the pipeline recovers what the measurement produces | pooled n-20 against all-learner observed: +.055 vs +.052; -.153 vs -.155; -.192 vs -.194; -.351 vs -.352 |
| FS3: direction | the gaps are +.208 and +.198, each more than 3 SE (SE .003) |
| FS4: deranged control | -.018 (SE .001). This is within the registered .02. It is the size a within-study derangement should give: about -r/(n-1) = -.33/19 |
| FS5: inert | 10 of 10 digests equal row 410's |
| FS6: positivity | no learner at ceiling; smallest pretest SD .053 |
| FS7: reliability reachable | mean .802 |
| FS8: 3 SE of P | .008 |

A finding from the floor, whatever follows: on the model's true-score shape at reliability .80, a world with **no
relation reads -.155**. A planted -.059 reads -.19. Shared pretest error in NG pulls the observed rNG down by about
.15 when the true relation is null.

## Arm 1, paper-style

    ROW 414 PAPER-STYLE (n 20, same test, reliability .80, uncorrected, random effects): rNG +0.334 [I3 +0.326, +0.342]:
    MODEL ABOVE SOURCE UNDER ITS MEASUREMENT

Every sensitivity is also ABOVE:

| sensitivity | rNG |
|---|---|
| reliability .65 | +.260 |
| reliability .90 | +.381 |
| native single sitting | +.245 |
| n 50 | +.324 |
| n 184 | +.318 |
| 20 from one class | +.365 |
| different test | +.366 |
| corrected | +.386 |
| group design | +.380 |
| different test, corrected | +.423 |

A meta-analysis of 69 such studies would report a median +.333 [+.282, +.382] with I2 0. None of 2000 draws overlaps
the source's CI. The model's studies come from one world, so the source's heterogeneity is not reproduced.

## Arm 2, the model's setting

    ROW 414 MODEL SETTING (theta / L, latent, end of block): rNG -0.286 [I3 -0.298, -0.275]: BELOW THE SOURCE'S CI

Read at the lesson instead, the same relation is -.084, which reproduces row 410's -.081 and lies inside the CI. Other
readings: absolute latent prior with a common maximum +.568; error-free test score T_EF +.455 (row 410's 64 same-day
sittings: +.398).

## The difference, decomposed (paired over seeds; I3 in brackets)

| step | change in rNG |
|---|---|
| timing (at the lesson -> end of block, theta / L) | -.203 [-.212, -.193] |
| **mapping** (prior and gain relative to the learner's maximum -> absolute, common maximum) | **+.855 [+.841, +.869]** |
| test scale (latent -> error-free test score) | -.113 [-.127, -.100] |
| occasion (transient) error | -.061 [-.063, -.059] |
| item error at reliability .80 | -.078 [-.082, -.074] |
| sample size and pooling (n 20, Fisher z) | +.018 [+.017, +.019] |
| **MEASUREMENT (P - T_EF)** | **-.120 [-.125, -.116]** |
| total, model setting -> paper-style | +.621 |

    ROW 414 MEASUREMENT (P - T_EF): -0.120 [I3 -0.125, -0.116]: THE SOURCE'S MEASUREMENT MOVES rNG DOWN

The direction was checked: the measurement moves rNG down, as the floor's null bias says it should.

The size of the measurement shift depends on the reliability:

| reliability | measurement shift |
|---|---|
| .65 | -.195 |
| .80 | -.120 |
| .90 | -.074 |

Other branches off configuration P:

- **Correction:** +.052.
- **Different test:** +.031. The model's same-minus-different difference is -.031 (SE .001), against the source's
  -.161. In the model the prior test and the gain's pretest are sat on the same day, so they share the day's occasion
  state. That is part of why the model's difference is small. The source's difference is not significant there.

**The share of the source's number that comes from measurement.** Assume the model's measurement shift transferred to
the source's studies. Then the source's error-free relation would be:

| reliability | the source's error-free relation |
|---|---|
| .80 | -.059 + .120 = **+.061** [-.030, +.154] |
| .65 | +.136 |
| .90 | +.015 |

So measurement can account for the source's slightly negative sign. It cannot account for the gap to the model: the
model's error-free test-scale value is +.455, about +.30 to +.44 above any of these. This rests on the model's own
true-score spread, which is narrow (pretest SD about .05-.10).

## What it implies for anchoring prior to the learner's maximum

The model's setting and the paper measure different things, and the difference between them is mostly not
measurement. Of the +.62 between them, measurement accounts for -.12. The largest part is the mapping, +.86: in the
model, learners with more prior knowledge have higher limits L. So a gain measured against a common test maximum rises
with prior, while a gain measured against each learner's own L does not.

The paper's measurement cannot see a learner's maximum. Its tests have a fixed scale. So:

- The source does not test the relative setting directly. The relative reading (-.08 at the lesson, inside the CI;
  -.29 at the end of the block, below it) agrees with the source only by comparing unlike quantities.
- Under the source's own measurement the model reads +.33, far above.

David's point stands. There may be reasons to define prior relative to the learner's maximum that the paper did not
consider. But the paper is evidence about absolute, fixed-scale prior, and on that scale the model's gain rises with
prior where the source's does not, after the measurement artifact is allowed for.

## Proposals (not made; model changes are David's decisions)

1. **If SIMON is scored, score it with the measurement.** Use the paper-style statistic (configuration P), or set the
   error-free statistic against the source net of measurement (about +.06 [-.03, +.15] at reliability .80, widened
   over .65-.90). Scoring an error-free model value against -.059 overstates the gap by about .12.
2. **Look for the remaining gap in the component that ties the limit L, or the learning rate, to the prior level.**
   This is row 410's queued prior-gain item. It is not in G_UNANCHORED (row 410) and not in measurement (here).
3. **A different-day different-test check.** Sit the prior test on another day from the gain's pretest. That would
   show whether the model's transient error is big enough to give the source's same-minus-different difference of
   -.161. The model now gives -.031 with a shared day.
4. **Hedges-Olkin.** The upward pooling bias at n 20 (+.018) is the size a Fisher-z mean of small-sample r carries.
   The source's pooled value would carry it too.

## Caveats

- Development evidence on spent seeds.
- The model's test of one component stands for the source's knowledge tests.
- The reliability range is justified from the source, not printed in it.
- The per-study n is David's example, because Table S1 has none.
- SM1 and SM3 were not read.
- No r(pre, post) or r(pre, post - pre) was computed: both are statistics of held-out targets.
- Priors against outcomes:
  - Verdict ABOVE (prior P .85).
  - P +.334 (prior +.30).
  - T_EF +.455 (+.42).
  - Measurement -.120 (-.12, DOWN).
  - n moved P by less than .02, as predicted.
  - Misses: the end-of-block relative reading, -.286 against -.05, and M_ABS, +.568 against +.35.
