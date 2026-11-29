# C1 draft: option-elimination (Choosing among options by elimination)

Drafted 2026-11-06 by claude/unspecified (workflow step "C1 drafts for C0 mechanisms"). Draft only: nothing in
`mechanisms.yaml` is changed; a reviewer moves the record.

**Verdict: BLOCKED.** Elimination makes one claim of its own: among errors that are *not* misconception answers, the
share on the lure rises with level from 1/3 to 1. No held dataset shows which errors those are, because no dataset
records a learner's misconception status apart from the trap item. So no observable separates the form from
misconception-only, and the record's blocker "no discriminating pattern found (K49)" still holds. The signature
against the format rival needs stem-equivalent MC and CR at school age, and none is held. Two signatures can be
registered now on Eedi (S1, S2), but they sink the **uniform base** that the in-world form shares with the null, not
elimination's slope. They are worth running, because a failure there sinks both and points to a third rival that is
missing from the record. To unblock this mechanism, one of these is needed: CR twins of Eedi-type trap items; a
reason or confidence tier per answer that marks misconception answers; or a join of Eedi 2020 items to a
misconception-to-option mapping, with sibling items per misconception.

## 0. Blindness record

- **No model output for this mechanism was opened while the signatures were written.** I did not open
  `out/discrimination.json`, `out/PARSIMONY.md`, the C4 trace, `FLAGS.yaml`, the STATUS pattern table or any run. I
  did not run the simulator.
- Read: PLAYBOOK.md 200–230 and 314–360; the `option-elimination` record; K49 §4, the summary table and the
  discriminating pairs; K51 §0, §2–4, the target table, the implications and the unverified list; `response.py`
  `lure_pick`; `world.py` code only (the elimination draws at 1754–1760 and 2076–2079, `mis_which`); DATASETS.md;
  `data/data-sources.json` (licence and notes).
- **Model output I saw by accident and did not use:** K51 quotes from its brief "a simulation in which every wrong
  answer comes from a misconception or from eliminating options onto the lure gives a bottom-third systematic share
  of ≈ .78". The record's `performance` and `influence` blocks (1 of 2 passing, 10 targets depending). None sets a
  threshold below. Every threshold below comes from the equation and the sources.
- Eedi's .30 and .61 (the systematic share of errors, bottom and top third) are the **programme's analysis of real
  data** (K1 3.6, J3 R3), not model output. K51 marks them brief-derived and not recomputed.

## 1. The in-world form (as coded)

- On a wrong MC answer to a **trap** item that no fragment produced, the answer lands on the misconception (lure)
  option with chance `lure_pick(frac) = lures/n + (n − lures)/n · frac`, n = options − keyed. On 4 options with 1
  lure that is **1/3 + 2/3 · frac**, and otherwise it falls uniformly on the other unkeyed options. Fragment answers
  land on the lure. A fragmentary attempt (FRAG) lands at `lure_pick(0)`.
- Elimination never changes **whether** an answer is right. It changes only **which** wrong option is chosen.
- What follows from the code: (a) on every item and in every band, the lure's share of errors is **at least 1/3**,
  and the other wrong options share the remainder equally; (b) no non-lure option can attract more than the lure;
  (c) among non-misconception errors, the slope of lure share on frac is 2/3.
- `mis_which` reuses `lure_pick` to choose which misconception answers, so the same rule does a second job there.
  This draft does not test that job.

## 2. Rivals and null

| id | mechanism | source |
|---|---|---|
| null `no_elimination` / **misconception-only** | non-fragment errors land uniformly whatever the level; only misconceptions put answers on the lure | the record. The two are the same object |
| **format** | when its own answer is not offered, an able learner re-solves (and recovers), and a non-master switches strategy or guesses | Katz et al. 1996 (FULL); Birenbaum & Tatsuoka 1987 (FULL); Rebello & Zollman 2004 (FULL), all via K51 §3 |
| (sources, **missing from the record**) **ordered partial knowledge / attractive non-target distractors** | options are ordered by level (don't know → naive → partial → correct). Each band has its own attractive option, which may not be the keyed lure | Sadler 1998; Herrmann-Abell & DeBoer 2011–16; Smith et al. 2020; Barmby 2024 (K45 DC3, DC5); Bock's nominal model (K45 DC9), all via K51 §2 |

## 3. Falsification signatures

### S1. The floor: the bottom third's lure share cannot fall below 1/3 (registrable on Eedi; sinks the base, not the slope)

**Observable.** On Eedi 4-option trap items, the share of the bottom attainment third's wrong answers that land on
the item's target (misconception) option, T.
**Direction.** The in-world form gives T ≥ 1/3 on every item, whatever the mixture of fragment and non-fragment
errors. The null gives the same floor. Ordered partial knowledge allows T < 1/3, when the bottom is drawn to a
different option.
**Size and existing evidence.** The programme's own Eedi result puts the bottom third at T ≈ .30 (K51 §0, on the T
reading). K51 notes that **which reading of "systematic" (T or S) that figure uses has not been established**, and
this must be settled before the figure counts. If it is T, **the in-world form and the null both sink if** the
bottom third's T is ≤ .30 with its upper 95% bound < .333 (learners clustered, items as a random effect). If the
bound reaches .333 or more, S1 is undecided, not passed.
**Data.** `eedi-neurips2020` (held; research use): the option chosen and the correct option. **Which option is the
"target" on a 2020 item has to be stated.** The 2020 release has no misconception labels (K51 §4). How C4 assigned
targets is not read here.

