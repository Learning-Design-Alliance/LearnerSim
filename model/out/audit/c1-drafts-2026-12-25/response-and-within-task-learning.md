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
| failure teaches as much or more | the record's process rival: an attempt is steps and repairs, and "a failed attempt can teach more than a fluent success" | no step model exists | **none** in sections 3 to 7; S6 in section 8 (S4 there tests the failure weight) |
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

**After the reviews of 3fdd798: S2 is claimed at the default RE_C and rapid-guess constants only.** On seed 8 the
form read -.485 at RE_C .5 with RG0 -2 and RG_K 8, past the line; on seed 9 errorless read -.42 at RE_C 2, on the
form's side. So the sentences in this section that say the two accounts "do not overlap" over the ranges, and the
ranges "-.41 to -.10" and "-.69 to -.47", are withdrawn. At the defaults the rule held on every seed run by anyone
(form -.21 to -.33, errorless -.51 to -.72, seeds 0, 1, 5, 8 and 9). A failing arm 12 logits harder separates better
(errorless -.67 to -.78, form -.29 to -.41) but has not been run over the ranges and is not the rule.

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
written down. Seeds 5 and 6 were named before that and run once afterwards. After two reviews of that commit
(3fdd798; recorded at the end of this section) S4 was redesigned: its new line was set on seeds 0 and 5 and
confirmed once on seeds 10 and 11, and `cases-process-observed.json` now holds seeds 10 and 11 (the first design's
seeds 5 and 6 are in commit 3fdd798). S5's line did not move; `cases-blend-observed.json` holds seeds 5 and 6. The
lines are not blind to the model. No data set was opened.

**The rule worked to** (`model/c1_crosscheck.py`, the stricter reading): a falsification signature for each recorded
rival and the null. Missing data and large samples are a later rung's matter and do not block. An ordinary artefact
that puts a true form on the rival's side does. Whether a milder reading applies is not decided here.

### S4. Against a failure weight of .9 or more (a test of the constant, not of the process rival)

**What it is a test of.** Both reviews, and the first most plainly: a failure weight of .9 is a value inside
FAIL_LEARN's own range (.5 to 1.3), so S4 separates two values of a constant. It is kept as that. The process
rival's own signature is S6 below.

**The two accounts as equations.** One engaged constructed-response attempt at a single component, chance of success
p, the answer shown afterwards. Its gain is `K x [success x a(p) + failure x F]`, with
`a(p) = (1 + RE_C (1 - p)) / (1 + RE_C / 2)`. Form: `F = .5`. The other account: `F` at .9 or above.

**Why the first draft's R could not separate them, and what does.** R compared an easy arm with a failing arm, and
the easy arm's gain moves with RE_C. But `a(.5) = 1` whatever RE_C is (`closed`: `P.bonus_at_success_chance_.5_*`).
So an arm held at a success chance of one half gains `K (1 + F) / 2` an engaged attempt, an arm that always fails
gains `K F`, and with the same number of engaged attempts in both

    Q = (failing arm's gain) / (half arm's gain) = 2 F / (1 + F)

which has no RE_C in it: .667 for the form, .947 at F = .9, 1.130 at F = 1.3, 0 for errorless (`closed`).

**Design (revised after the reviews).** Learners in the first weeks of a component, three random arms,
constructed-response items, no hint button, the answer shown after every attempt.
- Every practice item is preceded by one item of an earlier, known component, in every arm.
- Every arm starts with the same two warm-up attempts.
- Then: **fillers only**; **attempts kept near one success in two** (one-up one-down staircase, a logit a step);
  **attempts on items too hard to solve** (12 logits harder).
- **The two practice arms go on until each learner has ten engaged attempts** (attempts the log does not flag as
  disengaged or gamed), to at most forty. The arms are then equal in engaged attempts by design. Nothing is divided
  afterwards.
- Check: fresh items of the component, unaided. A gain is an arm's check logit minus the fillers-only arm's.
  `Q = failing arm's gain / half arm's gain`.

**Why the fillers: what the two reviewers' disagreement turned out to be.** At a failing-arm engaged share near .38
the first design read Q = .85 for the form on seed 8 (first review) and 1.10, 1.15 and 1.16 on seeds 5, 6 and 9
(this file and the second review). The cause was traced on seeds 5 and 8 (errorless world, so that almost nothing is
learned from the failing arm). On seed 5 the failing arm's check rose by .053 logits against .011 on latent ability.
Putting each changed state back in turn, only one removed the excess: the commonality state (`d2_r`, the IL_D2 rule
on the base). A run of attempts on one component raises it at every attempt, engaged or not, right or wrong, and the
check adds `D2_B x d2_r x` the component's dissimilarity to its neighbours. That dissimilarity is drawn per world: on
seed 8 it is near 0 for component 1 (check gain .010, latent .009), on seed 5 it is not. So the first design's arms
shared a gain that did not scale with engaged attempts, and dividing by the engaged share inflated it. The second
review's diagnosis ("the correction is wrong in kind") is right; the first review's seed happened not to show it.
With a filler between practice items there is no run and the state does not move. The warm-up remains for the
memory mechanism's restoration (section 1, item 6), which was not separately traced.

