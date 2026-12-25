# C1 draft: response-and-within-task-learning

Drafted 2026-12-25 by claude/unspecified. Not reviewed: C1 needs two independent reviews, and the rung is not moved here.

**Blocker addressed:** "C1: a falsification signature is not written."

**How the sizes were got.** From `world.py` as it stands (functions are named, not line numbers: the line numbers in the
record are out of date). Every size below is printed by `checks/c1_signature_cases.py`: `closed` is arithmetic on the
constants; `response` runs the simulator itself (release base, 1500 learners, seeds 0, 1 and 2) and its output is
`cases-response.json` beside this file. The writer saw those runs before fixing the thresholds, so the thresholds are not
blind to the model. They are blind to data: no data set was opened.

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

| id | account | how it is run |
|---|---|---|
| null | a constant accuracy for each learner: no component structure, so nothing gained from an attempt | not a switch; G_PRACTICE 0 with no lessons is its learning half |
| errorless | only a success teaches (added here: the simplest rival to the failure weight) | FAIL_LEARN 0 |
| failure teaches as much or more | the record's process rival: an attempt is steps and repairs, and "a failed attempt can teach more than a fluent success" | no step model exists; on the outcome of an attempt it predicts what FAIL_LEARN at or above about .9 gives |
| task-specific combination | each task has its own rule, from min (every step essential) to mean or max (alternatives) | not built |
| common rate | every learner learns at one rate | RATE_COMMON 1 |
| approaches to learning | conscientiousness scales the rate itself | ATL_GROWTH, ATL_G |

The last two already carry signatures and results in the record and are not rewritten: the learning-rate study read
COMMON RATE ADEQUATE on ASSISTments 2012-13, and the removal batch found the per-learner rate surplus on the held-out
graded rows (`findings.yaml` F-learning-rate, F-greybox). On the evidence in the record the per-learner rate is the
weaker account. Approaches to learning read +0.036 [+0.021, +0.051] against a margin of 0.05: undecided.

## 3. Falsification signatures

### S1. Against the null: does practice on a component raise accuracy on it?

**Design.** Learners in the first weeks of a component. At random, ten practice attempts on it with the answer shown, or
none. Then a check on fresh items of the component, unaided. Observable: the difference between the arms in the logit of
the check score.

**Predictions.**
- Form: positive. In the full world ten easy attempts raise ability by .29 to .30 logits (three seeds; .35 to .37 with
  help, rapid guessing and effort variation switched off), and the check score from .79, .68 and .79 to .87, .80 and
  .86. The closed form agrees: at level / limit .45 the gain line is .040 logits an attempt (`closed`:
  `R.gain_line_ability_logit_per_attempt_at_level_over_limit_0.45`).
- Null: 0.

**Sink rule.** Decision point .15 logits for ten attempts, half the form's full-world size.
- The form is sunk in favour of the null if the difference's 95% interval contains 0 and its upper bound is below .15.
- The null is sunk if the lower bound is above .15.

**What is already known.** The record's source reports a median gain of .09 log odds per opportunity on step data
(Koedinger et al. 2023, as entered in `constants.yaml`; not re-read here). That is the null's sunk outcome, on
observational data. So S1 is a weak test: nobody expects the null.

**The record's suggested signature does not do more.** "A gain per opportunity outside the sourced .02 to .12 log odds"
separates the form from the null only; every rival above can sit inside that range. It is also not one number in the
form: the gain line gives .13 logits an attempt at level / limit .2 and .011 at .75, so it is outside the range at both
ends (below .02 above level / limit .62, above .12 below .22; `closed`), and where it sits depends on where the learners
are. The world's own reading of the slope per opportunity is the job of held-out rows, which are not computed here.

**Uninformative if** the check is at ceiling, the component is already automated (the room term `1 - theta / limit` is near 0), or practice comes without the answer.

### S2. Against errorless and against failure-first: does practice that mostly fails teach less?

This is the form's own claim about the outcome: with the answer shown, a failure teaches FAIL_LEARN = .5 of the base
gain, a success between 2/3 and 4/3 of it, so at the same p a success teaches 1.33 to 2.67 times as much as a failure.

**Design.** As S1, with two practice arms on the same items, assigned at random. In one every item is made easy; in the
other so hard that most attempts fail. The answer is shown after every attempt in both. Ten attempts, then the same
check. Learners who already know the component are left out (in the world: below half their limit). Observable:
`R = (gain in the failing arm) / (gain in the easy arm) - 1`, the gains being check logit after minus before.

**Predictions.** In the world the easy arm succeeded on .80 to .85 of attempts and the failing arm on .34 to .43 (the
+3.40 and item memory keep it from lower). `response`, three seeds, full world (with help, rapid guessing and effort):

| account | failure weight | R, full world | R, clean | failing minus easy, logits (full world) |
|---|---|---|---|---|
| errorless | 0 | -.64, -.73, -.64 | -.64, -.77, -.68 | -.18 to -.20 |
| **form** | **.5** | **-.29, -.31, -.27** | -.09, -.13, -.11 | **-.08 to -.09** |
| failure as much | .9 | -.07, -.04, .00 | +.22, +.21, +.24 | -.02 to .00 |
| failure more | 1.3 | +.11, +.18, +.25 | +.46, +.46, +.54 | +.04 to +.08 |
| failure more | 1.5 | +.19, +.28, +.35 | +.56, +.57, +.66 | +.06 to +.11 |

