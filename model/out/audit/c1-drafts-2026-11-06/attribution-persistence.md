# C1 draft: attribution-persistence (Attribution and persistence after errors)

Drafted 2026-11-06 by claude/unspecified (workflow subagent), for review. Not applied: `mechanisms.yaml`,
`targets.yaml`, `world.py` and the decision log are unchanged. The record's blocker this answers:
`C1: rivals without signatures`. The record's next step also asks for "the mindset-mediator signature".

**Verdict: C1-READY DRAFT, with one limit stated plainly.** Signatures are written against the null and three
rivals. Two of them can be read on data we hold (ASSISTments skill-builder logs): S1, the difficulty of the failed
item, and S2, carry-over to the next day. They test consequences of the form. They do not test the attribution
itself. **No dataset we hold or know of records an attribution next to a logged quit**, so the claim at the centre
of the form, that quitting runs through an ability attribution, cannot be observed directly. The one study that
measured both (Mueller & Dweck 1998) measured a wish to persist, not behaviour, and its close replication found
nothing (Li & Bates 2019). That is a finding about the evidence, not a gap in this draft. The record also names
`mindset-mediator` as a rival, but it **is** the in-world form (below). The real rival is mindset acting directly,
and S4 is written against that.

## Blindness

Written from K4 (read in full), K50 §3 and its pattern table, I2 §2 and §4, the code that states the form
(`world.py` docstring v6b, l.246-257; `attribute` l.2425-2448; `quit_chance` l.2460-2470; the per-day practice
loop l.1940-1960; `effort` l.1532-1543; constants l.570-574), DATASETS.md and the maintainer's dataset index. Target
definitions were read from `targets.yaml` (band, source, estimand, harness text), without the grading clauses.
**No model output for this mechanism was opened**: no file under `out/` holding results, no trace, STATUS table,
score file or ablation log.
**Seen without opening, disclosed:**
- The record in `mechanisms.yaml` carries model-derived fields. These are `performance` (4 of 9 held-out targets
  passing, by name), `influence` (32 targets moved by `no_attribution`) and the AT5 dose note.
- The `discriminating` field of each AT target in `targets.yaml` gives how many of 19 ablations moved it.

I read these because the task said to read the record. No signature, direction or threshold below comes from them.
The sizes marked **(derived from the equation)** are worked by hand from `world.py`'s equation and constants at
stated reference inputs. They are not simulator runs.

## The in-world form being specified