**Predictions** (`process_obs`; about 1,000 learners below half their limit. On seeds 10 and 11 at the default
rapid-guess constants: half arm's success among engaged attempts .50 to .54, failing arm's .02 to .04; engaged share
.60 to .66 in the half arm and .53 to .56 in the failing arm; 14 to 15 attempts a learner in the half arm and 16 to
17 in the failing arm, up to 29 at the most rapid guessing). The first two columns set the line; the last two were run once afterwards.

| | Q, seed 0 | seed 5 | **seed 10** | **seed 11** |
|---|---|---|---|---|
| form, RE_C .5 | .71 | .72 | .72 | .72 |
| **form, RE_C 1** | .75 | .75 | **.74** | **.75** |
| form, RE_C 2 | .79 | .80 | .80 | .80 |
| failure weight .9, RE_C .5 | .98 | .99 | .99 | .99 |
| failure weight .9, RE_C 1 | 1.03 | 1.03 | 1.03 | 1.04 |
| failure weight .9, RE_C 2 | 1.09 | 1.07 | 1.06 | 1.08 |
| failure weight 1.3 | 1.21 | 1.20 | 1.20 | 1.20 |
| errorless | .07 | .07 | .07 | .07 |

Over the failing arm's engaged share, at the two cases nearest each other (form with RE_C 2 / weight .9 with RE_C
.5), by rapid-guess constants:

| RG0, RG_K | failing arm's engaged share | share of its learners reaching ten engaged | Q form / weight .9, seeds 0, 5 | **seeds 10, 11** |
|---|---|---|---|---|
| -4.5, 4 | .60 to .61 | .87 to .88 | not run | **.79, .80 / .99, 1.00** |
| -3, 4 (default) | .53 to .60 | .85 to .90 | .79, .80 / .98, .99 | **.80, .80 / .99, .99** |
| -2.5, 4 | .50 to .56 | .84 to .89 | .80, .80 / .98, .99 | **.79, .80 / .98, .99** |
| -2, 4 | .45 to .49 | .82 to .87 | .80, .79 / .98, .99 | **.78, .79 / .97, .99** |
| -2.5, 6 | .43 to .48 | .82 to .87 | .79, .79 / .97, .98 | **.78, .79 / .97, .98** |
| -2, 8 (most in range) | .29 to .32 | .68 to .74 | .74, .75 / .93, .93 | **.73, .73 / .92, .93** |

Q on the check now equals Q on latent ability to within .03 in every case, and errorless reads .07 on both. Q still
moves with RE_C by .08, because the chance that enters the bonus is the chance before a misconception error or a
confusion is applied and so is spread away from the observed one half (`closed`:
`P.Q_with_success_.03_and_variance_.08_over_RE_C`). Engaged shares above .61 could not be made: with fillers the
world's gaming and disengagement keep the failing arm near .6 even with rapid guessing almost off.

**Sink rule.** Decision point **Q = .89**, set on seeds 0 and 5: midway between the form's highest value (.80) and
the other account's lowest at engaged shares of .43 and more (.97), rounded up.
- The form is sunk in favour of a failure weight of .9 or more if Q's 95% lower bound is above .89.
- A failure weight of .9 or more is sunk if Q's upper bound is below .89.
- On seeds 10 and 11 every form case is below the line (highest .80) and every .9 case above it (lowest .92, at the
  engaged share of .29; .97 at .43 and above).
- **Read only if** at least four in five of the failing arm's learners reach ten engaged attempts and its success
  rate is under .1. Below that the sides still held in the world (.73 against .92), with a margin of .03.

**Reach.** `se(Q) = sqrt(.7 (1 + Q^2 + (1 - Q)^2) / n) / gain_half`, with the .7 of section 3 and a half-arm gain
of .23: `4.9 / sqrt(n)`. Each account sits .08 to .09 from the line: 2.8 standard errors need **about 30,000
learners an arm** (`closed`). That is a later rung's matter under the rule above; it is stated so that nobody
plans this as a classroom study.

