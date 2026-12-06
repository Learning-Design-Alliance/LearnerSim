# C1 draft: familiarity-recognition (Recognition by familiarity)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml` is changed; a reviewer moves the record.

**Verdict: C1-READY DRAFT (provisional).** The record's next step is "write the single-process signature (LA_r with
reliabilities)". That step finds that **LA_r as registered cannot discriminate**: both forms predict a disattenuated
r near 1 (S0). A discriminating signature against single-process exists and is written below (S1, S2), and one
against no-familiarity (S3). Of these, only S2 can run on data we hold (ASSISTments 2009-10). Its positivity and its
field semantics are **unverified**. If S2 fails positivity, the mechanism is **BLOCKED** until stem-equivalent MC and
CR responses on the same learners after a delay exist. DATASETS.md lists that need under "Gaps: none found", with
the route "the platform".

## 0. Blindness record

- **No model output for this mechanism was opened while the signatures were written.** I did not open
  `out/discrimination.json`, `out/PARSIMONY.md`, the STATUS pattern table, `out/harm-reference.json`, any
  `out/audit/*` file except this folder's earlier drafts (for format), or any run. I did not run the simulator.
- Read: PLAYBOOK.md 200–230 and 314–360; the `familiarity-recognition` record; K3 Part A §1–3, the synthesis, the
  proposed mechanism, the pattern table and the unverified list; K51 §3 (format sources); `world.py` code and the v6a
  design note (familiarity init, gains, forgetting, `fam_f`, `observed()` in response.py); `targets.yaml` `LA_diff`
  and `LA_r` (clauses, source, estimand, harness statistic); DATASETS.md.
- **Model output I saw by accident and did not use:** `LA_diff`'s `uncertainty` block in targets.yaml, which carries
  a between-seed SD from pooled base runs, and its `discriminating` line (moved by 5 of 19 ablations). Also the
  record's own `performance` and `influence` blocks (0 of 5 passing, 16 targets depending). None of them sets a
  threshold below.
- State-trace analysis (Bamber 1979; Dunn & Kirsner 1988; Dunn 2008) is cited **from memory**. No strand in this
  programme has read it, so its read level is NONE. Before S1 is registered, a strand must read it, and in particular
  whether state-trace tests of recognition memory have tended to favour one process (my recollection, **unverified**).

## 1. The in-world form (as coded)

- On MC: P = c + (1 − c)(q + (1 − q) · FAM_REC · f · (1 − lure)), with c = keyed/options and FAM_REC = .6. On CR:
  P = q.
- f ∈ [0, 1] **starts at θ/limit** (world.py 1024, 2374). It rises by FAM_G (.15) on every attempt, **including being
  shown the answer** (1834), and by FAM_LESSON (.3) on every lesson. It forgets while unused with **FAM_HALF_X = 3×
  the component's half-life**, so it decays more slowly than strength.
- A success through recognition alone teaches at FAIL_LEARN (.5) of a recall success (v6a note).
- What follows: f and θ are separate quantities. They are equal at the start and drift apart only through history:
  exposure without retrieval raises f and not θ, and the slower decay keeps f high after θ has fallen.
- A source tension, recorded for the reviewer: K3's proposed mechanism says familiarity "decays faster than m". The
  code says 3× slower, and K3-b (recognition outlasts recall, Conway 1991) points the code's way. One of the two
  must be corrected in the record's sources.

## 2. Rivals and null

| id | mechanism | source |
|---|---|---|
| **single-process** | one strength. Recognition is a lower threshold on it, and an MC/CR difference is difficulty, not a second route | K3 synthesis 1; Rodriguez 2003 (ABS); signal-detection single-process models (Dunn 2008, **not read**) |
| null `no_familiarity` (**no-familiarity**) | no recognition route. MC = guessing floor + recall | the record |

## 3. Falsification signatures

### S0. Not a signature: LA_r as registered

`LA_r` takes the disattenuated correlation of each learner's MC and CR scores at year end and bands it at ≥ .90
(Rodriguez 2003, ABSTRACT, "approaches unity"). Single-process predicts r ≈ 1. The in-world form starts f at θ/limit
and moves f with the same exposures that move θ, so it also predicts r close to 1 at year end. Both forms pass, and
both could fail only through reliability error. **LA_r does not discriminate.** It is a consistency check, which is
what its `report-only` role already says. Adding reliabilities, as the next step proposes, does not change this.

### S1. Against single-process: the MC–CR correlation after a delay (state trace over time)

**Observable.** On stem-equivalent MC and CR items for the same learners, measure the disattenuated r immediately
after teaching and again after ≥ 3 months of disuse. Do the same for the mean gap after chance correction.
**Direction.** Single-process predicts that r stays ≈ 1 at both times, because one strength drives both formats,
and that MC and CR move along one monotone curve (one state trace). The in-world form predicts that **r falls with
delay**, because f decays 3× more slowly than θ. Each learner's MC score then carries a familiarity term that no
longer tracks recall. The points also leave the immediate-test curve, with MC high for the recall level reached.
**Size.** This **sinks the in-world form if** r ≥ .95 at both times with CI half-width ≤ .03, **and** delayed (MC, CR)
pairs fall on the immediate curve within its CI. It **sinks single-process if** the delayed r ≤ .85 while the
immediate r ≥ .95, or if the delayed points sit above the curve by ≥ .05 in chance-corrected MC at matched CR.
**Target and data: none.** No held or public dataset has stem-equivalent MC and CR after a delay (DATASETS.md "Gaps").
Conway et al. 1991 (LB) gives recognition and recall after long disuse, but on different instruments and with no
per-person correlation. the platform could collect it.

### S2. Against single-process: exposure without retrieval raises MC and not CR

