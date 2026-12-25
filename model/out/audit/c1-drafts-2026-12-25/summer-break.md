# C1 draft: summer-break

Drafted 2026-12-25 by claude/unspecified. Not reviewed: C1 needs two independent reviews, and the rung is not moved here.

**Blocker addressed.** The record's reason for C0 (24 Nov) is that the mechanism's only target, the summer loss, is the
one its constants were tuned to. That is a reason it has no test on data, which is a later rung's matter. C1 asks for
rivals, a null, a falsification signature and conditions, and none of those was written. An earlier C1 draft failed its
check because a bound ("at most f x SD(G)") ignored that f differs between learners; that draft is not in this
repository and nothing is taken from it.

**How the sizes were got.** From `world.py` as it stands. Every size below is printed by
`checks/c1_signature_cases.py`: `closed` for the arithmetic, `summer` for the simulator itself (release base, 1500
learners, seeds 0, 1 and 2; output in `cases-summer.json` beside this file). The writer saw those runs before fixing the
thresholds. One source was opened and read for this draft (section 3, S2).

## 1. The claim, as the code makes it

- `calendar(day) = day + 2 (day // 5) + SUMMER_DAYS if day >= SUMMER_AT`, with SUMMER_AT 180 and SUMMER_DAYS 84. School
  day 179 is calendar day 249 and school day 180 is calendar day 336: **87 days apart** (84 and a weekend's 3).
- Nothing else happens in those days. No lesson, no practice, no growth (`R_INTRINSIC` is applied per school day), no
  weekly update. When school resumes, `school_day()` first calls `decay_to()`, and the memory mechanisms take 87 days of
  forgetting off every component in one step.
- One state takes a step for the break: the value state under V8F moves by twelve weeks (`v8f_value_update()`).
- Everything else resumes where it stopped: the day state and the engagement episode of the last day of term carry into
  the first day back as if one night had passed; self-concept, goals, belonging and friendships do not move.

So the mechanism's own content is small: **the break is 87 days of the ordinary forgetting clock, with no input, the
same for every learner.** Its size is the memory mechanisms'.

### Where the record and the code differ

1. The record's form reads "SUMMER_DAYS 377". The value is 84; 377 was a line number. Its other line numbers are stale.
2. The record says "a break of SUMMER_DAYS calendar days"; from the last lesson to the next it is 87.
3. The record does not say that the learner's states are frozen over the break (all but V8F's value step).
4. **The summer-use rival's code is older than the memory form now in the base.** `summer_use()` restarts the
   component's half-life decay at each use. It does not touch the labile part that the base's memory form (G9 5) takes
   off over the same days. As coded (US_RATE 4, US_G .05) it therefore changes little: 1.5% to 1.9% of learners rise
   in true score, against 0 without it.
5. The mean loss is fitted, and not by this mechanism's constants: the memory form's first stability was fitted to the
   summer loss (`world.py`, the comment on G9_M1_S1). So the mean loss cannot count as a test of anything here.

## 2. Rivals and null

| id | account | how it is run |
|---|---|---|
| null | no break: the first day back follows the last day like any Monday | SUMMER_DAYS 0 |
| summer use | some learners use maths out of school over the break, which refreshes and adds to what they practised | SUMMER_USE 1, US_RATE, US_G, US_SD, US_RH |
| measurement artefact | the loss is made by test dates and scaling, not by a fall in what learners know | no switch; a claim about the instrument |

For the signatures a second setting of summer use is needed, because the coded one is too weak to tell from the form:
**summer use, strong** is US_RATE 4 with US_G .2, the weakest setting tried at which a tenth of learners gain (11.7% to
14.1% rise in true score; `summer`). US_RATE 16 with US_G .1 is shown as a stronger case. Neither is fitted to anything
here.

## 3. Falsification signatures

### S1. Against the null and the artefact: what was learned last is lost most

**Design.** The same items on the last days of one school year and the first days of the next, scored by topic, for
topics first taught at different times of the year. Observable: `D = (change in the logit of the score on the topic
taught last) - (the same for the topic taught first)`, within learner, averaged.