**Plain artefacts.**
- *The failing arm tries less on the check.* The world cannot make this. In closed form, rapid guesses on 1% of the
  failing arm's check items lower Q by .06 and on 3% by .19 (`closed`), so a true .9 would read as the form at
  about 1.5%. The check's rapid-guess share must be reported by arm and must not differ by more than half a point,
  or flagged items are dropped in every arm.
- *Unequal engagement in practice*: removed by design within the stated limit.
- *A run of one component's items*: removed by the fillers. Without them the form read as high as 1.16.
- *A gain common to both arms* (retest, regression to the mean, the first attempt of a sitting): in the reference
  arm too.

**Doubts a reader should hold** (second review). Ten or more unsolvable items in a row are what rapid-guess research
is about: real learners may disengage more than the world's, and the reading condition may often not be met. An
item "12 logits harder of the same component" is hard to show to be an item of that component. The arms are the
same learners copied, not random thirds, so the seeds show no arm-sampling noise.

### S6. Against the process rival itself: repairs inside a failed attempt (added after the reviews; reworked after the final reviews)

**The record's prediction.** "Step-level logs: learning after failed attempts with many repairs exceeds learning
after failed attempts without; final correctness predicts later performance less than the step trajectory does."

**What the form says, from the code as it is.** Steps and repairs are not in the model. Two of its lines apply.
- A multi-step task is a composite item. Its gain does not depend on the outcome: the factor that is the bonus
  after a recalled success and FAIL_LEARN after a failure is applied to single-component items only, and is 1 for a
  composite (`attempt()` in world.py). So a failed composite task teaches what a solved one does, whatever happened
  inside it. The first version's "K x F" for a failed multi-step task was wrong, and so was its .19 (first reviewer).
- One try at one step is an ordinary attempt at a single-component item: gain `K x a(p)` after a success and
  `K x F` after a failure, with the answer shown.

**Design.** Multi-step constructed-response tasks on a platform that logs steps. After each failed task, at random:
- **repair**: the first wrong step is flagged and the learner tries that step again, then the answer is shown;
- **matched step**: the learner tries the same kind of step in a like item (same component, a second try of equal
  standing), then the answers are shown.
Both arms therefore make the same number of task attempts and of step attempts on the same component, with the
answer shown after each. Observable: fresh-item check of the component, repair arm minus matched-step arm, in
logits, over ten failed tasks.

**Predictions.**
- Form: the task attempts teach the same in both arms (outcome-free). The step attempts differ only through their
  success rates `s`: the difference is `10 K (E[a] - F) (s_repair - s_matched)`. With the like items chosen so that
  the two arms' step success rates are within .05 of each other, the form's value is **0, within .02 logits** over
  RE_C's range (`closed`: 10 K = .38 logits from the world's ten-failure gain of .19 at F = .5; `a - F` is at most
  1 at RE_C 2). The form has no other term in which a retry of the same step and a try at a like step differ.
- Process rival: **positive**. A repair teaches something a fresh step does not. The record gives no size. If a
  repair is worth one more failed step with feedback as the form counts it, the difference is `10 K F` = +.19
  logits; that size is this writer's assumption and not the record's.

