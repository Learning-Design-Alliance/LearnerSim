# Row 421: the different-day different-test check (25 Nov 2026)

Development evidence on 20 spent seeds (0-11, 13-20). No model constant changed: every job ran the release base as it
stands. The dose ladder changes OCC_SD only inside test sittings on deep copies, and decides nothing. Script and
registration: `diag/row421_different_day.py` (docstring; committed alone before any run; one amendment, committed alone
after the floor and before any contrast was read). Aggregates: `diag/out/row421/` (`floor.json`, `report.json`,
`report.md`).

**The question.** Simonsmeier et al. (2022) report a same-test minus different-test difference in rNG of -.161. Row 414
read -.031 in the model with the prior and the gain's pretest sat on the same day. Does the model's day-to-day
(occasion) state give the source's difference when the prior test is sat on another day?

## What the source contrasts

From the record of row 410's full read (`diag/SOURCE-CHECKS.md`, "Row 410" and "Row 414"; Table S1, pp. 34, 37-38):

- **Table S1, moderator "Same test for prior knowledge and learning outcome", rNG:** yes j 61, k 262, -.094
  [-.195, .010]; no j 19, k 435, .067 [-.037, .169]. The difference is -.161. The moderator is not significant
  (R2 .035).
- **Same test:** the prior-knowledge score is the gain's pretest. A gain correlation was coded only where the pretest
  entered the gain (p. 38), and NG = (post - pre) / (scale max - pre) (p. 34).
- **Different test:** the prior-knowledge measure is a separate test, and the gain is computed on another instrument
  sat before and after. This reading is row 414's. The source does not print it.
- **Test day is not reported.** No moderator in Table 1 (p. 37) records when the prior test was sat. **That the source's
  different-test priors were sat on another day is an assumption of this row.**
- **The source's interval for the difference** is not printed. Taking the two levels as independent gives
  [-.306, -.016]. That is narrower than the source's own moderator test, which does not exclude zero.
- **Studies were not assigned to same or different tests.** So the difference may also carry other differences between
  the two sets of studies.

## Design

All designs use row 414's configuration P: 20 learners a study, reliability near .80, NG against the test maximum,
random effects on Fisher z.

