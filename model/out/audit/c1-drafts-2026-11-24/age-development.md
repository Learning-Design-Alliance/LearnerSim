# C1 draft: age-development (Age, capacity growth and adolescence)

Drafted 2026-11-24 by claude/unspecified for the V1-freeze rule of 24 Nov (no mechanism stays at C0 without a stated reason). The simulator was not run; every in-world value below is
computed from the form and its constants as coded.

**Rung blocker addressed:** "C1: no falsification signature against grade-not-puberty or no-age-input, and conditions do
not cover the capacity term (they describe motivation surveys only)".

## 1. The in-world form (as coded, world.py)

Age is cohort time, the same for every learner: age = 8.5 + 2 cycle + day/180, one year of age per 180-day school year
(36 five-day weeks). Two parts:

- **Capacity** (always on, release base included): capacity = 3 + .8 b + .25 (day + 360 cycle)/180, that is
  3 + .8 b + .25 (age - 8.5). Overload on an attempt = max(0, unautomated elements (- 2 if assisted) + .3 automated -
  capacity); the response logit carries - GAMMA_R overload, GAMMA_R = .5.
- **Adolescence** (v7b, on only when a run sets `w.adol`): pubertal status P = sigmoid((age - onset)/P_WIDTH), onset
  ~ N(12, 1) per learner, P_WIDTH .5. Each week, value falls by FIT_V gap, gap = max(0, AUT_NEED0 + AUT_P P - offer),
  AUT_NEED0 0, AUT_P 1, offer AUT_ELEM .5 in an elementary class and AUT_MS -.5 after the middle-school move, FIT_V .004.
  Self-concept's target is standing plus an optimism OPT0 - OPT_SLOPE (age - 8.5) (.2, .04). Peer weight
  (1 + P)(1 - .15 max(0, age - 14)) scales friends' pull on value and classmates' work-avoidance pull. The move
  (`to_middle_school`) re-forms classes, lowers teacher warmth and shifts the class climate.

## 2. Rivals and null

| id | account | in the world |
|---|---|---|
| grade-not-puberty (K5) | grade and the school change, not puberty, drive the motivation changes | P has no effect; the move's changes stay |
| no-age-input | no age dependence beyond capacity | capacity grows; no P, no optimism fade, no peer-weight change |
| null (record) | no age dependence | capacity fixed at 3 + .8 b; no adolescence terms |

The capacity term has no named rival other than the null (no-age-input keeps it). A processing-speed account (Kail 1991:
capacity growth derived from speed) is noted in the sources and given no signature here.

## 3. Falsification signatures

### S1. Against grade-not-puberty: does pubertal status change value within a grade and school type?

**Observable.** Within one grade and one school type, the yearly change in task value of learners further through
puberty minus that of learners not yet in it: ΔV = dV/dt(P = 1) - dV/dt(P = 0), in value units per school year, from the
stage-environment route (the only P-dependent route with a non-zero mean: friends' pull is toward friends' mean and
teacher support does not depend on P). In data P is a pubertal-status rating (for example the Pubertal Development
Scale) placed on [0, 1].

**Predictions (derived).**
- Form, middle school (offer -.5): gap = P + .5, so ΔV = -FIT_V x 36 x (1.5 - .5) = **-.144** per year.
- Form, elementary or K-8 class (offer .5): gap = max(0, P - .5), so ΔV = -FIT_V x 36 x .5 = **-.072** per year, with
  no decline at all for a learner with P below .5.
- grade-not-puberty: **ΔV = 0** in both school types; the decline is a step at the school move, the same for every
  pubertal status.

Both accounts predict a step at the move (the form's offer falls by 1 there, a further -.144 per year for everyone,
plus the warmth drop), so the step does not separate them; the within-grade puberty contrast does.