- **Attribution (only after an outcome on the learner's own practice, `free & is_short & behav == 0`).** One cause
  is drawn by a softmax over three causes:
  - ability: AB0 + style + stab + (success: .5 + SSB) - MS_W * mindset, with
    stab = STAB_W (conf - .5) after a success and STAB_W (.5 - conf) after a failure, conf = sigmoid(self-concept);
  - effort or strategy: EF0 + .5 MS_W * mindset + CLIM_W * error climate;
  - external: EX0 -+ SSB + TASK_W (.5 - p), where p is the item's true chance of success.
- **What a failure's cause does.**
  - Ability: self-concept -AB_BETA, performance-avoidance +AB_PAV, `helpless` +HELP_TAU.
  - Effort: `helpless` -EFF_TAU.
  - External: value -EXT_VAL (off under V8E2).
- **Helplessness acts on the next day, not the next attempt.** `effort()` is computed once per day, before the
  session. `helpless` is subtracted from that day's tau and decays by HELP_DECAY = .7 a day. Within a session an
  attribution changes only the quit hazard.
- **Quitting.** After each failed attempt the learner stops that domain for the day with chance
  sigmoid(Q0 + Q_RUN * err_run + Q_AB * [last failure put down to ability] - Q_PI * pi - GOAL_SCALE * Q_MAP * MAP -
  Q_CLIM * error climate). Q_RUN = .5 and Q_AB = 1.0.
- **Mindset enters the world only through `attribute()`.** It is drawn N(0, 1), independent of everything. It moves
  the ability and effort logits and nothing else.
- So the form claims:
  - (i) a failure's cause, not the failure alone, raises quitting at once and lowers the next days' effort;
  - (ii) failures on items that are hard for everyone are blamed on the task, and do less of both;
  - (iii) mindset matters only through (i), so only where there are failures;
  - (iv) the error run raises quitting by itself as well (Q_RUN). Attribution adds to it and does not replace it.

**Reference sizes (derived from the equation).** At style 0, error climate 0, conf .5 and p .5, after a failure the
three logits are -1 - .6 ms, .3 ms and 0.
- P(ability | failure) is .155 at ms = 0, .28 at ms = -1 (fixed) and .08 at ms = +1 (growth).
- With the rest of the quit logit at -3.5 (Q0 plus one error, pi and goals at 0), P(quit | failure) is about .042
  (fixed) against .033 (growth), a ratio of about 1.3.
- One ability-attributed failure lowers the next day's tau by .3, which is .12 logits through ZETA = .4. That is two
  thirds of one DAILY_SD = .45 of tau.

## Rivals and null

| id | mechanism | status |
|---|---|---|
| no_attribution (null) | no attributions. Failures move motivation only through GOAL_FAIL and the self-concept update. Quitting rises with the error run only. | in the record (`null_model`) |
| error-run-quitting | quitting is set by the error run (and expectancy), not by attributions (K50). The cause of a failure adds nothing at equal run. | in the record |
| mindset-mediator | "mindset acts through attributions (K4)". **This is the in-world form, not a rival.** The record's discriminating prediction, "AT4 vanishes given attributions", holds in the world by construction. | in the record; restate it as the form |
| mindset-direct (proposed, replaces the above) | mindset acts on goals, effort beliefs and strategy directly, in success as well as failure (Burnette et al. 2013 list goal-setting paths). Or it acts on nothing (Li & Bates 2019). Either way, not through attributions for failure. | proposed |
| post-error-adjustment (proposed) | after an error, children slow down and the next answer is, at matched difficulty, *more* accurate (K50 RS1, RS2). Errors bring control, not helplessness. | proposed. It bears on the helplessness half of the form |
| diagnostic-expectancy (named, not separated) | a failure lowers expectancy in proportion to how diagnostic it is: failing an easy item says more than failing a hard one. Quitting follows expectancy. | listed because S1 cannot tell it from the form |

## Falsification signatures

### S1. Against error-run-quitting: the difficulty of the failed item (data held)

- **Observable.** In tutor logs, P(stop the session | an error), regressed on the error run, the learner (fixed
  effect or prior attainment) and the failed item's difficulty for the population (share of first attempts correct
  across learners). The statistic is the odds ratio for stopping after an error on an easy item (population p .8 or
  more) against a hard one (.3 or less), at equal error run within learner.
- **The form predicts** more stopping after errors on easy items. TASK_W = 2 moves hard-item failures to the external
  cause. **Size (derived from the equation)**: P(ability | failure) is .20 at p .9 and .10 at p .1. The odds ratio for
  quitting comes out about 1.15 at a quit logit of -3.5. It is a small effect, and it needs a large sample.
- **Error-run-quitting predicts** an odds ratio of 1 at equal run: the cause plays no part.
- **What sinks the form in favour of error-run-quitting:** easy-against-hard odds ratio ≤ 1.0, with a 95% interval
  whose upper end is below 1.10, on a log large enough that the detection floor finds a planted 1.15.
- **What it does not separate.** Diagnostic-expectancy predicts the same direction, through the expectancy drop
  rather than the cause. A result > 1 is evidence against error-run-only, not for attribution in particular.
- **Data.** ASSISTments 2009-10 skill builders (DATASETS "on hand"; `hint_count`, `attempt_count`, ordering within
  an assignment). Stopping before mastery is the quit event that Kai et al. 2018 define. The confound to remove:
  errors on easy items come from weaker learners, and weaker learners quit more. A within-learner design is needed.
  Also needed: a planted-effect detection floor (CLAUDE.md), and a control in which population difficulty is
  deranged across items in the same skill.