**Observable.** Group learner–skill pairs by their CR-type success, which stands in for strength. Within each group,
regress later MC-type success on the number of earlier **answer-shown events**, meaning a bottom-out hint, where the
learner sees the answer without retrieving it.
**Data (held, registrable).** ASSISTments 2009-10 skill builders: `answer_type` (choose_1 against fill_in_1 /
algebra) and `bottom_hint`. **These field names are recalled from the public file's documentation and have not been
checked against our copy.** **Positivity check first:** we need skills that hold both MC and fill-in items, and
learners with and without bottom-out events at the same fill-in rate. Confounds to control: gaming (bottom-out
hints cluster in gamers, `assist-longitudinal` detectors); item content differs between answer types within a skill
(use item fixed effects); selection into hints.
**Direction and size.** Single-process predicts that an answer-shown event moves MC and CR by the same amount on the
latent scale, so at matched later CR it adds nothing to MC. The in-world form predicts a positive MC-only effect.
This **sinks the in-world form if** the MC-only effect is ≤ .01 per event, with a detection floor: plant FAM_G-sized
familiarity gains in synthetic data of this shape and recover ≥ .03. It **sinks single-process if** the effect is
≥ .03 per event and CR at matched strength does not move.

### S3. Against no-familiarity: chance-corrected MC exceeds CR

**Observable.** Stem-equivalent items. Compare the chance-corrected MC proportion, (P_MC − c)/(1 − c), with the CR
proportion for the same learners.
**Direction.** No-familiarity predicts that the corrected MC proportion equals CR, because MC is only guessing plus
recall. The in-world form predicts that it exceeds CR, and by less when the lures are attractive. Single-process with
a lower threshold also predicts an excess, so **S3 does not separate the in-world form from single-process.**
**Size.** This sinks no-familiarity if the corrected gap is ≥ .05. It sinks the in-world form, and single-process with
it, if the gap is ≤ [sealed]. **Target:** Breuer et al. 2023 reports d uncorrected for guessing (LA_diff), so it cannot be
used as it stands. A per-study reanalysis, or a source that reports raw proportions, is needed. Birenbaum &
Tatsuoka 1987 (K51 3.1, FULL), with options built from common errors, found MC 16.20 against OE 17.73, with the
corrected gap ≤ 0. That is one between-groups sample with attractive lures, and it is consistent with the
(1 − lure) factor. **No held school-age dataset** has stem-equivalent pairs.

## 4. Conditions (to write into the record)

- **Assessment support:** MC against CR of the same items (Rodriguez 2003, Breuer et al. 2023); recognition against
  recall after long disuse (Conway et al. 1991); the dual-process account itself comes from episodic word-list
  memory (Yonelinas 2001, ABS). Applying it to school-maths MC items is an **extrapolation** across domains.
- **Performance regime:** typical, unaided, mostly low stakes.
- **Measurement assumptions:** observed formats. The familiarity route is latent and identified only by history (S1,
  S2), never by a single sitting.
- **Temporal scope:** one sitting (LA) up to years of disuse (Conway). The separation the form claims grows with time
  since the last retrieval.
- **Population and context:** Breuer pooled ages, 54% school, with G_q at ages 6–10 −.46 and 11–14 −.45;
  university (Conway, Rodriguez not stated). The world runs ages ≈ 8.5–10.5.
- **Claim support:** performance claims about the MC format.

## 5. Notes for the record

- `next_step`: replace "write the single-process signature (LA_r with reliabilities)" with "positivity and field
  check for S2 on ASSISTments 2009-10; a strand to read state-trace analysis (Dunn 2008 and its sources)". Horizon:
  weeks. S1 needs data collection (the platform; months).
- `construct_coverage`: the facet "recognition after disuse" (S1) is represented and observed by no target.
- `sources`: Yonelinas 2001 ABS and 2002 REC (K3 1.1); Rodriguez 2003 ABS. The record says `unspecified`.

## Check

Checked 2026-11-06 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md
314–360; the `familiarity-recognition` record; K3 §1.1, §2.1, the synthesis, the proposed mechanism and the K3-a and
K3-b rows; K51 §[sealed]; `targets.yaml` `LA_diff` (the Breuer basis lines); `world.py` (the constants at 565, familiarity
init at 1024 and 2374, the answer-shown gain at 1834, FAM_HALF_X at 1353 and 1383); `response.py` `observed()`. No
model output was opened and the simulator was not run.

**Verdict: REVISE.** The rivals and the null are named. The conditions are written. The record's blocker ("no
signature against single-process") is answered in principle by S1 (a state trace over delay) and S2 (exposure
without retrieval). S0's finding that LA_r cannot discriminate is sound reasoning, though asserted rather than
derived. Four gaps remain:

1. **S1's correlation clause can be met by single-process.** After a delay, CR scores fall toward the floor, and a
   single latent strength read through two thresholds is a monotone *nonlinear* map. Disattenuation corrects for
   unreliability, not for nonlinearity or floor compression, so a single-process world can give a delayed linear
   r ≤ .85. Make the state-trace clause the decisive one: delayed points leave the immediate monotone curve, using
   the ≥ .05 chance-corrected MC at matched CR. Mark the r clause as supporting only, or state r on a latent
   (ordinal or IRT) scale. The state-trace method is cited from memory (read level NONE), and the draft says so. A
   strand must read it before S1 is registered.
2. **S2 does not exclude item memory, which is a separate mechanism in this model.** If the later MC attempt is the
   *same item* whose answer was shown, a raised MC score with no CR change is what item-specific memory predicts
   under single-process (the `item-memory` mechanism exists in mechanisms.yaml). Item fixed effects do not remove a
   same-item re-encounter. Restrict S2 to later MC items other than the hinted one, within the same component. Also
   state when "CR-type success at matched strength" is measured (before or after the event). Matching on a later CR
   is conditioning on a post-treatment outcome.
3. **S3 cites Birenbaum & Tatsuoka 1987 against its own rule.** The draft reports a corrected gap ≤ 0 (OE 17.73
   against MC 16.20, five distractors; K51 3.1 supports the numbers) and calls it "consistent with the (1 − lure)
   factor". By S3's own threshold, a corrected gap ≤ .01 sinks the in-world form and single-process with it. The
   in-world form gives a corrected excess ≥ 0, and = 0 only when 1 − lure = 0. Say which applies: the sample is
   excluded (it is between groups, and a format study in which distractors cue errors, which is the format rival of
   `option-elimination`), or it counts against the form at lure ≈ 1. Do not report it as consistent.
