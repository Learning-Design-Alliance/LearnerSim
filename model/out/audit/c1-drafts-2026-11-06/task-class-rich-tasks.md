# C1 draft: task-class-rich-tasks (rich tasks, settings and task-class knowledge)

Drafted 2026-11-06 by an agent (claude/unspecified), for the certainty ladder in PLAYBOOK §5b. C1 needs three things:
rivals and a null named, a falsification signature against each rival, and conditions written. This is a draft. It
does not change `mechanisms.yaml`.

**Verdict: BLOCKED.** No existing or registrable school-age target separates the form from two of its three rivals:
- **`exposure`:** no dataset links a learner's own task-class experience to rater-scored rich tasks.
- **`no-task-class`:** no dataset crosses task class with setting, so a person × class component cannot be told apart
  from a person × setting one.

Against the third rival, occasion instability, a signature exists and can be computed from published variance
components. The form cannot reach C1 until a data source exists for the first two. That is the finding.

## 0. What was read, and what was not

- **Read:**
  - `mechanisms.yaml` (this record);
  - PLAYBOOK.md lines 200–230 and 314–360;
  - `world.py`, code and docstring only: the v2/v3 docstring on settings and task-class knowledge (lines 66–82), the
    constants (525–530), psi at entry (920–932), the weekly psi step (2142–2143) and `rich_score` (2619–2650);
  - C-task.md §1 and "What this means for the model";
  - the P5_rich_pt clauses, source and estimand blocks in `targets.yaml`.
- **No model output was looked at while these signatures were written.** No file under `out/` was opened, no
  simulator was run, and no score file or `out/discrimination.json` was read. Seen in passing in the P5 record: its
  role note ("carried since S1 … not credited until a right-reason audit"). Seen in this mechanism's record: its
  influence count. No signature below uses either.
- Nothing under a private research folder of the programme was read.

## 1. The in-world form

- A rich task's latent score is
  `eta = A(level) − GAMMA_R overload + ZETA tau + CONTEXT_SD x[person, setting] + SUPPORT support`,
  then a possible early wrong turn (`− CASCADE`, with chance sigmoid(−eta)), plus rater noise N(0, 0.3).
- `overload` counts unautomated elements. Task-class knowledge scales them by `2 sigmoid(−psi[person, class])`.
- psi is standard normal at entry and **fixed** (`G_TASK = 0` since S1). x (out-of-school familiarity with each of 24
  settings, SD 0.6 in the score) is also fixed.
- tau carries the daily effort state and its own daily noise, so it varies by occasion.
- The form therefore claims:
  - (T1) the person × task variance is mostly **stable**: it comes from fixed x and fixed psi;
  - (T2) part of it is organised by **task class**, separately from setting;
  - (T3) none of it is acquired in school during the simulated years;
  - (T4) trained-rater error is small and independent across calls.

## 2. Rivals and the null

| id | Mechanism | Source |
|---|---|---|
| **exposure** | psi grows with each learner's own experience of that task class, so p × t is partly learned and tracks the opportunities the learner had. | STATUS ("the faithful redesign"); C-task §5 (task- and component-specific skill from many varied episodes) |
| **occasion-instability** (added here) | Much of what a one-occasion G study calls p × t is p × t × occasion: a person's fit to a task changes from one sitting to the next. | Shavelson et al. 1993 (p × r × t × o study); Shavelson, Ruiz-Primo & Wiley 1999; Cronbach et al. 1997; Norman et al. 1985 |
| **no-task-class** (null) | No task-class term. p × t comes from settings x and component levels only. | PARSIMONY |

`occasion-instability` is not in `mechanisms.yaml`. It is added here because it is the rival the sources themselves
raise against reading p × t as stable, and the form takes a definite position against it (T1).

## 3. Why P5 cannot be the signature (the rung blocker)

The blocker reads "P5 carried but not credited until a right-reason audit". It is right, and for C1 the reason
matters more than the audit. P5 is the share of p × t in a **one-occasion** person × rater × task design. Every
candidate here can produce a large share there:
- the form, through x and psi;
- `exposure`, through learned psi;
- `occasion-instability`, through daily tau noise and the wrong turn, both of which vary per call;
- the null, through x alone. The docstring says v2 added settings precisely so that p × t could be large without
  task-class terms.

