# C1 draft: belonging-identity (Belonging, identity and agency)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml`, `targets.yaml`, `world.py` or the decision log is changed; a reviewer moves the record.

**Rung blockers addressed** (`certainty.rung_blockers`): "C1: rivals without signatures; B1 off-age". Both are
in scope: §3 gives a signature against each rival and the null, and §3.1 and §5 name on-age (grade 4–5) data where B1
could be re-registered.

## 0. How this was written (blindness record)

- **No model output for this mechanism was opened while writing the signatures.** Not opened: `traces/belonging_rig1/`
  (README and `out/rig1.json`), `out/discrimination.json`, the STATUS pattern table, any `out/` file naming B1, G4 or
  P7, any score or windtunnel output. The simulator was not run.
- Read: PLAYBOOK.md 200–230 and 314–360; the `belonging-identity` record in `mechanisms.yaml`;
  `a literature note` §5, §6, proposed mechanism (2), pattern table (3) and
  Unverified (4); `world.py` code only (docstring v5d l.195–215; `belonging()` l.1312; skipping l.1918–1921; protest
  l.1781; `weekly_belonging()` l.2280–2301; constants l.559–562); `targets.yaml` entries B1_test and G4_skip (band,
  source, estimand, harness statistic and declared mismatches only); `DATASETS.md` (what is on hand).
- **Model output seen incidentally, not used:** the record's `harness_note` and `rung_evidence` carry the rig-1 values
  for B1_test (isolated [sealed], null [sealed], integrated [sealed]) and the record's `performance` block says which patterns fail.
  These were on the screen when the record was read. No threshold below was set from them; every threshold comes from a
  source or is labelled a judgement.

## 1. The in-world form (as coded)

- Belonging per learner and domain = afford[class] · σ(app_trait + app_state). afford = σ(N(AFF_MEAN 1.5, AFF_SD 1.0)), one
  value per class, in (0, 1); app_trait ~ N(APP_MEAN 1.0, APP_SD 0.8).
- Weekly: app_state += RHO_APP (0.15) · (BS_TEACH 0.5 · tsup + BS_PEER 0.3 · peer + BS_REC 0.3 · z − BS_STEREO 0.5 ·
  stereo · max(0, −z) − app_state), where z is standing in class, `stereo` marks learners exposed to a domain stereotype
  (STEREO_SHARE 0.3, a feature of the setting) and `peer` (RELATIONAL on) is half friend count, half help given.
- Identity: ident += RHO_ID (0.03) · (logit belonging + ID_REC 0.5 · z − ident). Identity weights the pull of the class
  goal climate (low identity moves away from it) and adds IDC · identity · yesterday's difficulty to effort (Oyserman).
- Behaviour channels from belonging: skipping logit − BEL_SKIP (0.8) · (belonging − 0.5); protest logit PROT_BASE (−8)
  − PROT_K (1.5) · logit belonging; agentic engagement = ½ mastery goal + ½ logit belonging + noise, which moves teacher
  support next week (tsup += RHO_TS · (warmth + TS_AE · ae − tsup)).
- So belonging reaches achievement only through behaviour (skipping, effort, protest, teacher support), and standing z
  feeds back into belonging: the in-world B1 correlation is part effect and part reverse path by construction.

Every constant above is a judgement constant (record: 17 judgement, 1 structural, 0 sourced or fitted). Read from the
equations alone, standing enters the appraisal target with weight 0.3 against an appraisal trait of SD 0.8 and teacher
support at weight 0.5, so the form implies belonging is **mostly not standing**. Its exact r(belonging, standing) is not
derived here (that would need the prior-predictive check of PLAYBOOK §5 step 3, not a counted run).

## 2. Rivals and null

