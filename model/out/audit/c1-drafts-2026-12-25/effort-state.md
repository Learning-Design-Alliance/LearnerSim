# C1 draft: effort-state

Drafted 2026-12-25 by claude/unspecified. Not reviewed: C1 needs two independent reviews, and the rung is not moved here.

**Blocker addressed:** "C1: a falsification signature is not written."

**How the sizes were got.** From `world.py` as it stands (functions are named; the record's line numbers are out of
date). Every size below is printed by `checks/c1_signature_cases.py`: `closed` for arithmetic on the constants, `effort`
and `rapid` for the simulator itself (release base, 1500 learners, 180 school days, seeds 0, 1 and 2; output in
`cases-effort.json` and `cases-rapid.json` beside this file). The writer saw those runs before fixing the thresholds. No
data set was opened. Numbers quoted from sources are the record's, not re-read here, and are marked so.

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
5. **A rapid guess can be right through a friend.** If a friend has handed over the answer on that attempt, the rapid
   draw still marks it a guess but the handed answer's chance is used. 1.6% to 2.6% of disengaged guesses on
   constructed-response items are correct for this reason; on multiple choice the rate is .255 to .259, chance.
6. **Engagement acts twice.** The episode is in tau and also multiplies the learning rate (`rate()`,
   `exp(... + engagement)`).
7. **The rate drift (DRIFT_SD, DRIFT_HALF) is not in the base** (the record says so under its tests; the constants are
   still listed in its support).

### What the day state amounts to in tau

Of tau's variance in the world (three seeds): .47 is between learners, .08 learner by subject, **.16 to .17 shared by
all of a day's subjects** (the day state and the episode), and .29 subject within day (the daily noise). Without the
state and the episode the shared part is .01.

## 2. Rivals and null