So P5 passing or failing cannot falsify this form against any rival. The audit belongs to C3/C4. The signatures
below are what C1 needs.

## 4. Falsification signatures

### 4a. Against `occasion-instability`: same task, two occasions (observable now)

- **Observable.** A crossed person × task × occasion design: the same rich tasks, scored by trained raters, on two
  occasions some weeks apart. The statistic is the variance ratio σ²(p×t) / σ²(p×t×o, e).
- **What the form predicts.** Above 1 when x and psi dominate the daily terms. Under (T1), the stable parts (fixed x at
  SD 0.6 and fixed psi) carry the person-specific fit, and only tau's daily part, the wrong turn and rater noise vary
  by occasion.
- **What the rival predicts.** Below 1.
- **Real value.** Shavelson et al. 1993, science, p × r × t × o study: p × t 32%, p × t × o (with residual) 59%. The
  ratio is ≈ .54 (derived from the two printed shares). This is one study, grades 5–6, with no standard errors.
- **What sinks the form.** In the world's crossed harness, a ratio of 1 or more against the real ≈ .5. That would
  favour `occasion-instability`, and it would mean the form puts too much of p × t into fixed traits.
- **What counts as a miss.** A judgement, stated before any run: a world ratio outside [.25, 1.0]. That is about a
  factor of two around the one published value, given no standard errors.
- **A second observable from the same design.** Compare two correlations:
  - r(same task, two occasions), which the form predicts is clearly larger;
  - r(different tasks, same occasion).

  Norman et al. 1985 found low correlations "even to two presentations of the same problem" (adults, clinical; ABS),
  which is outside this mechanism's conditions.
- **Registrable.** Yes. A clause on P5's occasion-facet figure is the existing target: the same report's 32% / 59%,
  already noted by blind grader B. The world needs a two-occasion rich-task harness, and no data request is needed.

### 4b. Against `exposure`: does p × t track the learner's own task-class experience?

- **Observable.** For each learner and task class: the learner's recorded opportunities with that class, and that
  learner's person × task residual on a rated rich task of the class.
- **What the form predicts.** Correlation ≈ 0 between in-school exposure and the residual, and a p × t share that is
  constant across the school years. Under (T3) psi is fixed at entry, so school exposure cannot move it.
- **What the rival predicts.** A positive correlation. The class-specific residual should also shift after a unit
  that gives some learners that class.
- **What sinks the form.** r(exposure count, class residual) ≥ +.10 with a CI excluding 0. Or a reliable gain in
  class-specific scores for learners taught that class, against untaught learners matched on component level.
- **Where it could be observed.** **No dataset found.** Two half-leads, both unverified:
  - the Shavelson–Baxter hands-on science studies compared students taught through hands-on and textbook curricula on
    the same performance tasks (from memory, **not read** in any strand here). That is class-level exposure, not
    learner-level;
  - platform logs that record which task classes each learner met, beside rater-scored rich tasks (a designed
    study). This needs its own protocol and does not exist yet.
- **So this signature cannot be observed.** The form cannot reach C1 against `exposure` until one of these exists.

### 4c. Against the null `no-task-class`: is there a person × class component beyond setting?

- **Observable.** A G study with tasks nested in task classes, and settings crossed with classes: several tasks
  sharing a procedure and materials, posed in different settings, and the same settings used across classes. The
  statistic is σ²(p × class) as a share of the total person × task variance.
- **What the form predicts.** σ²(p × class) > 0. The null predicts σ²(p × class) ≈ 0, with all of it in p × setting
  and p × task-within-class.
- **What sinks the form.** σ²(p × class) below 5% of σ²(p × t), its CI touching 0, in such a design. That favours the
  null.
- **What would support the form.** A share of 10% or more. Both thresholds are judgement. They are stated before any
  run, and no source sizes this component at school age.
- **Where it could be observed.** **No school-age dataset found.** Two near misses:
  - Dory et al. 2010 (extended-matching questions, adults, medicine; ABS): reliability rose more with added topics
    than with more items per topic. That points to a person × topic component, but it is out of conditions, and its
    topics confound content with class.
  - The eTIMSS 2019 problem-solving and inquiry tasks (grades 4 and 8; several scored items per scenario; item data in
    the TIMSS IDB): a person × task-cluster component could be estimated, but each scenario fixes both its setting and
    its kind of task, so x and psi cannot be separated. This is unverified, from memory.