### S2. Against the null and error-run-quitting: carry-over to the next day (data held)

- **Observable.** Within learner and domain, next-day effort on *new* items regressed on today's failure count,
  with knowledge held as well as the log allows (skill-level opportunity counts, or accuracy on first attempts of
  new skills). Next-day effort is read as the share of rapid responses, the median response-time ratio, and
  whether the next session starts at all and how long it runs.
- **The form predicts** lower next-day effort after a failure-heavy day, decaying by about .7 a day.
  - **Size (derived from the equation):** one failure costs P(ability | failure) × HELP_TAU = .155 × .3 ≈ .05 of tau
    the next day, about .02 logits. Five failures cost about .09 logits, roughly 2 points at p .5.
  - The weekly GOAL_FAIL route adds to it. A result reaching several points at five failures would be larger than
    the form.
- **The null and error-run-quitting predict** no carry-over beyond what knowledge explains: a stopped session
  resets.
- **What sinks the form:** a within-learner next-day effect of today's failures on rapid-guess share or RT ratio
  whose interval excludes the form's sign and half its size, on a log with a detection floor. Equally, an effect
  that does not decay across days (the form fixes the half-life at about 2 days).
- **Status in the literature.** K50 RS7 ("effort after a bad test") and DS4 (day-to-day autocorrelation) are listed
  as **not found** at ages 9-14. DS1 gives self-reported effort carry-over of ρ .07-.08 (Malmberg & Martin 2019).
  This would be a study of ours, not a check against a published value.

### S3. Form check against post-error-adjustment: the next answer within the session (data held; one source)