| id | account | how it is run |
|---|---|---|
| null | effort is daily noise only: no day state, no episode | STATE_SD 0, ENGAGE_SD 0 (the record's `no_state`) |
| ten-day state | the earlier form: the day state has a half-life of ten school days | EFF_HALF 10 |
| no rapid rule | disengaged guesses come from low effort only, not from the judged chance of the item | RG0 -50 (the record's `no_rapid`) |
| no stamina | effort does not fall along a test | STAMINA 0 |
| per-learner fatigue | the fall along a test differs by learner, as a trait or with expertise or training | FATIGUE and its constants |
| block slope; low stakes | in the record, each with a switch and a written signature | BLOCK_SLOPE; LOW_STAKES |

Not treated here: the record's other rivals (anxiety by item demand; effort and attention as two states; an activity
layer; and two more whose verdicts are held out). Each has a discriminating prediction in the record; the activity layer
is recorded there as not testable on any corpus held. A reviewer may judge that C1 needs them written to the same
standard.

## 3. Falsification signatures

### S1. Against the null and the ten-day state: a bad day is bad in every subject, and is over by tomorrow

The day state and the episode are one value per learner, shared by all subjects that day. The daily noise is separate
for each subject. So the form says a learner's effort in two different subjects moves together on the same day, and
much less a day apart.

**Observable.** An effort index for each learner, subject and day (in the world: tau itself, or the share of that
sitting's answers that are disengaged guesses), centred within learner and subject. `C0` is the pooled correlation
between two different subjects on the same day; `C1` the same with the second subject taken one school day later;
`E = (C0 - C1) / C0`.

**Predictions** (`effort`, three seeds):

| | C0, tau | C1, tau | E, tau | C0, guess share | C1, guess share | E, guess share |
|---|---|---|---|---|---|---|
| form | .37, .37, .37 | .19, .19, .18 | .49 to .51 | .086, .074, .076 | .054, .047, .047 | .36 to .39 |
| null | .03, .03, .02 | .03, .03, .02 | none (C0 near 0) | .015, .014, .012 | .016, .013, .013 | none |
| ten-day state | .35, .35, .35 | .33, .33, .33 | .05 to .06 | .085, .073, .080 | .081, .072, .075 | .02 to .06 |

The tau columns follow from the three variances alone. State and episode together are .09 + .09; the daily noise is
.2025. `C0 = .18 / .3825 = .47`; a day later the state keeps .21 of its .09 and the episode nearly all of its .09, so
`C1 = .28` and `E = .40`; with a ten-day state `E = .04` (`closed`: `E.same_day_*`). The world's C0 is lower (.37)
because helplessness, the identity term and value also vary within a learner and subject.

**Sink rules.**
- Against the null, on C0. For a measure of effort corrected for its own unreliability, the decision point is .20,
  midway between .37 and .03. For the disengaged-guess share as the world logs it, .045. The form is sunk in favour of
  the null if C0's 95% upper bound is below the decision point; the null is sunk if the lower bound is above it.
- Against the ten-day state, on E, once C0 is above its decision point. Decision point .27 for a corrected measure, .21
  for the guess share. The form is sunk in favour of the ten-day state if E's upper bound is below it; the ten-day
  state is sunk if E's lower bound is above it. E is a ratio of two correlations of the same measure, so an error that
  is independent between sittings cancels in it.

**What is already known, and it leans to the null.** The record's source for the daily noise (Martin, Mansour &
Malmberg 2020, Table 2, as quoted in the record; not re-read here) splits self-reported persistence into lesson .34,
day .01, week .01 and student .69. On those numbers two lessons on one day share `(.01 + .01) / (.34 + .01 + .01) =
.056` of their within-student variance: a C0 of .06, against the form's .37 and the null's .03. The lesson share there
includes the measure's error. For the corrected C0 to reach the decision point of .20 the true lesson variance would
have to be .08, so 76% of the reported .34 would have to be error; to reach the form's .37, 90%. The earlier review of
this source said the same in words: "almost nothing at the day level, which agrees with a term drawn per occasion and
no extra day term".

**The record's suggested signature does not separate anything.** "A lesson-level share of effort variance outside the
sourced 17 to 41%" is met by the form (.29) and by the null (.37): both are inside. What differs between them, and from
the source, is the share common to a day's lessons: .16 to .17 in the form, .01 in the null, .02 in the source as quoted.

**The registered day-carry statistic does not separate them either.** The fitting row that reads "the effort-state
mechanism's day state" (item-centred accuracy on successive practice days) gave .20, .17 and .21 on the form, .19, .22
and .19 on the null and .19, .22 and .17 on the ten-day state. It reads learning trends and level shifts, as its own
definition warns, and the state is invisible in it. In tau itself the same subject a day later correlates .28 to .29
on the form, .18 on the null (helplessness, identity and value move slowly within a learner) and .43 to .44 on the
ten-day state, so the day state is there to be seen; the accuracy-based statistic does not see it.

**Uninformative if** the index cannot tell low effort from fast competent answers (in the world, of answers under 3
seconds only .18 to .21 are disengaged guesses; .53 to .55 are ordinary answers, and an index built on that flag has a
C0 of .012 to .015 against the null's .003 to .007); the subjects are taught by one teacher in one block (a shared
lesson, not a shared day); or fewer than two subjects are logged per learner and day. No public log with two subjects
per learner and day and response times is known to the writer; experience-sampling studies report the variance split
directly.

### S2. Against "no rapid rule": after a disengaged guess, does the learner come back?

Under the floor alone, a learner whose effort is under -1.8 stays under it for the rest of that sitting, because the
sitting shares one draw and effort only falls with each attempt. So disengaged guesses come in runs that end the
sitting. The rapid-guess rule is drawn afresh on every attempt, so its guesses are scattered.

**Observable.** Within a sitting (one learner, subject and day), among disengaged guesses that are not the last answer:
the share followed by an engaged answer.

**Predictions** (`rapid`, three seeds, 32,000 to 59,000 such guesses each).
- Form: .33, .37 and .36 are followed by an engaged answer.
- No rapid rule: .046, .044 and .047. One draw alone would give 0; the writer did not trace the remainder (a second
  draw of effort for the same subject on the same day would give it).
- The overall rate of disengaged guesses also differs (.031 to .037 against .021 to .026), but any change to the floor
  moves that, so it is not used.

**Sink rule.** Decision point .19, midway between .33 and .047. The form is sunk in favour of "no rapid rule" if the
share's 95% upper bound is below .19; "no rapid rule" is sunk if the lower bound is above .19. Both sizes are for a
flag that marks disengaged guesses without error. A flag that also marks fast competent answers raises the share under
both accounts, so the test needs a flag validated against accuracy at chance.

**The record's two starting points here do not separate the form from this null.**
- "Rapid guesses above chance accuracy" is true to the code (chance on multiple choice, 0 otherwise, item 5 aside), but
  the null keeps the same scoring, so it tests the scoring of a guess, not the effort mechanism.
- The rate of disengaged guesses by the judged chance of success looks like the rule's own signature and is not. The
  rate falls from .27 to .30 at judged below .2 to .014 to .016 above .8 with the rule (a ratio of 19 to 20), and from
  .19 to .22 to .007 to .010 without it (21 to 27). Low effort lowers the chance of success through `ZETA x tau`, so the floor alone makes
  guesses pile up where the judged chance is low.

**Uninformative if** guesses are flagged by response time on items that competent learners also answer fast, or
sittings are too short to have an answer after a guess.

### S3. Against "no stamina" and per-learner fatigue: the fall along a test

**Predictions** (`closed`, and one 40-item test in `effort`).
- Form: effort falls `STAMINA / 10 = .02` per item, so the response logit falls `.4 x .02 x 39 = .31` from the first
  item to the last. In the world the score on the first ten items was .487 and on the last ten .449 (no stamina: .472
  and .466, the gap being chance in the items drawn). The share of items under the floor rises along the test, and far
  more for learners who think the test unimportant: at the mean belief from .0001 to .009, one SD below from .001 to
  .046, two SDs below from .010 to .155.
- No stamina: no fall.
- Per-learner fatigue: the fall differs between learners beyond what the importance belief explains, and (as a trait)
  goes together across subjects. The record gives the sizes known in advance from the rival's construction: the partial
  cross-subject correlation of the slopes is +0.217 for a trait against +0.011 on the base.

**Sink rules.**
- Against no stamina: the logit fall from first to last place, decision point .16 (half of .31). The form is sunk in
  favour of no stamina if the fall's interval contains 0 and its upper bound is below .16; no stamina is sunk if the
  lower bound is above .16.
- Against per-learner fatigue: the partial cross-subject correlation of position slopes, read as latent parameters as
  the record requires, decision point .11 (midway between +0.011 and +0.217). The form is sunk in favour of the trait
  rival if the lower bound is above .11; the rival is sunk if the upper bound is below .11.

**Not checked here:** STAMINA's own sources (the record's K50) were not read, and the world test was one form on one
seed. This signature is about test effort only, which shares no term with the day state (section 1, item 3).

