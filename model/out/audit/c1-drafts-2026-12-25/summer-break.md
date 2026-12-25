# C1 draft: summer-break

Drafted 2026-12-25 by claude/unspecified; revised the same day after two independent reviews (section 6). Both
reviews said REVISE. The rung is not moved here.

**Blocker addressed.** The record's reason for C0 (24 Nov) is that the mechanism's only target, the summer loss, is the
one its constants were tuned to. That is a reason it has no test on data, which is a later rung's matter. C1 asks for
rivals, a null, a falsification signature and conditions, and none of those was written. An earlier C1 draft failed its
check because a bound ("at most f x SD(G)") ignored that f differs between learners; that draft is not in this
repository and nothing is taken from it.

**How the sizes were got.** From `world.py` as it stands. Every size below is printed by
`checks/c1_signature_cases.py`: `closed` for the arithmetic; `summer` for the latent quantities (release base, 1500
learners, seeds 0, 1 and 2; `cases-summer.json`); `summer_obs` for what a study would see, topic scores and totals from
two sittings on each side of the break (seeds 0 and 1; `cases-summer-observed.json`). Every decision line is taken
from `summer_obs`. One source was opened and read (section 4).

**The lines were set after seeing simulator runs.** They are not blind to the model; they are blind to data. **They
are frozen from this commit**; a data test must state them again on the estimator it will use.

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

| id | account | how it is run | signature here |
|---|---|---|---|
| null | no break: the first day back follows the last day like any Monday | SUMMER_DAYS 0 | S1 |
| measurement artefact, the same for every topic | the loss is made by test dates and scaling, not by a fall in what learners know | no switch; a claim about the instrument | S1 |
| measurement artefact, not the same for every topic | learners try less in the first week back, and guess most on what they find hardest | no switch; the world freezes effort across the break and cannot make it | S1 only with a response-time filter |
| summer use | some learners use maths out of school over the break, which refreshes and adds to what they practised | SUMMER_USE 1, US_RATE, US_G, US_SD, US_RH | **none** on scores alone (section 4); with a log of use, S3 in section 8 |
| forgetting differs, no use (added after review) | nobody practises and nobody gains; learners lose at different rates | no switch: each learner's loss in ability logits is multiplied by a lognormal factor of mean 1 (log SD .5 or .8) | not needed: S1 does not separate it, and it is why S2 fell |

For summer use a second setting is run, because the coded one is too weak to tell from the form: **summer use,
strong** is US_RATE 4 with US_G .2, the weakest setting tried at which a tenth of learners gain. It is a hypothetical
size, chosen because it separates on the latent share rising, and fitted to nothing.

## 3. The signature that stands

### S1. Against the null and the uniform artefact: what was learned last is lost most

**Design.** Two sittings in the last week of term and two in the first week back, on different days, the same forms on
both sides, ten constructed-response items a topic a sitting, for topics first taught at different times of the year.
Observable: `D = (change in the logit of the score on the topic taught last) - (the same for the topic taught first)`,
each topic's score pooled over learners and the two sittings of a side.

**Predictions** (`summer_obs`, seeds 0 and 1; the world teaches four maths components, one per 45 school days).

| | first | second | third | last | D on topic scores | D on latent ability |
|---|---|---|---|---|---|---|
| form, change in the logit of the topic score | -.30, -.27 | -.33, -.31 | -.32, -.31 | -.54, -.54 | **-.24, -.27** | -.34, -.33 |
| summer use as coded | | | | | -.27, -.29 | -.36, -.33 |
| summer use, strong | | | | | -.24, -.24 | -.27, -.24 |
| forgetting differs, log SD .5 / .8 | | | | | -.22, -.24 / -.20, -.22 | -.34 |

- Form: D on scores is about **-.25**, three quarters of its latent size (both reviews found -.25 and -.26 on their
  own runs). On scores the first three topics lose about the same and the last one stands out, so D is the last topic
  against the rest. All four components were practised within a day of the break, so this is not recency of the last
  practice: the older components have had more spaced retrievals and the memory form gives them longer stability.
- Null: no loss on any topic, D = 0.
- Uniform artefact: no loss in what learners know, so the same items show no fall and D = 0.
- Summer use and unequal forgetting: D stays negative. **S1 does not separate either from the form.**

