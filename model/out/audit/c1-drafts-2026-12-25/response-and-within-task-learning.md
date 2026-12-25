# C1 draft: response-and-within-task-learning

Drafted 2026-12-25 by claude/unspecified; revised the same day after two independent reviews (section 6). Both
reviews said REVISE. The rung is not moved here.

**Blocker addressed:** "C1: a falsification signature is not written."

**How the sizes were got.** From `world.py` as it stands (functions are named, not line numbers: the line numbers in the
record are out of date). Every size below is printed by `checks/c1_signature_cases.py`: `closed` is arithmetic on the
constants; `response` runs the simulator itself (release base, 1500 learners, seeds 0, 1 and 2) and its output is
`cases-response.json` beside this file; `response_obs` (seeds 0 and 1, `cases-response-observed.json`) reads the same
trial on the check the design names and over the constants' ranges, and every decision line below is taken from it.

**The lines were set after seeing simulator runs.** They are not blind to the model, and the seeds that set them cannot
also show that they work (the first review's seeds 3 and 4 were not used to set them). They are blind to data: no data
set was opened. **They are frozen from this commit**; a data test must state them again on the estimator it will use.

## 1. The claim, as the code makes it

One practice attempt, `attempt()`:

- **Ability.** `ability(level) = 1.6 ln(level / .6)`. For one component the level is its theta. For a composite item
  worked step by step, `elements()` gives `level = .5 min + .5 mean` of its components' thetas; on the chunked route it
  is `mean x proficiency`.
- **Logit.** `eta = ability - item difficulty + item memory + learner-by-item term + ZETA x tau - GAMMA_R x overload
  + ASSIST_ETA x assisted + hint boost + ATT_ETA0`, with ZETA .4, GAMMA_R .7 and ATT_ETA0 3.40.
- **Answer.** For one component: `q = notice x [kn (1 - SLIP) + (1 - kn) logistic(eta)]`, kn the chance of the known
  state (`known()`), SLIP .05. For a composite kn is 0. Other mechanisms then act: guessing and recognition on multiple
  choice, a disengaged guess, a confusion, a misconception, an answer handed over.
- **Gain.** `gain = G_PRACTICE x rate x sigmoid(1.5 + tau) x exp(-GAMMA_L x overload) x gen x retrieved`, and 0 on a
  disengaged, gamed or copied attempt. One component: `theta += gain x max(0, 1 - theta / limit)`, halved when assisted.
  A composite: each of its components gets `.7 x gain x max(0, 1 - theta / limit)`.
- **`retrieved`.** One component: a success through recall gets `(1 + RE_C (1 - p)) / (1 + RE_C / 2)`, which runs from
  4/3 at p = 0 to 2/3 at p = 1 (RE_C 1); a failure, or a multiple-choice success by recognition alone, gets FAIL_LEARN
  .5. A composite: 1, whatever the outcome.
- **`rate`** `= exp(RATE_B x b + engagement episode)`: one value per learner, moving with the weekly engagement state.

### Where the record and the code differ

1. **ATT_ETA0.** Every practice attempt's logit carries +3.40. The record's equation does not have it. Tests
   (`test_score()`) do not add it, so the same item is 3.4 logits easier in practice than on a test.
2. **Composites.** The record says a composite's gain is "full". The code gives each component .7 of the gain and makes
   it the same after a success and a failure.
3. **Engagement enters twice.** The engagement episode is in tau (the effort factor) and also in `rate`: a learner .3
   up in engagement learns e^.3 = 1.35 times as fast before the effort factor is counted.
4. **Two listed constants do nothing here.** RATE_V is not read on the base (V8E2 is on, which drops the value term from
   `rate`). ROLE_GAIN_FAIL is not in `attempt()`; it multiplies the restudy gain only, and is 1.
5. **The blend is less conjunctive than its name.** `.5 min + .5 mean` is taken on the level, and ability is its log.
   For two components the weakest one's share of the logit's slope is .75 only when the two are level. At 1, 2 and 3
   logits apart it is .62, .46 and .32, and the item is .31, .77 and 1.39 logits easier than the weakest component alone
   would make it (`closed`: `R.blend_two_components_*`). Overload is separate: each component that is not automated adds
   load, which is a second, additive route by which a weak component costs.
6. **The level also moves by the memory mechanism.** On the base (G9 5) a retrieval restores the fallen labile part of
   the level. The gain line above is what is left once that is out of the way; case (a) in `response` reads the second
   of two back-to-back attempts for that reason, and finds the line as written: where success was likely (p .7 to .9)
   a success gave .68 to .69 of the base gain and a failure .44 to .50 (three seeds; overload takes the rest).

## 2. Rivals and null

| id | account | how it is run | signature here |
|---|---|---|---|
| null | a constant accuracy for each learner: nothing gained from an attempt | not a switch; G_PRACTICE 0 with no lessons is its learning half | S1 |
| errorless | only a success teaches (added here: the simplest rival to the failure weight) | FAIL_LEARN 0 | S2 |
| failure teaches as much or more | the record's process rival: an attempt is steps and repairs, and "a failed attempt can teach more than a fluent success" | no step model exists; on the outcome of an attempt it predicts what FAIL_LEARN at or above about .9 gives | **none** in sections 3 to 7; S4 in section 8 |
| task-specific combination | each task has its own rule, from min (every step essential) to mean or max (alternatives) | not built | **none** in sections 3 to 7; S5 in section 8 |
| common rate | every learner learns at one rate | RATE_COMMON 1 | in the record, not rewritten |
| approaches to learning | conscientiousness scales the rate itself | ATL_GROWTH, ATL_G | in the record, not rewritten |

The last two already carry signatures and results in the record: the learning-rate study read COMMON RATE ADEQUATE on
ASSISTments 2012-13, and the removal batch found the per-learner rate surplus on the held-out graded rows
(`findings.yaml` F-learning-rate, F-greybox). On the evidence in the record the per-learner rate is the weaker account.
Approaches to learning read +0.036 [+0.021, +0.051] against a margin of 0.05: undecided.

## 3. Falsification signatures

Both use one trial. Learners in the first weeks of a component, assigned at random to three arms: **no practice**;
**easy practice** (ten attempts on items made easy); **failing practice** (ten attempts on the same items made so hard
that most attempts fail). The answer is shown after every attempt. Then every arm takes the same check: **fresh items
of the component, unaided, not the practised items**. A gain is an arm's check logit minus the no-practice arm's (not
after minus before: learners chosen on a pretest regress to the mean, and that would add the same amount to both
arms). In the world: maths component 1 on day 60, learners below half their limit (about 1,000 of 1,500), items 3
logits easier or 6 logits harder, the check twenty 40-item forms from `test_score(comps=[k])`.

**Why fresh items.** On the practised items the check carries item memory and the +3.40, and ten attempts raise it by
state that is not the component's level. The second review split that check: .20 to .24 logits of its rise came through
other state, the same in both arms, which pulls any ratio toward 0. Read on the practised items, a true errorless world
gave R of -.43 and -.39 (first review) and -.36 (second review, from this draft's first case file). On fresh items the
check gain equals the latent gain to within .03 (easy arm: latent .28 to .30, fresh .28 to .30). The first draft's check
figures (".79 to .87") were on practised items and are withdrawn. The two reviews differ here only in which check they
read; the computed case is in `cases-response-observed.json`.

### S1. Against the null: does practice on a component raise accuracy on it?

**Observable.** Easy arm minus no-practice arm, in the logit of the fresh-item check score.

**Predictions** (`response_obs`, full world, seeds 0 and 1).
- Form: **+.29 and +.30** (the no-practice arm scores .40 on the check on both seeds). Over RE_C's range .5 to 2: +.33 and
  +.33 at .5, +.24 and +.25 at 2. Over the failure weight's range it moves by under .03.
- Null: 0.

**Sink rule.** Decision point **+.12**, half the lowest value the form gave over those ranges.
- The form is sunk in favour of the null if the difference's 95% interval contains 0 and its upper bound is below .12.
- The null is sunk if the lower bound is above .12.

**Reach.** With a 20-item check and a pretest covariate a learner's check logit has a residual variance of about .7
(the second review's figure, taken as given). The arm difference then has a standard error of `sqrt(1.4 / n)`: .04 at
**875 learners an arm**, which puts the null 3 standard errors below the line and the form's default 4 above it.

**What is already known.** The record's source reports a median gain of .09 log odds per opportunity on step data
(Koedinger et al. 2023, as entered in `constants.yaml`; not re-read here). That is the null's sunk outcome, on
observational data. S1 is a weak test: nobody expects the null.

**The record's suggested signature does not do more.** "A gain per opportunity outside the sourced .02 to .12 log odds"
separates the form from the null only. It is also not one number in the form: the gain line gives .13 logits an attempt
at level / limit .2 and .011 at .75 (`closed`), so where it sits depends on where the learners are. The world's own
reading of the slope per opportunity is the job of held-out rows, which are not computed here.

**Uninformative if** the check is at ceiling or floor, the check uses the practised items, the component is already
automated (the room term `1 - theta / limit` is near 0), or practice comes without the answer.

### S2. Against errorless: does practice that mostly fails still teach?

**Observable.** `R = (failing arm's gain) / (easy arm's gain) - 1`, both gains against the no-practice arm on the
fresh-item check.

**Predictions** (`response_obs`; the easy arm succeeds on .80 of attempts, the failing arm on .33 to .40).

| setting | errorless (weight 0) | **form (.5)** | weight .9 | weight 1.3 |
|---|---|---|---|---|
| full world, defaults, seeds 0 / 1 | -.57 / -.64 | **-.26 / -.28** | -.06 / -.04 | +.13 / +.18 |
| the same on latent ability | -.64 / -.73 | -.29 / -.31 | -.07 / -.04 | +.11 / +.18 |
| full world, RE_C .5 | -.63 / -.68 | -.35 / -.35 | -.16 / -.13 | |
| full world, RE_C 2 | -.48 / -.56 | -.12 / -.15 | +.10 / +.13 | |
| full world, RG0 -2 and RG_K 8 (most rapid guessing in range) | -.60 / -.66 | -.33 / -.32 | -.15 / -.09 | |
| full world, RE_C .5 with RG0 -2 and RG_K 8 | -.64 / -.69 | -.41 / -.39 | | |
| full world, RE_C 2 with RG0 -5.5 and RG_K 2 | -.47 / -.56 | -.10 / -.12 | | |
| clean (no help, no rapid guessing, effort fixed), defaults | -.58 / -.68 | -.09 / -.13 | +.24 / +.21 | +.51 / +.50 |
| clean, RE_C .5 | -.64 / -.72 | -.19 / -.23 | +.10 / +.08 | |
| clean, RE_C 2 | -.48 / -.60 | +.10 / +.04 | +.48 / +.42 | |

Over the ranges of RE_C and the rapid-guess constants, one at a time and at the two corners that bring the accounts
nearest, the form lies between -.41 and -.10 and errorless between -.69 and -.47 in the full world. They do not
overlap, but at those corners they are .06 apart. The closed form says
why errorless stays low: its failing arm learns only from its successes, so R is near `s_failing x bonus / (s_easy x
bonus) - 1` whatever the other constants are (`closed`: clean, at the world's success rates, errorless -.44 to -.24
and the form -.12 to +.14 over RE_C).

**Sink rule.** Decision point **-.44**, midway between the lowest value the form gave over the ranges (-.41) and the
highest errorless gave (-.47), both on seed 0.
- The form is sunk in favour of errorless if R's 95% upper bound is below -.44.
- Errorless is sunk if R's lower bound is above -.44.
- The rule is read on the full design. It needs the failing arm to succeed on under half of its attempts and the arms
  to differ in rapid guessing by no more than the world's do; a study must report the share of failing-arm attempts
  flagged as rapid guesses or hinted. If 40% of them teach nothing for such reasons, where the world has about 22%,
  a failure weight of .9 would read as the form does (second review; `(1 - g)(1 + R clean) - 1`), and the form would
  read near the line.

**Reach.** With three arms of n learners and the .7 above, `se(R) = sqrt(.7 (1 + (1 + R)^2 + R^2) / n) / gain_easy`,
which is `3.7 / sqrt(n)` at R = -.27 and an easy gain of .29. At the defaults the form sits .17 from the line and
errorless .16: 2.8 standard errors need **about 4,200 learners an arm, 12,600 in all**. At the corners of the ranges
each account is .03 from the line, which no sample in reach resolves (about 100,000 an arm). So the rule holds over the
ranges in expectation and is a usable test only near the default constants. This is a platform experiment, not a
classroom study. A failing arm 12 logits harder separates more at the defaults (errorless -.78 and -.74, the form
-.41 and -.34), but was not run over the ranges and is not the rule.

**What S2 does not test, and what is withdrawn.**
- **The rule against "failure teaches as much or more" is withdrawn.** R moves with RE_C as much as with the failure
  weight: the form with RE_C 2 reads -.12 and -.15, and a failure weight of .9 with RE_C .5 reads -.16 and -.13. Both
  are inside the constants' ranges, so no line on R separates the form from the nearest failure-first value. S2 tests
  FAIL_LEARN and RE_C together. The first draft's lines at -.17 and -.07 held only at RE_C 1.
- A third arm at a middle success rate would in principle fix RE_C, since the bonus bends the gain with the chance of
  success. It was not sized and is not claimed.
- So **the record's process rival has no signature here.** Its own prediction (failures with many repairs teach more
  than failures without) needs step logs, which the world cannot make.

**What is already known about the failure weight.** Its entry in `constants.yaml` reads its sources as "a failure with
feedback is therefore not weaker than a success; the ratio of their gains is about 1" (Kornell, Hays & Bjork 2009,
Exp. 5; Rowland 2014; both as entered there, not re-read here or by either reviewer), with a range of .5 to 1.3 and a
centre of .9. The coded .5 is the edge of that range. The record's suggested signature, "failed recalls learning more
than successes counts against the form", is a result its own source reading expects, and by the paragraph above it
cannot be read off R without knowing RE_C. Both reviews judged this presentation fair.

**Uninformative if** the failing arm does not fail (success above about .5), no answer is shown after a failure (the
code then gives a failure no gain at all), the learners already know the component, the items are multiple choice (a
success by recognition gets the failure weight), the hard arm is hard through load and not through difficulty, or the
check uses the practised items.

## 4. Withdrawn: S3, the spread of the blend weight across items

The first draft set a sink rule on the SD over items of kappa in `level = kappa x min + (1 - kappa) x mean` (form 0,
rival .21 from the record's 21.6% of conjunctive triples, line .10), and said its floor had not been run. The first
review ran it: kappa fitted to the form's own noiseless composite logit, overload left in as S3's model had it, gave a
mean of .48 and an **SD of .32** on day 60, and 1.0 for every taught composite on day 180; with overload taken out the
fit returned .5 with SD 0. So with the form true the statistic can be three times the line and above the rival's
value. The second review adds that one item's kappa has a standard error near .2 at about 700 answers an item, the
size of the rival's whole predicted SD, and that item discrimination and error in the estimated levels also make
spread.

**S3 carries no sink rule and is not counted.** The task-specific rival keeps the prediction the record gives it and
has no signature. Before one is written, an estimator with a load term must return .5 with an SD under .05 on a world
with one rule, overload on and levels estimated from answers.

## 5. Conditions (proposed for `certainty.conditions`)

- **assessment_support:** correct or incorrect first answers to short constructed-response and multiple-choice maths
  items, each tagged with its components (the additive and performance factor models' data: Cen et al. 2008; Pavlik et
  al. 2009; Koedinger et al. 2023). No source supports the blend for a named kind of task.
- **performance_regime:** practice with the answer shown after each attempt, alone or with hints. A test sitting uses
  the same ability and blend without the +3.40 and without learning.
- **measurement_assumptions:** theta, the limit and tau are latent; the level is read only through answers. Knowledge,
  difficulty and state are assumed to share one logit scale. A gain per attempt is read as a difference between random
  arms on fresh items, never from the outcome of an attempt, because a success also marks an abler learner.
- **temporal_scope:** one attempt, and tens of attempts within days. Retention is the memory mechanisms'.
- **population_context:** the sources are school and college learners on tutoring systems, mostly US, grades 4 to 12.
  The world's learners are about 9 to 10.
- **claim_support:** performance claims (it makes every response). No state claim. Nothing here supports the size of
  FAIL_LEARN, RE_C, the blend weight or the 1.6.

## 6. Record of the two reviews (25 Dec 2026) and what changed

Both reviews: REVISE. Neither found a misstatement of the code.

| point | review | what was done |
|---|---|---|
| sizes were on latent ability, the design observes a check score | both | every line now comes from `response_obs`, on fresh items, against a no-practice arm |
| the script's check used the practised items | 1 (and 2's table, read on that check) | fresh-item check; practised items named as uninformative; old check figures withdrawn |
| gains as after minus before bring regression to the mean | 2 | gains are against the no-practice arm |
| S2 depends on RE_C and on rapid guessing | 2 | run over both ranges; the rule against errorless holds over them; the rule against failure-first is withdrawn |
| S2 has no sample size | 2 | given: about 4,200 an arm at the defaults; out of reach at the corners of the ranges |
| S3 fails its own floor | both | withdrawn |
| S1: give the size on the check, add a check a day later | 2 | size given on fresh items. The later check is not added: its reason was the rise through other state, which the fresh-item check does not show (fresh gain = latent gain within .03) |

**Where this revision disagrees with a review, with the computed case.** The second review estimated that RG_K 8 with
RG0 -2 would take the form's R "to about -.46 and below -.6". Run in the world it is -.33 and -.32: the failing arm's judged chance is not low enough for long enough. With RE_C
at .5 as well it is -.41 and -.39, which is why the line moved from the first draft's -.48 to -.44 and why the reach
at the corners is stated as out of range.

## 7. Verdict

- **S1 stands** against the null.
- **S2 stands against errorless**, a rival this draft added: over the ranges in expectation, at a reachable sample
  only near the default constants.
- **Against the record's process rival and its task-specific rival there is no sound signature.** S2's second rule and
  S3 are withdrawn.
- So the mechanism has a null, rivals and conditions, and signatures against two of the four accounts that need one
  here. Whether that meets C1 is the lead's and the reviewers' call; the writer's reading is that it does not yet,
  for the two rivals named in the record.

No data are claimed.

## 8. Second wave (25 Dec, later): designs for the two rivals section 7 left open

Written by a second writer who had not seen the first draft being made. Nothing above is changed except two pointers
to this section. Sizes: `closed` (names beginning `P.` and `B.`), and the world parts `process_obs` and `blend_obs`
(`cases-process-observed.json`, `cases-blend-observed.json`).

**How the lines were set.** Each design was first worked in closed form, then tried on seed 0, and its line was
written down. Seeds 5 and 6 were named before that and run once afterwards; the two case files hold those two seeds
only. The lines are not blind to the model. No data set was opened.

### S4. Against "a failure teaches as much as a success or more"

**The two accounts as equations.** One engaged constructed-response attempt at a single component, chance of success
p, the answer shown afterwards. Its gain is `K x [success x a(p) + failure x F]`.
- Form: `F = .5` and `a(p) = (1 + RE_C (1 - p)) / (1 + RE_C / 2)`.
- Rival, read on outcomes: `F` at or above about .9 of what a success gives (the record: "a failed attempt can teach
  more than a fluent success"; `constants.yaml` centres FAIL_LEARN at .9). It makes no claim about `a(p)`.

**Why the first draft's R could not separate them, and what does.** R compared an easy arm with a failing arm, and
the easy arm's gain moves with RE_C. But `a(.5) = 1` whatever RE_C is (`closed`: `P.bonus_at_success_chance_.5_*`).
So an arm held at a success chance of one half gains `K (1 + F) / 2` an attempt, an arm that always fails gains
`K F`, and

    Q = (gain per engaged attempt, failing arm) / (gain per engaged attempt, half arm) = 2 F / (1 + F)

which has no RE_C in it: .667 for the form, .947 at F = .9, 1.130 at F = 1.3, 0 for errorless (`closed`).

**Design.** Learners in the first weeks of a component, three random arms, constructed-response items, no hint button.
Every arm starts with the same two warm-up attempts. Then: **nothing more**; **ten attempts kept near one success in
two** (a one-up one-down staircase: the next item is a logit harder after a success and a logit easier after a
failure); **ten attempts on items too hard to solve** (12 logits harder). The answer is shown after every attempt.
Check: fresh items of the component, unaided, as in section 3. A gain is an arm's check logit minus the warm-up-only
arm's. Each gain is divided by the arm's share of engaged attempts (one minus the share the log flags as disengaged
or gamed), and Q is the ratio of the two.

Two things the first trial of this design showed, both now in it:
- Without the warm-up, each practice arm gained about .05 logits that did not grow with its number of engaged
  attempts (seed 0; errorless then read .27). Section 1, item 6 names a likely cause, the memory mechanism restoring
  the part of the level that had fallen; that was not traced here. In both arms alike, such a gain pulls any ratio
  toward 1. With the warm-up in every arm it is in the reference arm too.
- The items must be constructed response. On the world's mix of formats the "failing" arm still passes .12 to .36 of
  its attempts through recognition on multiple choice, and those successes carry the bonus.

**Predictions** (`process_obs`; about 1,000 learners below half their limit; half arm's success among engaged
attempts .50 to .55, failing arm's .02 to .04; engaged share .84 to .87 and .75 to .77).

| | Q, seed 0 (trial) | Q, seeds 5 / 6 | not divided by the engaged share, 5 / 6 |
|---|---|---|---|
| form, RE_C .5 | .77 | .80 / .82 | .71 / .72 |
| **form, RE_C 1** | .80 | **.83 / .84** | .73 / .75 |
| form, RE_C 2 | .85 | .86 / .87 | .76 / .77 |
| failure weight .9, RE_C .5 | 1.02 | 1.02 / 1.03 | .91 / .92 |
| failure weight .9, RE_C 1 | 1.06 | 1.05 / 1.05 | .93 / .94 |
| failure weight .9, RE_C 2 | 1.11 | 1.09 / 1.09 | .96 / .97 |
| failure weight 1.3 | 1.23 | 1.20 / 1.20 | 1.07 / 1.08 |
| errorless | .22 | .32 / .37 | .28 / .32 |

In the world Q is higher than the closed form and still moves with RE_C (.06 across its range, where R moved by
.25). Two reasons were found. The chance that enters the bonus is the chance before a misconception error or a
confusion is applied, so it is spread well away from the observed one half; with a variance of .08 the closed form
gives .73 to .79 for the form and .99 to 1.05 at .9 (`closed`: `P.Q_with_success_.03_and_variance_.08_over_RE_C`).
And the check gains more than the level does after failures: errorless reads .32 to .37 on the check and .07 on
latent ability. The code corrects a misconception when a wrong answer is followed by the shown answer, which the
check would see; that this is the cause was not traced.

**Sink rule.** Decision point **Q = .93**, set after seed 0 and before seeds 5 and 6: midway between the form's
highest value in the trial (.85, RE_C 2) and the rival's lowest (1.02, RE_C .5), rounded down.
- The form is sunk in favour of "failure teaches as much or more" if Q's 95% lower bound is above .93.
- That rival (at .9 or above) is sunk if Q's upper bound is below .93.
- On seeds 5 and 6 every form case is below the line (highest .87) and every rival case above it (lowest 1.02).

**It is read only if** the failing arm's engaged share is at least .7 and its success rate is under .1. With the
most rapid guessing in range (RG0 -2, RG_K 8) the failing arm is engaged on .37 to .39 of its attempts, and the form
then reads **1.10 and 1.15, the rival's side** (and the rival, not divided by the engaged share, reads .57 and .58,
the form's side). So neither version of Q survives that corner. A study sees its own engaged share, so it can tell.
Shares between .4 and .75 were not run.

**Reach.** `se(Q) = sqrt(.7 (1 + Q^2 + (1 - Q)^2) / n) / gain_half`, with the .7 of section 3 and a half-arm gain of
.27: `4.2 / sqrt(n)`. At the default RE_C the form sits .09 to .10 under the line and the rival .12 over: 2.8
standard errors need **about 16,000 learners an arm**. At the worst corner (form at RE_C 2, .06 under) about 40,000.
A check twice as long halves both. So this is a large platform's experiment. Twenty attempts an arm would raise the
gains and cut the sample; that was not run.

**Plain artefacts.**
- *The failing arm tries less on the check.* The world cannot make this (test effort does not depend on practice). In
  closed form, rapid guesses on 1% of the failing arm's check items lower Q by .06 and on 3% by .19 (`closed`), so a
  true rival would read as the form at about 2%. The check's rapid-guess share must be reported by arm and must not
  differ by more than half a point, or the flagged items dropped in every arm.
- *A gain common to both arms* (retest, regression to the mean): taken out by the reference arm; the warm-up takes out
  the sitting's first-attempt gain.
- *Unequal rapid guessing in practice*: handled by the engaged share within the stated limit, and not beyond it.

**What S4 does not test.** The rival's own step-level claim (among failures, those with more repairs teach more)
needs step logs, which the world cannot make. On attempt outcomes that claim and "F is high" are the same model, so
they are not told apart here. Whether C1 for the process rival is met by a signature against its outcome-level
reading is the maintainers' call. S4 also says nothing about where FAIL_LEARN should sit: the sources in
`constants.yaml` centre it at .9, on the rival's side of the line.

### S5. Against a task-specific combination rule

**The two accounts as equations.** A two-component task j worked step by step by a learner with component levels a
(weaker) and b: `level_j = kappa_j x min(a, b) + (1 - kappa_j) x (a + b) / 2`, ability `1.6 ln(level_j / .6)`.
- Form: `kappa_j = .5` for every task.
- Rival: each task has its own kappa_j (1: every step essential; 0: the mean; the record's 21.6% of triples
  conjunctive). The rival is not in `world.py`. `blend_obs` makes it by recomputing the level of each worked
  composite attempt with the task's kappa_j, leaving the load terms as the form has them.

**Why S3 failed and what is different here.** S3 fitted kappa from answers, and overload leaked into it. S5 fits
nothing. It trains one component by random assignment and reads which tasks benefit. Raising the weaker component by
a fixed amount moves a min task far more than a mean task; raising the stronger one does the reverse. Under one rule
for all tasks the difference between the two arms is the same on every task.

**Design.** A composite of two components that are both new to every learner. Three random arms: no practice (for
reporting only); ten attempts on the weaker component alone; ten on the stronger alone. Then all learners answer the
composite's ten tasks, no hints. For task j, `d_j = logit(pass rate, weak-trained arm) - logit(pass rate,
strong-trained arm)`. **H** is the SD of d_j over the tasks after the binomial error variance of the d_j is taken out
(square root of the variance left; negative if none is left). In the world: the maths composite of components 0 and
1 on day 20 (component 0 at .55 to .57 of its limit, component 1 not yet taught, at .11; weaker for every learner),
6,000 answers a task an arm.

**Predictions.**

| | H, seed 0 (trial) | H, seeds 5 / 6 | closed form (response logit, no load) |
|---|---|---|---|
| **form** | .02 | **.01 / .03** | 0 |
| rival: weights spread evenly from .17 to .83 (SD .21) | .14 | .14 / .14 | .21 |
| rival: 2 of 10 tasks min, 8 mean | .32 | .29 / .26 | .40 |

The world's values are about two thirds of the closed form's because pass rates pooled over learners have a flatter
logit than one learner's response, and a few learners answer by the chunked route, which no rule touches.

**Sink rule.** Decision point **H = .07**, half the smaller rival's trial value, set before seeds 5 and 6.
- The form is sunk in favour of a task-specific rule if H's 95% lower bound is above .07.
- A task-specific rule with a spread of weights of SD .21 or more is sunk if H's upper bound is below .07.
- **Read only if** the weak-trained arm gains at least .8 logits on a check of its own component (the world: .91 to
  1.03; the strong-trained arm .19), since H scales with that gain, and only where no learner is near automatic on
  either component.

**Reach.** With 6,000 answers a task an arm the error SD of one d_j is .037 and that of H squared .0007 (`closed`),
against .0049 at the line. About **2,500 answers a task an arm** put the form and the smaller rival 3 standard errors
from the line: 2,500 learners in each of the two trained arms answering each task once. Answers were counted as
independent; in the world each learner gave about four a task.

**Plain artefacts.**
- *Load.* Where the stronger component is near automatic for many learners, load is over capacity on some tasks and
  not on others, and training moves it. Run on day 60 under the form (`blend_obs`, "not to be read"), H was .04, -.03
  and .01 with a mean d of .02 to .04: below the line there, but the gains are a quarter of the design's, so the rule
  does not apply and the case shows only that the form does not make spread by itself.
- *Tasks that differ in discrimination* scale d_j: an SD of .3 in discrimination at the world's mean d of .12 gives
  H = .036 with one rule (`closed`), half the line. A study with a larger mean d must take this out (divide each d_j
  by the task's discrimination, or read the weak arm's share of the two arms' gains).
- *Test effort and per-attempt noise* are the same in both arms for every task and do not make spread.

**Not covered.** Tasks solved by either component alone (a max rule): by the equation the weak arm then gains nothing
and d_j is negative, which adds spread on the rival's side; not run. Composites of three components. The world's
history before day 20 was made under the form in every case. The size of the rival's spread is the reader's guess:
the record gives a share of conjunctive triples, not a distribution of weights.

### What this changes in the verdict

- A design and a statistic now exist against both rivals that section 7 lists as having none: S4 and S5. Each put a
  true form and a true rival on its own side of a line fixed beforehand, on two fresh seeds.
- Both are experiments nobody has run. S4 needs a very large sample and fails where most failing-arm attempts are
  rapid guesses. S5's rival exists only in the check script.
- Whether that meets C1 is still the lead's and the reviewers' call. The rung is not moved.

### Independent check of the signatures that stand (seed 5, not used before)

`response_obs` on seed 5. S1: the easy arm's gain was +.29 (+.33 at RE_C .5, +.24 at RE_C 2), line .12. S2: the form
read -.24 at the defaults and between -.36 and -.07 over the ranges and corners run; errorless read -.59 and between
-.64 and -.49; line -.44. Both hold. The nearest cases were .09 (form) and .05 (errorless) from the line.