4. **The K3 tension is recorded correctly, but it should be put to the reviewer as a source defect, not left open.**
   K3 says both "decays faster than m_i" (proposed mechanism, line 215, and implication 5, line 277) and "recall fades
   faster than recognition" (K3-b, Conway 1991, 71% vs 32%). The code follows K3-b (FAM_HALF_X = 3). S1's direction
   rests on the slower decay, so S1 is only as sound as that choice. Say so in S1.

Checked and supported: Rodriguez 2003 "approaches unity" (K3 2.1, an abstract quote); Conway et al. 1991 (71% vs 32%
via H2, K3-b); Yonelinas 2001 as the account and 2002 as a record only (K3 line 251); Breuer et al. 2023 (54% school,
G_q at ages 6–10 −[sealed] and 11–14 −[sealed]; `LA_diff` source basis); Birenbaum & Tatsuoka's totals; the coded form (MC
P = c + (1 − c)(q + (1 − q)·FAM_REC·f·(1 − lure)); f initialised at θ/limit; FAM_G on an answer shown; FAM_HALF_X
3.0). The ASSISTments `answer_type` and `bottom_hint` fields are stated as unchecked, and they remain so.

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or check, from this file, the record in
`mechanisms.yaml`, `world.py` (the familiarity gains at 2005, 2032 and 2476, the gain multiplier `gen` at 2423, the
forgetting at 1842 and 1883, constants at 655) and `response.py` `observed()`. No model output was opened and the
simulator was not run. Values marked (derived) are worked by hand from the form.

**1. S1: the state trace is the decisive clause (check gap 1).** The correlation clause is demoted to supporting
evidence only: a single strength read through two thresholds is a monotone nonlinear map, and floor compression after
a delay can lower a linear r with no second process. S1's sinks are now stated on the state trace alone:
- **Observable.** Stem-equivalent MC and CR items, same learners, immediately after teaching and after ≥ 3 months of
  disuse. Plot chance-corrected MC, (P_MC − c)/(1 − c), against CR per learner group (or per item set), and fit the
  immediate points with a monotone curve.
- **The form predicts** delayed points **above** the immediate curve: at matched CR (matched q), chance-corrected MC is
  q + (1 − q)·FAM_REC·f·(1 − lure), and f decays 3× more slowly than strength (FAM_HALF_X 3), so at the delay f is
  higher for the q reached than it was immediately. The deviation is .6 (1 − q)(1 − lure) Δf (derived), Δf the
  excess familiarity at matched q: at q .4, lure .3 a Δf of .2 gives .05.
- **Single-process predicts** delayed points on the immediate curve (one strength, one monotone trace).
- **Sinks the form in favour of single-process:** delayed deviations at matched CR with an interval inside [−.02, +.02]
  and excluding +.05. **Sinks single-process:** a deviation interval wholly above +.02 (the form's direction). A
  deviation wholly below −.02 sinks both (it is what a familiarity that decays *faster* than strength predicts).
- **The direction rests on FAM_HALF_X > 1 (check gap 4).** K3 contradicts itself: its proposed mechanism (line 215)
  and implication 5 (line 277) say familiarity "decays faster than m_i"; its K3-b row (Conway et al. 1991: recognition
  71% against recall 32% after long disuse) says recognition outlasts recall, and the code follows K3-b. **This is a
  defect in K3's proposed-mechanism text, put to the reviewer for correction** (lines 215 and 277 should agree with
  K3-b, or K3-b's reading of Conway should be revisited). S1 is only as sound as that choice: under faster-decaying
  familiarity the form's sign would reverse.
  **Resolved 20 Nov (fix-queue row 256):** K3 lines 215 and 277 had no read source for "faster" (Yonelinas 2001
  read in full: no forgetting rates; 2002 not read) and now say the relative rate is not established. Conway et al. 1991
  (read in full) shows recall fading faster than recognition for names only (asymptote 15 against 27 months; concepts
  both 39, p. 405), which is recognition against recall, not familiarity against strength. So FAM_HALF_X > 1 is a
  judgement in direction as well as size, and S1's sign rests on it.
- State-trace analysis (Bamber 1979; Dunn & Kirsner 1988; Dunn 2008) is still at read level NONE; a strand must read
  it before S1 is registered (a registration precondition, not a C1 gap).

**2. S2 excludes item memory and matches on a pre-treatment strength (check gap 2).** Rewritten:
- **Observable.** In ASSISTments 2009-10 skill builders, for each learner-skill pair: the count of bottom-out hint
  events on the skill, and later first-attempt success on **items of the same skill other than every hinted item**, MC
  (`choose_1`) and CR (`fill_in_1`, algebra) separately. Strength is matched on CR accuracy on the skill **before** the
  first bottom-out event (pre-treatment), never on a later CR.
- **The form predicts** an MC-only effect. In `attempt()` a bottom-out hint sets the gain multiplier `gen` to 0, so
  strength θ does not move, while familiarity moves by FAM_G (1 − f) on every attempt, the hinted one included. f is
  per learner and component, so it reaches other items of the skill; θ, and so later CR, is unchanged by the event.
  Size per event (derived, q .5, f .5, lure .3): chance-corrected MC rises by (1 − q)·FAM_REC·(1 − lure)·FAM_G·(1 − f)
  = .5 × .6 × .7 × .15 × .5 ≈ **.016**, before familiarity's forgetting; CR by 0.
- **Single-process predicts** that whatever the shown answer teaches moves MC and CR together on the latent scale: the
  MC-minus-CR difference in the event's effect (latent scale) is 0.
- **Sinks the form in favour of single-process:** an MC-minus-CR effect per event whose interval lies wholly below
  **.008** (half the form's size), on a log whose detection floor recovers a planted .016. **Sinks single-process:** an
  interval wholly above .008 with the CR effect's interval including 0. The draft's .01 / .03 thresholds are replaced:
  .03 was twice the form's own size.
- Positivity and the field names (`answer_type`, `bottom_hint`) remain unchecked, as before, and are checked first.
  Item memory is excluded by construction (no hinted item is an outcome item).

**3. S3 and Birenbaum & Tatsuoka 1987 (check gap 3).** In the form the chance-corrected excess is
(1 − q)·FAM_REC·f·(1 − lure) ≥ 0, and 0 only at lure 1. Birenbaum & Tatsuoka's corrected gap ≤ 0 is therefore **not
consistent with the form**. It is **excluded** from S3, for two stated reasons: it is a between-groups comparison (S3
is within learner), and its distractors were built from common errors, which is the format rival of
`option-elimination` (distractors that cue errors), not a test of recognition against weak lures. Were it admitted at
lure near 1 it would count against the form. Recorded here so it is not reported as consistent again.

**Verdict after revision: C1-READY.** Gap 1: the state trace is decisive, the r clause supporting only. Gap 2: S2
excludes item memory and matches before the event, with its size derived from the form. Gap 3: the sample is
excluded, with reasons. Gap 4: put to the reviewer as a source defect, and S1's dependence on it stated.

**Revision round 2 (answering the first cross-family check, below).**
- **S3's zero cases.** The form's corrected excess (1 − q)·FAM_REC·f·(1 − lure) is 0 when q = 1, f = 0 or lure = 1. S3
  is restricted to conditions where none holds: items whose CR proportion is at most .8 (so 1 − q ≥ .2), on components
  the learners have been taught and practised (f > 0: every lesson adds FAM_LESSON .3), with lures not built from
  common errors (lure < 1, the option-elimination case excluded as in item 3). There the form's excess is at least
  .2 × .6 × .3 × (1 − lure) (f ≥ .3 after one lesson, before forgetting; derived), .025 at lure .3, so S3's sink at a
  gap ≤ .01 is a prediction of the form only in that restricted set, and it is applied only there.
- **S2's scale.** S2 is stated on **the chance-corrected probability scale**, the scale of the derivation, not a latent
  one: the observable is the per-event effect on chance-corrected MC success, (P_MC − c)/(1 − c), minus the per-event
  effect on CR success, on other items of the skill, at matched pre-event CR accuracy. Single-process then predicts
  equal effects on that scale at matched strength **near the middle of the range**, where a probability-scale
  difference and a latent one agree in sign and the floor and ceiling do not compress either format; S2 is restricted
  to pre-event CR accuracy between .3 and .7. The form's per-event MC effect is .016 and its CR effect 0 (derived at
  q .5, f .5, lure .3; across the restricted range, q .3-.7 and f .3-.7, it runs from .5 × .6 × .7 × .15 × .3 = .009
  up to .7 × .6 × .7 × .15 × .7 = .031). The threshold .008 is half the reference size and below the range's lower end,
  so an interval wholly below it is outside what the form gives anywhere in the restricted set.
- **S1's conditions.** The form gives excess familiarity at matched q when, between the immediate and the delayed test,
  the component goes **unused** (no lesson, no attempt), since then f and strength only decay, f at a third of the rate;
  and when both tests are taken by the same learners on the same items, so q is matched within learner rather than
  across histories. Under those conditions (a disuse interval, same learners, no intervening exposure) f has decayed
  less than strength from the same start, so at the q reached f is higher than at the immediate test on the immediate
  curve: Δf > 0. S1 applies only under them. An intervening exposure (a lesson, practice, a hint) raises f with or
  without θ and is outside S1. The sink threshold +.05 is a judgement bound on the size; the sign is the prediction.

**Revision round 3 (answering the second cross-family check, below).** Each signature is restated so that its sink
follows from the form under stated conditions; the bounds use the form's floors (familiarity's floor is
FLOOR_FRAC × ROLE_FLOOR_FAM × its peak = .5 × peak, world.py 1883-1886, and one lesson takes the peak to at least
FAM_LESSON .3, so on any taught component f ≥ .15 at every later time; derived).