| id | mechanism | source |
|---|---|---|
| null (no-belonging) | belonging may exist as a state but has no effect on behaviour or achievement | the record (`null_model: no_belonging`; PARSIMONY) |
| standing-only | belonging is standing in class (plus noise); no separate teacher, peer or stereotype inputs | the record |
| additive (named in the sources, not in the record) | appraisal and affordance add rather than multiply | recorded for the reviewer; Walton et al. 2023 is the test (§3.4) |

## 3. Falsification signatures

### 3.1 In-world vs standing-only: how much of belonging is standing (B1's upper edge)

**Observable.** r(self-reported belonging, achievement) across learners, and r(belonging, class-relative standing)
where the data allow class standing to be computed.
**Targets and data.** Existing: `B1_test` (Korpershoek et al. 2020, read FULL: achievement r = [sealed] [[sealed], [sealed]], 54
studies; tests alone .12 [.06, .19]; middle school .19, high school .17; grades 6/7–12, OFF age). On hand: PISA 2022
BELONG with maths plausible values (age 15). Registrable on-age: ECLS-K:2011 grade 5 school belonging with the spring
grade-5 and grade-4 maths thetas (free public-use file, not on hand; `DATASETS.md`); TIMSS 2019 grade 4 sense of school
belonging (scale named from memory; confirm in the 2019 user guide before registering).
**Direction and size.** Standing-only makes belonging a near-function of standing, so r(belonging, achievement) should
approach r(standing, achievement) times the belonging scale's reliability: with any reliability above .7 that is well
above .30. The in-world form predicts a weak positive r, inside .05–.30, because most belonging variance comes from the
appraisal trait and teacher support. **Sinks standing-only** if r(belonging, achievement) ≤ .30 with r(standing,
achievement) ≥ .6 in the same data (Korpershoek's .18 already sits there for secondary pupils). **Sinks the in-world
form in favour of standing-only** if an on-age dataset gives r(belonging, standing) ≥ .5 after correction for the
belonging scale's reliability.
**Caveats.** School belonging (all sources) is not the model's maths belonging (declared mismatch in targets.yaml); no
dataset found at any age measures maths-specific belonging, so this signature tests the general construct only.

### 3.2 In-world vs standing-only: the ordering with mastery goals (B1's second half)

**Observable.** r(belonging, mastery-approach goals) against r(belonging, achievement) in the same learners.
**Targets.** Korpershoek 2020 Table 3 (FULL): mastery approach .34 [.23, .44] (8 tests) against achievement .18.
Registrable: PISA 2018 BELONG, MASTGOAL and maths (public, not on hand; `DATASETS.md` "B1, both halves"); age 15.
**Direction.** Standing-only predicts r(belonging, achievement) ≥ r(belonging, mastery) unless mastery goals track
standing more closely than achievement does. **Sinks standing-only** if r(bel, mastery) − r(bel, achievement) ≥ .10 with
the difference's CI excluding 0 (the source gives .16). **The in-world prediction is not determined by the equations**:
belonging moves agentic engagement and, through identity, the pull of the class climate on goals, but no term moves
mastery goals toward belonging directly. So this ordering can sink standing-only but cannot, as the form stands, sink or
support the in-world form; a prior-predictive check must say which way the form points before it is registered.

### 3.3 In-world vs no-belonging: belonging predicts later behaviour net of standing and goals

**Observable.** Partial association of belonging at wave t with (a) skipped or missing assigned work and absence, and
(b) achievement at t+1, controlling achievement at t and goal orientations.
**Targets and data.** Literature: Korpershoek 2020 abstract (I2 5.3): "a small negative correlation ... with absence
and dropout rates" (pooled r not read; not in the target registry's locator). ECLS-K:2011 cannot carry it: belonging is asked
only in grade 5, the last wave, so no later achievement follows it. Registrable: HSLS:09 (on hand, grade 9 → 11; whether a school-belonging scale is in the public file is to be
confirmed in its codebook before registering; X1MTHID is maths identity, not belonging).
**Direction and size.** No-belonging predicts both partials ≈ 0 (belonging moves nothing). The in-world form predicts a
negative partial with skipping (BEL_SKIP) and a positive one with later achievement. Judgement thresholds, to be fixed at
registration: **sinks the in-world form** if the partial β of belonging on next-wave achievement is ≤ .02 with upper CI <
.05 in a sample of thousands, with a detection floor passed at a planted β of .05; **disfavours no-belonging** if the
partial is ≥ .05 with lower CI > 0.
**Caveat.** Observational: a positive partial can come from a confounder, so this signature can sink the in-world form
(a null partial) more cleanly than it can sink no-belonging. The causal test is §3.4.

### 3.4 In-world vs no-belonging and vs additive: an appraisal intervention works only where membership is offered

**Observable.** Effect of a randomised belonging (appraisal) intervention on persistence or achievement, by site-level
affordance.
**Targets.** Walton et al. 2023 (I2 5.2, ABS): N = 26,911 at 22 institutions; raised first-year full-time completion,
"effective only when students' groups were afforded opportunities to belong". Walton & Cohen 2007/2011 (grades of Black
but not White students). Effect sizes not read (I2 Unverified). College only.
**Direction.** No-belonging predicts no effect of the intervention anywhere. The in-world multiplicative form (afford ·
σ(appraisal)) predicts an effect that rises with affordance and is ≈ 0 where affordance is low; an additive rival predicts
the same effect at every affordance. **Sinks no-belonging** if the pooled effect is positive with CI excluding 0 (the
abstract says it is); **sinks additive in favour of the in-world form** if the effect at low-affordance sites is under a
third of that at high-affordance sites. No size was read and **no school-age trial or dataset is held**; the trial's data
are not public as far as `DATASETS.md` records. The world has no intervention arm, so the harness would also need one.

### 3.5 Sub-claims with no rival in the record (for the reviewer)

- **Stereotype sensitivity** (BS_STEREO; Walton & Cohen 2007, Good et al. 2012): the in-world form predicts a steeper
  belonging–standing slope below the median for exposed learners. A standing-only or no-stereotype rival predicts equal
  slopes. Observable: slope of maths identity on maths score by sex below the median in HSLS:09 (on hand; identity as a
  stand-in for belonging, grade 9). No size read (abstracts only); the world's exposure is a setting share, not sex, so
  the mapping must be declared.
- **Agency** (TS_AE; Reeve 2013, N = 302 middle school, 3 waves): agentic engagement at t predicts change in perceived
  autonomy support at t+1; a null predicts zero. Size not read (ABS), no dataset held, and the world's lag is one week
  against a semester.
- **Identity → effort by difficulty** (IDC; Oyserman et al. 2006) and **protest** (PROT_*): no observable on any target
  or held dataset was found; I2 §7 found no prevalence data for deliberate wrong answering at school age.

## 4. Conditions (proposed)

- **assessment_support:** correlational meta-analysis of school belonging (Korpershoek 2020, secondary); randomised
  college trials (Walton et al. 2023; Walton & Cohen 2007, 2011); longitudinal mediation in college calculus (Good 2012).
- **performance_regime:** typical school work; skipping and absence as the behaviour channel.
- **measurement_assumptions:** self-reported school (not domain) belonging, uncorrected for reliability; latent maths
  belonging in the world is a declared mismatch.
- **temporal_scope:** weeks (appraisal, RHO_APP) to years (identity, RHO_ID); every sized source is cross-sectional or
  covers at most a college year.
- **population_context:** secondary pupils and US college students; nothing sized below grade 6. The model's ages 8.5–10.5
  are outside every sized source.
- **claim_support:** state-to-achievement associations (3.1–3.3); causal effects only at college (3.4).

## 5. Verdict

**C1-READY DRAFT, with the vs-null signature observational at school age.** Rivals and null are named, each has a
signature with a direction and a size threshold, and conditions are written. Against standing-only the signatures are
strong and already sized (B1's .18 against what a standing function would give; mastery .34 > achievement .18). Against
the null the causal signature (3.4) exists only for college students and has no size read; at school age only the
observational partial (3.3) is available, which can sink the in-world form but not cleanly sink the null.
**The "B1 off-age" blocker:** an on-age re-registration is possible from ECLS-K:2011 grade 5 (free, needs download and a
`data/data-sources.json` entry) or TIMSS 2019 grade 4 (scale to confirm); both measure school, not maths, belonging and
both are cross-sectional for belonging, so they carry 3.1 to age 10–11 but not 3.3. Before registering 3.2, run the
prior-predictive check so the in-world form's own ordering is known.

## Check

Checked 2026-11-07 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `belonging-identity` record, I2 §5–6 and its Unverified list, the B1_test entry in `targets.yaml` (band, sources,
mapping basis; no model values used), and DATASETS.md. No model output was opened and the simulator was not run.

**Verified.**
- Walton et al. 2023 (N 26,911, 22 institutions, "effective only when students' groups were afforded opportunities to
  belong") matches I2 5.2. Reeve 2013 (N 302, 3 waves) matches I2 6.4.
- Korpershoek's r .18 [.15, .21] (54 studies) and tests .12 [.06, .19] match the B1 registry, whose mapping basis cites
  the full text's Tables 2–3. I2's "pooled r not read" is out of date on this point, not the draft.
- ECLS-K:2011, PISA 2018 and HSLS:09 are listed in DATASETS.md as the draft says.
- Rivals and the null are named. The conditions are written. 3.3 and 3.4 are observable and directional, and each
  states what would sink the form.

**Verdict: REVISE.** The gaps:
1. **3.1's in-world prediction is B1's band, not the form's.** "The in-world form predicts ... inside .05–.30" is the
   registered band of B1_test. A band is not a prediction of the form. The draft says r(belonging, standing) "is not
   derived here".
   - It can be bounded from the equations already written in §1. Standing enters the appraisal target at weight .3,
     against an appraisal trait of SD .8 and teacher support at weight .5. So r(appraisal, z) is at most about .3/.86
     ≈ .35 before afford and the sigmoid attenuate it.
   - State that bound, or a prior-predictive value, as the form's prediction. Then check that it lies clearly below
     the ≥ .5 sink, and that the standing-only prediction lies clearly above it.
   - Also, "Korpershoek's .18 already sits there" overstates the source. Korpershoek reports no class-standing
     correlation, so the joint condition (r(standing, achievement) ≥ .6 in the same data) cannot be checked there.
2. **3.2 does not separate the in-world form.** The draft says so: the form's ordering is not determined. That leaves
   standing-only with two signatures and the form with one (3.1). This is acceptable only if 3.1 is sized as in gap 1.
   Otherwise, run the prior-predictive check the draft asks for before C1 is claimed, not just before 3.2 is
   registered.
3. **The "B1 off-age" blocker is routed, not answered.** Naming ECLS-K:2011 grade 5 and TIMSS 2019 grade 4 is the
   right route. The TIMSS scale is named from memory, and neither dataset is on hand. An off-age band is a target
   (C5) matter, not a specification one. Either move it out of the C1 blockers in the record, with the route
   recorded as the next step, or keep C1 open until the on-age band is registered. Say which.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or the 7 Nov check, from this file, the
record in `mechanisms.yaml`, `world.py` (`belonging`, `weekly_belonging`, `weekly_beliefs`' class-relative z) and
two sets of model values, both disclosed: (a) a prior-predictive check of the form written for this revision
(`diag/c1_belonging_pp.py`: world defaults, N 1,500, one school year, seeds 0-2; it reads only belonging and the
class-relative standing z, no target statistic), and (b) the base reads of the agentic-engagement statistics in the
floor (`diag/README.md`, row 222: spent seeds 0-3, development evidence), used only to state what the
form predicts against the five rivals the record gained on 19 Nov. No B1, G4 or P7 value was read. Thresholds below
are fixed rules (midpoints between the form's value and the rival's), not fitted to any target.

**1. 3.1's in-world prediction, sized from the form (check gap 1).** The check's bound (.3/.86 ≈ .35 for
r(appraisal, z)) holds only with teacher support and peer input independent of standing. In the form they are not:
standing raises belonging, belonging raises agentic engagement (½ logit belonging), engagement raises teacher support
(TS_AE), and support feeds appraisal (BS_TEACH .5); peer input carries help given, which tracks knowledge. So the bound
is not the form's value, and the prior-predictive check is needed, as the check's gap 2 allows. At world defaults the
within-class r(belonging, standing averaged over the second half-year) is **.498, .453 and .470** (seeds 0-2; .44 with
one week's z). This is latent belonging against latent standing, so it is the value an observed r should be compared
with **after** correcting both for reliability. The form therefore predicts a disattenuated r(belonging, class
standing) of about .45-.50, and the draft's ≥ .5 sink is withdrawn: it sits on the form's own value. Rewritten:
- **Standing-only predicts** a disattenuated r near 1: belonging is standing plus noise, and the noise is what the
  reliability correction removes (a stable non-standing component would be the form's appraisal trait, not this
  rival).
- **Sinks the form in favour of standing-only:** a disattenuated within-class r(belonging, standing) whose interval
  lies wholly above .75 (the midpoint between the form's .47 and standing-only's 1).
- **Sinks standing-only:** an interval wholly below .75.
- **A second signature, the one the form most clearly makes (3.1b).** The residual of belonging after standing is
  almost wholly stable in the form: its mid-year to year-end correlation is **.980, .980 and .981** (seeds 0-2), the
  appraisal trait (SD .8) and the class affordance being fixed. Standing-only predicts a residual stability of 0 once
  the scale's own retest reliability is removed. **Sinks the form in favour of standing-only:** a reliability-corrected
  half-year residual stability with an interval wholly below .5; **sinks standing-only:** an interval wholly above .5.
  (The form's .98 is high for a belonging scale; if data put it well below, that is a C4 miss on RHO_APP and the
  trait's share, not evidence for standing-only, unless it falls below .5.)
- **Struck:** "Korpershoek's .18 already sits there". Korpershoek reports no class-standing correlation, so the joint
  condition cannot be checked on that source; 3.1 needs a dataset with both standing and belonging.

**2. 3.2 (check gap 2).** It stays a signature against standing-only only. With 3.1 and 3.1b sized from the form, the
form now has two signatures against standing-only and the check's condition is met. 3.2's ordering in the form is not
stated and 3.2 is not used for or against the form.

**3. The off-age blocker (check gap 3).** Moved out of the C1 blockers, as the check offers: an off-age band is a
target (C5) matter. The route stays as the record's later step: ECLS-K:2011 grade 5 school belonging (free public-use
file, not on hand; needs a `data/data-sources.json` entry) or TIMSS 2019 grade 4 sense of school belonging (the scale's
name to be confirmed in the 2019 user guide, since it was named from memory).

**4. The five agentic-engagement rivals added to the record on 19 Nov, each signed.** Observable: the
correlation, in on-age learners, of agentic engagement with the named state, read in the world by the statistic
of the same name. The form's value is the base read; each rival's is the read under its switch at its prior
centre. Each sink is an interval wholly on the rival's side of the midpoint:

| rival | statistic | form | rival | sinks the form in favour of the rival |
|---|---|---|---|---|
| ae-goal-at-source-size | r(engagement, mastery goal) | .666 | .232 (prior r .28 [.11, .43]) | interval wholly below .45 |
| ae-goal-general | r(engagement, performance-approach) | .116 | .323 | interval wholly above .22 |
| ae-interest | r(engagement, value) | .294 | .618 | interval wholly above .46 |
| ae-efficacy | r(engagement, self-concept) | .199 | .537 | interval wholly above .37 |
| ae-autonomy-support | r_ae_tsup (support before the week, engagement after) | .489 | .575 | interval wholly above .53, read through the same lag as the source's within-person path |

- The form predicts the first, rivals the other four, so a datum can sink the form toward one rival while leaving the
  others. ae-interest and ae-efficacy are near-equifinal inside the model (value and self-concept r about .94): each
  raises the other's statistic by about two thirds of its own rise. Their separating statistic is r(engagement, value)
  minus r(engagement, self-concept): the form gives +.10, ae-interest +.21, ae-efficacy -.04; an interval wholly below
  +.03 favours ae-efficacy, wholly above +.155 ae-interest.
- Observed correlations are compared with these after correcting for both scales' reliability, since the world's
  states are latent. The sources (Jiang & Zhang 2021, Reeve 2013, Jang et al. 2024) are undergraduate or secondary:
  off-age, which is a C5 matter.

**Verdict after revision: C1-READY.** Gap 1 is answered by sizing the form's own prediction (prior-predictive) and
moving the sink; gap 2 by giving the form two sized signatures against standing-only; gap 3 by moving the off-age
item to the C5 route. Every rival in the record and the null now has a signature (null: 3.3, 3.4; standing-only: 3.1,
3.1b, 3.2; additive: 3.4; the five engagement rivals: item 4). Conditions as in §4.

**Revision round 2 (answering the first cross-family check, below).**
- **Gap 3 in the record.** The record's `rung_blockers` is changed now, before the rung: "B1 off-age" is removed from
  the C1 blockers and recorded as the C5 route in `next_step` (ECLS-K:2011 grade 5; TIMSS 2019 grade 4, scale to
  confirm). It is not a specification matter.
- **The additive rival's sink.** The form is multiplicative (afford × σ(appraisal)): an appraisal intervention moves
  belonging in proportion to the class affordance, so its effect at low-affordance sites is a fraction of its effect at
  high-affordance sites (roughly the ratio of their affordances). Additive predicts equal effects. **Sinks the form in
  favour of additive:** a low-to-high-affordance effect ratio whose interval lies wholly above 2/3 (both effects
  positive). **Sinks additive in favour of the form:** a ratio whose interval lies wholly below 1/3 (as drafted).
  Between the two, neither is sunk.
- **The autonomy-support row, corrected.** r_ae_tsup is a lagged correlation, not the source's within-person path, so it
  is kept only as the direction the switch moves (.489 to .575), not as the observable. The observable is the
  within-person cross-lagged path from support at one wave to agentic engagement at the next, estimated by the same
  RI-CLPM on the world's weekly panel aggregated to the source's wave spacing as on the data (Jang et al. 2024's
  design). The form predicts a positive path (support reaches engagement through belonging, BS_TEACH); the rival a
  larger one. Its two values are computed by that estimator in the world before registration (C4 work); the sink is
  fixed now as a rule: **an interval wholly above the midpoint of the form's and the rival's paths sinks the form in
  favour of ae-autonomy-support; wholly below it sinks the rival.**

**Revision round 3 (answering the second cross-family check, below).**
- **The additive sink, with the affordance values stated.** In the form an appraisal intervention that moves σ(appraisal)
  by Δ moves belonging by afford × Δ, so on the belonging scale its effect at a site is proportional to that site's
  affordance. The world's affordance is σ(N(1.5, 1)) per class: its bottom and top deciles of classes sit at .554 and
  .942 (derived), so the form's low-to-high effect ratio between them is **.589**; the additive rival's is **1**. The
  signature compares sites in the trial's bottom and top deciles of measured affordance, mapped to the world's deciles
  (a mapping assumption, stated: the trial's site indicator ranks affordance as the world's afford does). **Sinks the
  form in favour of additive:** a ratio interval wholly above .794 (the midpoint). **Sinks additive:** wholly below
  .794. The draft's "under a third" is replaced by this rule. On quartiles the form's ratio is .774, too close to 1 to
  separate, so deciles (or a continuous affordance slope) are required.
- **The autonomy-support signature, rebuilt so its ordering follows from the equations.** In the form, engagement is
  ½ mastery goal + ½ belonging logit + independent noise: given this week's belonging and goal, last week's support adds
  nothing. Its partial is **0 by construction**. The rival adds AE_AUT_W × z(last week's support) at its prior centre
  .12 (standardised, AE_SD_REF scaling), so its partial is **+.12**. Observable: the within-person partial of agentic
  engagement at wave t on support at wave t-1, controlling belonging and mastery goal at wave t as latent variables
  (so their measurement error does not leak support's association through them). **Sinks the form in favour of
  ae-autonomy-support:** a partial whose interval lies wholly above .06; **sinks the rival:** wholly below .06. The
  lagged correlation r_ae_tsup is dropped as an observable.

**Revision round 4 (answering the third cross-family check, below).**
- **Additive: group means, and the observable is belonging.** The mean affordance of the world's bottom decile of
  classes is **.441** and of its top decile **.960** (derived from σ(N(1.5, 1)), 4 million draws), so the form's
  low-to-high ratio of the intervention's effect is **.459**; additive's is 1. The observable is the intervention's
  effect on **measured belonging** at the site (the form's proportionality holds on the belonging scale; persistence or
  completion, Walton et al. 2023's outcome, passes through skipping and the rest and is not used for this signature).
  **Sinks the form in favour of additive:** a ratio interval wholly above **.729** (the midpoint); **sinks additive:**
  wholly below .729. This replaces round 3's .589 and .794, which used decile cut points.
- **Standing-only, defined so its predictions follow.** The rival is taken as the record states it, "belonging is
  standing in class": belonging = f(standing) + error, the error independent across waves (measurement and transient
  state). A stable component of belonging that standing does not explain is a different account, and it is the form's
  appraisal trait and class affordance. Under that definition, after correcting for the scale's reliability, the
  disattenuated r(belonging, standing) is 1 and the residual's half-year stability is 0, as 3.1 and 3.1b say. A rival
  with a stable non-standing component is not standing-only, and is not signed here.
- **Autonomy-support: the coefficient on a stated scale, and no within-person claim.** Observable: the pooled partial
  slope of agentic engagement, in units of its cohort SD that week, on last week's support, in cohort-z units,
  controlling the week's belonging logit and mastery goal (latent). The form: 0, since engagement's equation has no
  support term given those two. The rival's term is AE_SD_REF × AE_AUT_W × z(support) = .79 × .12 = .095 engagement
  units per SD of support; the base engagement SD is .78 (read), so with the term added the slope in SD units is
  .095 / √(.78² + .095²) = **.121**. **Sinks the form in favour of ae-autonomy-support:** a slope interval wholly above
  .06; **sinks the rival:** wholly below .06. The source's within-person RI-CLPM path (Jang et al. 2024, .12) is a
  different estimand; mapping one to the other is a target (C5) matter, recorded, not assumed.

**Revision round 5 (answering the fourth cross-family check, below).**
- **3.1, for any f and with transient error removed.** The statistic becomes the share of belonging's variance that
  standing explains by any function: the correlation ratio η² of belonging on standing (20 standing bins), not a
  Pearson r, so a nonlinear f is covered. The correction uses **short-interval retest reliability** (days, within one
  standing measurement), not internal consistency, so transient state as well as measurement error is in the error
  term the correction removes. Under standing-only (belonging = f(standing) + error independent across waves) the
  corrected η² is 1. In the form, latent belonging against latent half-year standing gives η² **.289, .241 and .257**
  (seeds 0-2, `diag/c1_belonging_pp.py`; the linear r is .45-.50). **Sinks the form in favour of standing-only:** a
  corrected η² interval wholly above **.63** (the midpoint of the form's .26 and 1); **sinks standing-only:** wholly
  below .63. This replaces the disattenuated-r rule of the first revision.
- **3.1b on the same footing.** The residual of belonging after the binned standing function has a mid-year to
  year-end correlation of **.979-.980** in the form (seeds 0-2). Under standing-only, with the error independent across
  waves, that residual's stability is 0. Measured over half a year, corrected for the short-interval retest
  reliability: **an interval wholly below .5 sinks the form in favour of standing-only; wholly above .5 sinks
  standing-only.** So the 3.1 comparison the check's gap 2 depends on is now stated on a statistic whose two
  predictions follow from the definitions.
- **Autonomy-support, the scale corrected.** The rival's term adds .79 × .12 = **.095** raw engagement units per cohort
  SD of last week's support, and the form adds 0. In SD units the slope is .095 / SD(engagement under the rival). That
  SD includes the covariance of base engagement with lagged support: taking lagged r .489 as that correlation,
  var = .78² + .095² + 2 × .095 × .489 × .78 = .690, SD .831, slope **.114**; with no covariance it is .122. The rule
  uses the smaller: **a slope interval wholly above .057 sinks the form in favour of ae-autonomy-support; wholly below
  .057 sinks the rival.** (In raw units the rule is .0475.)

**Revision round 6 (answering the fifth cross-family check, below).**
- **The rival's f constrained, and an estimator that recovers it.** Standing-only is taken as belonging = f(standing) +
  error, with f **monotone non-decreasing** (higher standing, more belonging: the direction the record's rival and every
  standing account give) and the error independent across waves. The estimator is **isotonic regression** of belonging
  on standing, two-fold cross-fitted; isotonic regression is consistent for any monotone f, so under the rival the
  corrected explained share tends to 1 and the residual's stability to 0 as n grows (the 20-bin estimator of round 5
  is withdrawn: it does not recover an arbitrary f). In the form, the explained share of the monotone fit is **.316,
  .272 and .282** (seeds 0-2), and the residual after it has a mid-year to year-end stability of **.979-.980**.
- **Rules (replacing round 5's):** with the short-interval retest correction of round 5, and a sample large enough that
  the cross-fitted isotonic fit recovers a planted monotone f to an explained share of .9 or more (a detection floor,
  run first): **an explained-share interval wholly above .65** (the midpoint of the form's .29 and 1) **sinks the form
  in favour of standing-only; wholly below .65 sinks standing-only. A residual-stability interval wholly below .5 sinks
  the form in favour of standing-only; wholly above .5 sinks standing-only.** A non-monotone f is outside the rival as
  stated, and is not signed.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 7 Nov check and the revision rounds, asked whether the revision answers every gap and the
draft meets C1 (prompt: `c1_crosscheck.py`, the brief the pass used; about $0.03-.04 a call). Six rounds:
1. REVISE: gap 3 still in the record's blockers; the additive rival had no sink in its favour; r_ae_tsup is a lagged
   correlation, not the source's within-person path. Answered by round 2.
2. REVISE: the autonomy-support ordering was deferred, not shown; the additive ratio was unspecified. Round 3.
3. REVISE: .554 / .942 were decile cut points, not group means, and proportionality holds on belonging, not
   persistence; "standing plus noise" did not fix the residual's stability; the .12 lacked a coefficient scale. Round 4.
4. REVISE: a nonlinear f and transient error break "disattenuated r = 1"; the .121 omitted a covariance. Round 5.
5. REVISE: 20 bins do not recover an arbitrary f. Round 6 (monotone f, isotonic regression, a floor).
6. **PASS**: all three gaps answered; new problems none; "the final sink directions favour the accounts that predict
   the specified outcomes".