- **Observable.** Post-error minus post-correct accuracy on the next item of the same difficulty band, within learner
  (K50 RS2's statistic). Beside it, post-error slowing (RS1).
- **The form predicts** a negative or zero value. Effort is fixed for the day, so nothing raises accuracy after an
  error. Learners who just erred know less, so at matched item difficulty the next item is less likely right.
- **Post-error-adjustment predicts** post-error ≥ post-correct (Jacobs 2024: 86.7 against 83.4%, 94.7 against 91.0%,
  d .28 and .34, Grades 2-3), with slowing (de Mooij 2022: +225 ms).
- **What sinks the form's account of the next attempt:** a sign-positive gap in an on-age sample, under the same
  harness, while the world gives ≤ 0. It would not sink attribution. It would show the form lacks a within-session
  control response that the data have.
- **Limits.** One sample for RS2, report-only in K50. Jacobs's task had no feedback; ASSISTments gives feedback and
  hints after an error, which raises post-error accuracy for another reason. The harness has to match that, or
  restrict to attempts with no hint.

### S4. Against mindset-direct: the effect needs failures (registrable; months)

- **Observable.** The mindset effect, split by how much failure a learner meets. In a trial, this is the treatment
  effect by prior-attainment third. In a cross-section, it is r(mindset, downstream state) after failure against
  after success.
- **The form predicts** mindset effects only where there are failures.
  - **Size (derived from the equation):** P(ability | failure) moves from .28 to .08 between ms -1 and +1. After a
    success the only mindset term is on the ability logit, which then raises self-concept through the success path.
  - So the form predicts larger mindset → persistence and mindset → achievement links in learners who fail more.
    For a trial, it predicts a treatment effect concentrated in the lowest prior third.
- **Mindset-direct predicts** an effect that does not depend on failure: equal across prior thirds, and equal after
  success and after failure. The Li & Bates version predicts no effect anywhere.
- **Sources.**
  - Burnette et al. 2013 (ABS): goal-setting and goal-operating links are "stronger in the presence (vs. absence) of
    ego threats such as failure feedback". This is direction only.
  - Yeager et al. 2019 (FULL in A-learner §6): lower achievers +.10 grade points, higher achievers B = .01.
  - Sisk et al. 2018 (FULL): the high-risk subgroup d .17-.19, low risk .06. This is weak (at-risk status was not a
    significant moderator).
  - Both point in the form's direction.
  - Macnamara & Burgoyne 2023 (ABS): "No theoretically-meaningful moderators were significant" (CAUTION).
- **What sinks the form in favour of mindset-direct:** in the National Study of Learning Mindsets (ICPSR 37353;
  AT5's source trial; access needs an application), a treatment × prior-third interaction whose interval excludes
  the form's ordering (bottom > top). An equal effect across thirds with a tight interval also counts against it.
- **The mediation half needs data no one holds.** NSLM may carry fixed-trait attribution items (Yeager et al. 2016
  report fixed mindset with fixed-trait attributions r = .28, a wiki pointer, not read). Whether the public files hold
  them is **not established**. If they do, the form predicts the GPA effect sits where attributions moved.

### S5. Against the null: an attributional message moves persistence (literature only; no dataset)

- **Observable.** Attributional retraining or praise framing against control: quitting or dropout after failure, and
  achievement, by initial performance.
- **The form predicts** fewer quits after failure and a small achievement gain, concentrated in low initial
  performers, when the failure cause is shifted from ability to effort or strategy. **The null predicts** none.
- **Sources.**
  - Wilson & Linville 1982 (FULL pp. 371-372): dropout 25% → 5%, n 40, p .059.
  - Perry et al. 2010 (ABS): gains for low and average initial performers only.
  - Wagner & Szamosközi 2012 (ABS): d .33 ceiling for motivation programmes in general.
  - Dweck 1975 (ABS): success alone did not cure the response to failure; retraining did (n 12).
  - Mueller & Dweck 1998 (FULL pp. 36-37): wish to persist d ≈ 1.0 between praise arms. Li & Bates 2019 (ABS):
    null on all 8 motivation and attribution measures.
- **What sinks the form:** a well-powered retraining or praise trial with logged persistence that finds a null on
  quitting after failure. Li & Bates is the nearest, and it measured self-reports.
- **No harness or dataset exists for this.** The world has no retraining branch. No registered target reads quitting
  under an attributional manipulation.

## Conditions (to write into the record)

- **Assessment support:**
  - attributions: allocation questionnaires after a staged failure (Mueller & Dweck), and the success-against-failure
    meta-analysis (Mezulis 2004, ABS);
  - quitting: tutor stopping (Kai et al. 2018, FULL), not linked to any attribution measure;
  - mindset: self-report scales and randomised messages (Yeager 2019; Sisk 2018).
- **Performance regime:** practice with feedback (tutor) for quitting. Staged failure on test-like tasks for
  attributions. Classroom grades for the mindset trials.
- **Measurement:** attributions self-reported or forced-choice. Quitting logged. Mindset self-reported. No source
  measures attribution and logged quitting in the same learners.
- **Temporal scope:**
  - attribution and wish to persist: minutes (Mueller & Dweck);
  - helplessness in classrooms: stable over two years (Fincham et al. 1989, ABS);
  - mindset effects: one school year (Yeager);
  - the form's day-level decay (HELP_DECAY .7): no source.
- **Population and context:**
  - Grade 5 laboratory (Mueller & Dweck; Diener & Dweck);
  - ages 9-13 in China (Li & Bates);
  - US Grade 9 (Yeager);
  - pooled ages for the self-serving gap (Mezulis);
  - US middle-school tutor logs for quitting (Kai).
  - Culture moves the self-serving gap: US 1.05, Asian .30 (Mezulis).
- **Claim support:** mixed. AT1 and AT3 read latent states, AT4 and AT5 an observed test (as in the record).
- **Outside the conditions:**
  - Q_RUN, Q_AB and the logit form of the quit hazard (K4 and K50: no source gives P(quit | k errors));
  - the three-cause coding (K4 1.9: many learners make no attribution);
  - the day-level helplessness decay;
  - TASK_W's size.

## Notes for the record

- Replace the `mindset-mediator` rival with `mindset-direct` (S4). The current one restates the form.
- Add `post-error-adjustment` as a rival or a known gap (S3). K50 RS2 calls it discriminating against helplessness.
- `construct_coverage.facets` is `unspecified`. Suggested facets:
  - "cause after failure": observed by AT1 (latent); no external validation;
  - "quitting after error": AT3_quit (behavioural count); external validation would be S1 on ASSISTments;
  - "next-day effort after failure": no target (S2 would add one).
- `sources.read_level`: Weiner 1985 ABS-x; Mezulis 2004 ABS; Diener & Dweck 1978 ABS; Mueller & Dweck 1998 FULL
  (pp. 36-37); Li & Bates 2019 ABS; Burnette 2013 ABS; Sisk 2018 FULL; Yeager 2019 FULL (via A-learner §6); Kai et al.
  2018 FULL; Jacobs 2024 FULL; Wilson & Linville 1982 FULL (pp. 371-372).
- S1 and S2 are studies on held data and need the full kit: a detection floor with a planted effect, a deranged
  family-matched control and a pre-registered verdict. Their sizes are small enough that the floor decides whether
  either can be run at all.

## Check

Checked 2026-11-07 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `attribution-persistence` record, world.py (`attribute` l.2425–2448, `quit_chance` l.2460–2470, the helplessness
decay l.1970, `effort` l.1537, constants l.570–574, ZETA l.380), K4 (Mezulis, Wilson & Linville, Perry, Wagner &
Szamosközi, Sisk, Macnamara & Burgoyne, Burnette 2013, Mueller & Dweck, Li & Bates, Fincham) and K50 (DS1, RS1, RS2,
RS7, DS4). No model output was opened and the simulator was not run.

**Verified.**
- The reference logits after a failure (−1 − .6 ms, .3 ms, 0) are correct.
- P(ability | failure) is .155 / .28 / .08 at ms 0 / −1 / +1.
- P(quit | failure) is .042 against .033 at a base of −3.5. The ratio is about 1.3.
- S1's odds ratio of about 1.15 re-derives.
- The source figures match K4 and K50: Mezulis US 1.05 against Asian .30; Wilson & Linville 5 of 20 against 1 of 20,
  p .059; Sisk .17 and .19; Macnamara & Burgoyne's "no theoretically-meaningful moderators"; Jacobs 86.7 against 83.4%
  and 94.7 against 91.0%; de Mooij +225 ms; Malmberg & Martin ρ .07–.08.
- The null is stated. The conditions are written. The finding that `mindset-mediator` restates the form is correct.
  `mindset-direct` and `post-error-adjustment` are sound additions. S1, S3, S4 and S5 are observable and directional.
  Each states what would sink the form.

**Verdict: REVISE.** The gaps:
1. **S2's sign is not the form's.** The draft sizes next-day helplessness as P(ability | failure) × HELP_TAU only. But
   `attribute()` also *lowers* `helpless` by EFF_TAU = .15 on every effort-attributed failure (l.2441). `helpless` has
   no floor and is subtracted from tau (l.1537).
   - At the draft's reference inputs (ms 0, conf .5, p .5), P(effort | failure) = .42. The expected change per failure
     is .155 × .3 − .42 × .15 ≈ −.017 of tau. That is *higher* next-day effort.
   - The net is +.037 (lower effort) at ms −1 and −.056 at ms +1.
   - Low self-concept also shifts the net. Below conf .5, the stab term moves failures toward ability.
   - So the form predicts lower next-day effort after failures only for fixed-mindset or low-self-concept learners. At
     the population mean it may predict a small rise.
   - Re-derive S2 with both terms, state the predicted sign by mindset and self-concept, and rewrite the sink rule.
     As written, a data result of "no carry-over, or a slight rise" would sink a prediction the form does not make.
2. **S1's intermediate probabilities are off, though its odds ratio stands.** At ms 0, conf .5, P(ability | failure)
   is about .17 at p .9 and .07 at p .1, not .20 and .10. The odds ratio is still about 1.15. Correct the two values.
3. **S4's success path does not exist in the code.** After a success, `attribute()` only counts the cause. Nothing
   downstream reads a success attribution (`attr_counts` is written only). So "raises self-concept through the success
   path" is wrong. The correct statement strengthens S4: in the form, mindset has no effect at all after a success.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or the 7 Nov check, from this file, the
record in `mechanisms.yaml` and `world.py` (`attribute`, `quit_chance`, `effort`, the daily `w.helpless *= HELP_DECAY`,
constants l.668-670). No model output was opened. Values marked (derived) are worked by hand from the equation and
constants (AB0 -1, EF0 0, EX0 -.5, SSB .5, MS_W .6, STAB_W 2, TASK_W 2, CLIM_W .5, HELP_TAU .3, EFF_TAU .15), not runs.
Only the check's gaps, and one rival the record gained after the draft was written, are changed.

**1. S2 re-derived with both helplessness terms (check gap 1).** `attribute()` adds HELP_TAU to `helpless` on an
ability-attributed failure and subtracts EFF_TAU on an effort-attributed one; `effort()` subtracts `helpless` from tau.
The expected change in next-day tau per failure is therefore -(.3 P(ability | fail) - .15 P(effort | fail)) (derived,
style 0, climate 0, p .5):

| mindset | conf .3 | conf .5 | conf .7 |
|---|---|---|---|
| -1 (fixed) | -.069 | -.037 | -.011 |
| 0 | -.006 | +.017 | +.034 |
| +1 (growth) | +.042 | +.056 | +.065 |

The sign flips at mindset about -.34 (conf .5) or conf about .35 (mindset 0). Averaged over the world's population
(mindset N(0, 1), style N(0, .73), climate N(0, 1), conf .5, p .5) it is +.002 tau per failure, with 41% of learners
on the negative side. So the check is right: the form does **not** predict lower next-day effort after failures on
average. S2 is rewritten:
- **Observable.** Within learner and domain, the slope of next-day effort (rapid-guess share, median RT ratio, whether
  and how long the next session runs) on today's failure count, **interacted with measured mindset** (and, second,
  with measured self-concept), with knowledge held as in the original S2.
- **The form predicts** a positive mindset × failures interaction: growth-mindset learners' next-day effort falls
  less (or rises) after failure-heavy days, fixed-mindset learners' falls. Size (derived): between mindset +1 and -1 at
  conf .5 the slopes differ by .093 tau per failure (.037 logits through ZETA .4). The interaction decays with the
  helplessness stock, .7 a day, so at lag 2 it is .7 of its lag-1 size. Its pooled main effect is about 0, and S2
  makes no prediction on the pooled slope: the form's other failure routes into next-day tau (identity × yesterday's
  error rate, GOAL_FAIL) do not involve mindset, which is why the interaction, not the main effect, is the signature.