- **So this signature cannot be observed** for the null either. A crossed class × setting assessment would have to be
  designed: horizon *years*, new data collection.

### 4d. Rater term (T4): no rival needs it, recorded for completeness

- C-task 1.1 reports trained-rater facets "zero or negligible". Untrained judges contribute more variance than the
  performer (C-task §1, 53–62%).
- The form's independent N(0, 0.3) noise fits the trained-rater condition only.
- Signature: a person × rater or rater-severity component above 10% under trained rubric scoring would sink (T4) for
  these conditions. No current target needs this.

## 5. Conditions

| Field | Value |
|---|---|
| assessment_support | G studies of rater-scored performance assessments (Shavelson et al. 1993; Shavelson et al. 1999; Cronbach et al. 1997), science and maths; adult clinical and job-performance analogues (out of conditions). |
| performance_regime | Typical, low stakes, one task per setting. |
| measurement_assumptions | Trained raters on rubric scoring (rater error small); a continuous score; variance components without standard errors in the main source. |
| temporal_scope | One sitting for P5. Two occasions weeks apart for 4a. A school year for 4b. |
| population_context | Grades 5–6 (the school-age G studies). Ages 9–14 otherwise unsourced. psi's spread (SD 1 at entry) is **unsourced**. |
| claim_support | Variance decomposition (descriptive). No source makes a causal claim about where p × t comes from. |

## 6. What the record would need, if this draft is accepted

- Rivals: add `occasion-instability`. Replace `exposure`'s `discriminating_prediction` ("P5 person x task by exposure")
  with 4b's exposure-residual correlation. Replace the null's ("P5_rich_pt moves") with 4c's person × class share,
  since a one-occasion P5 does not separate them (§3).
- `rung_blockers`: "C1: no target observes person × class apart from person × setting, or task-class exposure beside
  rich-task scores; only the occasion signature (4a) is observable."
- `next_step`:
  - now: register 4a from Shavelson 1993's occasion study and build a two-occasion harness;
  - weeks: read the Shavelson–Baxter curriculum comparisons;
  - years: a crossed class × setting assessment, with exposure logs (needs people: a partner school or platform and a
    protocol).

## Check

Checked 2026-11-07 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `task-class-rich-tasks` record, world.py (`rich_score` l.2619–2650, constants l.525–530), and C-task §1
(Shavelson, Baxter & Gao 1993; Norman et al. 1985; Dory et al. 2010). No model output was opened and the simulator was
not run.

**Verified.**
- The form matches the code:
  - eta = ability(level) − GAMMA_R overload + ZETA tau + CONTEXT_SD x + SUPPORT support;
  - overload's unautomated count scaled by 2σ(−psi);
  - the wrong turn and rater noise N(0, .3);
  - G_TASK 0.
- Shavelson et al. 1993's p × t 32% and p × t × o 59% (ratio about .54) match C-task 1.1. So do the raters' "zero or
  negligible" facets, and Norman's same-problem instability.
- §3's argument that a one-occasion P5 cannot separate any candidate is correct. It answers the blocker.
- `occasion-instability` is a sound addition. The null is stated, and the conditions are written.

**Verdict: REVISE.** The gaps:
1. **The verdict conflates C1 with having data.** 4b (exposure against the class residual) and 4c (σ²(p × class)
   beyond setting) are written signatures. Each has an observable, a direction and a sink threshold stated before any
   run. That no dataset exists blocks C4, not C1. This is the precedent set by the option-elimination and known-state
   checks. Restate the verdict as "C1 as specified; C4 blocked on data (4b, 4c)", and state `rung_blockers` in those
   terms.
2. **4a's in-world prediction is asserted, not derived, and it can be derived from the coded terms.**
   - Two terms vary per call in `rich_score`: tau's fresh N(0, DAILY_SD) draw, ZETA × .45 ≈ .18 SD; and the wrong turn,
     a Bernoulli × CASCADE 1.0, variance at most .25.
   - `w.state` belongs to the learner and the day. Across tasks taken the same day it goes to p × o, not to p × t × o.
     The draft's (T1) groups all of tau with the occasion-varying terms. Separate the two.
   - Rater noise (.3², .09) falls in the residual with p × t × o, as in the source's combined component.
   - The stable p × t part is at least CONTEXT_SD² = .36, plus psi's share.
   - A rough reading therefore puts the form's ratio near or above 1, against the source's .54. That suggests 4a may
     already count against (T1). Write the derivation, or a non-counted harness value, beside the sink rule, so the
     form's own prediction is on record before the comparison.