- **S1, the sign derived, with its conditions.** Matching: a delayed point (a learner group's chance-corrected MC and
  CR on the same items after disuse) is compared with the immediate curve **at its own delayed CR level**, i.e. with
  the immediate points of learners whose immediate CR equals it; the learner's own immediate level is not the match.
  In the form, strength and familiarity both decay hyperbolically to a floor while unused, x - F_x = (x_0 - F_x)/(1 + u)
  and f - F_f = (f_0 - F_f)/(1 + u/3), u the disuse time over the half-life (world.py 1879-1886). **Condition A:** at
  the immediate test familiarity is an increasing affine function h of relative strength x across the learners
  forming the curve, with the floors corresponding (h(F_x) = F_f). This holds at the world's start (f = θ/limit) and
  is preserved by shared lessons and practice; it is the condition under which S1 is a prediction of the form. Then a
  learner whose delayed strength is x_d started at x_0 > x_d, and the excess familiarity at matched x_d is
  Δf = (h(x_0) − F_f)/(1 + u/3) − (h(x_d) − F_f) = (h(x_0) − h(F_x)) [1/(1 + u/3) − 1/(1 + u)] > 0 for every u > 0
  (derived). Since recall q is increasing in x, matched CR is matched x, and the deviation is
  .6 (1 − q)(1 − lure) Δf > 0. **Condition B:** no exposure to the component during the disuse interval. Under A and
  B the form predicts a positive deviation; outside them S1 is not applied. The +.05 and ±.02 sink bounds stand as
  judgement bounds on the size.
