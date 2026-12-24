# C1 draft: goals-behaviour (Achievement goals act through behaviour)

Drafted 2026-11-06 by claude/unspecified (workflow subagent), for review. Not applied: `mechanisms.yaml`,
`targets.yaml`, `world.py` and the decision log are unchanged. The record's blocker this answers:
`C1: rivals without signatures`. Its next step: "write the value-common-cause signature".

**Verdict: BLOCKED. The signature against value-common-cause is written below (S1), but no target or dataset can
observe it.** It needs goals, value and a logged behaviour measured in the same on-age learners.
- **None of the data we hold measures goals.** The tutor logs (ASSISTments, EDM Cup, Junyi, DataShop) have no
  attitudes (DATASETS.md gap row). HSLS and TIMSS have value and no achievement goals. PISA 2022 (held) has mindset,
  self-efficacy and value items and, as far as DATASETS.md records, no goal scales.
- **The nearest is PISA 2018** (MASTGOAL, WORKMAST, COMPETE, GFOFAIL, with self-reported truancy). It is not on hand
  and its stems are unverified. It is age 15, with a reading-focus value, and only truancy for a behaviour. It could
  test one link (mastery → skipping, given enjoyment), off-age.
- The signatures against the other two rivals are written (S2, S3). S2 rests on printed numbers and **already points
  against the form's goal → harvest link**. S3 needs goal measures as well. Its literature gives directions, not
  sizes.
- **The mechanism cannot reach C1 against its principal rival until a goal survey is joined to logged practice in
  the same learners.** This is platform work: a short goal and value survey beside platform logs, or a data request to
  a tutor provider that ran one. Horizon: months.

## Blindness

Written from I2 (§1-4, the proposed mechanism, patterns and unverified list, read in full), the G4_map review
(`reviews/2026-11-04-g4map-gaming-rederivation.md`, a literature review) and K4 §4.4-4.5. Also the code that states
the form:
- goals l.1308-1309 and the draw l.973-975;
- the goal-state update l.2196-2215;
- `effort` l.1532-1543;
- skip and optional practice l.1918-1930;
- careless and harvest l.1778-1780;
- help l.1673;
- `quit_chance` l.2460-2470;
- constants l.545-551 and 677.

I also read DATASETS.md, the maintainer's dataset index, and the target definitions for G1, G1R, G3 and G4 in `targets.yaml` (band,
source, estimand, harness text), without the grading clauses.
**No model output for this mechanism was opened**: nothing under `out/` holding results, no trace, STATUS table or
score file, and not `traces/goal_harvest_ablation.md`.
**Seen without opening, disclosed:**
- The record in `mechanisms.yaml` carries the result of the goal → harvest ablation in its `repo_evidence` and
  `tests_run` (G4_map and G4_wa move toward 0; no gated harm). It also carries `performance` (2 of 6 held-out targets
  passing).
- The `discriminating` fields in `targets.yaml` give ablation counts.

I read these because the task said to read the record. S2 below is built from Baker et al. 2008 and the equation, not
from that ablation, and reaches its direction independently. Sizes marked **(derived from the equation)** are worked
by hand from `world.py`'s constants. They are not runs.

## The in-world form being specified

- **Goals.** Four goals per learner and domain (MAP, PAP, PAV, WA). Each is a general trait drawn with GOAL_CORR plus
  a domain part (SD .5) plus a weekly state.
  - The state moves on a failure (MAP -GOAL_FAIL, PAV +GOAL_FAIL; **PAP does not move**) and decays by GOAL_DECAY.
  - It is pulled toward the class climate (more so with high identity), and WA spreads from classmates.
- **Value is not a function of goals, and goals are not drawn from value.** Value is updated from self-concept and
  performance (`value_update`). The two share causes only through the failure history.
