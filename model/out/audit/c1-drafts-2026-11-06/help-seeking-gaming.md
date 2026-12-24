# C1 draft: help-seeking-gaming (Help-seeking and gaming)

Drafted 2026-11-06 by claude/unspecified (workflow subagent), for review. Not applied: `mechanisms.yaml`,
`targets.yaml`, `world.py` and the decision log are unchanged. The record's blocker this answers:
`C1: no written signatures; GAME_HARD magnitude unsourced`.

**Verdict: C1-READY DRAFT for the gaming half and for help as monitoring. The threat rival of help avoidance cannot
be observed on any data we hold.**
- The gaming signatures read data we hold or have registered (ASSISTments logs; the `guessing-gaming` G3 analysis)
  and one sign from a randomised Grade 7 trial. On present evidence they point against the item-blind form
  (GAME_HARD = 0). They favour the hard-item rival.
- Help as monitoring has a signature on held logs (S4).
- The rival in which low self-efficacy or competence threat suppresses help needs attitudes and help logs in the same
  learners. DATASETS.md lists that as a gap ("ASSISTments has no attitudes").
- **GAME_HARD's magnitude cannot be sourced.** No study prints a coefficient on item difficulty in an onset logit.
  Its sign is sourced (Cocea 2009; Vanacore 2024). Its size can only be fitted to GC4, so it belongs to C3 (fitted
  constant) and does not block C1.

## Blindness

Written from K59 (read in full), I2 §2-3, J2 §1 and its agent rules, K17's verdicts, the G4_map review
(`reviews/2026-11-04-g4map-gaming-rederivation.md`, a literature review), and the code that states the form
(`world.py` help block l.1666-1700; gaming, careless, harvest and protest block l.1765-1790; `judged` l.1150-1154;
constants l.538-550, 631-634). I also read DATASETS.md and the maintainer's dataset index, and the target definitions in
`targets.yaml` for G2, G3, G4 and H1 (band, source, estimand, harness text), without the grading clauses.
**No model output for this mechanism was opened**: nothing under `out/` holding results, no trace, STATUS table or
score file.
**Seen without opening, disclosed:**
- The record carries model-derived fields: `performance` (1 of 7 held-out targets passing), `influence`, and the
  next step's "calibrated 2, G2 5/5,".
- The `discriminating` fields in `targets.yaml` give how many ablations moved each target.
- K59 quotes `g2-mechanism.md`, which is model output: "about [sealed] of base G2_partial ... runs through the part of value
  the pre-test does not explain".

No signature, direction or threshold below comes from any of these. In particular, GAME_HARD's calibrated value is
not used. Sizes marked **(derived from the equation)** are worked by hand from the constants. They are not runs.

## The in-world form being specified