**Sink rule.** Decision point **-.12**, half the form's D on topic scores.
- The form is sunk in favour of the null or the uniform artefact if D's 95% interval contains 0 and its lower bound is
  above -.12. The two are then told apart by the mean: the null predicts no fall on the scaled score either.
- The null and the uniform artefact are sunk if D's upper bound is below -.12.

**Reach.** D's standard error is .022 at 1,500 learners (bootstrap over learners, `summer_obs`), so about .043 at 400.
**About 400 learners** with twenty items a topic on each side put both accounts 2.8 standard errors from the line.

**The artefact that S1 does not exclude by itself.** If learners try less in the first week back and their rapid
guesses fall on the topic they find hardest, which is the one taught last, D is negative with no loss of knowledge:
with spring scores of .8 and .5 on the first and last topic and autumn guesses on 3% and 15% of their items, D = -.16
(`closed`: `S.D_from_autumn_guessing_alone`; the second review's case). The world cannot make this rival because the
day state and the engagement episode are frozen across the break. So S1 needs autumn answers flagged as rapid guesses
to be removed, or the flagged share to be equal across topics, before the rule is read.

**What S1 is a test of.** That the break is the ordinary forgetting clock. A negative D follows from any memory curve
on which a recent gain is lost faster, so it is not particular to summer, and its size is the memory form's, which is
under revision by other work. The memory constants' ranges were not run here. If the memory form changes, re-run
`summer_obs` and reset the line before any data are read.

**Why not the mean loss.** It is fitted (section 1, item 5).

**Uninformative if** the school re-teaches before the autumn sittings, the early topics were dropped from practice
months before the break (the world keeps practising them), topic scores are near ceiling or floor, the autumn items
differ from the spring ones, or autumn rapid guessing is not handled as above.

**Where it could be read.** Any item log with dates and topics that spans a break. Whether Eedi's topic tags let
"first taught early" and "first taught late" be told apart was not checked.

## 4. Against summer use: nothing stands

The form's own content against this rival is that **no learner's true score rises** (0 of 1,500 on every seed; .10 to
.12 under strong use; 0 under unequal forgetting). The first draft offered two observables for it. Neither holds, and
a third, added at the second review's request, does not either.

**S2a, the SD of the summer change over its mean: withdrawn.**
- It does not need a riser. Losses of one sign with a long tail give a high ratio: a lognormal loss with log SD .7
  gives .80, .9 gives 1.12 (`closed`). In the world, unequal forgetting with nobody gaining gives .57 and .96 to .97 on
  the ability logit at log SD .5 and .8, against the form's .19 to .20 and strong use's 1.18 to 1.28. A ratio above
  the first draft's line of .77 therefore does not favour summer use (both reviews).
- A sitting-level error left in the "true" change gives it too. The world's occasion term alone (.32 logits a sitting)
  would add `.32 x sqrt(2) = .45` logits of spread to a mean loss of .33: a ratio of 1.44 with no use (second review).
- The ratio is not scale-free under a curved scale: the first draft's .41 to .44 was on a number-correct score, and on
  the ability logit the form gives .19 to .20.
- The earlier (November) draft failed on the same point: differences between learners were ignored.

**S2b, double risers: withdrawn as a sink rule.** A double riser is a learner whose two autumn scores are both above
both spring scores.

| account | sittings of a side on different days | both sittings of a side on one day | lowest third on spring score |
|---|---|---|---|
| form | .017, .025 | .043, .045 | .021, .045 |
| summer use as coded | .021, .028 | .047, .052 | .033, .057 |
| forgetting differs, log SD .5 | .031, .041 | .054, .066 | .039, .070 |
| forgetting differs, log SD .8 | .047, .053 | .074, .080 | .054, .080 |
| summer use, strong | .070, .082 | .104, .102 | .148, .186 |

(`summer_obs`, seeds 0 and 1; 40 items a sitting; two sittings of a side correlate .90 on different days and .93 on
the same day, where they share the world's occasion term.) Unequal forgetting with nobody gaining reads .05 on
different days and .07 to .08 on one day, which is strong use's .07 to .08 on different days. No line on this share
separates use from unequal forgetting once the sittings of a side may share error, and the first draft's line of .053
would have read log SD .8 as use.

**The 1/6 bound, restated for the group it holds for.** With no true rise, the chance of a double rise is at most 1/6
when (a) it is taken over all learners, with no selection on a spring score, and (b) the four sittings' errors are
independent and alike on both sides. Then the four scores are exchangeable under no change and 4 of the 24 orders are
double rises (`closed`). It fails otherwise, with no true change (`closed`, normal scores, reliability .87): .185,
.225 and .270 when the two sittings of a side share 10%, 30% and 50% of their error variance; .18 when autumn error
has twice the spring SD; .21 in the lowest third on spring scores (regression to the mean). The first draft's "whatever
the test's reliability" and "above 1/6 it is sunk whatever the test" are withdrawn. No account here predicts a share
above 1/6 in any case, so the bound decides nothing between them.

**The home link (the record's "SES link"): computed, does not separate.** Summer use is tied to the home (US_RH .25),
and error does not correlate with the home. The correlation between the observed change (mean of two autumn sittings
minus mean of two spring) and the home measure:

| account | r, seeds 0 / 1 |
|---|---|
| form | +.10 / +.08 |
| summer use as coded | +.11 / +.10 |
| summer use, strong | +.14 / +.13 |
| forgetting differs, log SD .5 / .8 | +.08, +.07 / +.06, +.06 |

The form's own value is not 0, because loss depends on what was learned and that depends on the home. Strong use is
.04 to .05 above the form; one correlation has a standard error of .026 at 1,500 learners, so telling them apart needs
about 5,000 learners (an error of .014) and a model-given value for the form that is itself uncertain by .02 between
seeds. The coded rival is .01 to .02 above the form. Not a signature.

**So the mechanism has no sound signature against summer use.** The coded rival cannot be told from the form by any
statistic tried (as the first draft said); the strong setting can be told apart only on the latent share rising.
A design that could do it would have to measure each learner's true change well enough to tell "lost nothing" from
"gained": several sittings on each side on separate days. It was not sized.

**What is already known about the spread.** Atteberry & McEachin (2019), "School's Out: The Role of Summers in
Understanding Achievement Disparities", EdWorkingPaper 19-82 (Annenberg Institute at Brown University),
https://www.edworkingpapers.com/ai19-82. The writer read the June 2019 PDF on 25 Dec 2026 (Table 3 on p. 28); the
second review found the same address serving a May 2020 version (Table 3 on p. 37) with the same maths figures. NWEA
MAP, US, grades 1 to 8. Maths, model-based summer change in RIT points and its student-level SD:

| summer after grade | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| mean | -6.4 | -4.8 | -4.6 | -4.3 | -4.0 | -2.7 | -2.0 |
| student SD | 10.7 | 5.9 | 3.7 | 4.7 | 5.2 | 4.9 | 4.6 |
| SD / mean | 1.67 | 1.23 | .80 | 1.09 | 1.30 | 1.81 | 2.30 |

What it can and cannot carry, from the two reviews' reading of the method (the writer had not weighed these):
- One score a term, with a random effect for the start and for every interval: true spread and a score's passing
  error are not separately identified. The authors say only that the estimates are "more conservative" than raw SDs.
- Each score is projected to the first or last day of school on the student's own rate (tests fall about 26 days
  after the start and 39 before the end), which adds spread; the paper calls the summer estimate sensitive to it.
- A leftover error of .8 to 3.3 RIT points a score (grades 2 to 7; 6.7 at grade 1) would by itself account for the
  distance between each grade's ratio and .77 (`closed`). The second review's case: a passing component of 2.4 RIT in
  each score, with no true spread in summer change at all, gives the grade 4 SD of 4.7 and a correlation of -.61
  between a year's gain and the summer after it, where the paper's Table 5 has -.40 to -.72. Both reviewers recall
  the test's standard error as about 3 RIT; neither checked it, and nor did the writer.
- Table 5 has summers two years apart correlating -.01 to .15, which a lasting home trait of summer use does not
  predict, and adjacent summers .42 to .65, which the noise case does not give either (second review).
- A normal reading of Table 3 gives 11% to 33% of pupils gaining in maths (`closed`), which does not match the text's
  "a little more than half ... exhibit summer learning losses" (p. 22 of the June 2019 version). The two should not be
  set side by side as if they agreed.

**Reading.** The source's spread is about what the form plus an ordinary sitting-level error would give in that
design. It reads against a loss that is nearly alike for all learners only if little test error is left in its SDs,
which the paper does not show. It does not tell the form from summer use, since unequal forgetting gives the same
ratios. The first draft's sentence, "reads against the adopted form and for strong summer use", is withdrawn. The
programme's own rows (`out/audit/summer-use.md`) found the share rising and the monthly spread outside their bands
without use; the same audit records that independent sitting noise alone gave a share rising of .27.

## 5. Conditions (proposed for `certainty.conditions`)

- **assessment_support:** the same or equated maths tests in spring and autumn, scored by topic (NWEA MAP in the source
  read here; ECLS-K in the record's sources, whose read level is unspecified).
- **performance_regime:** typical; low-stakes tests on both sides of the break, with autumn effort checked.
- **measurement_assumptions:** scale scores, or item scores on the same items; the change is true change plus the error
  of the sittings, and a spread or a share of risers cannot be read without a model of that error, including the part
  shared by sittings in one week. Test dates inside the term are a named artefact.
- **temporal_scope:** one break of about twelve weeks between two school years.
- **population_context:** US pupils in grades 1 to 7 (the source read); the world's learners are about 9 to 10. No
  source for year-round calendars or for breaks of other lengths.
- **claim_support:** performance claims about the change in test scores over a break. No claim about what learners do
  in the break.

## 6. Record of the two reviews (25 Dec 2026) and what changed

Both reviews: REVISE. Neither found a misstatement of the code.

| point | review | what was done |
|---|---|---|
| S1's size was on latent ability | both | D given on topic scores (-.24, -.27); line moved from -.17 to -.12; sample size given |
| S1 against an artefact that differs by topic | 2 | rival added, with its closed case; a response-time condition added |
| S2a lacks the rival "forgetting differs, no use" | 1 (2: losses with a long tail) | rival added and run; S2a withdrawn |
| S2a: a sitting-level error gives the ratio | 2 | stated; S2a withdrawn |
| S2b's bound: only for all learners with independent, like errors | both | bound restated with its conditions and the cases where it fails |
| S2b: make the share rising or S2b the signature against use (1); add independence and a sample size (2) | both | run on the new rival: S2b does not separate use from unequal forgetting; withdrawn as a sink rule |
| add the home link | 2 | computed; does not separate at a reachable sample |
| the source does not read for summer use | both | paragraph rewritten with the reviews' weaker reading; the registry sentence corrected |

**Where this revision goes further than a review.** The first review asked that S2b or the share truly rising become
the signature against use, and reported that the .053 line held on its seeds. With the rival that the same review
asked for, it does not hold: unequal forgetting at log SD .8 reads .047 and .053 on different days. The share truly
rising is latent and no observable recovers it here.

## 7. Verdict

- **S1 stands** against the null and against an artefact that is the same for every topic; against an artefact that
  differs by topic only with rapid guesses handled. Its sign is the summer's; its size is the memory form's.
- **S2a and S2b are withdrawn.**
- **Against summer use, the one rival the record tests in the world, there is no sound signature.** On the writer's
  reading the mechanism does not meet C1 for that rival.
- The evidence in hand neither supports nor counts against the form without use.

No data are claimed.

## 8. Second wave (25 Dec, later): summer use

Written by a second writer who had not seen the first draft being made. Nothing above is changed except pointers to
this section. Sizes: `closed` (names beginning `U.`). The first version (world part `use_obs`,
`cases-use-observed.json`, seeds 5 and 6) is withdrawn after two reviews of commit 3fdd798; the revised S3 is the
world part `prompt_obs` (`cases-prompt-observed.json`: seeds 10 and 11, run once; the line was set on seeds 0 and
5). The line is not blind to the model. No
data set was opened.

### On scores alone: not separated, as section 4 found

Section 4's reason holds and is not repeated. In short: the form says no learner's true score rises; on scores a
rise cannot be told from a small loss plus error, and unequal forgetting fills the same range of statistics. Nothing
new was found on scores alone. The coded rival moves 1.5% to 1.9% of learners above zero change, by small amounts.

### S3 (revised after the reviews). Randomly prompted topics, logged use, and which topics are kept

**What is added to the observables.** A record of use over the break by learner and topic: an app's log, or a diary
by topic. This is a response log, not a latent quantity. A study without one cannot run S3.

**The two accounts as equations.** For learner i and topic q, with `u_iq` logged uses over the break:
- Form: the change is the forgetting clock's, `change_iq = -loss_q(state of i at the break) + error`. Whatever is
  logged adds nothing: the slope on `u_iq` is 0.
- Summer use: each use on day d first decays the topic to d, adds `US_G x (1 - level / limit)`, and restarts the
  topic's decay from d. So `change_iq` rises with `u_iq`.
- Unequal forgetting (section 2): `change_iq = -f_i x loss_q`, `f_i` a learner's own factor. It has no `u_iq` in it.

**Why the first version is withdrawn.** It took the slope of topic change on logged use within learner, with use
left to the learner's choice. Both reviews planted the ordinary case in which learners use what they did worst on
at a spring sitting, and use does nothing: the first statistic read .015 to .019, five times its line of .003, from
regression to the mean alone (a topic that scored low by chance in spring scores higher in autumn). A separate
baseline sitting cut it to .004, still over the line. Reproduced here: .014 to .015 with all uses on the lowest
topics of spring sitting A, .009 to .010 with half of them, .003 with a quarter (table, last column).

**Design.**
- Two spring sittings on different days. **Sitting A** is the one anybody may see (teacher, learner, app).
  **Sitting B is the baseline** and plays no part in any choice.
- Over the break an app **prompts each learner on two of the four topics, drawn at random for that learner**, and
  logs every use by topic. Learners may also use any topic unprompted.
- Two autumn sittings. Ten constructed-response items a topic a sitting.

**Statistic.** For each learner: the mean change (autumn mean minus sitting B) on the two prompted topics minus that
on the two unprompted ones, each topic's own mean change first taken out. Divide the mean of that over learners by
the mean difference in logged uses between a prompted and an unprompted topic. Unit: **share correct per logged
use**. The only contrast used is the random prompt, so nothing a learner or teacher chooses can enter it; the log is
used only to scale.

**Predictions** (`prompt_obs`: 1,500 learners, 4 logged uses a learner on average; each value is the mean of eight
draws of the prompts, the days of use and the answers; one draw has a standard error of .0028, .004 where only half
the uses follow the prompt). The line was set on seeds 0 and 5; seeds 10 and 11 were run once.

| case | seeds 0 / 5 | **seeds 10 / 11** | first version's statistic on the same worlds |
|---|---|---|---|
| **form: use is logged and does nothing** | -.0005 / .0001 | **-.0031 / .0008** | -.0004 / -.0003 / -.0011 / -.0002 |
| summer use as coded (US_G .05), three uses in four follow the prompt | .0045 / .0051 | **.0025 / .0064** | .005 to .006 |
| the same, half the uses follow the prompt | .0044 / .0053 | **.0010 / .0070** | .005 to .006 |
| summer use, US_G .2 | .0308 / .0289 | **.0303 / .0331** | .021 to .027 |
| artefact: a quarter of the uses go to the lowest topics of sitting A, and do nothing | -.0005 / .0001 | **-.0032 / .0008** | **.0035 / .0034 / .0034 / .0033** |
| artefact: half the uses go to the lowest topics of sitting A, and do nothing | -.0008 / .0001 | **-.0048 / .0012** | **.0094 / .0093 / .0099 / .0092** |
| artefact: forgetting differs by learner (log SD .8), use does nothing | -.0007 / .0002 | **-.0024 / .0003** | about 0 |
| not this design: no prompt, every use on the lowest topics of sitting A, doing nothing | not defined (no contrast in use) | | **.0150 / .0150 / .0151 / .0136** |

On latent ability the coded rival is worth .022 to .028 logits a logged use and the form 0.

**Sink rule.** Decision point **.0025 share correct per logged use**, midway between the form (0) and the coded
rival (.005) on seeds 0 and 5.
- The form is sunk in favour of summer use if the slope's 95% lower bound is above .0025.
- Summer use of the coded size or more is sunk if the upper bound is below .0025.
- **Read only if** prompted topics get at least one more logged use a learner than unprompted ones (1.0 to 1.5 here,
  at four logged uses a learner). Below that the divisor is small and the error large; the reviews' rival at a
  quarter of the rate read about 0 for that reason.

**What seeds 10 and 11 showed, plainly.** The regression-to-the-mean artefact now reads exactly what the form reads
on every seed: it is on the form's side by design, where the first statistic put it at up to .015. The rival is
above the form by .005 to .006 on every seed. But the **level** moved between seeds: on seed 10 the form read -.003
and the coded rival .0025, which is on the line and not above it (with half the uses following the prompt, .001,
below it). The form and the rival share the same draws within a seed, so they move together. A further run on seed
10 with forty draws instead of eight (after the confirming run, so a diagnosis and not a confirmation) read form
-.0013 and rival .0043: most of that seed's shift was noise of the eight draws. So at the coded size the sides hold
in expectation and the world run at 1,500 learners times eight draws is too small to show it on every seed. At
US_G .2 every seed is far above the line.

**Reach.** One draw at 1,500 learners has a standard error of .0028. Three standard errors either side of the line
need about **17,000 learners** (`closed`) at the coded size. At US_G .2 a few hundred put the rival clear of the line. Under the rule worked to, a large
sample is a later rung's matter; it is stated so that nobody plans the coded size as a small study.

**What passes as what.**
- *Choice of topic, by anyone, on any information*: cannot enter, because the contrast is the random prompt. This
  covers use on the worst spring topics (run), on the best-known topics, and teacher advice.
- *Unequal forgetting, low effort on return, shared occasion error*: a learner's own factor is the same on prompted
  and unprompted topics and cancels (run for unequal forgetting; the others by the same argument, not run).
- *A prompt that works other than through use* (a reminder that makes the learner think about the topic): it would
  read as use. S3 then tests "prompted topics are kept better", which the form also denies.
- *Use that is not logged, if it follows the prompt*: the divisor is too small and the slope too large. The sign is
  not affected.
- *Learners who see the autumn test coming and revise prompted topics the night before*: reads as use; the autumn
  sittings should not be announced by topic.
- The world's four topics were all practised to within a day of the break. Where early topics were dropped months
  before, use on them is a first retrieval after a long gap and may be worth more than the coded gain.

**What S3 is a test of.** That out-of-school use over the break is too small or too rare to move topic scores. It
does not test the SD-over-mean or riser claims of section 4, which stay withdrawn. US_RATE and US_G are calibration
constants with no source. `apply_uses()` in the script repeats `summer_use()`'s update for a chosen list of uses and
is checked against that function on its own draws at every run.

### What this changes in the verdict

- With randomly prompted topics and a log of use, summer use has a signature in which the reviews' artefact lands
  on the form's side by design. At the coded size it needs about 17,000 learners, and on one of the two confirming
  seeds the world run did not put the rival clear of the line.
- Without prompts set at random the pair is not separated: on scores alone (section 4), or with a log of chosen use
  (first version, withdrawn). Whether the rival is then recorded as not distinguishable on scores, or C1 read as
  met through S3, is the maintainers' call. The rung is not moved.

### Record of the two reviews of commit 3fdd798 (25 Dec 2026) and what changed

Both said REVISE.

| point | review | what was done |
|---|---|---|
| use on the lowest observed spring topics, doing nothing, reads .015 to .019 (line .003) | A, B | reproduced (.014 to .015); statistic replaced by one that uses only a random prompt; the artefact now reads as the form on four seeds |
| a separate baseline sitting still leaves .004 | A | baseline is a sitting used in no choice, and the contrast no longer depends on it being so |
| the rival at a quarter of the rate reads about 0 | A, B | reading condition: at least one more logged use on a prompted topic; four logged uses a learner in the runs |
| "sides" at 1,500 learners were point estimates inside each other's intervals | B | said in the text; seed 10 is reported as on the line; reach restated (17,000) |

**Where this revision does not follow a review.** Neither review asked for the level shift on seed 10 to be
explained; the forty-draw run is this writer's, and it is not a third confirming seed.

### Independent check of the signature that stands (seed 5, not used before)

`summer_obs` on seed 5: D on topic scores was -.30 for the form (standard error .023), -.33 and -.31 under summer
use, -.26 and -.28 under unequal forgetting; line -.12. S1 holds, and as section 3 says it does not separate use.

### Final reviews of commit f1d4021 (25 Dec 2026): met

Both reviewers read the revised S3 as meeting the rule. Their own runs: seed 8, forty draws, form .0001 and coded
rival .0047 (line .0025); seed 9, form -.0007, rival .0052 (.0049 with half the uses following the prompt), the
three do-nothing artefacts -.0007 to -.0010. Both read seed 10's value on the line as noise of eight draws. One
condition from the second reviewer: "forgetting differs by learner, no use" is an **artefact control**, not a
rival: it has no signature against the form and is not claimed to have one. The need for about 17,000 learners is
a later rung's matter.