**Sink rule.** The form is sunk in favour of the process rival if the difference's 95% lower bound is above **.02**
(the form's largest value under the reading condition). The rival, at the assumed size or more, is sunk if the
upper bound is below .09. **Read only if** the two arms' step success rates are within .05; they are reported.
About 1,700 learners an arm for an interval of half-width .06 (section 3's formula).

**Not run.** The world has no steps and cannot make the rival; a retry and a like-item try are the same call in it.
The form's value is read off its gain line, which is what the rule asks; nothing here is a simulator result.

**What would spoil it.** A retry of the very step just failed is easier or harder than a like step for reasons
outside the form (the flag is a hint; the learner is discouraged): that moves `s_repair`, which the reading
condition bounds, but a flag that teaches by itself would read as the rival. Repairs that happen without being
assigned go with ability and effort: the record's observational version is not a test without the random
assignment. The record's second clause (the step trajectory predicts beyond final correctness) has no size and no
line is set on it.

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

**After the reviews: the form's own value, and what the line leaves.** On the reviewers' seeds the form read .04
(seed 8) and .044 (seed 9), not this file's .01 to .03; with task difficulties planted from -2 to +2 logits it read
.052 (second review). By the script's own error variance .044 is spread the form makes, not noise. The rivals read
.09 and .29 (seed 8) and .117 and .242 (seed 9). So over five seeds the form is **.01 to .05** and the smaller rival
**.09 to .14**: the line at .07 leaves about .02 on either side, not the .04 to .07 the table above suggests. The
rule is for **ten tasks**; an SD over fewer is too loose. The line is not moved.

**After the final reviews: S5 does not stand as written.** The first reviewer showed that training which carries
over to task j by a factor of its own, **independent in the two arms** (SD .2, one rule for all), reaches the line
with uncorrelated gains, so the condition "the two gains do not rise and fall together" lets it through. The cure
asked for was a clearly negative correlation of the two arms' task gains (below -.63 is the 5% two-sided point for
ten tasks). Run (`blend_obs`, seeds 5 and 6, 4,000 draws of the factors on each world):

| | H | correlation of the two arms' gains over tasks | independent transfer SD .2 planted: share of draws with H over .07 | ... and correlation below -.63 |
|---|---|---|---|---|
| form | .01 / .03 | +.80 / +.73 | .64 / .77 | **.000 / .001** |
| rival: 2 of 10 tasks min | .29 / .26 | **-.49 / -.27** | | |
| rival: weights spread, SD .21 | .14 / .14 | **+.04 / -.04** | | |

So with the condition the artefact no longer passes (1 draw in 1,000 or fewer). **But a true task-specific rule
does not meet the condition either**: its gains correlate -.49 to +.04, not below -.63, because the tasks' own
difficulty and discrimination move both arms' gains together (+.73 to +.80 under the form) and the rule only
partly undoes that. Without the condition independent transfer passes as the rival in two draws of three; with it
a true rival is unreadable. **The task-specific rule has no sound signature here.** H stays a description: under
the form it is .01 to .05.

**Plain artefacts.**
- *Training that transfers unequally across tasks*: see above; not separated.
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

- Process rival: S6, reworked so that the form's value follows from its own gain line. Not yet seen by a reviewer.
- Task-specific rule: **no sound signature** (S5 fails against independent transfer, and its cure hides a true
  rival).
- S4 tests the failure weight, a constant's value. S2 is claimed at the default constants only.
- The mechanism stays at C0. The rung is not moved.

### Record of the two reviews of commit 3fdd798 (25 Dec 2026) and what changed

Both said REVISE.

| point | review | what was done |
|---|---|---|
| S4: dividing by the engaged share inflates Q; the form crosses the line between shares of .72 and .60 | B | engaged attempts are equalised by design (each arm runs to ten engaged attempts); nothing is divided; run over failing-arm shares from .29 to .61; new line .89 set on seeds 0 and 5, confirmed on 10 and 11 |
| S4: Q near a share of .38 was .85 on one seed and 1.10 to 1.16 on three others | A and B disagree | traced to the commonality state built by a run of one component's items, whose weight is drawn per world; fillers added to every arm |
| S4: a failure weight of .9 is a constant's value, not the process rival | A | said; S4 kept as a test of the constant; S6 written from the record's step-level prediction |
| S4: a real failing arm may not stay engaged; "12 logits harder" is not a plain observable; arms are copies | B | stated as doubts under S4 |
| S2: the form reads -.485 at RE_C .5 with the most rapid guessing (seed 8); errorless reads -.42 at RE_C 2 (seed 9) | A, B | S2 is claimed at the defaults only; the range sentences are withdrawn (section 3) |
| S5: unequal transfer across tasks gives about .07 with one rule | A | added as a reading condition, with the check that tells it from a rule |
| S5: the form reads .04 to .05, not .01 to .03; state the number of tasks | A, B | restated; ten tasks named in the rule; line not moved |

**Where this revision does not follow a review.** The second review asked for S4 to be rerun "between shares of .4
and .8". With fillers in place the world's failing arm cannot be made more engaged than .61, so .29 to .61 is what
was run. The second review also proposed the 12-logit arm as S2's rule; it was not run over the ranges here, so S2
is narrowed instead.
### Independent check of the signatures that stand (seed 5, not used before)

`response_obs` on seed 5. S1: the easy arm's gain was +.29 (+.33 at RE_C .5, +.24 at RE_C 2), line .12. S2: the form
read -.24 at the defaults and between -.36 and -.07 over the ranges and corners run; errorless read -.59 and between
-.64 and -.49; line -.44. Both hold. The nearest cases were .09 (form) and .05 (errorless) from the line.

### Final reviews of commit f1d4021 (25 Dec 2026)

Both: not met for this mechanism. The first reviewer confirmed the commonality-state account of S4 (with the term
off in the check, the form's Q on seed 5 falls from 1.10 to .83). Asked for: S6's control arm to make a matched
step attempt and the form's value to follow from the code (done above; needs a reviewer's yes); S5 to require a
clearly negative correlation (done, and it shows S5 does not separate: recorded as unsigned).