3. **Minor.** The Shavelson–Baxter curriculum comparisons and the eTIMSS structure are cited from memory, and the draft
   says so. Mark both as read level NONE in the record's sources.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or the 7 Nov check, from this file, the
record in `mechanisms.yaml` and `world.py` (`rich_score`, x drawn N(0, 1) per learner and setting in `build`, the
constants GAMMA_R .5, ZETA .4, DAILY_SD .45, CONTEXT_SD .6, CASCADE 1.0). No model output was opened and the simulator
was not run. Values marked (derived) are worked by hand from `rich_score`.

**1. The verdict (check gap 1).** Restated: **C1 as specified; C4 blocked on data (4b, 4c).** 4b and 4c are written
signatures with an observable, both directions and a sink stated before any run; that no dataset exists blocks C4.

**2. 4a's in-world prediction, derived (check gap 2).** In a person × task × occasion design with one task per setting,
the terms of `rich_score` fall into the G-study components as follows:
- **varies by call (p × t × o, with residual):** tau's fresh N(0, DAILY_SD) draw, through ZETA: (.4 × .45)² = **.0324**;
  the wrong turn, CASCADE × a Bernoulli(σ(−eta)) indicator, whose within-person-task variance across occasions is
  E[p(1 − p)] ≤ **.25**; rater noise N(0, .3): **.09**. Total at most **.372**.
- **learner and day (p × o, not p × t × o):** `w.state`, which is the same for every task taken that day. The check is
  right that the draft put all of tau in the occasion-varying terms; only its fresh daily draw is.
- **stable person × task (p × t):** CONTEXT_SD × x[person, setting], x ~ N(0, 1), so **.36**, independent of every other
  term; plus non-negative parts from psi (task class), the component profile of each task (A(level) and overload
  differ by task for a learner) and the wrong turn's mean differing by task.
- So the form's ratio σ²(p × t) / σ²(p × t × o, e) is **at least .36 / .372 = .97** (derived; ≥ 3 if the wrong turn is
  rare), whatever psi and the components contribute.
- **The rival, specified by its source:** occasion-instability puts p × t × o well above p × t, as Shavelson et al.
  1993 found (p × t 32%, p × t × o with residual 59%: ratio **.54**).