- **The null (no_attribution) and error-run-quitting predict** no mindset × failures interaction: mindset enters the
  world only through `attribute()`, and under both accounts no attribution moves next-day effort.
- **What sinks the form in favour of the null or error-run-quitting:** an interaction whose interval includes 0 and
  excludes half the form's size, the size read on the observable's scale by passing the world through the same
  harness before registration (the tau-to-observable mapping is the harness's, not the form's), on a log with a
  planted-effect detection floor. **A form check, no rival named:** a lag-2 to lag-1 ratio of the interaction whose
  interval excludes .7 contradicts HELP_DECAY.
- **Withdrawn:** the original sink ("an effect excluding the form's sign and half its size" on the pooled slope). A
  pooled "no carry-over, or a slight rise" is what the form predicts.
- **Data.** Needs mindset measured beside logged practice. No dataset we hold has both (ASSISTments logs carry no
  mindset scale). This is a C4 matter, not a C1 one.

**2. S1's intermediate values (check gap 2).** Re-derived from the softmax at mindset 0, conf .5, style 0, climate 0:
after a failure the logits are ability -1, effort 0, external 2(.5 - p) (EX0 + SSB = 0). At p .9 the external logit is
-.8 and P(ability) = e^-1 / (e^-1 + 1 + e^-.8) = .202; at p .1 it is +.8 and P(ability) = .102. The draft's .20 and .10
stand; the check's .17 and .07 do not re-derive from the form as stated (they would need an external logit about
.5 higher than EX0 + SSB gives). The quit odds ratio, easy against hard, at a base quit logit of -3.5 with Q_AB 1.0,
is 1.14 (derived). S1's sink rule is unchanged (≤ 1.0 with the interval's upper end below 1.10, floor finding a
planted 1.14).