**Predictions.** The world teaches four maths components in the year, one per 45 school days. Change over the break in
the ability logit, first-taught to last-taught (`summer`, three seeds):

| | first | second | third | last | D |
|---|---|---|---|---|---|
| form | -.20 to -.21 | -.28 to -.30 | -.34 to -.35 | -.52 to -.57 | **-.33 to -.35** |
| share of the year's gain lost | .13 to .15 | .19 to .20 | .23 | .31 to .34 | |

- Form: D is negative, about -.34, and the last-taught component loses more than the first-taught for 99.1% to 99.7%
  of learners. All four components were practised within a day of the break (the median gap is 0 or 1 day), so this is
  not recency of the last practice: the older components have had more spaced retrievals, and the memory form gives
  them longer stability.
- Null: no loss on any topic, D = 0.
- Artefact: no loss in what learners know, so the same items show no fall and D = 0; a fall appears only on the scaled
  score and shrinks on same-form tests (the record's prediction for this rival).
- Summer use: D stays negative (-.33 to -.37 as coded, -.24 to -.28 strong). S1 does not separate it from the form.

**Sink rule.** Decision point -.17, half the form's D.
- The form is sunk in favour of the null or the artefact if D's 95% interval contains 0 and its lower bound is above
  -.17. The two are then told apart by the mean: the null predicts no fall on the scaled score either.
- The null and the artefact are sunk if D's upper bound is below -.17.

**Why this and not the mean loss.** The mean is fitted (section 1, item 5). Nothing was fitted to D.

**Uninformative if** the school re-teaches before the autumn sitting, the early topics were dropped from practice months
before the break (the world keeps practising them), the topic scores are near ceiling or floor, or the autumn items
differ from the spring ones. The size of D rests on the memory form, which is under revision; its sign should hold
under any form in which spaced retrieval lengthens retention. If the memory form changes, re-run `summer` and reset the
decision point before any data are read.

**Where it could be read.** Any item log with dates and topics that spans a break. The record's own Eedi study read a
general level across 1 September, not by topic. Whether Eedi's topic tags let "first taught early" and "first taught
late" be told apart was not checked.

### S2. Against summer use: nobody gains, and the changes are alike

Without input every component can only fall, so in the form **no learner's true score rises** (0 of 1500 on each seed),
and the falls are much alike.

**S2a. Spread relative to the mean.** Observable: the SD across learners of the true summer change divided by the size
of its mean. It has no unit, so it can be compared across scales.

| account | SD / mean | share whose true score rises |
|---|---|---|
| form | .41, .42, .44 | 0 |
| summer use as coded | .46, .47, .50 | .015 to .019 |
| summer use, strong (rate 4, gain .2) | 1.10, 1.19, 1.23 | .12 to .14 |
| summer use, stronger (rate 16, gain .1) | 2.2 to 2.8 | .22 to .24 |

In the world "true" is the expected score on one 40-item form (the mean of 24 sittings). In data it has to come from a
model that takes measurement error out of the SD.

**Sink rule.** Decision point .77, midway between the form's .42 and strong summer use's 1.10 or more.
- The form is sunk in favour of summer use (strong) if the ratio's lower bound is above .77.
- Strong summer use is sunk if the upper bound is below .77.
- The coded summer use cannot be sunk or supported by S2: it differs from the form by .05.

**What is already known, and it is against the form.** Atteberry & McEachin (2019), "School's Out: The Role of Summers
in Understanding Achievement Disparities", EdWorkingPaper 19-82 (Annenberg Institute at Brown University), June 2019
version, https://www.edworkingpapers.com/ai19-82, full text read 25 Dec 2026. NWEA MAP, US, grades 1 to 8, school
years 2008 to 2016. Table 3 (p. 28), maths, model-based estimates of the summer change in RIT points and its
student-level SD:

| summer after grade | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| mean | -6.4 | -4.8 | -4.6 | -4.3 | -4.0 | -2.7 | -2.0 |
| student SD | 10.7 | 5.9 | 3.7 | 4.7 | 5.2 | 4.9 | 4.6 |
| SD / mean | 1.67 | 1.23 | .80 | 1.09 | 1.30 | 1.81 | 2.30 |

The table's own column gives the same ratios ("Summer: Ratio of SD to Mean Gain": 1.7, 1.2, 0.8, 1.1, 1.3, 1.8, 2.3).
All seven are above .77, grade 3 barely; no interval is given for the ratio. The source's text: "During the summer, a
little more than half of students exhibit summer learning losses, while the others exhibit summer learning gains"
(p. 22). How the source's measure differs from the world's: the SD is a random effect's from a multilevel model, which
the authors call conservative because it is shrunk (p. 12); each score is projected linearly to the first and last day
of school (pp. 8-9), so test dates inside the term are allowed for, but the projection adds error of its own; the test
is adaptive and low-stakes, so effort in autumn may differ; the grades run from 1 to 7 and the world's learners are
about grade 4 (ratio 1.09). A reader should treat this as one source, on one test.

So on the evidence in hand S2a reads against the adopted form and for strong summer use, or for an artefact that adds
spread. That agrees with what the programme already found on its own rows (`out/audit/summer-use.md`: the share rising
and the monthly spread are outside their bands without use). It does not support the summer-use switch as built, which
failed its own counted tests there.

**S2b. Double risers (needs no model of error).** Two parallel sittings in the last week of term and two in the first
week back. A double riser is a learner whose two autumn scores are both above both spring scores.
- A bound that needs no simulation: if a learner's true score has not risen and the four sittings' errors are alike,
  the chance of a double rise is at most 1/6. With no true change the four scores are exchangeable, and in 4 of the 24
  orders both autumn scores are on top (`closed`: `S.double_riser_bound_one_sixth`); a true fall or ties only lower it.
  So under the form the share of double risers is at most .167 whatever the test's reliability.
- In the world it is far lower: form .027, .034, .039; summer use as coded .031, .038, .041; strong .067, .081, .085;
  stronger .091 to .115.

**Sink rule.** Decision point .053, midway between the form's highest seed and strong summer use's lowest.
- The form is sunk in favour of strong summer use if the share's lower bound is above .053; above 1/6 it is sunk
  whatever the test.
- Strong summer use is sunk if the upper bound is below .053.

The world's shares depend on the sittings' reliability (the two spring forms correlate .86 to .88 in the world), so the
.053 holds only for a test about that reliable; the 1/6 does not depend on it. No public data set with two sittings on
each side of a summer is known to the writer.

**Uninformative if** the autumn forms are easier than the spring ones or the scores are not on one scale (both break the
1/6), the sittings are weeks inside the term, or learners attended a summer school (that is school input, outside what
the mechanism covers).

## 4. Conditions (proposed for `certainty.conditions`)

- **assessment_support:** the same or equated maths tests in spring and autumn (NWEA MAP in the source read here;
  ECLS-K in the record's sources, whose read level is unspecified).
- **performance_regime:** typical; low-stakes tests on both sides of the break.
- **measurement_assumptions:** scale scores, or item scores on the same items; the change is true change plus the error
  of two sittings, and a spread or a share of risers has to be read net of that error. Test dates inside the term are a
  named artefact.
- **temporal_scope:** one break of about twelve weeks between two school years.
- **population_context:** US pupils in grades 1 to 7 (the source read); the world's learners are about 9 to 10. No
  source for year-round calendars or for breaks of other lengths.
- **claim_support:** performance claims about the change in test scores over a break. No claim about what learners do
  in the break: the form says they do nothing, and S2 is where that is wrong if it is.

## 5. Verdict

The three parts C1 asks for are written: a null and two rivals; S1 against the null and the artefact, S2a and S2b
against summer use, each with an observable, signs and sizes from the code, a threshold fixed here and what would make
it uninformative; conditions. Two things a reviewer should weigh. First, S2a's source already reads against the adopted
form, so "specified" here does not mean "supported". Second, S1's size is the memory form's, which other work is
changing; only its sign is the summer's own.