- **Every goal → behaviour link is scaled by GOAL_SCALE = .3:**
  - effort: .2 MAP + .1 PAP - .15 WA - .05 PAV;
  - skipping assigned work: WA .8, PAV .6, MAP -.5 (plus belonging);
  - optional practice: .4 MAP - .4 WA;
  - careless slips on automated components: × exp(.3 × .3 PAP);
  - answer harvesting: WA 1.0, PAP .6, MAP -.8;
  - help requests: MAP .4, PAV -.5;
  - quitting after an error: MAP -.5.
- **Gaming (`behav == 1`) has no goal term.** Only its other inputs are multiplied by GOAL_SCALE.
- So the form claims:
  - (i) goals change behaviour at fixed value;
  - (ii) mastery lowers harvesting and work avoidance raises it;
  - (iii) goals reach achievement through these behaviours, and also follow failure.

## Rivals and null

| id | mechanism | status |
|---|---|---|
| no-goals (null) | no goal effects; goals neither move behaviour nor respond to failure | in the record (`null_model: no_goals`) |
| value-common-cause | value (liking, interest, utility) drives both the goals learners report and their behaviours. At fixed value, goals predict nothing. | in the record |
| no-goal-harvest-link | harvesting does not depend on goals (HARV_WA, HARV_PAP, HARV_MAP = 0) | in the record |
| goals-as-readout (proposed) | goals follow results (Senko & Harackiewicz 2005: poor exams lower MAP and raise PAV) but do not cause behaviour. Goal–achievement correlations come from failure → goals. | proposed. The form contains this path (GOAL_FAIL) as well as the forward one, so the two can only be separated by timing (S3b) |

## Falsification signatures

### S1. Against value-common-cause: goals at fixed value (BLOCKED: no data)

- **Observable.** In one sample measuring goals, value and a logged behaviour (skipping assigned practice, optional
  practice volume, help requests, answer harvesting), the partial correlation of each goal with the behaviour given
  value. Compare it with the zero-order correlation.
- **The form predicts** a partial close to the zero-order. Goals and value are independent at trait level in the world,
  so conditioning on value removes little.
  - Derived from the equation: the form's ratio of partial to zero-order is about 1, less only the small shared
    failure history.
  - **The rival predicts** a partial near 0 with a zero-order that is not.
- **What sinks the form:** a partial below a third of the zero-order for the form's strongest links: WA → skipping, and
  MAP → optional practice and help. The zero-order has to be reliably non-zero, and the partial's interval must exclude
  two thirds of the zero-order.
- **A form check that comes first and is cheaper:** r(MAP, value) itself. The form puts it near 0 at trait level.
  - If surveys show MAP correlated with interest or value at the size usually reported, the world's independence
    assumption is wrong before any behaviour is read.
  - The sources read here **do not print r(MAP, value)**, so no number is given. PISA 2018 (MASTGOAL against
    enjoyment of reading) would give a domain-general, age-15 value.
- **Nearest evidence.** Baker et al. 2008 (FULL): in the same students, gaming tracked "I like math class" (r -.21)
  and "I am good at math" (-.26) but not goal items (r -.06 to .03). That fits value-common-cause for gaming, but gaming
  has no goal term in the form. The form's linked behaviour there is harvesting (S2).
- **Data status.**
  - No on-age dataset. ASSISTments has no attitudes, and HSLS and TIMSS have no goals.
  - PISA 2018 is age 15, not on hand, and its stems are unverified. Its behaviour is self-reported truancy, which tests
    one link (MAP → skipping given enjoyment) at the wrong age and grain.
  - The National Study of Learning Mindsets: whether it carries goal items is **not established**.

### S2. Against no-goal-harvest-link: mastery goal and gaming-family behaviour (printed numbers; points against the form)

- **Observable.** r(mastery-approach goal, frequency of answer-revealing gaming) across learners. Under an earlier decision,
  harvesting is gaming the system.
- **The form predicts** a negative correlation. **Size (derived from the equation):** with GOAL_CORR, domain SD .5,
  disp SD 1.5 and GOAL_SCALE .3, the latent correlation of MAP with the harvest logit is about **-.19**. The coefficient
  vector on (MAP, PAP, PAV, WA) is .3 × (-.8, .6, 0, 1.0). The observed share of a rare event is attenuated below that.