- **S2, valid for any two response functions.** One strength read through any two monotone response functions
  moves MC and CR only through that strength, so to first order ΔMC = g′ ΔCR, g′ the state-trace slope of
  chance-corrected MC on CR. g′ is estimated on the pre-event cross-section (learners' MC against CR on the skill
  before any bottom-out event). The observable is **the event's MC effect minus g′ times its CR effect** (both on other
  items of the skill, pre-event CR matched, chance-corrected probability scale). Single-process predicts 0 for any
  response functions. The form predicts ΔCR = 0 (gen = 0 on a bottom-out hint, so θ does not move) and ΔMC =
  (1 − q)·FAM_REC·(1 − lure)·FAM_G·(1 − f) > 0, so the difference equals ΔMC: .016 at q .5, f .5, lure .3, and at
  least .2 × .6 × (1 − lure) × .15 × (1 − f) on items with CR ≤ .8 (derived). Restricted to items whose lure is at
  most .5 and learners with pre-event f below .85 (proxied by pre-event MC chance-corrected success ≤ .85), the
  form's minimum is .2 × .6 × .5 × .15 × .15 = **.0014**; its reference value is .016. **Sinks the form in favour of
  single-process:** an interval wholly below **.0014** (below anything the form gives in the restricted set), on a log
  whose floor recovers a planted .016. **Sinks single-process:** an interval wholly above 0. The earlier .008 rule is
  withdrawn. (The sink against the form is weak by design: the form's minimum is small.)
- **S3, bounded below in its restricted set.** Conditions: components taught at least once (f ≥ .15, from the floor),
  items with CR ≤ .8 (1 − q ≥ .2), and lures not built from common errors with measured lure attractiveness at most .5
  (a mapping assumption: the most popular distractor's share of wrong answers above the uniform share, rescaled to
  0-1, read as the world's `lure`). There the form's corrected excess is at least .2 × .6 × .15 × .5 = **.009** per item,
  and so on average (derived). **Sinks the form in favour of no-familiarity:** a corrected gap interval wholly below
  **.009** in that set. **Sinks no-familiarity:** an interval wholly above 0 (no-familiarity predicts exactly 0). The
  draft's "≤ .01" rule is replaced. Single-process with a lower threshold also predicts an excess, so S3 still does not
  separate the form from single-process.

**Revision round 4 (answering the third cross-family check, below).**
- **S2, the form's prediction computed per group from observables.** f is not observable, so no bound on it from
  MC alone is used (round 3's ≤ .85 proxy is withdrawn: f = 1 can give MC .65). Instead the form's own response
  equation is solved for its familiarity term. Before the event, chance-corrected MC is M = q + (1 − q)·a·f with
  a = FAM_REC (1 − lure), so (1 − q)·a·(1 − f) = (1 − q)·a − (M − q), and the form's per-event MC effect is
  **ΔMC_form = FAM_G [(1 − q)·a − (M − q)]** (derived; the event's CR effect is 0). Every term is observed per learner
  group before the event: q from pre-event CR accuracy, M from pre-event chance-corrected MC accuracy on the skill,
  lure from the items' distractor shares (the round-3 mapping). Groups where the bracket is ≤ 0 (the form puts f at 1)
  are excluded. **Sinks the form in favour of single-process:** an observed (MC effect − g′ × CR effect) whose interval
  lies wholly below **half of ΔMC_form** for those groups (pooled with the same weights), on a log whose floor recovers
  a planted ΔMC_form. **Sinks single-process:** an interval wholly above 0. The fixed thresholds of rounds 1-3 are
  withdrawn.
- **S1, a lower bound that scales with forgetting.** Under conditions A and B, with x and f decaying as stated and h
  affine with slope b, Δf = b (x_0 − x_d) × (2/3)/(1 + u/3) (derived from round 3's expression), so for a disuse of at
  most three half-lives (u ≤ 3) **Δf ≥ (b/3)(x_0 − x_d) > 0**: the form's deviation is at least a third of the
  familiarity-scaled drop in strength. Its size in observed units depends on b and on the recall function, neither
  observed, so the form's deviation for the registered design (same items, the same disuse interval, the learners'
  measured immediate scores) is **computed in the world before registration**, with condition A checked there. The
  ordering is fixed now: the form predicts a deviation > 0, single-process exactly 0. **Sinks the form in favour of
  single-process:** a deviation interval wholly below half the form's computed deviation. **Sinks single-process:** an
  interval wholly above 0. The ±.02 and +.05 judgement bounds are withdrawn; a design whose CR barely falls is
  uninformative, since the form's deviation is proportional to the drop.

**Revision round 5 (answering the fourth cross-family check, below).** Each sink in favour of a rival now requires
the outcome that rival predicts (an interval that **includes 0**) and excludes the form's prediction; a wholly
negative interval is credited to neither:
- **S1:** a deviation interval that **includes 0 and lies wholly below half the form's computed deviation** sinks the
  form in favour of single-process. A deviation wholly below 0 sinks the form and is not credited to single-process
  (it is what familiarity decaying faster than strength predicts, the K3 text's version). Wholly above 0 sinks
  single-process.
- **S2:** an (MC effect − g′ × CR effect) interval that **includes 0 and lies wholly below half of ΔMC_form** sinks the
  form in favour of single-process. Wholly below 0 sinks the form and is credited to neither. Wholly above 0 sinks
  single-process.
- **S3:** a corrected-gap interval that **includes 0 and lies wholly below .009** (in the restricted set) sinks the
  form in favour of no-familiarity. Wholly below 0 sinks the form and is credited to neither (no-familiarity predicts
  exactly 0; a negative gap is the distractors-cue-errors pattern of option-elimination). Wholly above 0 sinks
  no-familiarity.

**Revision round 6 (answering the fifth cross-family check, below).** S2's first-order subtraction is replaced by an
exact state-trace comparison:
- **Observable.** Two groups on the same skill, the same later items (none of them hinted) and the same test time,
  matched before the event on pre-event CR accuracy (q) and pre-event chance-corrected MC (M): learners who then had a
  bottom-out event, and learners who had none. The statistic is the event group's later chance-corrected MC minus the
  value of the no-event group's monotone MC-on-CR curve (fitted across no-event learners at that time) **at the event
  group's later CR**.
- **Single-process predicts exactly 0**, for any monotone response functions and any size of change: with one strength,
  every learner's (CR, MC) pair at a given time on given items lies on one monotone curve, so the event group's point
  is on the no-event group's curve wherever its strength moved to.
- **The form predicts ΔMC_form**, exactly: the event leaves θ (and so CR) where the matched no-event group's is, and
  raises f by FAM_G (1 − f), so at equal later CR the event group's MC is higher by FAM_G [(1 − q)·a − (M − q)] (round 4;
  forgetting between event and test shrinks it, and the no-event curve's value at that CR is the matched group's MC,
  since matched pre-event q and M give equal f).
- **Rules (replacing rounds 4-5's for S2):** an interval that includes 0 and lies wholly below half of ΔMC_form sinks the
  form in favour of single-process; wholly above 0 sinks single-process; wholly below 0 sinks the form, credited to
  neither. g′ is no longer used.

**Revision round 7 (answering the sixth cross-family check, below), and a correction found on re-reading the code.**
- **Correction.** world.py 2476 raises familiarity by FAM_G (1 − f) on **every** short attempt, not only on a shown
  answer; what is special about a bottom-out hint is that `gen` = 0, so θ does not move. Comparing learners by their
  count of bottom-out events, as the draft and rounds 2-6 did, therefore compares attempts that raise f with θ against
  attempts that raise f without θ, and the form's effect is not ΔMC_form there. The control must be **no attempt**.
- **S2, final design.** Within one school day (under the default memory form forgetting is applied once, at the start
  of each school day, `decay_to` in `school_day`, so nothing decays between attempts of a day): event group, the
  learner's next attempt on the skill after a bottom-out attempt, with no other attempt in between; control group, the
  learner's next attempt on the skill after the same pre-window with no attempt in between. Both groups are matched on
  pre-window CR accuracy q and chance-corrected MC accuracy M on the skill (same day), and the outcome attempt is on an
  item never hinted. The statistic is the event group's chance-corrected MC on the outcome attempt minus the control
  group's monotone MC-on-CR curve at the event group's outcome CR (round 6).
- **The form's value at that test, exactly.** Between the pre-window and the outcome the event group gained f by
  FAM_G (1 − f) and no θ; the control gained nothing; nothing decayed. So at the outcome, CR is equal across the groups
  and chance-corrected MC differs by **ΔMC_form = FAM_G (1 − f)(1 − q) a_out**, with f = (M − q)/((1 − q) a_pre) solved
  from the pre-window (a = FAM_REC (1 − lure) for the pre-window items and for the outcome item; derived). Cells where
  that f is ≥ 1 are excluded.
- **Single-process: exactly 0**, by the state-trace argument of round 6 (one strength, one curve at a given time on
  given items), whatever the bottom-out hint taught.
- **Rules (as round 6):** an interval that includes 0 and lies wholly below half of ΔMC_form sinks the form in favour of
  single-process; wholly above 0 sinks single-process; wholly below 0 sinks the form, credited to neither. The floor
  plants ΔMC_form in synthetic data of this shape first.

**Revision round 8 (answering the seventh cross-family check, below).** Two conditions are added to S2, each with
what makes the stated value follow:
- **One component, one item pool.** S2 uses only skill-builder problem sets tagged with a single skill, mapped to one
  component of the world (a mapping assumption, stated), and outcome items from the same templates as the pre-window
  items (ASSISTments skill builders draw a set's problems from its templates), so the pre-window CR accuracy is the
  pool's q for the outcome item and the solved f is that component's familiarity. Sets tagged with more than one skill,
  and outcome items from another template, are excluded. Within the pool, q and lure vary by item; the form's value is
  then the mean of FAM_G (1 − f)(1 − q_j) a_j over the outcome items j, with q_j and a_j each item's pre-window CR
  accuracy and lure, and the rules use that mean.
- **No intervening lesson.** In the world lessons are delivered once a day, before the day's practice (`lessons(w)` at
  the start of `school_day`), so between two attempts of one day's practice no lesson can intervene. S2 is restricted
  to pre-window, event and outcome attempts within **one sitting** (the data's session), the data analogue of one day's
  practice; a sitting that spans a lesson in the data is outside the condition, and sittings that cross midnight are
  excluded. Under these conditions the control gains no familiarity between pre-window and outcome, and nothing
  decays, so the round-7 value follows.

**Revision round 9 (answering the eighth cross-family check, below).**
- **S2's inversion, for a heterogeneous pool.** With item-level q_j and a_j = FAM_REC (1 − lure_j) on the pre-window's
  MC items, the form gives M̄ − q̄_MC = f · mean_j[(1 − q_j) a_j] over those items (f is one value per learner and
  component), so **f = (M̄ − q̄_MC) / mean_j[(1 − q_j) a_j]**, the mean taken over the pre-window MC items with each
  item's q_j its CR accuracy in the pool's CR form (stem-equivalent pairs per template) and lure_j its distractor
  measure. Round 7's pooled product is withdrawn. The outcome-side value is then mean over outcome items j of
  FAM_G (1 − f)(1 − q_j) a_j, as in round 8.
- **S1's condition A, not asserted.** The claim that A "holds at the world's start and is preserved by shared lessons
  and practice" is withdrawn. At build f = θ/limit, an affine map of relative strength, but the floors need not
  correspond (θ's floor is max(θ0, FLOOR_FRAC peak), f's is .5 × its own peak), and lessons and attempts move f and θ
  by different rules (FAM_LESSON, FAM_G against the gain function), so histories need not keep h affine. A is
  therefore a **precondition checked, not assumed**: before S1 is registered, the world is run through the registered
  design (the same teaching, the same disuse interval) and (i) h's affinity and floor correspondence are checked on
  the immediate test across the curve's learners and (ii) the form's deviation is computed there. If A fails, S1 is
  applied only with the sign and size the world computes for that design, and if the world gives a deviation whose
  interval includes 0, S1 is not a signature for that design. The ordering used by the rules (form > 0, single-process
  0) is asserted only where A holds.

**Revision round 10 (answering the ninth cross-family check, below).** S2 no longer infers f from the data. Rounds
4, 7, 8 and 9's inversions are withdrawn, and S2 is put on the same footing as S1:
- **The sign, from the form alone.** In the round-7 design (event group: a bottom-out attempt, then the outcome
  attempt; control: the outcome attempt with no attempt before it since the pre-window; same sitting, one component,
  never-hinted outcome items), the only difference between the groups' states at the outcome is the event's update:
  f → f + FAM_G (1 − f), θ unchanged (`gen` 0), nothing decayed, no lesson. Whatever each learner's history (every
  pre-window attempt moves f and θ in both groups alike, which the matching on the pre-window balances in
  expectation), the event raises the outcome's chance-corrected MC by FAM_G (1 − f)(1 − q)(1 − lure) FAM_REC, which is
  **> 0 for every learner** with f < 1, q < 1 and lure < 1 (f < 1 always holds after build unless θ equals its limit,
  since each update moves f a fraction of the way to 1), and leaves CR unchanged. So the form's deviation from the
  control's curve at equal CR is strictly positive; single-process's is exactly 0 (round 6).
- **The size, computed in the world.** The form's deviation for the registered design is computed by running the world
  through that design (same sitting structure, the same item pools mapped to one component, the same matching), before
  registration; that value, not one inferred from the data's pre-window, sets the half-size threshold. **Rules:** an
  interval that includes 0 and lies wholly below half the world's computed deviation sinks the form in favour of
  single-process; wholly above 0 sinks single-process; wholly below 0 sinks the form, credited to neither.

**Revision round 11 (answering the tenth cross-family check, below).** The check is right that observed matching does
not equate latent states or remove selection into hints. Round 10's "the only state difference" is withdrawn. S2 is
restated so that neither rival's prediction depends on balance:
- **Single-process's prediction does not need balance.** Under one strength, every learner's (CR, MC) pair on given
  items at a given time lies on one monotone curve whatever their history and however they selected into hints. So
  the event group's outcome point lies on the control group's curve: deviation exactly 0, with or without matching
  (matching is kept only for precision).
- **The form's prediction is computed with selection in it.** The event's within-learner update (f up, θ unchanged)
  is what can lift the event group off the curve, but who takes a bottom-out hint is not random in the world either
  (gaming, help-seeking and low strength select into it), so its cross-group deviation is **computed by running the
  world through the registered design**, selection and all, as S1's is. **S2 is a signature for that design only if the
  world's deviation is positive with an interval excluding 0**; otherwise it is recorded as not separating the form
  from single-process for that design. The ordering used by the rules is then the world's computed one, not one
  asserted from the update.
- **Rules (where the world's deviation D is positive):** an interval that includes 0 and lies wholly below D/2 sinks
  the form in favour of single-process; wholly above 0 sinks single-process; wholly below 0 sinks the form, credited to
  neither.

**Revision round 12 (answering the eleventh cross-family check, below).** The check is right: a group statistic on a
nonlinear curve is not exactly 0 under single-process when the groups' strength distributions differ (Jensen), and
selection into hints, or different forgetting, makes them differ. The same holds for S1's delayed groups. So **both
rivals' predictions for S1 and S2 are computed, not asserted**:
- **Single-process as a world variant.** Familiarity is replaced at every read by a fixed increasing function of
  relative strength, f = θ/limit (the world's own build-time relation), so recognition is a lower threshold on the one
  strength and has no history of its own. It is specified here as the rival's implementation for these two
  signatures (a default-off switch to be built; no world change now).
- **Both values from the same design.** For the registered design (S1: the teaching, disuse interval and items; S2:
  the sitting structure, one-component pools, never-hinted outcome items, the pre-window matching), the world is run
  as is and as the single-process variant, giving the form's group deviation D_form and single-process's D_sp, each
  with its interval over seeds; Jensen and selection effects are in both.
- **A signature only where they separate:** if the two intervals overlap, the signature is recorded as not separating
  the form from single-process for that design. Otherwise, with m the midpoint of D_form and D_sp: an observed
  interval that includes D_sp and lies wholly on D_sp's side of m sinks the form in favour of single-process; one that
  includes D_form and lies wholly on D_form's side of m sinks single-process; an interval on neither side, or beyond
  both, is credited to neither. These rules replace the "includes 0" rules of rounds 5-11 for S1 and S2; S3's rule
  (no-familiarity predicts exactly 0, which is a per-item statement of chance-corrected accuracy, not a curve
  comparison) stands.

**Revision round 13 (answering the twelfth cross-family check, below).** The signature against single-process is
rebuilt as a **within-learner** test whose two directions follow from the definitions, with no group curve, no
matching across learners and no computed values. S1 and round 12's computed-value version of S2 are kept only as
further designs (recorded, not counted for C1).
- **The rival, stated.** Single-process: one strength s per learner and time, read through format-specific logistic
  response functions with their own slopes and thresholds (the standard one-dimensional IRT reading of "one strength,
  two thresholds"): logit P_MC = a_MC s + b_MC + item terms, logit P_CR = a_CR s + b_CR + item terms. Eliminating s,
  **logit P_MC = α + β logit P_CR** for every learner at every time, with one α and β (after item terms).
- **Observable (S2, final).** Learners with both MC and CR responses on the skill's one-component pool in the
  pre-window and again after a bottom-out event in the same sitting (no other attempt between the event and the
  post-window, never-hinted post items; the round-8 conditions). From a joint model with a latent probability per
  learner, time (pre, post) and format, and item terms (not empirical logits, so estimation error is not carried
  through the logit), the statistic is each learner's **change in the residual** r = logit P_MC − (α + β logit P_CR)
  from pre to post, averaged over learners; α and β are estimated on the pre-window cross-section.
- **Single-process predicts 0** for every learner, whatever the event did to s (any Δs moves both logits along the
  same line) and whoever selected into hints (the residual is defined within learner).
- **The form predicts > 0** for every learner: the event leaves θ, and so P_CR, unchanged (`gen` 0, no decay or lesson
  within the sitting), and raises f by FAM_G (1 − f), so P_MC rises (strictly, where q < 1, lure < 1, f < 1). The
  residual's change is then logit P_MC,post − logit P_MC,pre > 0, whatever β is (derived).
- **Rules:** a mean change whose interval includes 0 and lies wholly below **.05 logits** sinks the form in favour of
  single-process; wholly above 0 sinks single-process; wholly below 0 sinks the form, credited to neither. The .05 is
  a judgement floor on the form's size: at the reference values (q .5, f .5, lure .3, four options) the event moves
  chance-corrected MC by .016 and raw MC from .704 to .716, logit +.057 (derived), so an interval wholly below .05
  excludes the reference size; a detection floor recovering a planted +.057 is run first.
- **S1 and the round-12 S2 design** are not used for C1; S1's direction depends on condition A and FAM_HALF_X (rounds
  3, 9), and both need computed values (round 12).

**Revision round 14 (answering the thirteenth cross-family check, below).**
- **The rival is specified in the record, not only here.** The record's single-process ("one strength signal for recall
  and recognition") does not say how the strength is read; an arbitrary monotone pair of response functions makes it
  unfalsifiable by any contrast short of a state-trace reversal, which neither format study held or planned can
  produce. Specifying a mechanism is the C1 step, so the record's rival is now written as **one strength per learner and
  time, read through format-specific logistic response functions (own slope and threshold; one-dimensional IRT)**, the
  reading under which "MC and CR measure one construct" is tested in the format literature (Rodriguez 2003 uses
  disattenuated correlations, i.e. one linear factor). The nonparametric version (any monotone pair) is recorded as a
  **limit**: separable only by a reversal (a learner group whose CR falls while its MC rises), for which no design here
  is offered. The record's rival entry is changed in this commit to say both.
- **The sink against the form uses the form's own value for the design.** The direction is derived now: the form's
  residual change is logit P_MC,post − logit P_MC,pre > 0 for every learner (round 13), so its mean over any set of
  learners is > 0; the rival's is 0. Its size depends on each learner's f, q and lure, and can be small where f is near
  1, so no fixed number excludes it. The size is computed by running the world through the registered design (same
  sitting structure, one-component pools, selection into hints as the world makes it, the same joint model), before
  registration; call it D. **Rules:** an interval that includes 0 and lies wholly below D/2 sinks the form in favour of
  single-process; wholly above 0 sinks single-process; wholly below 0 sinks the form, credited to neither. Because the
  form gives a strictly positive change for every learner, D > 0 for any design the world can run; the reference
  value (q .5, f .5, lure .3) is +.057 logits. Round 13's fixed .05 is withdrawn.

**Revision round 15 (answering the fourteenth cross-family check, below).** The check is right that log data cannot
give a same-state MC/CR pair: every practice attempt in the pre- or post-window updates f and θ, and items differ. So
the signature against single-process is moved to a **randomised design in which the form's state is fixed between
the measurements** (S2-exp). It needs new data (an experiment; the platform could run it), which is a C4 matter; C1 asks only
that the signature be specified. The log version (round 13-14) is kept as a weaker further design, not counted.
- **Design.** One component, its stem-equivalent items in both formats. (1) Pre-test: a fixed set of items, each in
  MC and in CR, unaided, no feedback. (2) Randomise learners to the **event arm**: shown the worked answers to other
  items of the component without being asked to produce them (the world's bottom-out case: an attempt with `gen` 0),
  or the **control arm**: a time-matched filler with no attempt on any component. (3) Post-test: **the same items**,
  both formats, unaided, no feedback, in the same sitting.
- **What the form says happens.** A test sitting writes no state in the world (`test_score` reads θ and f and updates
  nothing), and nothing decays or is taught within a sitting. So in the control arm every learner's state is unchanged
  and every item's P_MC and P_CR are unchanged: the change in the residual r = logit P_MC − (α + β logit P_CR) is
  **exactly 0** (same items, same state). In the event arm θ and the limits are unchanged (`gen` 0; no attempt elsewhere,
  so no coupling change), so P_CR is unchanged, and f rises by FAM_G (1 − f), so P_MC rises on every item with q < 1,
  lure < 1: the residual's change is logit P_MC,post − logit P_MC,pre **> 0 for every learner**. The arm difference is
  therefore > 0 (randomisation removes selection; the same items remove item differences). Its size depends on f, q
  and lure (reference +.057 logits per item at q .5, f .5, lure .3); D, the form's arm difference for the registered
  item set and sample, is computed by running the world through the design before registration.
- **What single-process says.** With logit P_MC = α + β logit P_CR for every learner at every time, the residual's
  change is 0 in both arms, whatever the shown answers did to strength: the arm difference is **0**.
- **Rules:** an arm difference whose interval includes 0 and lies wholly below D/2 sinks the form in favour of
  single-process; wholly above 0 sinks single-process; wholly below 0 sinks the form, credited to neither; a detection
  floor recovering a planted D first. In real learners a repeated test can itself teach (a testing effect), equally in
  both arms by randomisation; under single-process it moves both formats along the line and leaves the residual's
  arm difference at 0.

**Revision round 16 (answering the fifteenth cross-family check, below).** f = 1 is excluded by eligibility, and the
sink is used only on a design whose positive prediction is verified:
- **When f can be 1.** f starts at clip(θ/limit, 0, 1) and every later update moves it a fraction of the way toward 1
  (FAM_G, FAM_LESSON) or toward its floor (forgetting), so it is 1 only for a learner whose θ was at or above the
  component's limit at build and whose component has not been unused for a day since (world.py 1328, 2005, 2476,
  1886). Such a learner is at the recall ceiling of the component. **Eligibility:** learners whose pre-test CR success on
  the component is below .95, and items whose CR success in the pre-test is below .95 (q < 1), with lures not built from
  common errors (lure < 1, S3's measure ≤ .5). In the world the eligibility rule is applied the same way, and the world
  run checks that no eligible learner has f = 1.
- **Verified before use.** D is computed in the world for the registered design on eligible learners; S2-exp's rules are
  used only if D's interval excludes 0 and D > 0. If not, S2-exp is recorded as not separating the form from
  single-process for that design.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 6 Nov check and the revision rounds, asked whether the revision answers every gap and the
draft meets C1 (prompt: `c1_crosscheck.py`, the brief the earlier cross-check pass used; $0.02-.05 a call). Sixteen rounds; the
check answered the four 6 Nov gaps from round 3 on, and every later REVISE was a new problem in the replacement
signatures:
- rounds 1-3: S3's zero cases (q 1, f 0, lure 1); S2's scale; S1's sign needed conditions (condition A, disuse);
- rounds 4-5: thresholds needed the form's own size; sinks had to require the rival's outcome (an interval including 0);
- rounds 6-12: S2's log design: forgetting between event and test, every attempt (not only a shown answer) raises f
  (a correction to the draft found in round 7), one-component pools, lessons, heterogeneous items, selection into hints,
  and Jensen effects in group curves; each fix exposed the next, so the log version was withdrawn;
- round 13-14: a within-learner logit-linear residual against a single-process rival specified as one-dimensional IRT
  (the record's rival changed to say so, with the nonparametric version as a limit); pre-window attempts still move
  the state;
- round 15: a randomised fixed-state experiment (S2-exp); round 16: f = 1 excluded by eligibility and the positive
  prediction verified before use;
- **round 16: PASS**, all four gaps answered, "none in the operative signatures".

**Operative signatures for the record:** S2-exp (round 15-16) against single-process; S3 as restricted in rounds 2-3 and
5 against no-familiarity. S1 and the log versions of S2 are further designs, not counted.
