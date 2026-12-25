# C1 draft: effort-state

Drafted 2026-12-25 by claude/unspecified; revised the same day after two independent reviews (section 6). Both
reviews said REVISE. The rung is not moved here.

**Blocker addressed:** "C1: a falsification signature is not written."

**How the sizes were got.** From `world.py` as it stands (functions are named; the record's line numbers are out of
date). Every size below is printed by `checks/c1_signature_cases.py`: `closed` for arithmetic on the constants;
`effort` and `rapid` for the first draft's latent readings (seeds 0, 1 and 2; `cases-effort.json`, `cases-rapid.json`);
`effort_obs` for the statistics the designs name, on a log of 180 school days and on 20-day windows of it, at the
defaults (seeds 0 and 1) and at values inside the constants' ranges (seed 0) (`cases-effort-observed.json`). Every
decision line is taken from `effort_obs`. No data set was opened. Numbers quoted from sources are the record's, not
re-read here, and are marked so.

**The lines were set after seeing simulator runs.** They are not blind to the model; they are blind to data. **They
are frozen from this commit**; a data test must state them again on the estimator it will use.

## 1. The claim, as the code makes it

**In practice** (`effort()`, called by `school_day()`): one tau for each learner, subject and day,

    tau = V8F_AV x value (in cohort SDs) + .4 x conscientiousness + class incentive + day state + engagement episode
          + goal terms + IDC x (identity, centred) x (yesterday's difficulty, centred) - helplessness + N(0, DAILY_SD)

then `tau - .05 x slot` for the slot-th attempt of that subject that day. The day state is an AR(1) over school days,
carry .21 (EFF_HALF .444), SD .3. The engagement episode is an AR(1) stepped once a week, half-life 8 weeks, SD .3.
DAILY_SD is .45.

What tau does in `attempt()`: adds `ZETA x tau` (.4) to the response logit; scales the gain by `sigmoid(1.5 + tau)`;
speeds the answer (`rush = .6 + .4 sigmoid(1.5 + tau)`); and below -1.8 the attempt is a disengaged guess, scored at
chance on multiple choice and 0 on constructed response, with no gain. A second trigger, the rapid-guess rule, makes any
attempt a disengaged guess with chance `sigmoid(RG0 + RG_K (.4 - judged))`, judged being the learner's own estimate of
success: .142 at judged .1, .032 at .5, .007 at .9 (`closed`).

**On a test** (`test_score()`): `tau = V8F_BI x importance belief + N(0, .6) per item - STAMINA x (place - mean) / 10`,
with V8F_BI .4 and STAMINA .2. Below -1.8 the item is scored at chance. Nothing else.

### Where the record and the code differ

1. **The daily noise is not per attempt.** The record says N(0, DAILY_SD) is "drawn fresh each call of effort(), once
   per attempt". `school_day()` calls `effort()` once per learner, subject and day, and every attempt of that sitting
   shares the draw. The noise is a subject-within-day term. This changes what the term's source comparison means.
2. **A within-sitting fall is not in the record.** Practice effort falls .05 with each attempt of the sitting. It is a
   bare number in `school_day()`, not STAMINA.
3. **A test's effort is a different quantity.** On the base, test effort has no day state, no engagement episode, no
   conscientiousness, no class incentive, no goals and no helplessness: they enter only under a rival switch (RIVAL
   "A") or not at all. So the record's claim that one scalar "drives ... test sittings", and its condition "performance
   claims under low-stakes test conditions", rest on a tau that shares only its name with practice effort. The sitting's
   occasion term (OCC_SD) is separate and does not enter tau.
4. **The rapid-guess rule runs only in practice.** Its sources are about tests (the record: Wise & DeMars; Lindner et
   al.). On a test the code has only the floor at -1.8, so a test-taker's rapid guessing does not depend on how hard the
   item is for them.
5. **A handed answer is never a floor guess, and a rapid guess can be right through a friend.** The floor reads
   `(tau < -1.8) & (support != ANSWER_AI)`: a learner under the floor who is handed the answer by a classmate or a
   parent is not flagged as a guess (traced by the first review; this draft's first guess, a second draw of effort,
   was wrong). The rapid draw has no such exception, so a rapid guess with a handed answer is marked a guess and
   scored at the handed answer's chance: 1.6% to 2.6% of disengaged guesses on constructed-response items are correct
   for this reason; on multiple choice the rate is .255 to .259, chance.
6. **Engagement acts twice.** The episode is in tau and also multiplies the learning rate (`rate()`,
   `exp(... + engagement)`).
7. **The rate drift (DRIFT_SD, DRIFT_HALF) is not in the base** (the record says so under its tests; the constants are
   still listed in its support).

### What the day state amounts to in tau

Of tau's variance in the world (three seeds): .47 is between learners, .08 learner by subject, **.16 to .17 shared by
all of a day's subjects** (the day state and the episode), and .29 subject within day (the daily noise). Without the
state and the episode the shared part is .01.

## 2. Rivals and null

| id | account | how it is run | signature here |
|---|---|---|---|
| null | effort is daily noise only: no day state, no episode | STATE_SD 0, ENGAGE_SD 0 (the record's `no_state`) | S1a |
| episode only (added after review) | the weekly engagement episode is kept; there is no day state | STATE_SD 0 | S1b |
| ten-day state | the earlier form: the day state has a half-life of ten school days | EFF_HALF 10 | S1b, S1c |
| no rapid rule | disengaged guesses come from low effort only, not from the judged chance of the item | RG0 -50 (the record's `no_rapid`) | S2b |
| noise per attempt, no rule (added after review) | effort noise is drawn for each attempt, as the record's text said, and there is no rapid rule | RG0 -50, DAILY_SD .335, and N(0, .3) added to each attempt's tau by the case script (the day's total noise variance kept) | S2b |
| no stamina | effort does not fall along a test | STAMINA 0 | S3 |
| per-learner fatigue | the fall along a test differs by learner, as a trait or with expertise or training | FATIGUE and its constants | the record's own, not recomputed; on scores, S4 in section 7 |

**The record's other rivals, with the predictions the record gives them** (none has a signature in sections 3 to 6;
section 7 adds one for low stakes, a conditional one for block slope, and says why three others still have none):
- *Block slope* (BLOCK_SLOPE): the halves of a learner's test blocks differ the same way in every block, but the end
  of one block and the start of the next are no more alike than questions further apart. The record holds a written
  signature; no target.
- *Low stakes* (LOW_STAKES): the same learners score lower and more spread out on a test that does not count, with
  some near chance; the form gives the two the same scores. The record holds a written signature; no target.
- *No rate drift* (DRIFT_SD 0): a removal test, already read in the record (learner-level dynamics not justified).
- *Effort and attention as two states*: lapses widen both tails of response time and give errors on easy items at
  normal or slow speed; low effort gives rapid guesses and giving up on hard items.
- *Task-level value*: within a child, interest in a task predicts that task's score while the domain's value predicts
  it at about zero; the form puts all within-domain variation in the daily noise.
- *The day state lowers the ceiling*: a low day raises errors on easy items about as much as on hard ones; the form
  shifts every item's logit alike.
- *An activity layer*: recorded as not testable on any corpus held.
- One rival whose account is withheld until its study is published, and the demand-scaled form it is compared with:
  named here without results.

## 3. Falsification signatures

### S1. Against the null, "episode only" and the ten-day state: a bad day is bad in every subject, and is over by tomorrow

The day state and the episode are one value per learner, shared by all subjects that day. The daily noise is separate
for each subject.

**Observable.** An effort index for each learner, subject and day: in the world tau itself (what a self-report
corrected for its unreliability would track) and, from the log, the share of that sitting's answers that are
disengaged guesses. **The class's mean for that subject and day is taken out first**, then each learner's own mean
for the subject within the window. Without the first step anything common to a class or a day (a supply teacher, the
day before a holiday) gives a same-day correlation with no learner state at all (second review). In the world this
step changes nothing (C0 .370 with it, .371 without), because the world has no such events.
`C0`, `C1`, `C2` are the pooled correlations between two different subjects on the same day, one and two school days
apart. Three statistics: `C0`; the day part `C0 - C1`; the carry ratio `(C1 - C2) / (C0 - C1)`.

**The window matters** (first review): centring within learner removes whatever is slow against the window, so the
eight-week episode is nearly gone from a month's record. Lines are given for a window of **20 school days** (a
month of experience sampling, or a month of a log) and for **180** (a year's log). `effort_obs`, seeds 0 and 1 where
two values are given, seed 0 otherwise:

*Tau, 20-day windows (mean of nine windows)*

| | C0 | C0 - C1 | carry ratio |
|---|---|---|---|
| form, defaults | .30, .30 | .24, .24 | .23, .23 |
| null | .00, .00 | .00, .00 | - |
| episode only | .04, .04 | .01, .01 | not defined (no day part) |
| ten-day state | .16, .16 | .03, .03 | .97, 1.00 |
| form, STATE_SD .15 (the range's centre) | .12 | .08 | .27 |
| form, STATE_SD .07 (the range's low end) | .07 | .02 | .44 |
| form, DAILY_SD .75 (the range's top) | .14 | .11 | .23 |
| form, ENGAGE_SD 1.0 (the range's top) | .46 | .21 | .37 |

*Tau, 180 days*

| | C0 | C0 - C1 | carry ratio |
|---|---|---|---|
| form, defaults | .37, .37 | .18, .18 | .23, .23 |
| null | .03, .03 | .00, .00 | - |
| episode only | .19, .18 | .01, .00 | not defined |
| ten-day state | .35, .35 | .02, .02 | .97, .99 |
| form, STATE_SD .15 | .25 | .06 | .27 |
| form, STATE_SD .07 | .20 | .02 | .45 |
| form, DAILY_SD .75 | .19 | .10 | .23 |
| form, ENGAGE_SD 1.0 | .73 | .09 | .37 |

*Disengaged-guess share of a sitting (the log's own flag), C0 and C0 - C1*

| | 20-day windows | 180 days |
|---|---|---|
| form, defaults | .054, .048 and .039, .034 | .090, .078 and .032, .028 |
| null | -.001, .002 and -.002, .003 | .015, .016 and -.002, .003 |
| episode only | .008, .009 and .000, .001 | .052, .045 and .000, .001 |
| ten-day state | .032, .025 and .007, .003 | .090, .077 and .005, .002 |
| form, STATE_SD .15 | .021 and .014 | .065 and .012 |
| form, STATE_SD .07 | .014 and .005 | .055 and .004 |
| form, DAILY_SD .75 | .034 and .024 | .055 and .022 |

The tau columns follow from three variances (`closed`: `E.three_term_profile_over_the_ranges`): state and episode
.09 + .09, daily noise .2025, so C0 = .47, the day part .19 and the carry ratio .23; the world's C0 is lower (.37)
because helplessness, the identity term and value also vary within a learner and subject.

**Sink rules.** "Corrected" means a self-report measure corrected for its unreliability at the level of one sitting;
the guess-share lines are for a flag that marks disengaged guesses without error.

- **S1a, against the null, on C0.** 180 days: line **.08** for a corrected measure, **.035** for the guess share. 20-day
  windows: **.06** and **.010** (the form at STATE_SD .07 reads .07 and .014 there, just above). The null is sunk if C0's 95% lower bound is above the line; the form is sunk in favour
  of the null if the upper bound is below it. At 180 days the lines are midway between the null (.03; .015) and the lowest
  value for the form run or computed (.13 for STATE_SD .15 with DAILY_SD .75, the closed form's .167 times the
  world's factor .79; .055 on the guess share). At 20 days they are half the form's value at STATE_SD .15, the null
  being 0.
- **S1b, against "episode only" and the ten-day state, on the day part C0 - C1.** 20-day windows: line **.055** for a
  corrected measure, **.010** for the guess share. 180 days: **.04** and **.008**. Both rivals are sunk if the lower
  bound is above the line; the form is sunk in favour of one of them if the upper bound is below it. Which one is then
  read from C0 in a 20-day window (ten-day state .16, episode only .04; line .10).
- **S1c, against the ten-day state, on the carry ratio**, read only where S1b's lower bound is above its line and
  only on a corrected measure: line **.60**, midway between .23 and .97. Where S1b passes, the form's ratio stays
  between .07 and .37 over the ranges of EFF_HALF, STATE_SD, DAILY_SD and ENGAGE_SD run or computed (`closed`); with a
  small day state the episode leaks into it (.44 at STATE_SD .07; .84 by the closed form with ENGAGE_SD 1.0 as
  well), which is why it is not read where S1b fails. On the guess share the
  ratio read .28 to .40 for the form and .9 to 2.2 for the ten-day state, whose day part is too near 0 to divide by:
  no rule is set on it there.

**What these rules test: the day state at about its coded size, not its existence.** STATE_SD's default, .3, is the
top of its range (.07 to .3, centre .15). At the centre the form's day part is a third of the default's and still
clears the corrected lines (.08 against .055 at 20 days; .06 against .04 at 180). At the low end it does not:
its day part is .02 on tau at either window (lines .055 and .04) and .005 and .004 on the guess share (lines .010 and .008), the
size the ten-day rival gives. So a day state of SD .07 would be read as "episode only" or as the ten-day state. The first draft's ratio E,
`(C0 - C1) / C0`, is withdrawn: it measured STATE_SD against ENGAGE_SD more than the carry (second review: E = .17 at
STATE_SD .15 with the carry unchanged) and moved from .49 to .78 with the window (first review).

**Reach.** Over nine 20-day windows of 1,500 learners C0 had an SD of .003 to .007 on either index, so one such window
gives C0 and the day part to about .005 to .01. At the defaults the guess-share day part (.034 to .039) is then five
standard errors from its line in one month's log of 1,500 learners with four subjects a day. At STATE_SD .15 (.014
against .010) it needs about ten such windows. For self-reports the unknown is the reliability of one rating, which
nobody reports at the level of a sitting; a corrected coupling cannot be had without it. **No public log with two
subjects per learner and day and a validated disengagement flag is known to the writer or to either reviewer.**

**What is already known: two sources that disagree, neither opened here.** Both are quoted from `constants.yaml`
(STATE_SD; read level PARTIAL there).
- Martin, Papworth, Ginns, Malmberg, Collie & Calvo (2015), 20 boys, 759 ratings over a month, Table 1: variance
  within day / between days / between weeks, .24 / .03 / .07 for the mean of eight items and .28 / .02 (not
  significant) / .06 for persistence. Two ratings on one day then share `(.03 + .07) / .34 = .29` and
  `(.02 + .06) / .36 = .22` of the within-student variance, uncorrected (`closed`). The form over a month gives .30,
  the null 0. So on C0 this source agrees with the form and is against the null. But only .30 and .25 of that shared
  part is the day's and the rest the week's, where the form over a month puts .78 at the day (.24 of .30). That is
  against the size of the day state and for a slower shared state, nearer "episode only" or the ten-day state. The
  STATE_SD entry already says the paper "is consistent with no day state at all".
- Martin, Mansour & Malmberg (2020), 113 students, 452 ratings, Table 2: lesson .34, day .01, week .01. The first
  draft derived a same-day coupling of .06 from it and said it "leans to the null". That is withdrawn: the entry it
  was quoted from says this design has "about four ratings a student, one a week, so it cannot separate days from
  lessons". A coupling between two lessons of one day cannot be read from it.
Twenty boys in one school; the day term was not significant. Neither source sets any line above.

**The record's suggested signature does not separate anything.** "A lesson-level share of effort variance outside the
sourced 17 to 41%" is met by the form (.29) and by the null (.37).

**The registered day-carry statistic does not separate them either.** The fitting row that reads "the effort-state
mechanism's day state" (item-centred accuracy on successive practice days) gave .20, .17 and .21 on the form, .19, .22
and .19 on the null and .19, .22 and .17 on the ten-day state.

**Uninformative if** the class-by-day mean is left in; the index cannot tell low effort from fast competent answers (in
the world, of answers under 3 seconds only .18 to .21 are disengaged guesses, and an index built on "under 3 seconds
and wrong" has a C0 of .012 to .015 against the null's .003 to .007); the window is not stated; or fewer than two
subjects are logged per learner and day.

### S2. Where disengaged guesses fall

Answers handed over by a classmate or a parent are left out throughout (section 1, item 5), as are gamed, harvested
and protest attempts. In data that means dropping answers that follow a request for the answer.

**S2a. Do guesses stick for a sitting? One-sided.** Among disengaged guesses that are not the last answer of their
sitting, the share followed by an engaged answer.

| account | share |
|---|---|
| form, defaults | .30, .35 |
| no rapid rule (one effort draw a sitting, floor only) | **0, 0** (.046, .044 with handed answers left in) |
| noise per attempt, no rule | .33, .35 |
| form, RG0 -5.5 (the range's low end) | .04 |
| form, RG_K 2 (the range's low end) | .45 |

A share above **.15** (lower bound) sinks "floor alone with one draw of effort a sitting". It does **not** show the
rapid rule: noise drawn per attempt gives the form's share with no rule (second review's point, here run in the
world), and a share below .15 does not sink the form, which reads .04 at the low end of RG0. The first draft's
two-sided rule at .19 is withdrawn.

**S2b. Against "no rapid rule" in both its forms: inside a sitting, are the guesses on the harder items?** The rule
sends guesses to items the learner judges hard. The floor makes a sitting on or off, and noise per attempt makes
guesses fall on any item. Sittings that hold both a disengaged guess and an engaged answer are taken; within each,
the mean pass rate of the guessed items minus that of the engaged items (an item's pass rate is taken over all
engaged answers in the log), averaged over sittings. This conditions on the sitting, which removes the objection the
first draft made to "rate by judged chance" (low effort lowers the judged chance: a difference between sittings).

| account | guessed minus engaged, item pass rate | the same on the learner's judged chance (latent) | sittings with both |
|---|---|---|---|
| form, defaults | **-.021, -.020** | -.054, -.052 | 31,800, 31,200 |
| form with no day state / STATE_SD .15 / DAILY_SD .75 | -.023, -.020 / -.022 / -.020 | | |
| form, RG0 -5.5 | -.010 | -.021 | 7,500 |
| form, RG_K 2 | -.009 | -.021 | 57,600 |
| no rapid rule | -.003, -.002 | +.002, +.001 | 5,100, 4,500 |
| noise per attempt, no rule | -.001, +.001 | -.012, -.011 | 24,700, 22,000 |

**Sink rule.** Decision point **-.006**, midway between the lowest value the form gave in range and the most negative
value either no-rule account gave. Both no-rule accounts are sunk if the 95% upper bound is below -.006; the form is
sunk in favour of them if the lower bound is above -.006. The standard error was .0006 to .0007 at about 31,000
sittings and .0012 to .0015 at 5,000 to 7,500: the line is 2.5 to 3 standard errors from either side at **about 7,500
sittings that hold both kinds of answer**, which the world's 1,500 learners give in under a term at the defaults.

**Uninformative if** guesses are flagged by response time on items that competent learners also answer fast: those
answers are on easy items and push the statistic above 0 under every account, so the flag must be validated against
accuracy at chance. Also if harder items come later in a sitting by design (place must then be controlled; the no-rule
world's -.003 is of that kind).

**The record's starting point.** "Rapid guesses above chance accuracy" is true to the code (chance on multiple choice,
0 otherwise, item 5 aside), but every account here keeps the same scoring, so it tests the scoring of a guess, not
the effort mechanism.

### S3. Against "no stamina" and per-learner fatigue: the fall along a test

**Design.** A 40-item low-stakes test with **places rotated**: every item appears in every place across learners (in
the world each learner draws their own items). Without rotation a test that runs from easy to hard gives any fall
with no stamina (second review). Observable: the logit of the score on the first ten places minus that on the last
ten.

**Predictions** (`effort_obs`: sixty tests on the day-180 world, seeds 0 and 1).

| | first ten minus last ten, score logit | line through the forty place means, place 1 to 40 | lowest minus highest third of importance belief |
|---|---|---|---|
| form (STAMINA .2) | **.12, .12** | .15, .16 | .06, .08 |
| STAMINA .1 | .06, .06 | .08, .08 | .02, .04 |
| no stamina | .00, .00 | .00, .00 | -.01, .00 |

The latent fall is `.4 x .02 x 39 = .31` logits of the response logit (`closed`). On scores it is half that, because
the score's logit is flatter than the response logit across learners and items. The first draft's line of .16 was on
the latent scale and a true form could never have cleared it (both reviews; the first review's own figure is .14 for
places 1 to 40).

**Sink rules.**
- Against no stamina, on the first-ten minus last-ten logit: decision point **.06**, half the form's size on scores.
  The form is sunk in favour of no stamina if the interval contains 0 and its upper bound is below .06; no stamina is
  sunk if the lower bound is above .06. With 1,500 learners each end's score rests on 15,000 answers and the difference
  has a standard error near .024: 2.5 standard errors either side. **About 2,000 learners.** A stamina of half the
  coded size sits on the line: the rule tests the coded size. `constants.yaml` records no range for STAMINA.
- The importance-belief prediction (the fall is larger for learners who think the test unimportant, because they are
  nearer the floor: .06 to .08 between the outer thirds, 0 without stamina) is sized but gets **no rule**: with one
  test a learner the difference of two falls has a standard error near .06 at 1,500 learners, so a line at .03 needs
  about 14,000 learners a third.
- Against per-learner fatigue: the partial cross-subject correlation of position slopes, read as latent parameters as
  the record requires, decision point .11 (midway between the record's +0.011 on the base and +0.217 for a trait).
  These two values are the record's, known in advance from the rival's construction, and were not recomputed here or
  on scores.

**Not checked here:** STAMINA's own sources (the record's K50) were not read. This signature is about test effort only,
which shares no term with the day state (section 1, item 3).

## 4. Conditions (proposed for `certainty.conditions`)

- **assessment_support:** for practice: first answers in a tutoring log with a validated disengagement flag, or
  lesson-by-lesson self-reports of effort (experience sampling). For tests: low-stakes tests with rotated item places.
- **performance_regime:** daily practice in several subjects; low-stakes test sittings. The two do not share a state in
  the code, so a result in one says nothing about the other.
- **measurement_assumptions:** tau is latent. A disengaged guess is seen only through a flag, which a response-time
  rule contaminates with fast competent answers; self-reported effort carries occasion-level error of unknown size.
- **temporal_scope:** within a sitting (the fall per attempt), across a day's subjects, day to day (carry .21) and
  weeks (the episode, half-life 8 weeks). S1's lines are for stated windows of 20 and 180 school days.
- **population_context:** the sources are secondary-school students (experience sampling) and low-stakes test takers of
  school age in several countries; the world's learners are about 9 to 10.
- **claim_support:** performance claims about practice answers and low-stakes test scores. No state claim.

## 5. Record of the two reviews (25 Dec 2026) and what changed

Both reviews: REVISE. Neither found a misstatement of the code; the first corrected one guess about it.

| point | review | what was done |
|---|---|---|
| S1: a shared class or day event matches C0 | 2 | class-by-day means are removed in the observable |
| S1: thresholds hold only for a year's log | both | lines for 20-day windows and for 180 days |
| S1: E does not measure the carry; it fails inside the ranges | 2 | E withdrawn; the day part C0 - C1 and the carry ratio replace it; the form is run over the ranges and the rules are said to test the coded size |
| S1: "episode only" is the nearest simpler account | 1 | added, run, and covered by S1b |
| S1: the evidence does not "lean to the null"; Martin 2015 | both | rewritten with both sources; the 2020 figure withdrawn as a coupling; the registry sentence corrected |
| S1: say that no data are known | 2 | said in S1 and in the verdict |
| S2: the .045 is handed answers, not a second draw | 1 | traced as the review says; handed answers excluded; the null is exactly 0 |
| S2: noise per attempt gives the same share without a rule | both | rival added and run in the world (.33, .35); S2a made one-sided |
| S2: test the rule within sittings | 2 | S2b added, on item pass rates |
| S2: a low RG0 sinks a true rule | 2 | run: S2a reads .04 there (so one-sided); S2b reads -.010 and its line is set to hold there |
| S3: threshold on the latent scale; rotation; a rule for the importance belief | both | line on scores; rotation required; the belief prediction sized, and no rule set because it is out of reach |
| the other rivals should be listed with their predictions | both | listed in section 2 |

**Where the two reviews differ, with the computed case.** The second review's test of the rule conditions on tau
above the floor, which is latent (guess rate .07 to .08 against .006, twelve to fourteen times). S2b uses only what a
log holds; on it the form's effect is a difference of .02 in item pass rate, small but 30 standard errors from 0 in
the world's log. The second review's simulated share for noise per attempt at SD .3 was .42; in the world it is .33
to .35. The first review's two-normal figure was .65, which appears to put all of the day's noise at the attempt; here .3 of the .45 is.

## 6. Verdict

- **S1a stands** against the null. **S1b stands** against "episode only" and the ten-day state, and **S1c** against
  the ten-day state on a corrected measure, for a day state of SD .15 or more; at the low end of STATE_SD's range the
  form itself fails S1b. No data set known can deliver any of them.
- **S2b stands** against "no rapid rule" in both its forms, on a log with a validated flag. S2a is kept as a
  one-sided test of a narrower account.
- **S3 stands** against no stamina, on scores with rotated places, at the coded size.
- **Withdrawn:** S1's ratio E; S2's two-sided rule at .19; S3's line at .16; the reading of Martin et al. 2020 as
  leaning to the null.
- **Without a signature here:** per-learner fatigue (the record's own values only) and the rivals listed at the end
  of section 2.

No data are claimed.

## 7. Second wave (25 Dec, later): per-learner fatigue and the other listed rivals

Written by a second writer who had not seen the first draft being made. Nothing above is changed except pointers to
this section. Sizes: `closed` (names beginning `F.` and `E.`) and the world part `fatigue_obs`. The first version's
lines were set on seed 0 and run on seeds 5 and 6 (commit 3fdd798). After two reviews of that commit the part was
revised, tried on seeds 0, 5 and 6 and run once on seeds 10 and 11, which is what `cases-fatigue-observed.json` now
holds. All of it is about **test** effort, which shares no term with the day state (section 1, item 3). The lines are
not blind to the model. No data set was opened.

### S4. Against per-learner fatigue as a trait, on scores: withdrawn as a signature after the reviews

**The two accounts as equations.** Effort on item j of a test in subject d:
`tau = importance + N(0, .6) - s x (place - middle) / 10`.
- Form: `s = STAMINA` for every learner and subject.
- Rival: `s = STAMINA x exp(FAT_SD z - FAT_SD^2 / 2)`, z standard normal for each learner and subject, correlated
  FAT_RHO across subjects. The record's trait arm is FAT_SD .6, FAT_RHO .9; its "unshared" arm is FAT_RHO 0.

**Observable.** Low-stakes 40-item tests with rotated places in two subjects. For each learner and subject, the
**fall**: the mean score on places 1 to 20 minus that on places 21 to 40, averaged over the learner's sittings in the
subject. Statistic: the correlation over learners of the two subjects' falls, with both subjects' total scores and
their squares partialled out (a raw fall depends on where a score sits between floor and ceiling; the record's
warning about raw slopes).

**Why it is withdrawn.** The first version set a line of .125 at sixteen sittings a subject and the form read .05 to
.06 at the default constants. Both reviews showed the form's own value is not a property of the form:

- *It comes from the importance belief.* The belief enters test effort in every subject with weight V8F_BI (default
  .4, labelled range 0 to 1), and a learner with more effort falls less along a test. On the first reviewer's seed
  the form read .18 at V8F_BI .6 and .34 at 1.0, and the trait arm read .11 at V8F_BI .15.
- *Items not reached* (second review): if 5% of learners leave the last three places of every sitting unanswered,
  the form reads .18 and a world with no stamina at all .16.
- *A drift with place that is shared across subjects but is not fatigue* (POS_DRIFT, SD .1) reads .25 with one
  stamina slope for all.

**What was tried in reply** (`fatigue_obs`, 1,500 learners, sixteen sittings a subject, places rotated; seeds 0, 5
and 6, then 10 and 11 once; standard error of one value .026). Columns: (a) as first written; (b) with the
importance belief, its square and cube and its products with the two totals also partialled out, the belief as the
world holds it; (c) the same with a questionnaire measure of the belief of reliability .75; (d) as (b) with the last
four places dropped for everyone.

| case | (a) seeds 0 / 5 / 6 / 10 / 11 | (b) | (c) | (d) |
|---|---|---|---|---|
| form, V8F_BI .15 | .01 / .04 / .00 / .03 / -.05 | .01 / .03 / .00 / .03 / -.05 | .01 / .03 / .00 / .03 / -.05 | .04 / .01 / .00 / .04 / -.02 |
| **form, V8F_BI .4 (default)** | .05 / .06 / .05 / .07 / -.01 | .02 / .04 / .00 / .04 / -.04 | .02 / .04 / .02 / .05 / -.03 | .05 / .00 / .00 / .05 / -.02 |
| form, V8F_BI .6 | .14 / .16 / .16 / .16 / .10 | .03 / .05 / .02 / .05 / -.04 | .06 / .09 / .08 / .10 / .03 | .05 / .01 / .01 / .06 / -.02 |
| form, V8F_BI 1.0 | .33 / .33 / .33 / .36 / .28 | **.14 / .14 / .12 / .16 / .03** | .20 / .22 / .21 / .27 / .16 | .14 / .08 / .08 / .13 / .03 |
| trait, V8F_BI .15 | .15 / .16 / .12 / .20 / .08 | **.15 / .16 / .12 / .20 / .08** | .15 / .16 / .12 / .20 / .08 | .13 / .09 / .07 / .15 / .06 |
| trait, V8F_BI .4 | .20 / .21 / .21 / .25 / .15 | .19 / .19 / .17 / .23 / .12 | .19 / .20 / .19 / .24 / .13 | .15 / .11 / .10 / .17 / .08 |
| trait, V8F_BI 1.0 | .46 / .45 / .44 / .50 / .43 | .38 / .36 / .33 / .42 / .30 | .39 / .39 / .38 / .46 / .37 | .32 / .26 / .26 / .33 / .22 |
| unshared (FAT_RHO 0) | .05 / .05 / .06 / .05 / .00 | .02 / .04 / .02 / .03 / -.02 | | |
| no stamina | .01 / .03 / .00 / .02 / -.05 | .01 / .03 / -.01 / .02 / -.05 | | |
| artefact: shared drift, SD .1 | .23 / .28 / .26 / .28 / .17 | .22 / .26 / .24 / .26 / .15 | .21 / .26 / .25 / .27 / .16 | .21 / .18 / .17 / .22 / .14 |
| artefact: 5% do not reach the last 3 places | .18 / .18 / .17 / .20 / .11 | .16 / .16 / .15 / .18 / .09 | | **.05 / .00 / .00 / .05 / -.02** |

**Reading.**
- Partialling out the belief removes its part only up to V8F_BI .6, and only if the belief is known exactly. At
  V8F_BI 1.0 the form still reads .12 to .16 on four seeds of five (the cube and products do not catch a floor in
  effort), which is where the trait arm sits at V8F_BI .15 (.08 to .20). With a belief measure of reliability .75
  the form reads .06 to .10 already at V8F_BI .6. **No one line holds over V8F_BI's range.**
- Not-reached items are handled by dropping the trailing places for everyone (column d returns to the form's value).
- The shared drift is not separated by anything here, and cannot be on this observable: a slope with place that
  differs by learner and is shared across subjects *is* a fatigue trait as scores see it, whatever causes it.
- Seed 11 reads about .07 lower than the other seeds in every row. That is more than the .026 of one value; the
  seeds differ by more than sampling of learners alone, and a line needs that margin too.

**What stands.** At a V8F_BI known to be .4 or less, with the belief measured and trailing places dropped, form
(-.05 to .04) and trait (.12 to .23 at .4) are apart; a line near .09 would sit between them, but it leaves the
trait arm at V8F_BI .15 on seed 11 (.08) on the wrong side. That is a claim at the default constants, not a
signature over the ranges, and it is not offered as one. **Per-learner fatigue as a trait has no sound signature on
scores here.**

**A lead, not confirmed.** Among learners in the upper half of the belief, the form's value did not move with
V8F_BI at all (seed 0: -.05, -.06, -.07, -.06 at .15, .4, .6 and 1.0; seed 5: .06, .05, .05, .06), while the trait
arm read .08 higher on average (form -.05 / .05 / -.03 / .04 / -.03 at the default, trait .03 / .15 / .06 / .14 /
.02). The gap is steady within a seed and the seeds differ by more than it, at 750 learners. No line was set before
seeds 10 and 11 were run, so this is not a confirmed signature. In closed form a gap of .08 with a line at .04 needs
about 10,000 learners (se `1 / sqrt(n / 2)`).

### S5. Against the low-stakes rival

**Equations.** On a test the learner is told does not count: form, nothing changes. Rival: a share LOW_STOP of
learners (labelled range .05 to .12, default .10) lose all effort and score at the floor; the rest lose LOW_EASE
(default 0).

**Design.** Every learner sits two 40-item constructed-response forms on two days; one counts, one does not; which
form counts is set at random for each learner, so the forms' difficulty cancels. Statistic: the share scoring 2 of 40
or fewer on the sitting that does not count, minus that share on the sitting that counts.

| | seed 0 (trial, forms not yet balanced) | seeds 5 / 6 |
|---|---|---|
| **form** | .005 | **-.001 / -.002** |
| LOW_STOP .05 | .061 | .043 / .047 |
| LOW_STOP .10 | .099 | .090 / .087 |
| artefact: one form a logit harder, stakes do nothing | .041 | -.003 / .006 |

**Sink rule.** Decision point **.025**, half the rise at the low end of LOW_STOP's range. Form sunk if the lower
bound is above it; the rival (LOW_STOP .05 or more) sunk if the upper bound is below it. About **1,000 learners**
(`closed`). The trial showed why the forms must be balanced: with the harder form always the one that does not
count, a difference in difficulty alone read .041, which is LOW_STOP .05's size.

**Limits.** The rival's second part (everybody tries a little less, LOW_EASE) is 0 by default and has no size to
test. The statistic needs constructed-response items or a response-time flag: on multiple choice a learner who stops
trying scores at chance, not at 0. Order of the two sittings must be balanced too; the world has no order effect.

**After the reviews: a second line, on the mean.** The second review pointed out that a rival is not sunk by the
floor share alone if it works by everyone easing off (LOW_EASE). The rule now has two parts, on the same two
sittings: the floor-share difference above, and the **fall in the logit of the mean score** from the sitting that
counts to the one that does not.

| | fall in logit of mean score, seeds 0 / 10 / 11 | floor-share difference, seeds 0 / 10 / 11 |
|---|---|---|
| **form** | .01 / -.01 / -.01 | -.003 / .005 / .005 |
| LOW_STOP .05 | .12 / .09 / .08 | .053 / .063 / .051 |
| LOW_STOP .10 | .19 / .17 / .17 | .089 / .108 / .097 |
| artefact: one form a logit harder | .01 / .00 / -.02 | -.008 / .007 / .002 |

Decision point for the mean: **.05**, proposed on seeds 0, 5 and 6 and run once on 10 and 11. The form is sunk if
either statistic's lower bound is above its line. The low-stakes rival is sunk only if **both** upper bounds are
below their lines: a rival that works only by easing (LOW_STOP 0, LOW_EASE above 0) moves the mean and not the
floor share. In closed form an ease of e logits of effort moves the score logit by ZETA x e = .4 e, so the mean line
catches LOW_EASE of about .13 or more; a smaller ease is not separated from the form. LOW_EASE above 0 was not run.

### S6. Against a slope that starts again at each block

**Equations.** Rival: the response logit moves by `z x BLOCK_SLOPE_SD x (place in the block - the block's middle) /
BLOCK_ITEMS`, z one standard normal per learner, subject and test day, the same in every block. The switch's spread
is 0 and the record recommends no size, so the sizes below are hypothetical.

**Design.** One 96-item test of eight 12-item blocks, places rotated. `h_b` is block b's last six items minus its
first six. **A** is the correlation over learners of the mean h of blocks 1, 3, 5, 7 with that of blocks 2, 4, 6, 8.
**B** is the correlation of the jump across a block boundary (first six of the next block minus last six of this
one, at two boundaries) with the mean h of four other blocks.

| | A, seeds 0 / 5 / 6 | B, seeds 0 / 5 / 6 |
|---|---|---|
| **form** | .01 / .02 / -.01 | .01 / -.02 / -.01 |
| block slope, SD 1.0 logit a block | .12 / .16 / .12 | -.05 / -.11 / -.11 |
| block slope, SD .5 | .04 / .07 / .04 | .00 / -.04 / -.04 |
| per-learner fatigue, trait arm | .01 / .03 / -.01 | .01 / -.02 / -.01 |

**Sink rule, for a spread of 1 logit a block or more only.** Decision point **A = .06**, set before seeds 5 and 6.
About 2,500 learners for 2.5 to 3 standard errors either side. At SD .5 the rival reads .04 to .07, across the line:
at that size the pair is **not separated** at any sample near this (A's gap to the form is about .03: some 40,000
learners). B was meant to tell a restart (negative) from fatigue that runs through the whole test (positive). In one
96-item test per-learner fatigue moves neither A nor B, so B's sign marks a restart but no line is set on it.

### S7. Against "the day state lowers the ceiling" (from the record's prediction, closed form)

**The record's prediction.** A low day raises errors on easy items about as much as on hard ones.

**Equations.** Form: `P = logistic(eta + ZETA x state)`: a low day costs the same in the logit at every difficulty.
Rival: `P = (1 - c x low day) x logistic(eta)`: a low day multiplies every pass rate by the same factor, so it costs
about the same number of errors on easy and hard items, which in the logit is far more on easy items.

**Observable.** Each learner's days are split into low and other by the **same day's rapid-guess share in the other
subjects** (so the split does not use the answers being scored). Among answers not flagged as rapid guesses, items
are grouped by pass rate on other days: easy (.9) and hard (.4). `G = (logit fall on easy items on low days) /
(logit fall on hard items on low days)`.

**Predictions** (`closed`, names beginning `E.`). With c set so that an item of pass rate .7 falls by the form's
ZETA x STATE_SD = .12 logits (c = .037): rival, easy items fall .32 logits and hard items .06, **G = 5.2**. Form:
**G = 1**. A split by another subject's guess share finds low days only weakly (S1: the coupling is .05 to .09), so
both falls shrink by the same factor and G does not move; the sample needed does.

**Sink rule.** Decision point **G = 2.3** (the geometric middle of 1 and 5.2). Form sunk if G's lower bound is
above it; the ceiling rival sunk if the upper bound is below it. No sample size is given: it depends on how well low
days are found, which is a later rung's matter.

**The artefact that matters.** Under the form itself a low day adds disengaged guesses, and a guess that is not
flagged lowers every pass rate by the same factor, which is the rival's own shape. If one fifth of the low-day fall
comes that way, the form reads G = 1.85 (`closed`), and at about three tenths it reaches the line. **Read only if**
the flag catches guesses well: constructed-response items with response times, and the share of fast wrong answers
left among unflagged answers reported for low and other days. **Not run in the world**: it has no ceiling rival.
The size of c is the writer's (matched to the form at .7), not the record's.

### S8. Against effort and attention as two states (from the record's prediction, closed form for the form only)

**The record's prediction.** Within a session the share of slow answers and the share of rapid guesses rise
together; the source it cites has the two going with attention lapses at r = .30 and -.26 between people.

**Equations.** Form: one state. Response time is the route's time `x (0.6 + 0.4 logistic(1.5 + tau)) x` noise, and
the chance of a rapid guess rises as tau falls. So when a session's effort is lower, guesses go up and times go
**down**. Rival: a second state (lapses) that makes answers slow and wrong, and that goes with low effort.

**Observable.** Per learner and session: the rapid-guess share, and the share of the other answers in the learner's
own slowest tenth (times taken relative to the item's median). Statistic: the within-learner correlation, over
sessions, of the two shares.

**Predictions.** Form: **negative**. In closed form a fall of one within-learner SD of tau (.62) shortens log time
by .04 and moves the slow-tenth share from .100 to .079 (`closed`), while the guess share rises. Rival: positive;
the record gives no within-learner size.

**After the final reviews: helped and gamed attempts are left out, and the line is positive.** The first reviewer
ran the statistic in the world: with every unflagged answer kept the true form read +.011 to +.016 (standard error
.002), which a rule on the sign would count against it. A hinted answer is slow by construction and gaming rises
when effort is low. Without helped and gamed attempts the form read about 0: the closed-form fall above is real
but small beside noise. So the statistic is taken over answers that are **not rapid guesses, not helped and not
gamed**.

**Sink rule.** Decision point **+.05**, this writer's choice: three times the largest value the form gave with the
artefact left in, and well under the between-person size in the record's source (.30). The form is sunk in favour
of two states if the within-learner correlation's 95% lower bound is above .05. A two-states rival of that size or
more is sunk if the upper bound is below .05. The record gives no within-learner size, so a smaller true rival is
not separated. **Not run here** (the reviewer's run is the only one), and the world cannot make the rival.

**What would spoil it.** Flagged guesses must be left out of the times, or they pull the slow share down by
themselves. Harder sessions are slower and have more guessing, a positive correlation under the form: times must be
taken relative to the item, and sessions compared within a unit. A learner who is stuck and slow, then gives up, is
the form's own persistence route and reads positive within an item: use the session's shares, not runs within an
item.

### S9. Against task-level value (from the record's prediction)

**The record's prediction.** A learner's interest in a task predicts that task's quiz score (standardised slope .078
to .100 in its source) while domain-level value predicts about 0; 46% to 55% of interest varies between tasks.

**Equations.** Form: effort has a learner-and-subject part and a day part; nothing belongs to a task. Given the
learner, the subject and the day, a task's rated interest predicts its score with slope **0**. Rival: slope .078 to
.100.

**Observable.** Several tasks a learner in one subject and one sitting, each rated for interest **before** it is
attempted and scored after. Statistic: the within-learner standardised slope of task score on task interest, with
task fixed effects (so a task's difficulty and its general appeal are out).

**Sink rule.** Decision point **.04**, half the low end of the source's range. Form sunk if the lower bound is
above it; the rival, at the size its source reports, sunk if the upper bound is below it. About 6,200 learner-task
pairs for three standard errors either side (`closed`).

**What would spoil it.** Interest rated after the task follows success: ratings must come first. Prior knowledge
of a task's topic raises both interest and score: a pretest of the topic must be partialled out, and without one a
positive slope is not evidence against the form. **Not run**: the world has no task-level interest, so the form's 0
is by construction.

### The activity layer and the withheld rival

- **An activity layer.** The record's prediction: two learners with the same state and the same counts of attempts,
  doing differently coded activities, end in different later states. Signature, from that sentence: at a matched
  rapid-guess share, time on task and attempt count, a random assignment of the *activity* (for example explain a
  worked step against re-read it) leaves the later check score unchanged under the form (0) and moves it under the
  rival. The record gives no size and says it is "not testable on any corpus held". No line can be set without a
  size, but the rule asks for the outcome and not a size: **an interval for the arm difference in the later check
  score that excludes 0 sinks the form in favour of an activity layer.** Not testable on any corpus held, which is
  a later rung's matter.
- **The withheld rival**: withheld, not read, no signature.

### What this changes in the verdict

- **Per-learner fatigue as a trait: no signature on scores** (S4 withdrawn over V8F_BI's range; an unconfirmed lead
  is recorded). The form itself has a per-learner slope switch for it, and the record's own identification work is
  the place this is decided.
- Low stakes: S5, now with two lines.
- Block slope: S6, for a spread of 1 logit a block or more only.
- Ceiling, two states, task value: signatures written from the record's predictions (S7 to S9), sized in closed
  form where the record or the form gives a size, none run in the world because the world cannot make those rivals.
- Activity layer: direction and sinking outcome, no size. Withheld rival: withheld.
- **The mechanism stays at C0**: the recorded fatigue trait has no signature.
- Whether that meets C1 on the stricter reading is the lead's and the reviewers' call. For fatigue and the activity
  layer the open question is the maintainers': record them as not distinguishable on the observables in hand, or
  not. It is not decided here. The rung is not moved.

### Record of the two reviews of commit 3fdd798 (25 Dec 2026) and what changed

Both said REVISE.

| point | review | what was done |
|---|---|---|
| S4: the form's value comes from the importance belief and moves with V8F_BI (.18 at .6, .34 at 1.0) | A | belief partialled out and run at V8F_BI .15 to 1.0 on five seeds; it does not survive the range; **S4 withdrawn** |
| S4: items not reached read as the trait | B | planted; dropping trailing places for everyone removes it; kept as a condition of any future version |
| S4: a shared drift with place reads as the trait | A | named as not separated on scores |
| S5: a floor-share line alone does not sink a rival that works through the mean | B | mean-fall line .05 added; rival sunk only if both are below |
| ceiling, two states, task value, activity layer had no signature | A, B | S7 to S9 written from the record; activity layer has a direction and no size |
| "sides" were point estimates on two seeds | B | the tables give every seed; seed-to-seed spread is stated under S4 |

### Independent check of the signatures that stand (seed 5, not used before)

`effort_obs` on seed 5, six cases. Every rule held: C0 on tau .37 (form) and .02 (null) at 180 days, .30 and .00 in
20-day windows; day part in 20-day windows .24 (form), .03 (ten-day state), .00 (episode only) on tau and .042,
.003, .001 on the guess share; carry ratio .23 against .95; S2a .33 against 0; S2b -.021 (form), -.003 (no rule),
-.001 (noise per attempt); S3 .12, .06 at half the stamina, .00 without.

One doubt about S1 that the runs cannot settle: on self-reports, a learner's rating style on a day (a mood that
lowers every rating without lowering effort) is shared by that day's subjects and would read as the day state. The
class-by-day step does not remove it, because it is the learner's own. The guess-share version of S1 does not have
this problem.

### Final reviews of commit f1d4021 (25 Dec 2026)

Both: not met for this mechanism, because per-learner fatigue has no signature. S7 and S9 were accepted as
written. S8 now leaves out helped and gamed attempts and has a positive line; the activity layer has its sinking
outcome. Effort stays at C0.