### S2. The bottom's modal distractor (registrable on Eedi; sinks the base)

**Observable.** For each trap item, the attainment band's most chosen wrong option and its share minus the lure's
share.
**Direction.** By property (b), the in-world form and the null predict that no non-lure option ever beats the lure,
in any band. Ordered partial knowledge predicts that on some items the bottom's modal option is a non-target option.
Barmby 2024 found this on 2 of 3 hard Year 7 items (K45 DC5, report-only).
**Size.** The base sinks if, on ≥ 20% of trap items, the bottom third's modal wrong option is non-target with a share
≥ .10 above the lure's (CI excluding 0). It survives if this happens on ≤ 5% of items, with a floor of planted
per-item attractors recovered.

### S3. Against misconception-only: the slope among non-holders (**no data**)

**Observable.** Among learners shown **not** to hold the misconception, by other evidence (a CR twin answered
without the misconception error; sibling items of the same misconception never answered with its lure; a reason
tier), the lure share of their errors on the trap item, plotted against attainment.
**Direction and size.** The in-world form predicts a rise from ≈ 1/3 at the bottom toward 1 at the top, a slope of
2/3 per unit of frac. In attainment terms the slope should be large: at least +.25 in lure share from bottom to top
third. Misconception-only predicts that the share stays flat at 1/3. The in-world form sinks if the bottom-to-top
difference is ≤ .05 with a detection floor, and misconception-only sinks if it is ≥ .20.
**Data: none.** Eedi 2020 cannot mark non-holders: it has no labels, keeps only the latest answer, and has no CR. The
Kaggle 2024 misconception mapping (K43 1.2) has labels and no responses, and whether its items join to the 2020
items is **unknown**. Herrmann-Abell & DeBoer and Sadler do not split by misconception status. The data would come
from the platform, or from Eedi through a data request.

### S4. Against format: accuracy depends on whether the learner's own answer is offered (**no school-age data**)