- **Help (chosen before the attempt, on the learner's own practice).**
  - The learner asks if judged < .6, with chance min(1, HELP_PROP exp(GOAL_SCALE (HELP_MAP MAP - HELP_PAV PAV)) ×
    sigmoid(3 (.5 - judged))).
  - judged is the learner's estimate of the coming item's success. It is miscalibrated toward .5 + by a factor
    m = .3 + .7 sigmoid(2 prior_z), so low attainers are pulled toward about .59, near the cut.
  - The request goes to a peer (PEER_SHARE .4 on short items) or to the teacher or software.
  - **The previous attempt's outcome does not enter.** Help reads the coming item only.
  - Self-concept does not enter at all.
- **Gaming onset (item-blind while GAME_HARD = 0).**
  - The onset logit is GAME_BASE (-5.5) + disp (SD 1.2, per learner) + GOAL_SCALE (.3) × (-GAME_VALUE (.8) value +
    GAME_FRUST (2.0) frust - GAME_PRIOR (.6) prior_z + GAME_HARD (1 - p0)).
  - frust = 1 - **yesterday's** accuracy in the domain.
  - A burst lasts a geometric number of attempts (mean 4.5), whatever the items.
  - A gamed attempt is bottom-out, wrong, a guess, and teaches nothing.
- **Where the variance sits (derived from the equation).**
  - The learner's disposition carries 1.2 logits of SD.
  - Frustration from .2 to .8 moves the onset logit by .36.
  - A 2-SD move in value moves it by .48, and a 2-SD move in prior attainment by .36.
  - So the form puts gaming mostly in the learner, a little in the day, and nothing in the item or problem beyond who
    is assigned it.

## Rivals and null

| id | mechanism | status |
|---|---|---|
| no help, no gaming (null) | neither behaviour | in the record. The registered descriptive targets refute it (G2_share band .01-.06; Aleven et al. 2006: help abuse 36% and avoidance 19% of actions), so it needs no new signature |
| hard-item-gaming | gaming falls on the least-known steps and the hardest problems (K59 §3; GAME_HARD on) | in the record |
| content-placed gaming (proposed, a wider form of the above) | which lesson, template or problem it is predicts gaming as much as or more than who the learner is (Baker 2007: lesson r² .55 against student .16; G3: content 7.5%, learner 7.5%) | proposed. It includes hard-item-gaming and adds content features (item format, Vanacore: multiple-choice and select-all over numeric) |
| boredom-onset (proposed) | moment to moment, boredom and low challenge precede gaming, not frustration (Baker, D'Mello et al. 2010, REC and secondary; K27 BC rows) | proposed. It predicts the opposite of the form's frust term on S3 |
| help-avoidance | "performance-avoidance suppresses help (I2)" | in the record. **This is already in the form** (HELP_PAV). Restate it as the threat rival below |
| competence-threat avoidance (proposed restatement) | at equal knowledge and item, low self-efficacy or high perceived threat lowers help requests (Ryan & Shin 2011; Ryan & Pintrich 1997; K17: "threat, not low ability itself, predicts the fewest requests") | proposed. **Unobservable on held data** (S5) |
| error-triggered help (proposed) | an error is the need signal: help on the next attempt rises after an error, at equal predicted success (Nelson-Le Gall 1985; Wood & Wood 1999 count help per error) | proposed. Held logs bear on it (S4) |

## Falsification signatures

### S1. Against the item-blind form, for hard-item-gaming: gaming and problem accuracy (registrable; one source)

- **Observable.** Across problems, r(share of attempts on the problem that are gamed, the problem's mean accuracy).
  The model statistic is r(item's share of gamed attempts, item accuracy) over items with enough attempts (K59 GC4).
- **The form with GAME_HARD = 0 predicts** r ≈ 0, apart from composition: which learners are given which items.
  **Hard-item-gaming predicts** r < 0.
- **Source.** Vanacore et al. 2024 (FULL; US Grade 7, ASSISTments, randomised trial; N 779): problem gaming rate
  against problem accuracy **r = -.21**. One sample, and sign only (K59 band: < 0).
- **What sinks the item-blind form in favour of the rival:** a problem-level r ≤ -.10 in on-age logs, under a harness
  that reproduces the model's composition: the same assignment rule, read on the world's items. The world's value must
  sit above -.05.
  - The composition control has to be the size of the composition effect. Deranging gaming flags across learners
    within problem keeps the learner composition and removes any item placement.
  - Data: ASSISTments 2012-13 (registered, `assist2012`; gaming by the G3 rule proxies, fast bottom-out and rapid
    guess-and-check), and `assist-longitudinal` (detector outputs).
- **What it says for GAME_HARD.** This is the statistic GAME_HARD would be fitted to (C3). The sign is sourced. The
  size rests on one Grade 7 sample with a detector-coded rate.

### S2. Against the item-blind, learner-placed form, for content-placed gaming: variance shares (data held)

- **Observable.** A variance decomposition of gaming flags: learner, problem, template, environment (the G3 model).
- **The form predicts** the content share near 0 once composition is removed, and nearly all non-residual variance
  in the learner (disp SD 1.2 dominates). **Content-placed gaming predicts** a content share at least comparable to
  the learner share.
- **Held data.** the guessing-gaming study G3 (ASSISTments 2012-13, rule proxies, a data analysis):
  latent shares learner 7.5%, content 7.5% (problem 3.5%, template 4.0%), environment 12.3%. The top 10% of templates
  make 90% of flags. Baker 2007 (FULL): lesson r² .55, student .16, in Cognitive Tutor.
- **What sinks the form:** a content share ≥ half the learner share in the world-matched decomposition, with the
  world's share < a fifth of its learner share. On G3's figures the data already sit in the sinking region. The
  model side has to be read under the same decomposition before this counts.
- **Mismatch.** G3's flags are rules, not the true state. The model's `behav == 1` is exact. Rule proxies flag fast
  bottom-out hints, which some templates invite by design (format). Content share then mixes "gaming placed on hard
  content" with "content that makes gaming easy". S1 separates the first.

### S3. The onset trigger: yesterday's failure, the last few errors, or boredom (data held; sources disagree)

- **Observable.** Within learner, the onset of a gaming run on attempt t (first flagged attempt after at least 3
  unflagged), regressed on:
  - (a) yesterday's accuracy in the domain;
  - (b) errors in the last 3 attempts today;
  - (c) a run of 3 correct on easy items today (low challenge).
  - Learner fixed effects; the item's predicted success as a covariate.
- **The form predicts** (a) positive (GAME_FRUST: frust from .2 to .8 is ×1.43 on the onset odds, derived) and (b),
  (c) null, because nothing within the day enters except p0 under GAME_HARD. **Boredom-onset predicts** (c) positive
  and (a) null or negative. **A within-session frustration variant** (not the form) predicts (b) positive and (a)
  absorbed.
- **Sources.** Baker et al. 2008 (FULL): "items ... too hard" r .228 with gaming frequency, student level, a
  questionnaire. Baker et al. 2010 (REC; secondary): boredom, not frustration, precedes gaming. The two disagree on
  grain, and I2 3.3 says to read the 2010 paper first.
- **What sinks the form's trigger:** within learner, (a) with an interval spanning 0 while (b) or (c) is reliably
  positive, or (a) reliably negative.
- **Detection caveat.** Rule and detector proxies use errors on the step to flag gaming (Baker 2008 UMUAI features),
  so (b) is partly built into the flag. Use flags that do not read errors (bottom-out speed only), or a detector
  trained without error features. Otherwise (b) cannot be read.
- **Data.** ASSISTments 2009-10 or 2012-13 logs (dates give "yesterday"). The affect detectors in `assist2012` and
  `assist-longitudinal` give boredom and frustration directly. They are model outputs of a detector, not observations,
  so they are a second reading, not the test.

### S4. Against error-triggered help: does an error raise the next help request? (data held)

- **Observable.** Within learner and skill, P(any hint on the next problem | the previous problem was wrong) against
  (| right), at matched predicted success of the next problem. Match on a knowledge-tracing estimate updated through
  the previous answer, and on the problem's population difficulty.
- **The form predicts** an odds ratio near 1. Help reads only the coming item's judged success, so an error changes
  it only through the knowledge state, and matching removes that. **Error-triggered help predicts** an odds ratio
  clearly above 1.
- **Sizes.** No source prints this contrast at matched success. Wood & Wood 1999 (FULL, ages 14-15, n 42) give
  P(help | error) .27 (high knowledge) and .11 (low) with no base rate after correct answers. J2 R3 (ASSISTments)
  gives the reverse direction only: the next problem after a hint is .61 logits less likely right within learner.
- **What sinks the form in favour of the rival:** a within-learner odds ratio ≥ 1.5, with an interval excluding 1.2,
  on held ASSISTments skill-builder logs. A planted floor has to show the matching does not create the ratio by
  itself. Derange the previous outcome within learner × skill.
- **Why it matters.** H1 (help per error by attainment) is a ratio with errors in the denominator. If help is not
  triggered by errors, H1's gap comes from how often each group is below the judged cut, and calibration then decides
  it.

### S5. Against competence-threat avoidance: self-efficacy at equal knowledge (no dataset)

- **Observable.** The partial correlation of self-efficacy or self-concept with adaptive help seeking, holding prior
  attainment. Beside it, the same for perceived threat.
- **The form predicts** about 0. Help reads goals and judged success, not self-concept. Self-concept reaches help only
  through goal correlations. **Competence-threat avoidance predicts** a positive partial for self-efficacy, or a
  negative one for threat.
- **Sources (directions, abstracts).**
  - Ryan & Shin 2011: self-efficacy positively related to adaptive help seeking, negatively to avoidant (Grade 6,
    n 217, teacher-rated).
  - Middleton & Midgley 1997: performance-avoidance and low efficacy predict avoiding help.
  - K17 (a 10-12-year-old sample): help moderated "by perceived threat to competence ... but not by perceived
    competence".
  - The sources disagree on whether competence or threat is the operative variable.
- **No target or dataset can observe it.** ASSISTments, EDM Cup, Junyi and the DataShop exports have no attitude
  measures beside the help logs (DATASETS.md gap row "ASSISTments has no attitudes"). The route is a platform log
  joined to a short survey, which needs a new collection or a data request: months.
- **Until then this rival stays unsigned on data**, and the record should say so.

### S6. Form check: bursts are memoryless and item-blind (data held)

- **Observable.** The hazard of leaving a gaming run, by run length, and by whether the next item's component is
  known (high predicted success).
- **The form predicts** a constant hazard (1/4.5 per attempt) that does not depend on the item. **K59's suggested
  change** (end a burst early on a known item) predicts a higher exit hazard on known items, in line with Baker 2008
  UMUAI: quick actions count as gaming only after an error on the step.
- **What sinks the form:** an exit hazard that rises with the next item's predicted success, reliably, within learner.
  Data: the same ASSISTments logs as S3, with the same flag caveat.

## Conditions (to write into the record)

- **Assessment support:**
  - gaming: detector- or observer-coded in Cognitive Tutor and ASSISTments (Baker 2004, observation; Baker 2008,
    detectors; Vanacore 2024, detector on 20-s clips);
  - help: logged hint requests (Aleven 2006; Wood & Wood 1999) and teacher- or self-reported tendencies (Ryan & Shin
    2011).
- **Performance regime:** tutor practice with on-demand hints and immediate feedback.
- **Measurement:** gaming is never observed directly in any source; it is coded. The harness reads the true state
  (`behav == 1`).
- **Temporal scope:** within practice. Gaming's learning cost sits on the gamed step and its displacement (Cocea
  2009). No carry-over is sourced (K59 GC7: gap).
- **Population and context:**
  - US middle school (Grades 6-8) for gaming;
  - Grades 5-7 for the game studies (Richey 2021; Baker 2024);
  - ages 14-15 (UK) for Wood & Wood;
  - grades 3-7 for help preferences (Newman & Schwager 1993).
  - No sized gaming study below age about 10 (G2 review).
- **Claim support:** performance claims about logged behaviour.
- **Outside the conditions:**
  - GAME_HARD's size;
  - the day lag of frustration;
  - the judged < .6 cut and the factor 3 in the help sigmoid;
  - GAME_BURST's geometric shape;
  - the peer share of requests at ages 8-10.

## Notes for the record

- Replace `help-avoidance` with `competence-threat avoidance`. The current one is a term of the form. Add
  `error-triggered help`, `content-placed gaming` and `boredom-onset`.
- `sources.read_level`: Cocea et al. 2009 FULL; Vanacore et al. 2024 FULL; Baker 2004 FULL; Baker et al. 2008 JILR
  FULL; Baker 2007 FULL; Baker et al. 2010 REC; Wood & Wood 1999 FULL; Aleven et al. 2006 FULL; Ryan & Shin 2011 ABS;
  Middleton & Midgley 1997 ABS.
- `construct_coverage.facets` is `unspecified`. Suggested facets:
  - "gaming rate and concentration": G2_share, G2_heavy; external validation Baker 2004;
  - "gaming cost": G2_partial;
  - "gaming placement": no target; S1 would add GC4;
  - "help after error by attainment": H1;
  - "help and self-efficacy": no target, no data.
- S1-S4 and S6 are studies on held or registered data and need the full kit: a detection floor with a planted
  effect, family-matched deranged controls, and a verdict written before the run. S1 and S2 also need the model's
  side read under an identical harness before they count.

## Check

Checked 2026-11-07 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `help-seeking-gaming` record, world.py (`judged` l.1150–1154, the help block l.1666–1690, gaming onset
l.1765–1774, GAME_HARD comment l.631–634, HELP_* l.538, 551), and K59 (Vanacore, Baker 2007, G3, GC rows), J2 (Aleven
2006, Wood & Wood 1999, Ryan & Shin 2011, R3), K17 (Butler 1998, Ryan, Patrick & Shim 2005) and I2 §3.2. No model
output was opened and the simulator was not run.

**Verified.**
- The form matches the code:
  - the judged cut < .6 and the factor 3;
  - the calibration factor m = .3 + .7 σ(2 prior_z); low attainers sit near .59 at p .5;
  - help reads no previous outcome;
  - frust = 1 − yesterday's accuracy;
  - GAME_HARD = 0 and HELP_PAV is in the form.
- The sizes re-derive: .36 logits from frustration, and ×1.43 on the odds.
- The figures match the sources:
  - Vanacore r −.21 (N 779, Grade 7);
  - Baker 2007 r² .55 against .16;
  - G3's shares 7.5 / 7.5 / 12.3% and 90% of flags in the top 10% of templates;
  - Aleven abuse 36% and avoidance 19%;
  - Wood & Wood .27 against .11;
  - J2 R3 −.61 logits within learner;
  - Butler's "threat to competence ... but not by perceived competence";
  - Ryan & Shin (Grade 6, n 217, teacher-rated).
- The null is handled correctly. The descriptive targets already refute it.
- Every rival has a signature that is observable, directional and separating: S1, S2 and S6 against the item-blind
  form; S3 on the trigger; S4 against error-triggered help; S5 against competence-threat.
- Restating `help-avoidance` as competence-threat is right. HELP_PAV is already in the form.
- The conditions are written. The blocker is answered: signatures are written, and GAME_HARD's size is correctly moved
  to C3 as a fitted constant, with its sign sourced.

**Verdict: PASS.** It meets C1 as drafted. S5 has no data route. That is a C4 matter, and the draft records it. Notes
to carry when it is applied:
1. In S4, the form's predicted odds ratio is "near 1" only if the matching recovers the world's knowledge state. A
   knowledge-tracing estimate will not, and an error then predicts lower knowledge than the match allows, so the form
   can itself give an OR above 1. Read the world's OR under the same matching, as S1 and S2 already require, rather
   than assuming 1. The derangement control does not cover this.
2. In S3, (b) and (c) are null in the form only to the extent that value_units and prior_z are fixed within the day.
   Say so.