**Sink rule (pre-stated).** The decision point is half the form's ΔV for the school type: -.072 in a middle school,
-.036 in a K-8 or elementary class. The reading is in value units, converted for data by the world's own value SD at
that grade, read on the same harness when registered.
- The form is sunk **in favour of grade-not-puberty** if ΔV's 95% interval contains 0 and its lower bound is above the
  decision point (no puberty contrast: the rival's outcome).
- grade-not-puberty is sunk if ΔV's upper bound is below the decision point.
- Otherwise indeterminate.

**The K-8 form check.** In a K-8 school (no move), the form predicts a value decline among learners with P > .5 that
starts near the onset age (12, varying with each learner's onset) whatever the grade; grade-not-puberty predicts no
decline at those grades in a K-8 school. This is the record's discriminating prediction ("K-8 schools vs
middle-school transition") and is S1 read in the K-8 arm.

### S2. Against no-age-input: does self-concept's optimism fade with age at a fixed standing?

**Observable.** The age slope of self-concept at a fixed standing (self-concept regressed on age with standing and the
comparison terms held), within one school (so the move does not enter), in units of the standing SD.

**Derivation.** On the default self-concept path (release base: SC_V7W 0, V8E2 0) the weekly update is
beta += RHO_SELF (own' - beta) - KAPPA_SELF (other - own') + KAPPA_NEAR (nb - own'), own' = own + OPT0 - OPT_SLOPE
(age - 8.5), RHO_SELF .10, KAPPA_SELF .15, KAPPA_NEAR .05. Its fixed point moves with the optimism by
1 + (KAPPA_SELF - KAPPA_NEAR)/RHO_SELF = 2, so:
- Form: self-concept at fixed standing falls by 2 x OPT_SLOPE = **-.08 standing SD per year** (from +.40 at age 8.5 to 0
  at 13.5). On the SC path the factor is SC_SCALE (1 + SC_A - SC_C) = 1.234 (-.049 per year); under V8E2,
  V8E2_S (1 + V8E2_A - V8E2_C) = .798 (-.032 per year). The registration names the path.
- no-age-input: **0** (no optimism term; self-concept tracks standing at every age).
- grade-not-puberty: the record gives it no self-concept term; it carries the form's optimism or not depending on how it
  is specified, so S2 is a signature against no-age-input only.

**Sink rule.** The decision point is half the form's slope on the named path (-.04 per year on the default path).
- The form is sunk **in favour of no-age-input** if the slope's 95% interval contains 0 and its lower bound is above
  the decision point.
- no-age-input is sunk if the upper bound is below the decision point.

### S3. Against the null: does capacity grow with age at matched knowledge?

**Observable.** At matched component knowledge (the same items, learners matched on a knowledge estimate from
low-element items), the yearly change in the response logit on items whose unautomated element count exceeds capacity,
minus the same on items with no overload: ΔA = d logit/dt(overloaded) - d logit/dt(not overloaded). Directly, a
working-memory span measured at two ages at a fixed general ability.

**Predictions (derived).**
- Form: capacity rises .25 per year, so on an item overloaded at both ages the logit rises GAMMA_R x .25 = **+.125 per
  year** at matched knowledge; on an item with no overload, 0: **ΔA = +.125**. Span rises .25 units per year at fixed b.
- Null: capacity is fixed: **ΔA = 0**; span flat at fixed b.
- no-age-input and grade-not-puberty keep the capacity term, so they predict the form's ΔA; S3 does not separate them.

**Sink rule.** The decision point is +.0625. The form's capacity term is sunk **in favour of the null** if ΔA's 95%
interval contains 0 and its upper bound is below .0625; the null is sunk if the lower bound is above .0625.

## 4. Conditions (proposed rewrite of `certainty.conditions`, now covering capacity)

- **assessment_support:** motivation: value and self-concept surveys across Grades 5-9 with a pubertal-status rating and
  school type recorded (K5: Simmons & Blyth's school-structure contrast; Eccles et al.). Capacity: working-memory span
  tasks across ages with slow presentation and rehearsal suppressed (Cowan 2014), and in the world the overload term on
  multi-element school-maths items.
- **performance_regime:** motivation: typical schooling, survey responses; capacity: span tasks under test conditions
  and practice items, unassisted (assistance lowers the element count by 2).
- **measurement_assumptions:** motivation: self-report scales read through the world's own value and self-concept units,
  converted by their SD at the reading's grade; pubertal status self- or parent-rated, placed on [0, 1]; capacity: span
  in units held in mind; overload is not observed and is read through accuracy at matched knowledge, which needs a
  knowledge estimate independent of the overloaded items.
- **temporal_scope:** years (ages 8.5 to about 14.5 in the world; the age runs cover Grades 3-8); the adolescence terms
  only where a run sets `w.adol`.
- **population_context:** motivation: US and European Grades 5-9; capacity: children about 8 to 14; the world's single-year
  release base covers about ages 8.5 to 10.5, where only the capacity term acts.
- **claim_support:** state claims (motivation trajectories) and a performance claim (accuracy on overloaded items
  rising with age at matched knowledge).

## 5. Verdict

Rivals and null named; a signature against each (S1 grade-not-puberty, S2 no-age-input, S3 the null for the capacity
term) with an observable, each account's direction and size derived from the coded form, and a pre-stated sink rule whose
outcome is the named rival's; conditions written for both the motivation terms and the capacity term. No data are
claimed: these are C4 matters. Every constant used (FIT_V, AUT_*, OPT_SLOPE, the capacity rate .25, GAMMA_R) is a
judgement constant, so the sizes are the form's at its coded values; the signs hold for any positive FIT_V, OPT_SLOPE
and capacity rate.

## Check (cross-family round 1, 2026-11-24)

openai/gpt-6-sol through `c1_crosscheck.py`, temperature 0, seed 0 ($0.019). VERDICT: REVISE. Gaps:
1. S1's "a further -.144 per year for everyone" at the move does not follow from the gap formula: the move's extra
   decline is -.072 per year at P = 0 and -.144 at P = 1.
2. New problem: the K-8 check says grade-not-puberty predicts no decline in a K-8 school, although that rival allows a
   grade-driven decline without a move.

## Revision 1 (answers the round-1 check)

1. **The step at the move, corrected.** Before the move gap = max(0, P - .5); after it gap = P + .5. The move's extra
   yearly decline is FIT_V x 36 x [(P + .5) - max(0, P - .5)]: **-.072 at P = 0, rising to -.144 at P >= .5** (at
   P = .5 and above the bracket is 1; below .5 it is P + .5). So the form's move step is itself larger for more pubertal
   learners. That does not change S1's sink rule, which is read within one school type, where the step does not enter;
   it adds one statement: the form predicts a move step that grows with P (by FIT_V x 36 x P up to P = .5),
   grade-not-puberty a step the same at every P. It is recorded as a direction check, not a second sink rule.
2. **K-8, restated.** grade-not-puberty allows a decline driven by grade without a move. What it does not allow is a
   decline that differs by pubertal status within a grade. So in a K-8 school: the form predicts the decline within a
   grade to be steeper for learners with P > .5 (ΔV = -.072 per year between P = 1 and P <= .5, from S1's elementary
   row) and zero for P <= .5; grade-not-puberty predicts ΔV = 0 between pubertal groups in the same grade, whatever
   the common grade trend. The K-8 check is therefore S1's elementary-row sink rule (decision point -.036), applied in
   K-8 schools; any decline common to all pubertal groups is consistent with both and decides nothing.

## Check (cross-family round 2, 2026-11-24)

REVISE ($0.018): both round-1 gaps answered; new problem: the move-effect expression lacks its minus sign.

## Revision 2 (answers the round-2 check)

The move's extra yearly change in value is **-FIT_V x 36 x [(P + .5) - max(0, P - .5)]**: -.072 at P = 0, -.144 at
P >= .5. Likewise the move step's dependence on P below .5 is -FIT_V x 36 x P (a steeper decline for more pubertal
learners). Every value in S1 and in Revision 1 is a change in value, negative for a decline; the expressions now carry
the sign they produce.

## Cross-family check 2026-11-24

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0; prompt
`c1_crosscheck.py`, with a note that there was no earlier reviewer's check). Three rounds, $0.052 in all:
1. REVISE: the move step's size; the K-8 reading of grade-not-puberty (round 1 above).
2. REVISE: a missing minus sign (round 2).
3. **PASS**: every gap answered; new problems none.