- **No-goal-harvest-link predicts** about 0.
- **Sources (via the G4_map review, FULL).**
  - Baker et al. 2008 ASSISTments: r = .03 on a "learn new things" item. The review computed [-.079, .138] from the
    printed r and df.
  - Cognitive Tutor Study One: r -.03 and -.06 for performance-against-learning orientation.
  - Baker et al. 2005 is the same sample.
  - No study under age 12 exists.
- **What sinks the form in favour of the rival:** on a harness matched to Baker 2008, the world's r must fall inside
  [-.08, .14], or the form is sunk on this link. The harness needs: the goal read with single-item error (reliability
  unknown; run .5 and .7), gaming as the union of `behav` 1 and 3, a whole year, and the learner as the unit.
  - The form's latent -.19 lies outside that interval, and nothing in the form pulls it toward 0 except attenuation.
  - So the sign is against the form on present evidence. Whether attenuation alone reaches -.08 has to be read on the
    harness, not assumed.
- **Work avoidance has no source on gaming.** HARV_WA = 1.0 is the largest coefficient in the harvest logit. Fritz et
  al. 2023 (WA r .19) is academic dishonesty, a construct an earlier decision ruled out. Baker 2008's "I try to finish whatever I
  begin" (r -.26) is closer to persistence than to a WA scale. **No target or dataset observes r(WA, gaming).**

### S3. Against the null and goals-as-readout: direction and timing (literature directions; no on-age data)

- **S3a, direction against the null.** The form's signs: PAV and low MAP raise help avoidance; WA raises disengagement
  and skipping; performance goals bring slips forward. The null predicts none of these.
  - Middleton & Midgley 1997 (ABS, Grade 6, n 703): task goals predict lower help avoidance; PAV predicts more.
  - Ryan & Pintrich 1997 (ABS, n 203): help avoidance runs through perceived threat and benefit.
  - Mendoza & King 2022 (ABS, n 1,524): WA leads to disengagement, and classmates' WA predicts one's own at T2, given
    T1.
  - Hershkovitz et al. 2011 (FULL poster, Grade 8, n 130): carelessness rises sooner across trials for
    performance-goal learners.
  - All are directions. None is a logged behaviour with a size beside a goal scale at ages 8-11.
  - **What sinks the form:** a well-measured null or reversed sign on any of these at the target age. None is
    available.
  - **A form detail the sources contradict:** the AIED 2011 report (secondary, via the poster) says mastery *or*
    performance goals double carelessness against low-both. The form has no MAP term in carelessness. Not testable on
    held data.
- **S3b, timing against goals-as-readout.**
  - **Observable:** r(goal at time 1, achievement gain to time 2 | achievement at time 1), beside r(achievement at time
    1, goal change to time 2 | goal at time 1).
  - **The form predicts** both non-zero: forward through behaviour, backward through GOAL_FAIL. **Goals-as-readout
    predicts** only the second.
  - **Sources:** Senko & Harackiewicz 2005 (ABS) give the backward path (poor exams lower MAP and PAP, and raise PAV).
    They contradict the form on PAP, which the form leaves unmoved by failure. No source read here prints the forward
    path with prior achievement controlled. Van Yperen et al. 2014 (FULL) pool correlations with no lag coded.
  - **What sinks the forward half:** a prior-controlled forward coefficient whose interval spans 0 while the backward
    one is reliable. **No held dataset has goals in two waves.**

## Conditions (to write into the record)

- **Assessment support:** self-report goal scales (PALS, AGQ and adapted scales; Van Yperen 2014) against reported
  behaviours (Middleton & Midgley; Ryan & Pintrich; Fritz 2023) or detector-coded gaming (Baker 2008). None against
  logged skipping, optional practice or help at ages 8-11.