## 4. Conditions (proposed for `certainty.conditions`)

- **assessment_support:** for practice: response times and first answers in a tutoring log, or lesson-by-lesson
  self-reports of effort (experience sampling). For tests: low-stakes tests with item positions and response times.
- **performance_regime:** daily practice in several subjects; low-stakes test sittings. The two do not share a state in
  the code, so a result in one says nothing about the other.
- **measurement_assumptions:** tau is latent. A disengaged guess is seen only through a response-time flag, which also
  catches fast competent answers; self-reported effort carries occasion-level error. Sizes for a "corrected" measure
  assume its reliability at the level of one sitting is known.
- **temporal_scope:** within a sitting (the fall per attempt), across a day's subjects, day to day (carry .21) and
  weeks (the episode, half-life 8 weeks).
- **population_context:** the sources are secondary-school students (experience sampling) and low-stakes test takers of
  school age in several countries; the world's learners are about 9 to 10.
- **claim_support:** performance claims about practice answers and low-stakes test scores. No state claim.

## 5. Verdict

A null and five rivals are named with switches; S1 to S3 each give an observable, each account's sign and size, a
threshold fixed here and what would make the test uninformative. No data are claimed. Three things a reviewer should
weigh. The record's quoted source already reads against a shared day state (S1). Two of the record's three suggested
starting points do not separate the mechanism from its null. And the rivals listed as "not treated here" have no
signature of this kind.
