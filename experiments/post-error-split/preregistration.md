# Pre-registration: the post-error target, split by item type

- **Study id:** `post-error-split`
- **Issue:** #458 (the pooled target), #332 (the rival post-error-adjustment); the finding is PR #462's
  `SchoolDay.postError_within_sitting_positive`
- **Authors and coders:** Claude Code, an agent run by a maintainer. Coded constructs: the item type (trap or other)
  and the practice type (cued or uncued). In the simulator both are read off the world (`w.item_trap`, `attempt`'s
  `cued`). In data no coder exists yet: no corpus held or open tags misconception-trap items (section 5).
- **Date written:** 2026-12-09, before any value of either statistic was read, in data or in a simulated world.

This plan registers two target definitions and their expected signs. It runs nothing. No data are read and no world
is run: both statistics score the rival post-error-adjustment, which is held out, so a simulated value of either is
read only by the held-out scorer.

## 1. Question

Within a learner and a sitting, is the next answer on an item of the same difficulty band more or less often correct
after an error than after a correct answer, and does the answer differ by item type? It bears on mechanism
`attribution-persistence` and its rival `post-error-adjustment` (`model/mechanisms.yaml`). A data verdict would be C4
evidence for that rival or against it.

## 2. Why it is open

The pooled target (#458) compared accuracy after an error and after a correct answer over all items and read the
current form as giving a gap of at most zero, because school-day practice fixes effort for the day (`taus_fixed`).
PR #462's spec showed a second within-sitting channel: on a misconception-trap item, the `attempt` that records the
misconception error calls `correct_error`, which can switch the fragment off for the rest of the sitting, so the next
trap answer can be more often correct after an error than after a success (`postError_within_sitting_positive`,
`postError_hyp_met`). A pooled gap therefore averages two cells whose signs differ under the current form, and its
sign decides nothing. Reading `attempt` for this plan found a third channel (section 3): on an uncued item, a
confusion error trains discrimination three times as much as a correct choice (`inc = D1_G (1 + DISC_ERR confused)`,
`DISC_ERR` 2.0 at the release base, `IL_D1` on), so the gap on uncued items is not signed either.

## 3. Hypotheses and rivals

The statistic in every cell: within learner and sitting, first-attempt accuracy on the next item of the same
difficulty band after an error, minus after a correct answer, with no hint requested on either item before its first
answer. Sign convention: positive means more accurate after an error.

What the current form does to the next answer within a sitting, channel by channel (world.py at this commit):

| channel | where | sign of its effect on the gap | cells |
|---|---|---|---|
| effort fixed for the day | `school_day` computes tau once (`SchoolDay.taus_fixed`) | none | all |
| smaller gain on a failure | `attempt`, gain times `FAIL_LEARN` (0.5) | at most zero | all |
| state selection: a learner who erred knows less | the item's own state | at most zero | all |
| misconception correction | `correct_error` after a trap error | can be positive (`postError_within_sitting_positive`) | trap items only |
| discrimination trained by a confusion | `attempt`: `inc` larger by `1 + DISC_ERR` when confused; only on uncued items after a different component the same day (`IL_D1`) | can be positive | uncued items only |
| ability attribution lowers `beta` | `attribute`; lower belief raises protest | at most zero | all |
| external attribution lowers value (off under `V8E2`) | `attribute`; lower value raises gaming | at most zero | all |
| ability attribution raises PAV | `attribute`; PAV raises help requests | excluded by the no-hint condition | all |

Two population channels are not fixed-state effects and are not signed by this table: who stops the sitting after an
error (`quit_chance` reads `err_run`, `last_attr`, value and `beta`, so the post-error next answers come from the
learners who went on), and who is left once attempts with a hint are dropped (PAV raises help after an ability
attribution). Either could push the harness value up. They are the risks to the sign stated for target B.

The two targets:

- **Target A, `PE_gap_trap`**: the statistic on misconception-trap items (cued or uncued).
  - Current form: **unsigned; a positive gap is allowed** (the correction channel).
  - post-error-adjustment: at least zero (its `discriminating_prediction`).
  - So the sign of A in data cannot sink the current form. A gap below zero would count against the rival only if
    the current form's world gives a gap at or above the data's; that is a size comparison, made only by the held-out
    scorer. No size band exists (none sourced).
- **Target B, `PE_gap_other`**: the statistic on items that are not misconception traps, in cued (blocked) practice:
  the item's component is announced, as in a skill-builder assignment of one skill, so no component choice is made
  and the discrimination channel is off.
  - Current form: **at most zero**. Every fixed-state channel in cells "all" is at most zero or excluded; the
    correction and discrimination channels do not act in this cell.
  - post-error-adjustment: at least zero, and positive where errors bring control.
  - B is the only cell whose sign separates the two.

The third cell, other items in uncued practice, is not a target: the current form's sign there is not fixed
(discrimination channel), so a sign verdict would decide nothing, as the pooled target did.

Q1 (is the default rejected) is answered by B's sign. Q2 (which alternative leads) has one alternative,
post-error-adjustment.

## 4. Design

- Unit: the learner; the contrast is within learner and sitting. Sitting: one school day's practice in the world; in
  data, a run of attempts with no gap over the corpus's sitting threshold (to be fixed with the corpus).
- Difficulty band: population p of the next item in fifths, held equal between the two arms.
- Simulator settings: the release base, no switch. The world's value of either target is read only by the held-out
  scorer; nobody else runs a readout of it.
- Data: none yet (section 5).

## 5. Detection floor and positivity

- **Positivity, by corpus** (fields from each corpus's codebook or registry entry; no row read for this plan):

| corpus | sequences within a sitting, first-attempt correctness, hints | item marked as a misconception trap | item marked as not a trap | cued practice | A | B |
|---|---|---|---|---|---|---|
| ASSISTments 2012-13 skill builders | yes | no: no misconception or distractor tag, and no answer-content column in the documented fields | no | yes (one skill per skill builder; multi-skill problems repeat per skill) | UNANSWERABLE | UNANSWERABLE |
| ASSISTments Longitudinal 2004-07 | yes (`correct`, `hintCount`, `responseIsChosen`) | no | no | partly | UNANSWERABLE | UNANSWERABLE |
| Eedi NeurIPS 2020 | answer chosen (`AnswerValue`) and minute time, latest answer per question only; no hint field | no tag; Eedi's 2024 distractor labels are question-level and their join to these question ids is not established | no | quizzes, not established | UNANSWERABLE | UNANSWERABLE |
| Eedi Mining Misconceptions 2024, MAP 2025 | no learner sequences | yes (distractor level) | yes | n/a | UNANSWERABLE | UNANSWERABLE |
| EdNet KT1, XES3G5M, Junyi, KDD Cup 2010 | yes, by corpus | no | no | varies | UNANSWERABLE | UNANSWERABLE |

  B needs items known not to be traps. On untagged items a positive gap could come from trap items, which is exactly
  the direction that would sink the current form, so assuming untagged skill-builder items are trap-free is not a
  conservative assumption and is not made. A pooled gap on untagged items is not registered as a target.

- **Routes to answerability:** an Eedi export with every attempt kept on questions whose distractors carry
  misconception labels (both A and B, once the join is exact); or a rule or model that tags trap items in a corpus
  with answer content, named as a coder and checked against labelled distractors (lowered confidence until then).
- **Floor (owed before any data are read):** plant a positive gap of the rival's size in B's cell and a positive
  correction-driven gap in A's, in synthetic data shaped like the chosen corpus (sitting lengths, band mix, hint rate,
  quitting after an error), and confirm the statistic finds each with its sign. The plant's size is set blind by an
  agent that has read no source figure for this rival.

## 6. Measures and analysis

- Statistic and sign: section 3. Code: none yet; written with the floor.
- Reliability: first-attempt correctness on one item; the band-matched gap is the outcome. Its noise is carried by a
  learner bootstrap.
- Controls: the same statistic with the error and correct labels deranged within learner, sitting and band
  (family-matched, never permuted across learners); the unit resampled is the learner.
- Direction: every threshold below is signed.

## 7. Verdicts (fixed now)

| condition (signed) | verdict string |
|---|---|
| no corpus tags trap items (today, both targets) | `UNANSWERABLE: no corpus marks misconception-trap items, so neither half can be selected` |
| floor fails | `FLOOR FAIL: the gap statistic does not find its planted sign` |
| B: lower end of the 95% learner-bootstrap interval > 0 | `FORM CONTRADICTED ON OTHER ITEMS: errors raise the next answer where the form allows at most zero; post-error-adjustment leads` |
| B: otherwise | `FORM NOT CONTRADICTED ON OTHER ITEMS` |
| A: any value | `REPORT ONLY: the form allows either sign on trap items; A enters only the held-out scorer's size comparison` |
| held-out scorer: the current form's world gives B > 0 beyond seed noise | `SIGN CLAIM FAILED: a selection channel (quitting or the no-hint filter) or an unlisted channel makes B positive in the form` |

## 8. Compute

None in this plan.

## 9. What is returned

This plan only. A later amendment names the corpus, the code and the floor before any data are read.

## 10. Ethics and consent

Simulation and secondary data only; each corpus's licence is in `data/data-sources.json` when it is first read.