- **Performance regime:** classroom and tutor practice. Lab feedback for the goal-change path (Senko & Harackiewicz).
- **Measurement:** goals self-reported, often single items in the tutor studies (Baker 2008). The harness reads the
  latent goal without error.
- **Temporal scope:** concurrent (most sources), one semester (Mendoza & King; Senko & Harackiewicz). The weekly goal
  state and its decay have no source.
- **Population and context:** Grades 6-8 for help and gaming, Grade 8 for carelessness, college for goal change, and
  pooled ages for Van Yperen and Fritz. No source below age 11 relates a goal to a logged behaviour.
- **Claim support:** state-to-behaviour associations (as in the record). No experiment moves a goal at fixed value
  and logs behaviour.
- **Outside the conditions:**
  - every HARV_* and SKIP_* coefficient;
  - GOAL_SCALE's single factor across links (fitted on G1, per the record);
  - goals independent of value at trait level;
  - PAP unmoved by failure, against Senko & Harackiewicz.

## Notes for the record

- `rung_blockers` should read: C1 blocked on value-common-cause (no data with goals, value and logged behaviour);
  S2 written.
- Add `goals-as-readout` as a rival. Its separation from the form needs two-wave goal data (S3b), which nothing held
  has.
- `sources[0].read_level`: Van Yperen et al. 2014 FULL; Fritz et al. 2023 FULL (construct ruled out for G4);
  Baker et al. 2008 FULL; Middleton & Midgley 1997 ABS; Ryan & Pintrich 1997 ABS; Mendoza & King 2022 ABS; Senko &
  Harackiewicz 2005 ABS; Hershkovitz et al. 2011 FULL (poster).
- The data need for S1 belongs in DATASETS.md's gap table: "Achievement goals and value beside logged practice
  (skips, optional practice, help, harvesting), ages 8-11 | G1, G3, G4, goals-behaviour C1 | none found | platform logs
  plus a survey, or a tutor provider that ran one".

## Check

Checked 2026-11-07 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md 314–360,
the `goals-behaviour` record, world.py (constants l.545–551, 677; the harvest and careless lines l.1778–1780), I2 §2–4
(Baker et al. 2008 at §3.2, Hershkovitz §3.6, Senko & Harackiewicz §4.1, Middleton & Midgley, Ryan & Pintrich,
Mendoza & King) and `reviews/2026-11-04-g4map-gaming-rederivation.md`. No model output was opened and the simulator was
not run.

**Verified.**
- The form in the draft matches the code: GOAL_CORR, domain SD .5, GOAL_SCALE .3, the harvest coefficients
  (WA 1.0, PAP .6, MAP −.8) and careless × exp(.3 × .3 PAP).
- S2's latent r(MAP, harvest logit) of −.19 re-derives exactly at trait level, with disp SD 1.5 (cov −.336, logit
  variance .242 + 2.25).
- Baker 2008's r .03 on the "learn new things" item, the CT Study One values (−.03, −.06), and the computed
  [−.079, .138] match the review. The ages, ns and directions for Middleton & Midgley, Ryan & Pintrich, Mendoza & King,
  Hershkovitz and Senko & Harackiewicz match I2.
- The null is stated (`no_goals`), and the conditions are written. The record's blocker (signatures, including
  value-common-cause) is answered: S1 is observable in principle, directional (partial ≈ zero-order against partial
  ≈ 0) and separating.

**Verdict: REVISE.** The gaps:
1. **The draft's verdict conflates C1 with having data.** C1 asks for a signature, not a dataset. S1 is a written
   signature with an observable, a direction and a sink rule. The absence of goal, value and behaviour data in the
   same learners blocks C4, not C1. This is the precedent set by the option-elimination and known-state checks.
   Restate the verdict as "C1 as specified; C4 blocked on data (S1, S3b)", and state `rung_blockers` in those terms.
2. **S3a against the null has no sink that held targets can meet, though held targets exist.** The draft says no data
   are available against the null. But the record's own null signature is on registered targets: G3_pap, G4_map,
   G4_wa and G4_skip are goal–behaviour associations that `no_goals` sets to [sealed] Write the null's signature on those
   targets: their sign, with a minimum size taken from the bands. Keep the literature directions (S3a) as supporting
   evidence.
