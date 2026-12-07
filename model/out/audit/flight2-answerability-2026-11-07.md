# Flight 2 answerability: secondary and tertiary candidates on spent half A (7 Nov 2026)

**Feeds:** flight 2 registration Amendment 2 (three tiers). **Corpus:** KDD Algebra I 2006-07 **half A only**
(spent), as the stand-in for half B (same tutor, format and school year). **Half B was not read**, by any path.
**Prior and verdict rule:** `out/ledger/prior-flight2-answerability-1107.json`, committed before anything was
computed. **Code:** `flight2_answerability.py` (new; no file in `flight2.PINNED` or `reflight.PINNED` edited).
**Numbers:** `out/audit/flight2-answerability-2026-11-07.json`.

## Verdicts

| candidate | tier asked | verdict |
|---|---|---|
| S-H1: help after an engaged error, by attainment half | secondary | **ANSWERABLE** |
| S-S4: error-triggered help (matched odds ratio, C1 S4) | secondary | **NOT ANSWERABLE** |
| S-G: gaming by rule proxies (G2 analogues, C1 S1) | secondary | **TERTIARY ONLY** |
| T-E: effort, time per step | tertiary | **TERTIARY ONLY** |
| T-P: persistence, abandoning a problem view | tertiary | **TERTIARY ONLY** |

The verdict strings, one per candidate:

- `ANSWERABLE: D = top - bottom per-learner share of engaged errors followed by a hint on the next same-combination
  opportunity within 24 h; positivity 313 / 315 learners and 37,721 / 32,082 paired errors per half on half A (half B
  x1.06 learners); floor +/-.04 found 20/20 with the sign right, null +.0007 (SD .007), deranged-attainment control
  -.0017` (S-H1)
- `NOT ANSWERABLE: the null is not centred: worlds with the form (no error trigger) read OR 1.06-1.17 under the
  stand-in match, and a derangement control on real rows reads .91-.92; the C1 sink line (lower bound > 1.2) separated a
  planted OR 1.5 (16/16) from the form (0/24) and may be reported tertiary` (S-S4)
- `TERTIARY ONLY: a rule-coded construct with no reference coding on this tutor's step rows; it flags 0.26% of rows
  (2,238, below the 10,000-row bar) against observer-coded G2_share .01-.06; needs Step Duration and Error Step
  Duration, which the run cache does not hold` (S-G)
- `TERTIARY ONLY: effort-state has no signed prediction (rung none, no signatures); rapid wrong answers are 0.45% of
  rows; the run cache's timestamp difference tracks Step Duration at Spearman .44 only` (T-E)
- `TERTIARY ONLY: attribution-persistence is at C0 (rivals without signatures); the proxy is 4.8% of 113,054 views, slope
  +.52 log-odds per wrong first attempt, floor .20 recovered as .201 with the null at .001; needs problem id, view number
  and Corrects, which the run cache does not hold` (T-P)

So "help-seeking and gaming, if half B can answer them" splits in two. **Help-seeking is answerable** through
one statistic (S-H1), which needs only the run cache that flight 2 already loads. **Gaming is not answerable** as a
secondary. Effort and persistence can be reported as tertiary only, and both need extra fields loaded after RUN-OPEN.

## The rule (from the prior, unchanged)

**ANSWERABLE** needs all five:
- (a) the quantity is logged (hints, errors, times), or it is a coded construct with an independent reference on this
  tutor;
- (b) the model makes a signed prediction about the statistic (a C1 signature or a registered target);
- (c) positivity: at least 200 learners and at least 10,000 contributing rows in each contrasted cell, with half B
  within 10% of half A;
- (d) a floor: an effect of the target's size, planted in a world built on half A's rows, is found in at least 18 of 20
  seeds, and the null is centred (|mean| < 1/4 of the planted effect);
- (e) every field it needs is in half B's run cache, or the loader change is named before G2.

**TERTIARY ONLY:** measurable, but (a) or (b) fails. **NOT ANSWERABLE:** positivity or the floor fails, the null is
not centred, or the quantity cannot be identified from step-level fields.

**Scale.** Half A's cache holds 851,236 rows and 635 learners. Half B's structure file holds 957,236 rows and 675
learners, after the same filters and before the outcome filter. So every half-A count should be about 1.06 times
larger in learners, and about 1.12 times larger in rows, on half B.

## What half B's run cache holds