**Observable.** The MC − CR accuracy gap on stem-equivalent items, split by whether the learner's CR error appears
among the MC options, and by attainment.
**Direction.** Elimination never changes accuracy, so the in-world form predicts that the gap (which comes from
guessing and familiarity) does not depend on whether the error is offered. Format predicts that the gap concentrates
where it is not offered (Katz 1996: "the MC options often did not include the erroneous answers generated by
subjects"). Rebello & Zollman found that replacing unchosen options with errors students actually produce raised
correct answers by ≈ .20.
**Size.** The in-world form sinks if the gap is ≥ .10 larger on not-offered items than on offered ones. Format sinks
if the difference is ≤ .02. **Data:** university physics (Rebello & Zollman) and SAT-Maths think-aloud with n 55
(Katz). DATASETS.md finds no school-age stem-equivalent MC and CR data.

## 4. Conditions (to write into the record)

- **Assessment support:** MC diagnostic items with a keyed misconception option (Eedi; K45 Barmby, Year 7); MC
  against OE format studies (K51 §3).
- **Performance regime:** typical, low stakes. Eedi questions are designed for under a minute each (Foster 2022).
- **Measurement assumptions:** observed option choice. Which wrong answers are misconception answers is latent and
  **not identified** in any held data. This is why the mechanism is blocked.
- **Temporal scope:** one sitting.
- **Population and context:** England ages ≈ 10–13 (Eedi), Year 7 (Barmby); US science grades 4–12
  (Herrmann-Abell); university physics (Rebello & Zollman); high-school SAT (Katz). The partial-knowledge sources are
  mostly science, and the world's items are maths.
- **Claim support:** performance claims about MC option choice.

## 5. Notes for the record

- `rivals`: add **ordered partial knowledge / attractive non-target distractors**. It is the rival S1 and S2 would
  favour, and K51 rates it, with format, above disengagement.
- `misconception-only` duplicates the null `no_elimination`. Merge them or say so.
- `next_step`: "register S1 and S2 on Eedi 2020 after the T-vs-S reading and the target-option definition are
  stated (weeks); request a misconception-labelled response set or CR twins (months, needs people: a data request
  to Eedi, or a platform item design)". The record now says "Eedi option choice by ability (K51 gap) as a data test".
  On held data that test cannot reach C1 against misconception-only (S3).
- `current_form` line numbers are stale. The draws are at world.py 1754–1760 and 2076–2079.

## Check

Checked 2026-11-06 by claude/unspecified, an independent checker with no part in drafting. Read: PLAYBOOK.md
314–360; the `option-elimination` record; K51 §0, §2 verdict, §3.1–3.3, §4 (Foster), the target table and the
implications; K45 DC1, DC5 and the implications; `response.py` `lure_pick`; `world.py` (the elimination draws at
1754–1760 and in `answer_kind` at 2060–2086, the guess and confusion paths at 1710–1745); `patterns.py`
`ee_options` and the C4 S statistic. No model output was opened and the simulator was not run.

**Verdict: REVISE.** The rivals and the null are named. The record's missing rival (ordered partial knowledge) is
correctly added. The conditions are written. Property (a) of the coded form, a lure share of at least 1/3, holds:
guesses never pass through `lure_pick` but are counted at 1/3 by the harness, confusions do pass through it, and
`ee_options` spreads kind-2 answers over the two non-lure options. S4 against format is observable, directional and
separating. Four gaps remain:

1. **The draft's own verdict conflates C1 with data availability.** C1 asks for rivals, a null, a falsification
   signature and conditions (PLAYBOOK, certainty ladder). It does not ask for a dataset. S3 and S4 are signatures
   against the two record rivals, and neither can run on held data. That blocks C4, not C1. Restate the verdict as
   "C1 as specified; C4 blocked on data (S3, S4)" and answer the record's blocker in those terms, or say why a
   signature with no data route fails C1.
2. **S3 can be met by misconception-only through classification error.** Non-holders are identified "by other
   evidence" (a CR twin, sibling items, a reason tier). Top attainers who hold the misconception are more likely to
   pass a CR twin or a sibling item by other routes, so they are misclassified as non-holders more often. Their trap
   errors land on the lure, so under misconception-only the measured lure share among "non-holders" rises with
   attainment. That is the in-world signature. Add a control: plant misconception-only with a misclassification
   rate that varies with attainment, sized from the classifier's own error, and require the floor to show a slope
   < .05 there. Alternatively, require two independent non-holder criteria to agree.
3. **S2 overstates Barmby 2024.** K45 DC5 records that "the modal distractor differs between bottom and top" on 2 of
   3 hard items (Q4 A → D; Q14 B → A). It does not record that the bottom's modal option is a *non-target* option,
   because those items have no single keyed misconception option in the Eedi sense, and they have four distractors,
   not three. Restate it as a leader switch, report-only, and do not use it as evidence for S2's specific prediction.
4. **S1 and S2 do not separate the in-world form from the ordered-partial-knowledge rival when the result favours the
   form.** That rival allows T < 1/3 but does not require it. So T ≥ 1/3 on Eedi (S1 undecided or passed) does not
   sink it, and S2's "survives if ≤ 5% of items" sinks it only if the rival *predicts* > 5%. State the rival's
   predicted share, sourced from K45 (2 of 3) or Herrmann-Abell, or label S1 and S2 one-sided: they can sink the base
   and cannot sink this rival.

Checked and supported: the coded rule `lure_pick` = lures/n + (n − lures)/n · frac (response.py 67–72); the stale
line numbers (1754–1760 and 2076–2079 are right); Eedi .30 and .61 as the programme's brief-derived figures, with the
T-or-S reading not established (K51 scope, §0, line 171); K51's ranking of format and partial knowledge above
disengagement (implication 1); Katz et al. 1996 (N 55 high school, SAT-Mathematics, the "did not include the
erroneous answers" quote); Rebello & Zollman 2004 (≈ 20%, university physics); Foster 2022 "under a minute" (read at
summary level in K51).

## Revision 2026-11-20 (for V1)

Revised by claude/unspecified, a session with no part in the 6 Nov drafting or check, from this file, the record in
`mechanisms.yaml`, `response.py` `lure_pick` and the K45 DC5 entry. No model output was opened and the simulator was not
run.

**1. The verdict (check gap 1).** Restated: **C1 as specified; C4 blocked on data (S3, S4).** S3 (against
misconception-only) and S4 (against format) are written signatures with an observable, both directions and a sink;
that no held dataset can run them blocks C4, not C1. The record's blocker is answered in those terms.

**2. S3 against misclassification (check gap 2).** Two changes:
- **Two independent non-holder criteria must agree.** A learner counts as a non-holder of the item's misconception only
  if (i) they answered a CR twin of the item without the misconception's error **and** (ii) they never chose the
  misconception's lure on its sibling items (other items keyed to the same misconception). A learner meeting one and
  not the other is excluded.
- **A planted control sized from the classifier.** The floor plants misconception-only (every non-fragment error
  uniform over the unkeyed options at every level; holders' answers on the lure) with a share of holders misclassified
  as non-holders that **rises with attainment**, at the classifier's own error rates by attainment third (estimated
  from learners whose holding status is known by both criteria and a third, e.g. a reason tier, where available), and
  requires the measured bottom-to-top difference in "non-holders'" lure share to stay below .05 there. If it does not,
  S3 is not read on that classifier.
- **The form's size, restated from the equation.** Among true non-holders the lure share of errors is 1/3 + 2/3 · frac,
  so the bottom-to-top-third difference is **2/3 × Δfrac**, Δfrac the difference in mean frac between the thirds. The
  draft's "+.25" is withdrawn (it assumed a Δfrac of .375 without saying so). Δfrac for the registered sample is
  computed in the world through the same attainment measure. **Rules:** a difference interval that includes 0 and lies
  wholly below **1/3 × Δfrac** (half the form's) sinks the form in favour of misconception-only (which predicts 0); an
  interval wholly above 0 sinks misconception-only.

**3. Barmby 2024 (check gap 3).** Restated as K45 DC5 records it: on 2 of 3 hard Year 7 items the modal distractor
differs between bottom and top (Q4 A → D; Q14 B → A), items with four distractors and no single keyed misconception
option in the Eedi sense. It is a **leader switch, report-only**, and is not used as evidence for S2's specific
prediction (a non-target option beating the keyed lure in the bottom band).

**4. S1 and S2 are one-sided against ordered partial knowledge (check gap 4).** That rival allows the bottom's lure
share below 1/3 and allows a non-target modal option, but does not require either on any given item, and no source read
gives it a predicted share of items (K45's 2 of 3 is a leader switch on items without a keyed lure, item 3). So S1 and S2
are labelled **one-sided**: an outcome the rival allows and the form forbids (S1: the bottom third's T with an upper 95%
bound below 1/3; S2: on ≥ 20% of trap items the bottom's modal wrong option non-target, ≥ .10 above the lure, CI
excluding 0) sinks the form in favour of ordered partial knowledge; T ≥ 1/3, or ≤ 5% of items, does **not** sink the
rival. The draft's "survives if ≤ 5%" is kept only as "the form is not sunk". The T-versus-S reading of Eedi's .30 and the
target-option definition remain to be stated before S1 counts (unchanged).

**5. Rivals for the record:** misconception-only (the null `no_elimination`, the same object; S3); format (S4);
ordered partial knowledge / attractive non-target distractors (added; S1, S2, one-sided).

**Verdict after revision: C1 as specified; C4 blocked on data (S3, S4; S1 and S2 need the Eedi reading settled).**

**Revision round 2 (answering the first cross-family check, below).**
- **S3's form value, error-weighted.** `lure_pick` acts on each qualifying wrong-answer draw at that draw's frac, so
  the lure share among a group's non-holder errors is 1/3 + 2/3 · **E[frac | a qualifying error in that group]**, the
  mean frac weighted by each learner's count of qualifying wrong answers, not the group's overall mean. Round 1's Δfrac
  is redefined as the difference in this **error-weighted** mean frac between the top and bottom thirds, computed in the
  world for the registered sample and classifier; the rules (half of 2/3 × Δfrac) are otherwise unchanged.
- **Ordered partial knowledge, specified so it predicts an outcome.** The rival is written as K51's verdict (iii) and
  K45's implication 3 describe it: options are ordered by level (naive → partial → correct; Sadler 1998, Herrmann-Abell &
  DeBoer), and **on an item whose keyed misconception is a partial-level conception (above the bottom's level), the
  bottom third's errors go mainly to an earlier, naive option**, so its modal wrong option there is a non-target
  option. The items are coded naive-key or partial-key from the misconception's content by coders blind to the response
  data, before any count (a coding step with its own agreement check, CLAUDE.md: a coded construct names its coder
  and its agreement with a second, independent coder).
- **S2, two-sided on partial-key items.** The form gives the lure at least 1/3 of every band's errors and each other
  option an equal share of the rest (property b), so **no non-target option beats the lure in any band** on any item:
  0 items. The rival predicts the bottom's modal wrong option is non-target on partial-key items, i.e. on **most** of
  them. **Rules:** on ≥ 20% of partial-key trap items, the bottom third's modal wrong option non-target with a share at
  least .10 above the lure's (CI excluding 0) sinks the form in favour of ordered partial knowledge; on ≤ 5% of
  partial-key items, with a floor recovering planted per-item attractors, sinks the rival (it predicts most). Naive-key
  items are not read for this rival (it predicts the bottom on the key there, as the form does).
- **S1 demoted.** The bottom third's T below 1/3 is an outcome the rival allows; it is kept as a one-sided form check
  (T's upper bound below 1/3 contradicts the form's floor), not as a signature in the rival's favour.

**Revision round 3 (answering the second cross-family check, below).** Both remaining rules are restated on computed
values for the **measured** groups, with midpoint sinks, as for the other signatures in this batch:
- **S3.** The two predictions are computed for the group the classifier actually labels "non-holders" (misclassified
  holders included), by planting each account through the same classifier and attainment measure: under
  misconception-only, c_mo (the slope the misclassification alone produces; the floor requires c_mo < .05 for S3 to be
  read); under the form, D_form (its 2/3 × error-weighted Δfrac among true non-holders, plus the same misclassification
  share, computed together). With m their midpoint: **a difference interval that includes c_mo and lies wholly below m
  sinks the form in favour of misconception-only; one that includes D_form and lies wholly above m sinks
  misconception-only.** Round 1's "wholly above 0" and "half of 2/3 × Δfrac" are withdrawn.
- **S2.** The margin threshold is dropped. The statistic is the **share of partial-key trap items whose bottom-third modal
  wrong option is a non-target option** (argmax per item, any margin, with a bootstrap over learners for the share's
  interval). The rival predicts more than half (its specification: most). The form predicts none in expectation, but a
  finite sample can put a non-target option first by chance where the lure's lead is small (near frac 0 the non-holders'
  errors are uniform), so the form's share s_form is computed by the floor for the registered items and sample. With m
  the midpoint of s_form and .5: **a share interval wholly above m that includes a value above .5 sinks the form in
  favour of ordered partial knowledge; one that includes s_form and lies wholly below m sinks the rival.**

**Revision round 4 (answering the third cross-family check, below): guards on both computed comparisons.**
- **S2 is read only if s_form's interval lies wholly below .5** (the floor computes it; if not, the registered items or
  sample cannot separate the accounts and S2 is recorded as not separating for that design). Then .5 lies above the
  form's value and the round-3 rules hold. Under the form each non-target option's expected share of a band's errors is
  below the lure's on every item with any holder or any frac above 0, so s_form falls toward 0 as the per-item sample
  grows: the guard is a sample-size requirement, met by enlarging the sample, not a change of prediction.
- **S3 is read only if D_form's interval lies wholly above c_mo's** (computed together by the floor). The form gives
  each non-holder error a lure share 1/3 + 2/3 · frac, rising with frac; the error-weighted difference between thirds is
  positive whenever the top third's qualifying errors come at higher frac than the bottom's, which the floor checks
  rather than assumes. If the guard fails, S3 is recorded as not separating for that design.

## Cross-family check 2026-11-20

Independent check by a model of another family (openai/gpt-6-sol through `shared/llm.py`, temperature 0, seed 0), given
the record, the draft, the 6 Nov check and the revision rounds (prompt: `c1_crosscheck.py`, the brief the earlier cross-check pass
used; $0.02-.03 a call). Four rounds:
1. REVISE: S3's form value needs the error-weighted frac; S1 and S2 described outcomes the rival allows, not predicts.
   Round 2 (the rival specified on partial-key items).
2. REVISE: S3's control and the measured group's predictions; S2's .10 margin was not the rival's prediction. Round 3.
3. REVISE: guards that the computed values separate (s_form below .5; D_form above c_mo). Round 4.
4. **PASS**: all four gaps answered; new problems none.

**Operative signatures:** S3 against misconception-only (the null), S4 against format, S2 (partial-key items) against
ordered partial knowledge; S1 a one-sided form check.