**3. S4's success path (check gap 3).** Corrected as the check says: after a success `attribute()` only increments
`attr_counts` and sets `last_attr` to 0, and nothing in the dynamics reads `attr_counts` (world.py: "No dynamics read
them"). So in the form **mindset has no effect at all on a learner's state after a success**; every mindset effect
runs through a failure's attribution. S4's prediction is sharpened: a learner who meets no failures has a mindset
effect of exactly 0, and the mindset effect grows with failures met. Mindset-direct predicts an effect independent of
failures (or, in the Li & Bates version, none anywhere). The sink rule stands: a treatment × prior-third interaction
whose interval excludes the form's ordering (bottom > top), or an equal effect across thirds with an interval
excluding the form's predicted gap, sinks the form in favour of mindset-direct.

**4. The record's rival content-driven quitting (added to the record after this draft; F-multi-outcome).** Problem
templates carry 23% of session ends in ASSISTments 2012-13 (a separate study). In the form an item
reaches the quit hazard only through its failure probability (the failure itself, the error run and TASK_W's shift
of the cause to the task): a template has no term of its own. S6:
- **Observable.** P(end the session | an error), with a template random effect, conditioning on the error run, the
  learner and the item's population difficulty (S1's covariates). Statistic: the residual template variance share,
  against a control in which templates are deranged within skill and difficulty band (family-matched, CLAUDE.md).