`flight2_loader.load` reads these fields from half B after RUN-OPEN: user, item, problem, view, KC, First Transaction
Time, Correct First Attempt, Incorrects and Hints. It saves these arrays: `user_id`, `item_id`, `combo`, `ts`, `cfa`,
`inc`, `hints`, `view1`, `first_try`, `first_step`, `opp`, `gap_days` and `Q`. It does **not** save Step Duration,
Correct Step Duration, Error Step Duration, Corrects, Step Start Time, the problem id or the view number.

- **S-H1 and S-S4 need only the saved arrays.** E3's P stands in for this audit's matching predictor.
- **S-G, T-E and T-P need fields the cache does not hold.** The cache's only timing is `ts`. Its difference to the
  next row in the same problem view tracks Step Duration at Spearman **.44** on half A (737,185 pairs). That is too
  weak to stand in for Step Duration.
- **The loader change, if Amendment 2 carries the tertiary reads.** A **side file** `rows-extra.npz` would be written
  next to the run cache, after RUN-OPEN only. It would hold Step Duration, Error Step Duration, Corrects, the problem
  id and the view number. `rows-main.npz` and `rows-no10.npz` must stay byte-identical, so G4's md5 equality with the
  re-flight's half-A cache still holds.
  - `flight2_loader.py` is in `flight2.PINNED`. So the change has to land before G2, the code check, which 
    already puts after Amendment 2.
  - This audit's `stage_load` is the pattern. It reads the five fields through the loader's own `_pass1` half rule,
    `awk` before `cut`, and checks row-for-row alignment with the cache (user, ts, row count, all equal on half A).

## S-H1: help after an engaged error, by attainment half (ANSWERABLE)

**The statistic.** These steps are taken in order:
1. An **engaged error** is a row with CFA 0 and no hint, so its first action was a wrong answer.
2. Each engaged error is paired with the learner's **next opportunity on the same KC combination**, if it comes within
   24 hours. The outcome is whether that next row has any hint.
3. **Attainment** is each learner's U accuracy over their first 25% of rows, in time order. It stands in for a
   pre-test, which half B does not have. The learners are split at the median, with ties going to the bottom half.
4. The per-learner share is read on the remaining 75% of rows, for learners with at least one paired error.
5. **D** = mean share in the top half - mean share in the bottom half. Its 95% CI comes from a learner bootstrap.

This is the H1_1101b harness's definition, with two substitutions: a 24-hour window for "same day", and the
early-rows accuracy for the start-of-year test.

**What the model predicts.**
- The base harness reads **H1_bottom_1101b [sealed] against H1_top_1101b [sealed]**, so D is about **[sealed]**: bottom above top
  (`STATUS.md`, base-s2; I read this after the prior was committed).
- The source predicts the opposite. Wood & Wood 1999 report **top .27 against bottom .11**, so D is about +.16. The
  registered sign-only ordering is top > bottom.
- So this statistic separates the model from the source by sign.
- Age: the harness reads simulated ages 9.5-10.5. Algebra I learners are about 14-15, which is Wood & Wood's age.

**Half A (spent; this is now known).**

| | value |
|---|---|
| D (top - bottom) | **-.047 [-.060, -.034]** |
| top / bottom | .059 / .106 |
| learners top / bottom | 313 / 315 |
| paired errors top / bottom | 37,721 / 32,082 (5,317 followed by a hint) |

**Controls and floor (20 seeds each).**

