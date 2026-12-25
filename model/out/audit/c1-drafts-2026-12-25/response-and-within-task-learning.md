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
| failure teaches as much or more | the record's process rival: an attempt is steps and repairs, and "a failed attempt can teach more than a fluent success" | no step model exists; on the outcome of an attempt it predicts what FAIL_LEARN at or above about .9 gives | **none**: withdrawn (S2, last part) |
| task-specific combination | each task has its own rule, from min (every step essential) to mean or max (alternatives) | not built | **none**: withdrawn (section 4) |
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