3. **Two source readings are stronger than the source.**
   - "Goal items r −.06 to .03" leaves out Baker 2008's marginal r = .10 (p = .09) on "get through as many items as
     possible" (I2 §3.2). Give the full range, −.06 to .10.
   - "I am good at math" (r −.26) is self-concept, not value. Only "I like math class" (−.21) and "Math is boring"
     (.19, p = .07) bear on value-common-cause. The sentence "fits value-common-cause for gaming" should rest on those
     two.
4. **Minor.** In S1, the claim that conditioning on value "removes little" also needs the shared failure history to
   be small. GOAL_FAIL moves MAP and PAV on every failure, and value follows performance. State that the ratio is
   about 1 only at trait level, or give the expected shrinkage from the failure path.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or the 7 Nov check, from this file, the
record in `mechanisms.yaml`, `world.py` (GOAL_CORR and goal constants l.632-637, the harvest logit l.2386, skipping,
`value_update`), the band and simulator-statistic text of G3_pap, G4_map, G4_wa and G4_skip in `targets.yaml`, and
one prior-predictive check written for this revision (`diag/c1_goals_pp.py`: world defaults, N 1,500, one school
year, seeds 0-1; it reads latent goals, value and the share of assigned work skipped, no target statistic). No G3 or
G4 value was read.

**1. The verdict (check gap 1).** Restated: **C1 as specified; C4 blocked on data.** S1 is a written signature with an
observable, the two directions and a sink; that no dataset holds goals, value and logged behaviour in the same
on-age learners blocks C4 (and S3b's two-wave goals likewise), not C1. The record's `rung_blockers` is written in
those terms.

**2. The null's signature on registered targets (check gap 2).** `no_goals` sets every goal → behaviour coefficient to
0. Of the four targets the check names, two separate the form from the null and two do not:
- **G4_map** (r(latent MAP, year-2 harvest rate)): the form's latent r with the harvest logit is **-.19** (derived:
  coefficients .3 × (-.8, .6, 0, 1.0) on (MAP, PAP, PAV, WA), GOAL_CORR plus domain variance .25, harvest disposition SD
  1.5; the check verified it), attenuated toward 0 on a rare-event share; the null gives 0. Band [-.28, -.06].
- **G4_wa** (r(latent WA, year-2 harvest share)): the form's latent r is **[sealed]** (derived the same way); the null 0.
  Band [.08, .30].
- **Rules (restated 20 Nov, fix-queue row 257), midpoint rules on the form's own value, not on a band edge,** on
  a registered data value of the matched estimand. Let m_map and m_wa be the form's value of the G4_map and G4_wa
  statistics, computed in the world at the base in force at registration (spent seeds, before any data value is read);
  the null gives [sealed] **G4_map: an interval including 0 and wholly above m_map / 2 sinks the form in favour of the null;
  wholly below 0 sinks the null. G4_wa: an interval including 0 and wholly below m_wa / 2 sinks the form in favour of the
  null; wholly above 0 sinks the null.** On the C2 base of 4 Nov (out/audit/goal-harvest-ablation.txt, A0, spent seeds
  0-4) the form gave G4_map [sealed] and G4_wa [sealed], and the arm with the goal -> harvest link removed gave [sealed] and
  +.009 (near the null's 0), so the cut points were -.067 and +.056. These replace the registered band edges -.06 and +.08:
  G4_map's band came from Fritz et al.'s dishonesty construct and was withdrawn (an earlier decision), and G4_wa's band rests on the
  same source (an earlier decision). The bands' sources
  (Fritz et al. 2023: MAP -.169 [-.204, -.133], WA .190 [.015, .354]) are academic dishonesty, a construct mismatch
  the targets declare (an earlier decision), so they are supporting evidence against the null, not counted.
- **G3_pap does not separate.** Its statistic reads the gaming rate (`behav` 1), which has no goal term in the form, so
  the form and the null both predict about 0 (band [-.1, .1]).
- **G4_skip does not separate either.** Its statistic is r(skip share, year-2 test); under `no_goals` skipping is still
  driven by belonging and still costs practice, so the null does not set it to 0. The check's premise is corrected here.
- The literature directions (S3a) stay as supporting evidence.

**3. Source readings (check gap 3).** Corrected: Baker et al. 2008's goal items run **r -.06 to .10** (the ASSISTments
item "get through as many items as possible" r .10, p .09, I2 §3.2, included). "I am good at math" (r -.26) is
self-concept, not value, and is removed from the value-common-cause reading; the sentence now rests on "I like math
class" (r -.21) and "Math is boring" (r .19, p .07) only.

