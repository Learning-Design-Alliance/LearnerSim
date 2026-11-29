# C1 draft: spacing (Spacing changes a component's half-life)

Drafted 2026-11-24 by claude/unspecified for the V1-freeze rule (no mechanism stays at C0 without a stated reason before the
V1 freeze). The simulator was not run; every in-world value below is computed from the form and its constants as coded.

**Rung blocker addressed:** "C1: no falsification signature written against v7f or M1F, and conditions not written to
the C1 standard (the rivals and null are named)".

## 1. The in-world form (as coded, world.py `space()`)

On a component's first practice on a new calendar day (gap = days since it was last practised, gap >= 1), with h its
half-life before the review and R = 1/(1 + gap/h) the retrievability at review:

- success: h' = min(HALF_MAX, h (1 + SP_G2 (1 - R))) = h (1 + SP_G2 gap/(gap + h)), SP_G2 = 2;
- failure (the answer is then shown): h' = SP_FAIL h, SP_FAIL = .85;
- repetitions later the same day: no change to h.

Retention above the floor then follows the hyperbolic curve 1/(1 + t/h') from the review. HALF_MAX (2000 days) does not
bind at any value used below. The form's starting half-life is KC_HALF 195 days, scaled by encoding.

## 2. Rivals and null (from the record)

| id | account | as coded |
|---|---|---|
| v7f | gap-only lengthening (Cepeda 2008) | success: h' = h (1 + SP_G (1 - exp(-gap/SP_T))), SP_G .15, SP_T 10; the gain depends on the gap, not on h or R |
| M1F | a failure followed by the answer lengthens or leaves h (ACT-R, SAM, MCM; K7, K11) | failure: h' = h (1 + SP_G2 EPS_F (1 - R)), EPS_F .15, where the attempt encoded something; h' = h where it encoded nothing |
| null (space_off) | half-lives fixed at teaching | h' = h after every review |

The statistic in every signature is the **log stability ratio** L = ln(h'/h) of a component (or item set) across a
review. In data it is estimated from recall at two or more delays before and after the review under the hyperbolic
retrievability R(t) = 1/(1 + t/h), the curve the form itself uses; the same estimator is run on the world's output, so
any bias of the estimator (floor, selection) falls on every account alike.

## 3. Falsification signatures

### S1. Against v7f: at an equal gap, does the gain depend on how much was retained?

**Design.** Two prior-strength conditions on the same material (for example one against three study-test trials before
the review), giving pre-review half-lives near h_w = 50 and h_s = 200 days; one successful review at the same gap,
20 days, in both. Observable: ΔL = L_weak - L_strong among successful reviews.

**Predictions (derived from the coded forms).**
- Form: L_weak = ln(1 + 2 x 20/70) = ln 1.571 = .452; L_strong = ln(1 + 2 x 20/220) = ln 1.182 = .167; **ΔL = +.285**.
  For any SP_G2 > 0 the sign is positive: at equal gap the weaker trace (lower R) gains more.
- v7f: both conditions get 1 + .15 (1 - e^-2) = 1.130, L = .122; **ΔL = 0**: the gain is set by the gap alone.
- Null: L = 0 in both; ΔL = 0.

**Sink rule (pre-stated).** The decision point is .142, half the form's ΔL.
- The form is sunk **in favour of v7f** if ΔL's 95% interval contains 0 and its upper bound is below .142, *and* L in
  each condition is above 0 (lower bound > 0). That is v7f's outcome: a positive gain that does not depend on prior
  strength. If L is not above 0 in either condition, the outcome is the null's (S3), not v7f's.
- v7f is sunk if ΔL's lower bound is above .142 (the form's outcome).
- Anything else is indeterminate, and the design is too small.

**Second contrast (equal R, different gaps).** Gap set to h/4 in each condition (R = .80): 10 days at h = 40, 50 days at
h = 200. Form: 1 + 2 x .2 = 1.4 in both, ΔL = 0. v7f: 1.0948 against 1.1490, ΔL(long gap minus short) = +.048. The
difference is too small to carry a sink rule against v7f at plausible precision, so it is recorded as a direction
check only: the form predicts no gap effect at matched R, v7f a small positive one.

### S2. Against M1F: does a failed review followed by the answer shorten the half-life?

**Design.** The same material with a review gap long enough that a share of reviews fail (h near 50, gap 20, R = .714);
the answer is shown after every failure. Observable: L among failed reviews, with pre-review stability estimated from the
recall history before the review (not from the review's outcome), and the same estimator run on the world under both
forms (M1F's switch exists in world.py), so the selection of weaker traces into failure biases both alike.

**Predictions (true half-life, before selection).**
- Form: L = ln .85 = **-.163**, at every gap and R.
- M1F: where the failure encoded something, L = ln(1 + 2 x .15 x .286) = ln 1.086 = **+.082**; where it encoded nothing,
  **L = 0**. So M1F predicts L >= 0.
- Null: L = 0. v7f: has no failure rule (it lengthens on the first practice of a day whatever its outcome),
  L = ln 1.130 = +.122.

**Sink rule.** The decision point is -.081, midway between the form's -.163 and the nearest M1F value, 0 (read as the
difference from the world's estimator output under each form once registered, so selection does not move it).
- The form is sunk **in favour of M1F** if L's 95% interval lies above -.081 (lower bound > -.081): failure followed by
  the answer leaves or lengthens the half-life, M1F's outcome.
- M1F is sunk if L's upper bound is below -.081.
- Otherwise indeterminate.

### S3. Against the null: does a successful spaced review lengthen the half-life at all?

**Design.** As S1's weak condition (h = 50, gap 20), against a matched set of items not reviewed. Observable: L among
successful reviews, and the stability ratio of the unreviewed set over the same interval (which every account predicts
is 0, so it is the control for the estimator).

**Predictions.** Form: L = **+.452**. v7f: +.122. Null: **L = 0** (and the unreviewed control 0 under every account).

**Sink rule.** The decision point is +.226, half the form's L.
- The form is sunk **in favour of the null** if L's 95% interval contains 0 and its upper bound is below .226, with
  the unreviewed control's interval containing 0: the half-life did not change, the null's outcome.
- The null is sunk if L's lower bound is above .226 while the control contains 0.
- An L between 0 and .226 with an interval excluding 0 is v7f's region, and S1 decides it.

### S4. Form check: repetitions within a day

Under the form (and v7f and the null), a second and third successful retrieval on the same day leave h unchanged:
L(three same-day retrievals) - L(one) = 0. A positive difference is outside every account carried here; it would not
sink the form in favour of a named rival, so it is a form check, not a signature.

## 4. Conditions (proposed rewrite of `certainty.conditions`)

- **assessment_support:** laboratory cued recall of facts at two or more retention intervals after a review (Cepeda et
  al. 2008's design); self-scheduled flashcard review logs with a recorded outcome per review (the FSRS literature).
  In the world: a component's items in school maths practice. No school-maths dataset with a review-then-two-delays
  design is held.
- **performance_regime:** practice with feedback (the answer shown after a failure); the first retrieval of a component
  on a calendar day; self-paced or teacher-set.
- **measurement_assumptions:** recall scored correct or incorrect per attempt; the half-life is not observed and is
  estimated from recall at two or more delays under the hyperbolic retrievability 1/(1 + t/h); R at review is the
  pre-review curve's prediction, not the observed accuracy at review; the same estimator is applied to the world's
  output, so floor and selection effects are read through it, not corrected by hand.
- **temporal_scope:** review gaps of 1 to about 60 days; retention intervals from days to a school year.
- **population_context:** the sources are mostly adults (laboratory) and adult and adolescent flashcard users; the
  world's learners are about 9 to 10 years old, where no source read sizes these signatures.
- **claim_support:** performance claims (recall at a retention interval after a review); no state claim about the trace
  structure.

## 5. Verdict

C1's three parts are written: rivals and null named (v7f, M1F, space_off); a falsification signature against each with
an observable, every account's predicted direction and size derived from the coded forms, and a pre-stated sink rule
whose outcome is the named rival's prediction; conditions written. No data are claimed: S1 to S3 need a review design
with two post-review delays, which is a C4 matter. SP_G2 and SP_FAIL are judgement constants; S1's sign holds for any
SP_G2 > 0 and S2's for any SP_FAIL < 1, while the sink points are read at the coded values.

## Check (cross-family round 1, 2026-11-24)

openai/gpt-6-sol through `c1_crosscheck.py`, temperature 0, seed 0 ($0.017). VERDICT: REVISE. Gaps:
1. S2's sink rule in favour of M1F accepts negative values of L (anything above -.081), although M1F predicts L >= 0.
2. S2's decision threshold is labelled an M1F outcome when it need not be one.
3. New problem: S2 gives v7f a positive gain after failure, although v7f's rule is stated for success only.

## Revision 1 (answers the round-1 check)

1 and 2. **S2's sink rule is restated so that the outcome that sinks the form is M1F's own (L >= 0).**
- The form is sunk **in favour of M1F** if L's point estimate is >= 0 *and* its 95% interval's lower bound is above
  -.081 (so the interval excludes the form's -.163 by at least half the distance to M1F's nearest value). That is M1F's
  outcome: the failed review followed by the answer left the half-life unchanged or lengthened it.
- M1F is sunk if L's 95% interval's upper bound is below 0 *and* the interval contains -.163 (the form's outcome), or its
  upper bound is below -.081.
- An L whose interval lies between -.081 and 0 without containing 0 matches neither account and is indeterminate (it is
  not counted for M1F). -.081 is a decision point, not any account's prediction.

3. **v7f after a failure.** The record states v7f's rule without an outcome; as coded (world.py `space()`, branch
`SPACE_RULE == "v7f"`) the multiplier 1 + SP_G (1 - exp(-gap/SP_T)) is applied on every new day's first practice,
success or failure (the branch never reads the outcome). So v7f's L = +.122 after a failure is the coded rival's
prediction, not an addition to it. It plays no part in S2's sink rule, which is between the form and M1F; S2 would
also sink the form against v7f, whose L > 0 meets M1F's sink outcome, and that is stated here so the overlap is not
read as a separate result.

## Cross-family check 2026-11-24

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0; prompt
`c1_crosscheck.py`, with a note that there was no earlier reviewer's check). Two rounds, $0.038 in all:
1. REVISE: S2's sink rule admitted negative L for M1F; v7f's failure rule (round 1 above).
2. **PASS**: all three gaps answered; new problems none.