- **Rules (replacing the draft's [.25, 1.0] window):** with m = (.54 + .97)/2 = **.755**, a ratio interval that includes
  .54 and lies wholly below .755 sinks the form in favour of occasion-instability; one that includes .97 or more and lies
  wholly above .755 sinks the rival. **On the published point value (.54, no standard errors) the form is already on the
  wrong side**: recorded as a finding for C4 (a single study, grades 5-6, no SE, so not counted as a sink), and as the
  reason the record's T1 (p × t mostly stable) is suspect.
- The second observable (r same task across occasions against r different tasks same occasion) stays supporting.

**3. Read levels (check gap 3).** The Shavelson-Baxter curriculum comparisons and the eTIMSS 2019 task structure are
cited from memory: **read level NONE**, recorded so in the record's sources.

**4. Rivals for the record:** exposure (4b, its discriminating prediction replaced by 4b's exposure-residual
correlation); no-task-class, the null (4c, replaced by the person × class share); occasion-instability (added; 4a).

**Verdict after revision: C1 as specified; C4 blocked on data (4b, 4c).** 4a is derived from the form and observable
on a published value that already points against T1.

**Revision round 2 (answering the first cross-family check, below).** The check is right on both counts: the fresh
tau draw and the wrong turn are correlated (a low draw makes a wrong turn likelier), so their variances do not add, and
`w.state` can reach p × t × o through the wrong turn, whose chance differs by task. The bound of round 1 (.97) is
withdrawn, and so is the statement that the published .54 is already on the form's wrong side **by that derivation**.
The form's ratio is computed instead, by the crossed design itself:
- **Computation** (`diag/c1_rich_occasion.py`): P5's own 12 tasks and 400 learners (as `patterns.p5_p6_rich` draws
  them), scored at day 300 and again 15 school days later, the ratio estimated from the p × t × o ANOVA with one rater
  call per cell (rater noise in the residual, as the source's combined component). Every interaction the check names
  is inside it. World defaults, seeds 0-2: σ²(p × t) **10.73 / 10.81 / 10.56**, σ²(p × t × o, e) **.198 / .207 / .206**,
  ratio **54.2 / 52.3 / 51.4**. The p × t component is dominated by the tasks' different component profiles (each task
  reads five components across two domains, and a learner's levels differ across them), not by x or psi.
- **Rules (replacing round 1's):** the form's ratio (about 52) and the rival's (.54, the source) are two orders of
  magnitude apart, so the midpoint is taken on the log scale: **√(.54 × 52) ≈ 5.3**. A ratio interval that includes .54
  and lies wholly below 5.3 sinks the form in favour of occasion-instability; one that includes the form's computed
  value and lies wholly above 5.3 sinks the rival. The published .54 has no standard errors (one study, grades 5-6), so
  it is recorded as pointing strongly against the form, for C4, and not counted as a sink until a registered value with
  an interval exists. What it points at is T1 together with the size of the component-profile term, not psi alone.

**Revision round 3 (answering the second cross-family check, below).** The record is changed now, before the rung:
its `rung_blockers` reads "C1 as specified (this file), pending its independent check; P5 cannot be the signature;
C4 blocked on data (4b, 4c)", and its `sources` carry the two memory-cited leads (the Shavelson-Baxter curriculum
comparisons; the eTIMSS 2019 task structure) with **read level NONE**.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 7 Nov check and the revision rounds (prompt: `c1_crosscheck.py`, the brief the pass
used; $0.02-.03 a call). Three rounds:
1. REVISE: the hand bound (.97) treated correlated terms as additive and put all of the day state in p × o. Round 2
   (the ratio computed by the crossed design, `diag/c1_rich_occasion.py`: about 52).
2. REVISE: the record's blockers and sources not yet changed. Round 3 (changed before the rung).
3. **PASS**: all three gaps answered; new problems none.

## Note 20 Nov 2026 (row 258): the source's table read

Shavelson, Gao & Baxter, *Sampling Variability of Performance Assessments*, CSE Technical Report 361 (CRESST; the
preprint of Shavelson, Baxter & Gao 1993, JEM 30(3), 215-232, doi:10.1111/j.1745-3984.1993.tb00424.x), read in full
from the CRESST copy. Table 3 (p. 12), person x rater x task x occasion G study, science notebooks, 26 students, 2 tasks
(Bugs, Paper Towels), 2 raters, 2 occasions (May and October): p .07 (4%), pt .63 (32%), pto 1.16 (59%), prto,e .08 (4%),
every other component .01 or less.
- The 59% is pto alone; the residual prto,e (4%) is a separate component. This file's "p x t x o (with residual) 59%"
  is therefore slightly wrong. With one rater call per cell, as `diag/c1_rich_occasion.py` scores, the world's residual
  corresponds to pto + prto,e, so the comparable source ratio is .63 / (1.16 + .08) = **.51** (the .54 above is pt over
  pto alone). The log-scale midpoint of 4a becomes sqrt(.51 x 52) = **5.1** (was 5.3). Direction checked: in the source
  pt < pto; in the world pt (about 10.7) far exceeds the residual (about .20). The ratio is unitless and the facets match,
  so the factor of about 100 is not a definitional or units mismatch.
- The source's occasions are five months apart, across a summer, not weeks. At that spacing in the world (days 170 and
  205, across SUMMER_AT 180; `diag/c1_rich_occasion.py <seed> 170 205`, spent seeds 0-2) the ratio is **43.1 / 40.3 /
  39.9** (pt 11.82 / 11.91 / 11.67, residual .274 / .296 / .293). The spacing explains little of the gap.
- The source's sample is small and homogeneous (n 26, high scorers; one task, rater and occasion gives G .04), and it has
  no standard errors. The verdict above stands: recorded for C4, not counted. For V1 the miss is disclosed
  (`out/release/disclosures-draft.md` section 13).