- **The form predicts** residual template variance no larger than the deranged control's: once difficulty and the
  error run are held, which template it was adds nothing. And it predicts that easier templates' errors end more
  sessions (S1's sign), never fewer.
- **Content-driven quitting predicts** residual template variance well above the control (templates differ in how
  aversive they are, beyond difficulty), and, per F-multi-outcome, a large share.
- **What sinks the form in favour of content-driven quitting:** a residual template share whose interval excludes the
  deranged control's upper bound, on a fit whose floor recovers a planted template share of the size the
  form's difficulty route leaves (computed on the world through the same harness). F-multi-outcome's 23% is a total
  content share with difficulty not removed, so it is not yet this statistic.

**5. Mindset-mediator, as the draft said.** Kept in the record as a restatement of the form, with a note; the rival
signed against is mindset-direct (S4), added to the record.

**Verdict after revision: C1-READY.** Gaps 1 and 3 are answered as the check asks; gap 2 is answered by re-derivation
(the draft's values stand); every rival in the record and the null now has a signature (null and error-run: S1, S2;
mindset-direct: S4; post-error-adjustment: S3; content-driven: S6; the null also S5). Conditions are as drafted.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 7 Nov check and this revision, asked whether the revision answers every gap and the draft
meets C1 (prompt: `c1_crosscheck.py`, the brief the pass used; $0.028). One round:
1. **PASS**: gap 1 answered (both helplessness terms, signs by mindset and self-concept, the pooled-slope sink replaced
   by the interaction); gap 2 answered (.202 and .102 follow from external logits -.8 and +.8; the check's .17 and .07
   do not); gap 3 answered (no success path). New problems none.