| world | mean D | SD | CI excludes 0 | CI covers the planted value | sign right |
|---|---|---|---|---|---|
| attainment deranged across learners (real hints) | -.0017 | .0076 | | | |
| null, real per-learner rates deranged across learners | +.0007 | .0070 | 1/20 | 19/20 | |
| planted +.04 (the model's size, reversed) | +.038 | .0085 | 20/20 | 18/20 | 20/20 |
| planted -.04 (the model's size) | -.038 | .0086 | 20/20 | 18/20 | 20/20 |
| planted +.16 (Wood & Wood's gap) | +.134 | .0081 | 20/20 | 2/20 | 20/20 |

- The +.16 world is attenuated by the clip at 0 (bottom-half learners whose base share is below .08). It is found,
  with the right sign, in 20 of 20 seeds, but its interval covers +.16 in only 2. The floor of record is the model's
  size, ±.04.
- The null is centred and the control is centred. Every criterion (a)-(e) is met.

## S-S4: error-triggered help, the matched odds ratio (NOT ANSWERABLE)

**The statistic (C1 draft S4).**
- The previous opportunity on a KC combination is either an engaged error or a correct first attempt. The next
  opportunity on that combination comes within 24 hours.
- The outcome is any hint on the next row.
- The Mantel-Haenszel common odds ratio is taken over strata of learner × decile of the next row's predicted success.
- The predictor stands in for E3's P. It is a logistic model cross-fitted by learner in 5 folds, with combination
  intercepts, combination × log(1 + prior successes) and log(1 + prior failures) on that combination, problem
  intercepts, and the learner's running accuracy. Its AUC on U rows is .763.
- The form predicts an OR "near 1". The error-triggered rival predicts an OR clearly above 1. C1's sink line is
  **OR ≥ 1.5 with the interval excluding 1.2**.

**Half A.**
- 648,485 pairs: 94,662 after an error and 553,823 after a correct answer. 630 learners have both kinds.
- The raw hint rates are .077 after an error and .037 after a correct answer.
- **Matched OR .942 [.913, .972]**. Holding the opportunity band as well, it is **.975 [.944, 1.007]**. With hint-first
  as the outcome, it is .846 [.783, .916].

**Where the null lies.**

| world (8 seeds each; the floor of record used 20 elsewhere) | mean OR | SD | lower bound > 1.2 | predictor AUC |
|---|---|---|---|---|
| real rows, previous outcome deranged within learner × combination | .912 | .015 | | |
| the same, also within opportunity band | .920 | .012 | | |
| form, no hidden knowledge (sig_u 0) | 1.058 | .014 | 0/8 | .736 |
| form, hidden learner × combination knowledge sig_u .8 | 1.169 | .019 | 0/8 | .749 |
| form, sig_u 1.2 | 1.156 | .016 | 0/8 | .776 |
| rival OR 1.5, sig_u 0 | 1.578 | .027 | 8/8 | .736 |
| rival OR 1.5, sig_u .8 | 1.731 | .025 | 8/8 | .748 |

The world: each learner's ability is N(0, 1), and learning adds .3 per log opportunity. sig_u is knowledge the match
cannot see. A hint is asked before the attempt, with logit N(-2.2, .8) per learner, minus logit(p), plus log OR times
"the previous opportunity was an engaged error". A hint-first row is CFA 0. The predictor is refitted on each world's
own synthetic CFA.

**Why it fails the rule.**
- **The form's own worlds read OR 1.06-1.17, not 1.** On the log scale that is .056-.156, against a bar of 1/4 of
  log 1.5 = .101.
- **The realistic worlds fail the bar.** Their predictor AUC (.749-.776) brackets the real .763.
- **The derangement control on real rows sits on the other side, at .91-.92.**
- So "OR near 1" is not what the form predicts under any match a log allows. This is the C1 checker's note 1, now
  measured. The form's prediction would have to be the **world's** OR, read under the identical match, which means E3
  run on simulated logs. Flight 2 has no such run, and building one is not secondary-tier work.
- The **one-sided sink line does separate**: the rival was found in 16 of 16 seeds and the form in 0 of 24, even at the
  largest leak. Half A sits far below it (.94).
- **Recommendation:** report S4 in the tertiary tier, at the sink line, labelled exploratory. It makes no binding
  prediction.

Deviation: these worlds ran 8 seeds, not the prior's 20. The verdict does not rest on the seed count, because it is the
centring that fails.

## S-G: gaming by rule proxies (TERTIARY ONLY)

**The proxies (step level; Baker's G3 rules, reduced to what the step rows hold).**
- **Fast bottom-out:** hints at least the step's maximum over learners, with that maximum at least 2, and the step
  taking at most 10 s per hint.
- **Rapid guess-and-check:** at least 3 incorrects, with error time of at most 3 s per incorrect.

**Half A.**

| | share |
|---|---|
| any hint | 8.5% of rows |
| hint-first | 2.3% |
| bottom-out proxy (no speed condition) | 1.13% |
| fast bottom-out | 0.13% |
| rapid guess-and-check | 0.16% |
| either flag (G2_share analogue) | **0.26%** (2,238 rows; 366 learners with any flag) |
| learners above 10% flagged (G2_heavy analogue) | **0** |

**Why it is tertiary only.**
- **(a) fails.** Nothing on this tutor's step rows codes gaming independently, so a rule code here is a descriptive
  count (CLAUDE.md, "a construct a model coded").
- The proxy flags **0.26%** of rows. The observer-coded band G2_share is .01-.06, and G2_heavy's is .05-.20. So it is
  not the construct those targets register. A step-level row aggregates the transactions the detectors read.
- **Positivity fails too:** 2,238 flagged rows, below the 10,000 bar.
- **(e) fails:** it needs Step Duration and Error Step Duration.

**C1 S1 (problem-level r of the gaming share against accuracy on unflagged rows; 1,561 problems with at least 50
rows).**
- Real r is **-.295**.
- The control that removes placement but keeps who games (flags deranged within learner) reads -.049 (SD .029).
- Floor: a null world at the real learner shares reads -.059 (SD .031; 3 of 20 at or below -.10). A world with
  placement planted reads -.486, and 20 of 20 are at or below -.10.
- So the instrument sees placement. But its input is the uncoded proxy, and the null is offset by composition, at
  about -.05. That is C1's "world above -.05" condition.
- Report-only, tertiary.

## T-E: effort, time per step (TERTIARY ONLY)

**The proxies.**
- **Rapid wrong:** a step of at most 3 s, first attempt wrong, no hint. It is 0.45% of rows.
- **Slow tail:** a step longer than 4 times the learner's median. It is 14.5% of rows.
- Step Duration's median is 7 s, and 0.1% of rows have none.

**The attention rival** (effort-state record: lapses and low effort vary separately) says the two shares rise together
within a session. Measured within learner across learner-days with at least 20 rows (10,316 learner-days, 625
learners), **r = -.103**.

**Floor.**
- An independent null reads -.003 (SD .011).
- A planted shared day factor reads +.068 (SD .009). It is found, but attenuated: the binomial noise on shares this
  small swamps it.

**Why it is tertiary only.**
- **(b) fails.** effort-state is at rung "none", with no signatures and only a one-sided target.
- **(e) fails.** It needs Step Duration (`ts` differences track it at .44 only).
- **Positivity is thin for the rapid share:** about 3,800 rows.

## T-P: persistence, abandoning a problem view (TERTIARY ONLY)

**The proxy.**
- **Abandoned:** a problem view with fewer distinct steps than the problem's modal count among first views, which the
  learner returns to in a later view.
- It is **4.8%** of 113,054 views on half A (566 learners).
- 83% of first views sit at their problem's mode. 7.4% of views hold a step never completed (Corrects 0).

**The read.**
- The abandon rate rises with wrong first attempts in the view: .013, .044, .072, .092, .094 and .104 for 0 to 5 or
  more.
- The slope is **+.52 log-odds per wrong first attempt, with steps held**.
- Floor: a planted .20 is recovered as .201 (SD .012), and the null reads .001 (SD .012).

**Why it is tertiary only.**
- **(b) fails.** attribution-persistence is at C0, and its rivals (error-run quitting, the mindset mediator) have no
  signatures. So there is no signed prediction that would separate them. Both say quitting rises with the error run.
- **(e) fails.** It needs the problem id, the view number and Corrects.
- **Abandon views are about 5,500,** below the 10,000 bar.
- The slope is confounded with problem difficulty. Within-problem strata would be the tertiary read.

## Text Amendment 2 should carry

**A2.x Secondary endpoint S-H1 (help after an engaged error, by attainment).**
- **Statistic.** On half B's run cache (no new field):
  - An engaged error is a row with CFA 0 and Hints 0. It is paired with the next opportunity on the same KC combination
    within 24 h. The outcome is Hints ≥ 1 on that row.
  - Attainment is each learner's U accuracy over their first 25% of rows in time order. The learners are split at the
    median, with ties going to the bottom half. The shares are read on the remaining 75% of rows, for learners with at
    least one paired error.
  - D = mean share in the top half - mean share in the bottom half. Its 95% CI comes from a learner bootstrap (2,000
    draws, seed 0).
  - Code: `flight2_answerability.h1_parts` and `h1_stat`, copied into a pinned file before G2.
- **Prediction (the model).** D < [sealed] The base harness reads H1_bottom_1101b [sealed] above H1_top_1101b [sealed].
  - Before RUN-OPEN, H1_1101b is recomputed at the bundle's simulator setting and committed. If that recomputation's
    sign differs, the recomputed sign is the prediction.
  - The levels are report-only, against the bands [.05, .20] and [.18, .40] (sign-only).
- **Disconfirming result.** The CI lies wholly above 0, which is the source's ordering (Wood & Wood 1999, top .27 above
  bottom .11).
- **Reading.**
  - `S-H1: PASS` if the CI lies wholly below 0.
  - `S-H1: FAIL` if it lies wholly above 0.
  - `S-H1: NOT SEPARATED` if it spans 0.
  - Each is followed by `, D <v> [<lo>, <hi>]`.
- **Gates in flight.**
  - Positivity: at least 200 learners in each half and at least 10,000 paired errors in each half. Otherwise the result
    is `S-H1: NOT READ (positivity)`.
  - The deranged-attainment control (20 derangements across learners) must have |mean| < .01. Otherwise it is
    `S-H1: NOT READ (control)`.
  - The floor of record is this audit's half-A floor: ±.04 found 20 of 20, null +.0007.
- **Tier.** Secondary. It is reported and never blocks the flight's verdict.
- **Disclosure.**
  - Spent half A reads D -.047 [-.060, -.034] (bottom .106, top .059), so half B is a replication.
  - Attainment is a stand-in for a pre-test.
  - The model's harness age (9.5-10.5) is not the corpus's age (about 14-15).

**A2.y Tertiary (exploratory, no binding prediction, labelled so).**
- **T-S4.** The matched OR of any hint after an engaged error against after a correct answer, matched on E3's P
  (learner × P decile). It is reported against C1's sink line (lower bound > 1.2). It is not a test of the form, whose
  null under any log-feasible match is 1.06-1.17 (this audit).
- **T-G.** The rule-proxy shares (fast bottom-out, rapid guess-and-check) and C1 S1's problem-level r with the
  within-learner derangement control. These are descriptive, because the proxy has no reference coding on this tutor.
- **T-E.** The rapid-wrong share, the slow-tail share, and their within-learner correlation across days.
- **T-P.** The abandoned-view share, and its slope on wrong first attempts within problem.
- **What T-G, T-E and T-P need.** A side file `rows-extra.npz`, holding Step Duration, Error Step Duration, Corrects,
  the problem id and the view number. It is written by `flight2_loader` after RUN-OPEN only, with `rows-main.npz` and
  `rows-no10.npz` unchanged (G4 still byte-equal). The change lands before G2. If the side file is not built, T-G, T-E
  and T-P are `NOT READ (fields)`, and T-S4 still runs.

**Proposed decision line.** "flight 2 secondary and tertiary scope from the answerability check on spent half
A (out/audit/flight2-answerability-2026-11-07.md):
- help-seeking is carried as **secondary S-H1** (help after an engaged error, by attainment half; model D < 0 against
  the source's > 0; half A reads -.047 [-.060, -.034]; floor ±.04 20/20);
- error-triggered help (S4) is **not answerable** as a test (the form's null under the match is 1.06-1.17, and a real
  control reads .91) and is reported tertiary at C1's sink line;
- gaming, effort and persistence are **tertiary only** (rule codes with no reference, or mechanisms with no
  signatures). Their fields need a post-RUN-OPEN side file in flight2_loader before G2."

## Priors against outcomes

| prior | p | outcome |
|---|---|---|
| S-H1 ANSWERABLE | .60 | yes |
| S-S4 ANSWERABLE / NOT ANSWERABLE | .60 / .20 | NOT ANSWERABLE |
| S-G TERTIARY ONLY | .70 | yes |
| T-E TERTIARY ONLY | .75 | yes |
| T-P TERTIARY ONLY | .50 | yes |
| positivity met for help after error | .90 | yes |
| floor detects a planted OR 1.5 (S4) | .85 | yes (16/16) |
| S4 null centred when hints read only the matched P | .80 | **no**: 1.058, with every CI excluding 1, even at sig_u 0 |
| S4 matching leak gives OR > 1.2 under the form | .50 | no (1.17 at most; lower bound > 1.2 in 0 of 24) |
| floor detects H1's .16 gap | .90 | yes (found 20/20; attenuated) |
| the run cache suffices for both help statistics | .85 | yes |
| some tertiary candidate needs a loader change | .50 | yes (all three) |
| ts difference tracks Step Duration at ≥ .7 | .45 | no (.44) |
| an incomplete view is identifiable on ≥ 2% of views | .55 | yes (4.8%) |

Score: S-S4's outcome had p .20 (2.3 bits). The S4 null-centring prior (.80) was wrong. The rest went as expected.

## Limits

- The S4 predictor stands in for E3. E3's P may leak more or less than it does.
- H1's attainment comes from the learner's own early rows. A pre-test would be cleaner, and half B has none.
- No world here is the whole-model simulator. The model's H1 sign comes from the base harness (base-s2), not from the
  bundle setting, and Amendment 2 recomputes it.
- Cost: about 25 minutes of wall-clock compute, at most 3 cores, nice 19. About 1.2 core-hours.