The clean column follows from the closed form. With s the chance of success, the expected `retrieved` is
`s x bonus(s) + (1 - s) x FAIL_LEARN`. At s = .9 against s = .1 that is .710 against .577 for the form, R = -.19; for
errorless -.81; at .9, +.25 (`closed`: `R.failing_vs_easy_*`). The world's clean values are smaller in size because its
failing arm still succeeds a third of the time. The full world is lower than the clean one for every account because
hard items also bring more rapid guesses and hint requests, which teach nothing or less: that part belongs to
effort-state and help-seeking, not to this mechanism.

**Sink rules.** Read on R in the full design.
- The form is sunk **in favour of errorless** if R's 95% upper bound is below -.48, midway between the form's -.29 and
  errorless's -.67 (seed means).
- The form is sunk **in favour of failure-first** if R's point estimate is at or above -.07 and its lower bound is above
  -.17. -.07 is the lowest value any failure weight at or above .9 gave; -.17 is midway between -.29 and -.04.
- Errorless is sunk if R's lower bound is above -.48; failure-first if R's upper bound is below -.17.
- Anything else is indeterminate. An interval lying wholly between -.17 and -.07 fits no account here.

**What is already known, and it leans against the form.** The failure weight's own entry in `constants.yaml` reads its
sources as "a failure with feedback is therefore not weaker than a success; the ratio of their gains is about 1"
(Kornell, Hays & Bjork 2009, Exp. 5, test-then-answer .47 against read-only .35; Rowland 2014; both as entered there,
not re-read here), with a range of .5 to 1.3 and a centre of .9. A success equals a failure where FAIL_LEARN equals the
bonus, that is between .67 and 1.33 (`closed`: `R.failure_weight_that_equals_a_success_*`), which is inside that range.
So the record's suggested signature, "failed recalls learning more than successes counts against the form", is a result
its own source reading expects. The coded .5 is the edge of the range; S2 is a test of that value's sign, and the form
with a larger failure weight would pass it. If S2 comes out for failure-first it does not show that the process rival
(steps and repairs) is right: it shows only that the outcome weight is too low. Telling the two apart needs step logs
(the rival's own prediction: failures with many repairs teach more than failures without), which the world cannot make.

**Sizes a study needs.** After ten attempts the form and its nearer rival differ by about .07 to .10 logits on the check
(the last column). In the world's own check that is under .02 of a proportion, because the check scores .78 to .87
after practice. A study needs a check near .5 and a standard error near .02 logits on the arm difference.

**Uninformative if** the failing arm does not fail (success above about .5), no answer is shown after a failure (the code
then gives a failure no gain at all, by the feedback lever), the learners already know the component, the items are
multiple choice (a success by recognition gets the failure weight), or the hard arm is hard through load and not
through difficulty (overload cuts the gain by `exp(-GAMMA_L x overload)` whatever the outcome).

### S3. Against the task-specific rule: do tasks differ in how they combine their components?

**The form's prediction.** One rule for every composite item: kappa = .5 in `level = kappa x min + (1 - kappa) x mean`.
Across items the spread of kappa is 0.

**The rival's prediction.** Items differ. The record's own finding (a separate study, not read here) is that 21.6% of
component triples on XES3G5M behave conjunctively. If those items sit at kappa = 1 and every other item at the form's
.5, the SD of kappa over items is `.5 x sqrt(.216 x .784) = .21`; if the others are spread, more.

**Design.** Items that need two or three components, with each learner's level on each component estimated from
single-component items. A model with one kappa per item against a model with one kappa for all. Observable: the SD of
kappa over items, with its interval.

**Sink rule.** Decision point .10, half the rival's .21.
- The form is sunk in favour of the task-specific rule if the SD's lower bound is above .10.
- The task-specific rule is sunk if the SD's upper bound is below .10.

**Not derived here, and it matters.** The world's composite logit also falls with overload, and load counts each
component that is not automated. An estimator of kappa has to be run on the world first and has to return .5 with no
spread; until that floor passes, a spread found in data may be load, not the rule. The closed form in section 1, item 5,
is for the level term alone. This is the signature the writer trusts least for that reason.

## 4. Conditions (proposed for `certainty.conditions`)

- **assessment_support:** correct or incorrect first answers to short constructed-response and multiple-choice maths
  items, each tagged with its components (the additive and performance factor models' data: Cen et al. 2008; Pavlik et
  al. 2009; Koedinger et al. 2023). No source supports the blend for a named kind of task.
- **performance_regime:** practice with the answer shown after each attempt, alone or with hints. A test sitting uses
  the same ability and blend without the +3.40 and without learning.
- **measurement_assumptions:** theta, the limit and tau are latent; the level is read only through answers. Knowledge,
  difficulty and state are assumed to share one logit scale. A gain per attempt is read as a difference between random
  arms, never from the outcome of an attempt, because a success also marks an abler learner.
- **temporal_scope:** one attempt, and tens of attempts within days. Retention is the memory mechanisms'.
- **population_context:** the sources are school and college learners on tutoring systems, mostly US, grades 4 to 12.
  The world's learners are about 9 to 10.
- **claim_support:** performance claims (it makes every response). No state claim. Nothing here supports the size of
  FAIL_LEARN, RE_C, the blend weight or the 1.6.

## 5. Verdict

Rivals and a null are named; S1 to S3 each give an observable, each account's sign and size, a threshold fixed here and
what would make the test uninformative. No data are claimed. Two things a reviewer should weigh: S2's likely outcome on
the record's own sources is against the coded failure weight, and S3 has no world floor yet.