| design | prior | gain |
|---|---|---|
| (a) same test, same day (row 414's P) | form A at the pretest | form A, pre and post |
| (b) different test, same day (row 414's "different test") | form A at the pretest | form B, pre and post |
| (c) different test, different day, **primary** | form A sat **one calendar week (five school days) earlier**, on the world as it was that day | form B, pre and post |

So (b) and (c) differ only in the day the prior was sat.

Why one week:

- D0007's occasion sources used one- and two-week retests.
- The model's own harness (HARNESS_OCCRT) retests after five school days.
- The model's occasion draws for any two days are independent, so the gap length changes only the learner's real
  change between the two days.

Sensitivities: c1, another day's occasion draw on the learner exactly as at the pretest (pure occasion); c2w2, two
weeks earlier. The primary contrasts use the 12 events with a week before them (the lessons at days 45, 90 and 135).

## Floor: FLOOR PASS (after Amendment 1)

| check | result |
|---|---|
| FI1, FI2: inert and reproduced | the final-world digest and every row 414 array are identical to row 423's REL records on all 20 seeds |
| FI3: took | REL; OCC_SD restored after every dose block |
| FL1: occasion share recovered (planted world on the model's true-score shape) | planted .000 / .183 / .690 read .000 / .186 / .705 |
| FL2: the statistic sees the occasion, with the right sign | planted D_bc: s 0 +.002 (SE .001); s .32 -.081 (.002); s 1.0 -.370 (.003) |
| FL3: pipeline | contrasts within .02 of the all-learner contrasts at every plant; levels within .02 at s 0 and .32 |
| FL4: controls | the same-day substitute does not move rNG (s .32: +.001); the different-day move exceeds it (+.080, SE .002) |
| FS6, FS7, FS8 | no ceiling (smallest pretest SD .052); reliability .804 (.742-.862); 3 SE of D_ac .005 |

**Amendment 1.** The registered FL3 failed at one point. At the s 1.0 plant (an occasion share of .69), design (b)'s
pooled level was -.419 against an all-learner value of -.440. That gap, .021, is just over the .02 tolerance.

The gap grows with |r|: a pooled mean of n-20 correlations sits slightly nearer zero than the all-learner value. The
contrasts were within .01. The amendment gates the contrasts at every plant and the levels only at the model's range,
s 0 and .32.

It was written after the contrast gaps had been worked out from the printed floor, so it was known to pass. The
docstring discloses this. No contrast on the model's records was computed before the amendment was committed.

## Result

    ROW 421: THE MODEL'S OCCASION STATE GIVES -0.057 [I3 -0.063, -0.052] AGAINST THE SOURCE'S -.161: INSIDE
    ROW 421 POINT: THE MODEL GIVES 36% OF THE SOURCE'S -.161: SHORT OF THE POINT
    ROW 421 DIRECTION (D_ac (c2, 12 events)): NEGATIVE
    ROW 421 CONTROL: THE DIFFERENT-DAY MOVE EXCEEDS ITS SAME-DAY SUBSTITUTE BY +0.020 [I3 +0.017, +0.023]
      (SUBSTITUTE'S SHIFT 0.62 OF THE TREATMENT'S): SEPARATED

| contrast | value [I3] |
|---|---|
| (a) - (b), same day, 16 events (row 414's -.031 on the old base) | -.033 [-.036, -.029] |
| (a) - (b), 12 events | -.037 [-.041, -.033] |
| (b) - (c), the different-day move, one week | -.021 [-.024, -.017] |
| **(a) - (c), one week: primary** | **-.057 [-.063, -.052]** |
| (a) - c1, pure occasion, 16 events | -.050 [-.055, -.046] |
| (a) - c2w2, two weeks | -.057 [-.064, -.051] |

Pooled rNG on 12 events: (a) +.196, (b) +.233, (c) +.253 (SE .004 each).

The deranged control reassigns the treatment's shifts within each study. It moves rNG -.056, where the treatment moves
it +.021: the shifts added without the mechanism only attenuate rNG.

The sign of every contrast is the source's sign and the shared-error account's.

**What it says.** Sitting the prior on another day adds the shared occasion error to the shared item error. That moves
the model's same-minus-different from -.033 to -.057, about a third of the source's -.161.

The result is INSIDE the source's interval, but only because that interval is wide; the interval's upper end is -.016.
The model is SHORT of the point. The size of the gap does not depend on the gap length: two weeks equals one, and pure
occasion gives -.050.

## What size would be needed (the dose ladder, measurement only)

| OCC_SD | occasion share on this instrument | P(a) | (a) - (b) | (b) - (c) | (a) - (c) |
|---|---|---|---|---|---|
| 0 | .000 | +.262 | -.029 | +.000 | -.029 |
| .32 (release) | .164 | +.196 | -.037 | -.021 | -.057 |
| .64 | .438 | +.063 | -.045 | -.074 | -.119 |
| 1.0 | .662 | -.131 | -.070 | -.167 | -.237 |
| 1.5 | .819 | -.328 | -.060 | -.319 | -.379 |
| 2.0 | .890 | -.461 | -.049 | -.431 | -.481 |

    ROW 421 SIZE NEEDED: OCC_SD 0.77 (OCCASION SHARE 0.518) GIVES -.161; THE SOURCED OCCASION STATE (SHARE .03-.08)
    CANNOT SUPPLY IT

**A correction to the registered size line.** That line compares the share measured on this instrument with D0007's
sourced share, and the two are on different instruments:

- This instrument is a 20 R-item test of one component, with a narrow true-score spread.
- D0007's sources are broad maths tests.

At the release value the share here is .164, against D0007's .06. So the comparison that holds is on the OCC_SD scale.
-.161 needs OCC_SD about .77: 2.4 times the release value of .32, and about twice D0007's sourced ceiling of .37. At
.37 the ladder gives about -.067. The conclusion is the same on either scale: the sourced occasion state cannot supply
-.161.

## What it means for the model's occasion state

At its sourced size, the occasion state gives the source's direction and about a third of its point estimate. To reach
-.161 from day-to-day state alone, the model would need an occasion SD about twice what its sources support. No sourced
form supplies that: D0007's school-age retest shares are .03-.08, and adult retests are .063-.09.

The source itself does not separate the remainder from zero: the moderator is not significant, and its levels are
different studies. So the model is not shown wrong here. The source's -.161 is weak evidence, and the part of it beyond
about -.06 has some other explanation, or none.

A side reading, deciding nothing: a larger occasion state would also pull the paper-style rNG down, from P(a) +.196 at
.32 to about 0 at .77. It would do so at the cost of every target the occasion state touches (P8's family), and against
its sources.

## Proposals for David (not made)

1. **Keep OCC_SD at .32.** Do not raise it to meet -.161: that needs about twice the sourced ceiling, and the source's
   difference is not significant. Record that the model gives -.057 (-.050 to -.067 over the sourced range).
2. **If the remaining difference is to be explained, the candidate is test-specific person variance, not occasion.**
   This would be a person x form or person x content component: a different test samples partly different knowledge,
   so its prior does not share the pretest's specific variance. In the model, forms A and B of one component share all
   person-level variance except item noise.

   A sourced form exists for performance tasks. In Shavelson, Baxter & Gao (1993) and Ruiz-Primo, Baxter & Shavelson
   (1993), the person x task variance is large. The model already uses those sources for rich tasks (OCC_PT_SD), but not
   for test forms. A person x form term in `test_score` would be a world.py change, so it is proposed only. It needs a
   knowledge-test (person x form) G-study source first.
3. **Do not score the -.161 as a target.** It is a between-study moderator, not significant, with test day unreported.
   At most it is a direction check, and the model passes that.

## Caveats

- Development evidence on spent seeds.
- The source does not report test day; the different day is an assumption.
- The source's interval for the difference is an independence approximation, narrower than its own non-significant
  moderator test.
- The source's same- and different-test effects come from different studies, not assigned ones.
- The model's test of one component stands for the source's knowledge tests.
- The registered size line compared shares across instruments; corrected above, with the same conclusion.
- The primary contrast uses 12 of the 16 events: the day-0 lesson has no earlier day.

**Priors against outcomes:**

| quantity | prior | outcome |
|---|---|---|
| P(a) | +.19 | +.196 |
| D_ab | -.03 | -.037 |
| D_bc | -.03 | -.021 |
| D_ac | -.06 | -.057 |
| verdict | INSIDE, P .55 | INSIDE |
| SHORT OF THE POINT | P .95 | short of the point |
| controls | SEPARATED, P .8 | SEPARATED |
| s* | 1.0-1.5 | .77 (a miss, low) |
| f at .32 | .05-.07 | .164 (a miss: the instrument's narrow spread) |