**4. S1's ratio, with the failure path (check gap 4).** The check is right that "removes little" holds only at trait
level. In the world the failure path (GOAL_FAIL moves MAP and PAV on each failure; value follows performance), the
class climate and identity make the year-end latent r(MAP, value) **.35** (seeds 0-1: .347, .349), and r(WA, value)
about **-.07**. The form's partial-to-zero-order ratio for the goal → skip-share association, given value, is then
**.87-.88 for MAP** and **1.03-1.06 for WA** (seeds 0-1; zero-order -.57/-.59 and +.49/+.52). The draft's "form check"
(r(MAP, value) near 0) is withdrawn: the form gives .35. S1's sink is restated against these values:
- **Value-common-cause predicts** a partial near 0 (ratio 0).
- **Sinks the form in favour of value-common-cause:** a ratio interval that includes 0 and lies wholly below **.44** for
  MAP → skipping (the midpoint of the form's .875 and 0) or wholly below **.52** for WA → skipping (midpoint of 1.04 and
  0), with the zero-order reliably non-zero. **Sinks value-common-cause:** a ratio interval wholly above the midpoint.
  The draft's "below a third" is replaced. Observed values are compared after correcting goals and value for
  reliability (the world's are latent).

**5. The rival no-goal-harvest-link and goals-as-readout** are as drafted (S2 and S3b); S2's sink is unchanged: on the
Baker-matched statistic, a world value inside [-.08, .14] sinks the form on this link in favour of
no-goal-harvest-link, whose prediction, 0, lies inside it.

**Verdict after revision: C1 as specified; C4 blocked on data** (S1 needs goals, value and logged behaviour in one
on-age sample; S3b needs two-wave goals). Every rival and the null has a signature: null G4_map and G4_wa (item 2),
value-common-cause S1 (item 4), no-goal-harvest-link S2, goals-as-readout S3b.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 7 Nov check and this revision (prompt: `c1_crosscheck.py`, the brief the earlier cross-check pass used;
$0.034 a call). **PASS** in the first round (all four gaps answered, new problems none); re-run after two sentences of
the revision were tidied (no content change): **PASS** again.

Note added when applying (no change to the checked signatures): the record says G4_map's band came from Fritz et al.'s
dishonesty construct and is withdrawn as a source band (an earlier decision), so item 2's [sealed] edge for G4_map is the registered
band's edge, kept as the rule's number until the band is replaced; if it is replaced, the rule moves to the new inner
edge.

Restated 20 Nov (fix-queue row 257): that edge rested on a withdrawn band, so item 2's rules now cut at half the
form's own computed value of each statistic (G4_map [sealed] and G4_wa [sealed] on the 4 Nov C2 base, cut points [sealed] and
+.056), with the null at 0. The restated rule was put through the same cross-family check; the result is recorded below.

Cross-family check of the restatement, 20 Nov (row 257): openai/gpt-6-sol through `c1_crosscheck.py` (the earlier cross-check brief,
temperature 0, seed 0; $0.036): **PASS**, all four gaps answered, new problems none; on gap 2 it notes that both sink
intervals include the null's predicted value, 0. The rung stays C1.
