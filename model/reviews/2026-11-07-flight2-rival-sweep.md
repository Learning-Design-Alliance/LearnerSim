# Flight 2: rival explanations for the primary retention result (sweep for Amendment 5)

Written 7 Nov 2026 by a worker agent for (David: "we need to test as many things as we can with each flight").
This is reading and literature only. No model was run, no half B file or output was opened, no untouched KDD file was
read, and nothing under the programme's private research folder or `a separate study` was read.

**Prior first.** `out/ledger/prior-flight2-rival-sweep-1107.json` was committed alone (17816343) before any input
below was read.

**Read:** registration DRAFT s1-s5, s4.2-s4.8, A2.4 and A2.6 (the side file), and the headers of A1-A4;
`flight1_bridge06.py` (`build_rows`, `rows`, `sets`, `planted_world`, `stat`, `summarise`, `retention_steps`);
`retention_v2.Ctx` and `stat_v3`; `reflight_floor_v3_longbins.contexts`; `kt_check.encode` (what Best-LR sees);
the maintainer's dataset index on the KDD files; `out/reflight-halfb-structure-algebra0607.json` (structure only: no outcome field);
decisions -.

**Verdict: `RIVALS LISTED: 8 answerable, 3 not answerable`** (14 rivals besides SETTLING IN: 8 answerable, 3
already handled by T's design or the floor, 3 not answerable).

## 0. Three facts about T that decide most of the rows below

1. **Neither model can see anything that changes at a return except time.** Best-LR (`kt_check.encode`) has
   item and KC one-hots and log counts of attempts and successes per KC, per item and in total. It has no time
   feature, no recency and no curriculum position. E3 adds a gap term (a step plus a dose on gap time). So any
   drop in performance that comes with a return, whatever causes it, shows as Best-LR missing it, and E3's
   gap term takes it up as "forgetting". **The rival checks cannot change the verdict string. They change what
   the verdict means.** A PASS with a rival unexcluded reads "E3's gap term accounts for the drop at a return",
   not "E3 accounts for forgetting".
2. **Item difficulty is not modelled for most gap rows.** On half B, 957,236 rows fall on 325,642 items
   (problem:step), with a median of **1.0 learner per item** (structure file). Folds split learners, so most
   test-fold items never occur in training and get no item weight. Whatever makes the problems met at a return
   harder is therefore not absorbed by the residual. Without this fact, a T built on residuals would look
   protected against item composition.
3. **The contrast is not matched by KC combination or by day.** `stat_v3` keys on learner x stratum (first step of
   a view x first try x opportunity bin). The KC combination is not part of the key. A gap row on combination A is
   compared with the same rows on A, B and C (any combination with a return), from any day. Same rows include the
   rows right after the return on the same pair, which pulls T toward 0 if relearning is incomplete. That bias is
   conservative.

Half A's development reading points the same way. The fitted dose was flat past 28 days on all five folds, with a
step of .22-.31 (s4.5). **A step with no dose is what most rivals below predict.** Decay over time predicts a dose.
So the dose shape is the cheapest omnibus discriminator, and a weak one. It is already reported (s4.5) and does not
decide anything.

## 1. The ranked table (by threat to the primary claim)

Key: **A** answerable on half B; **H** already handled (by the part named); **N** not answerable (reason).
"Fields" means fields half B's file holds. The file has 19 columns: Row, Anon Student Id, Problem Hierarchy,
Problem Name, Problem View, Step Name, Step Start Time, First / Correct Transaction Time, Step End Time, the three
durations, Correct First Attempt, Incorrects, Hints, Corrects, KC(Default), Opportunity(Default).
**Problem Hierarchy and Step Start Time are non-outcome fields that the loader does not read now** (the structure
file's `fields_read`). Both can join the structure-only cache before RUN-OPEN.

| rank | rival | status | discriminating readout (one line) |
|---:|---|---|---|
| 1 | R1 Curriculum position: the return is a new section, or a new sub-skill under a coarse KC label | **A** (needs Problem Hierarchy in the cache) | T split by same-section vs new-section return |
| 2 | SETTLING IN (accepted) | A | gap dose, session position, rapid-answer exclusion, relearning savings |
| 3 | R2 Stopping selection: the gap row follows a stop, or is the step left open at the stop | **A** (needs Step Start Time) | exclude steps started before the gap; stratify both sides by the pair's previous answer |
| 4 | R3 Tutor scheduling: knowledge tracing decides what returns | **A**, approximately (residue is N13) | T on pairs mastered before the gap vs unmastered |
| 5 | R4 Day effects: class schedules, holidays, absence, return-day disruption | **A** | day-matched T (learner x calendar day added to the key) |
| 6 | R5 Same-row inflation: a short-term boost that is gone within hours, not decay over days | **A** if positivity holds | residual on returns of 1-24 h against 1+ d |
| 7 | R6 KC mix within a stratum | **A** | pair-matched T (KC combination added to the key) |
| 8 | R7 Weekday, time of day and term confounded with gap length | **A** (dose); T itself is covered by R4 | dose within weekday (Monday 3 d vs Monday 10 d) |
| 9 | R8 Interference from other units during the gap (a rival to decay, not to forgetting) | **A** | residual on intervening practice, holding gap time |
| 10 | R9 Teacher or class assignment (which unit, review before tests) | **N**: no class or teacher field | partly covered by R1 and R4 |
| 11 | R10 Out-of-tutor instruction during the gap | **N**: classroom work is not logged | partly covered by R8 |
| 12 | R11 The tutor's own skill state differs from any reconstruction | **N**: the tutor's state is not logged | the residue of R3 |
| 13 | R12 Gaming, abandonment and disengagement after breaks | **H**: U, SETTLING IN's rapid-answer exclusion, R4 | n/a |
| 14 | R13 Strata and residual artefacts | **H**: floor v3 (20 nulls, three families), bias-corrected T | n/a |
| 15 | R14 Learner composition across gap lengths | **H** for T (within-learner D_u) | within-learner dose for the dose readout |

R1 is ranked above SETTLING IN for two reasons. Fact 2 means the model is blind to the problems met at a return.
And the Cognitive Tutor runs as an ordered sequence of units and sections, under mastery learning within each
section (Ritter et al., 2007; Corbett & Anderson, 1995). So a return after days is often the learner's first
meeting with the KC in a new section's problems. SETTLING IN acts at session start only. Gap rows met later in a
session escape it, and its own session-position readout separates them.

## 2. Each rival

For each: mechanism; what it predicts on half B that forgetting does not; positivity; the planted-effect floor on
spent data. **One floor rule for all** (CLAUDE.md, "a control has to be the size of the thing it controls for"):
- Each rival world plants **no forgetting**. Its rival effect is sized so that Best-LR's plain T, on spent half A,
  reads at least half A's own Best-LR deficit on the judged statistic.
- **The readout passes its floor when three things hold:**
  - in the rival world, the readout puts the deficit on the rival's side (that side's CI below 0, the other
    side's CI covering 0);
  - in phi .3 (flight 1's planted forgetting), the forgetting side's CI is below 0;
  - its 20 null worlds centre within ±.005 on the readout.
- Floors run on spent half A (and on bridge06 where its fields allow), never on half B.

### R1 Curriculum position and KC-label coarseness (A; rank 1)

- **Mechanism.** Units and sections run in order, and a KC combination recurs across sections in new problem
  types. A return after a gap is often the first meeting with the KC in a new section's problems. Two versions:
  - **(a) transfer.** The problems are harder or less familiar, and no forgetting is involved. Fact 2 means the
    model cannot absorb the difficulty.
  - **(b) the return is not a return.** KC(Default) lumps distinct sub-skills under one label, so the row is the
    first meeting with a new sub-skill and there was nothing to forget.
- **Discriminating readout.** Classify each gap row from Problem Hierarchy (unit, section) as a same-section return
  (resuming a section) or a new-section return.
  - Forgetting predicts a deficit on same-section returns, rising with the gap.
  - R1 predicts the deficit sits on new-section returns and does not depend on gap length once the section change
    is held.
  - Second readout: same rows that fall in a new section (combination met under 1 hour earlier in the previous
    section) against same rows in the same section. This gives the section-change effect with no gap at all.
- **Positivity.** Countable from structure before RUN-OPEN: gap rows by same-section and new-section return; same
  rows across a section change. Sections run over several days, so resumptions should be common. A cell under 200
  learners or 10,000 rows reads `NOT READ (positivity)`, as T-A's rule.
- **Floor.** Rival world: a logit penalty on the first rows of a combination in a new section, sized per the rule,
  no forgetting. Check that the split readout puts it on new-section returns; then phi .3 on same-section returns.

### R2 Stopping selection and the open step (A; rank 3)

- **Mechanism.** Work on a combination stops for a reason: the period ends, or the learner gives up after errors.
  The gap row follows that stop.
  - (a) If stops follow error runs, the gap row follows a bad recent state. Best-LR's order-blind counts
    over-predict it, with no time effect.
  - (b) The step left open at a session's end, often the one the learner was stuck on, is answered first on return.
    Its First Transaction Time falls after the gap and its Step Start Time before it.
- **Discriminating readout.**
  - (i) **Structure only, before RUN-OPEN:** flag gap rows whose Step Start Time is 1 hour or more before their
    First Transaction Time. Count them, and report T with them excluded.
  - (ii) **In flight:** stratify gap rows and same rows alike by the pair's previous answer (correct first attempt
    or not). Forgetting predicts a deficit after a correct previous answer as well (there is more to lose).
    Stopping predicts the deficit only after an error.
- **Positivity.** Every gap row and every same row has a previous answer on its pair. (i) is a count.
- **Floor.** Rival world: a latent dip on the last k rows before each real gap that carries to the next row on the
  pair, no time term. Check that (ii) puts it after errors only; then phi .3 after a correct answer.

### R3 Tutor scheduling (A, approximately; rank 4)

- **Mechanism.** Mastery learning picks problems for the skills its knowledge tracing has not yet mastered
  (Corbett & Anderson, 1995). So a combination that returns within a section is one the tutor judged unmastered.
  Mastery-based selection is known to distort learning curves in Cognitive Tutor data (Murray et al., 2013).
- **What it predicts.** Returning pairs are weaker than Best-LR's counts say. Recency of errors matters to the
  tutor's state and not to the counts.
- **Discriminating readout.** T on pairs mastered before the gap, against unmastered pairs, with mastery defined as
  in T-A (3 consecutive correct first attempts with no hint, latched).
  - Forgetting predicts T below 0 on mastered pairs.
  - Selection predicts about 0 there, with the deficit on unmastered pairs.
  - Crossed with R1: mastered combinations come back mostly in new sections, so the 2 x 2 is reported and the
    same-section x mastered cell is the clean one.
- **Positivity.** In flight (mastery needs outcomes), with T-A's 200-learner and 10,000-row rule. On spent half A,
  T-A's mastered arms held 93,292 error rows from 615 learners, so mastered pairs are common. The cell size for
  returns is not yet known.
- **Why only approximately.** The file has one KC model and no tutor state, so selection on the tutor's own state
  cannot be removed (R11).
- **Floor.** Rival world: a latent deficit on the pairs the real schedule shows returning within a section, before
  and after the return, no time term. Check that the mastered stratum stays centred; then phi .3 below 0 in the
  mastered stratum.

### R4 Day effects (A; rank 5)

- **Mechanism.** Whole classes return together after weekends, holidays and lab days. A learner returns after an
  absence. Return days may be worse days for everyone (disruption, substitutes, testing weeks).
- **Discriminating readout.** Day-matched T: add the learner's calendar day to the stratum key, so gap rows are
  contrasted with same rows from the same day.
  - A day-level effect vanishes under it; forgetting stays.
  - Within-day order is not removed, so SETTLING IN is still needed beside it.
  - Holidays can be read from structure alone (dates with no rows from any learner).
- **Positivity.** Nearly full: the rows after a gap row on its pair that day are same rows.
- **Floor.** Rival world: a learner-day effect of -.2 logit on return days, with day noise SD .3, no forgetting.
  Check that day-matched T is centred; then phi .3 recovered.

### R5 Same-row inflation (A if positivity holds; rank 6)

- **Mechanism.** Same rows are inflated by a short-term boost (recency, priming) that is gone within hours. The
  contrast then measures the loss of that boost, not decay over days and weeks (Soderstrom & Bjork, 2015). It is
  still forgetting, but at another timescale, and flight 2's claim is about weeks.
- **Discriminating readout.** The residual on returns of 1-6 h and 6-24 h, which T excludes from both sides,
  against 1+ d.
  - A boost predicts the full drop already within 24 h, then flat.
  - Decay over days predicts a graded drop.
- **Positivity.** Countable from structure: next-school-day returns under 24 h should be common.
- **Floor.** A step world (a drop at any gap of 1 h or more, no dose) against flight 1's log-dose world. Check that
  the readout separates them.

### R6 KC mix within a stratum (A; rank 7)

- **Mechanism.** Gap rows fall more on combinations where the model over-predicts, because `stat_v3` pools
  combinations within a learner's stratum. None of the three null families plants misfit by combination that
  correlates with returns.
- **Discriminating readout.** Pair-matched T: add the KC combination to the key. Composition predicts the deficit
  shrinks; forgetting predicts it holds.
- **Positivity.** High: a gap row's own pair carries its post-return same rows.
- **Floor.** Rival world: a combination effect correlated with each combination's real return share, no
  forgetting. Check that pair-matched T is centred; then phi .3.

### R7 Weekday, time of day and term (A for the dose; rank 8)

- **Mechanism.** In a school schedule, 3-day gaps are mostly Monday returns and 1-day gaps fall Tuesday to Friday.
  Long gaps cluster at term breaks, and evening sessions are homework. So gap length is confounded with weekday,
  term and context.
- **Where it bites.** On the pooled T it is removed by R4's day-matching. It bites on the dose readouts (s4.4, s4.5,
  SETTLING IN's gap dose).
- **Discriminating readout.** Dose within weekday (for example, Monday returns after 3 d against after 10 d), and
  dose within term period.
- **Precondition (a sentinel check, CLAUDE.md "an artefact that parses").** Confirm that the timestamps are local
  clock time before reading hour or weekday: the rows should concentrate on weekdays and in school hours.
- **Floor.** A weekday world (Monday -.2, no forgetting): check that the within-weekday dose is flat.

### R8 Interference during the gap (A; rank 9)

- **Mechanism.** Practice on other units during the gap interferes with the combination. Wixted (2004) argues that
  everyday forgetting is mostly interference from later mental activity, not decay.
- **What it threatens.** It is forgetting, so it is not a rival to the claim that something was forgotten. It is a
  rival to E3's time-based form.
- **Discriminating readout.** The residual on log intervening rows (all other combinations, and same-unit ones from
  Problem Hierarchy), holding gap time in bins. Decay predicts time matters with intervening rows held; interference
  predicts the reverse.
- **Positivity.** Time and intervening practice come apart in absences (long, little practice) and busy weeks.
  Countable from structure.
- **Floor.** Two worlds, a deficit by log time and a deficit by log intervening rows. Check that the readout
  separates them.

### R9 Teacher or class assignment (N; rank 10)

Teachers choose units and assign review before tests, and whole classes share pace. KDD's files carry no class,
teacher or school field. Partial cover: R4 (day level) and R1 (an old-section return reads as review). Classes
could be inferred by clustering learners with shared calendars, but that construct would have no reference sample
and could not gate anything (CLAUDE.md).

### R10 Out-of-tutor instruction (N; rank 11)

Classroom teaching and homework during the gap can help or interfere, and none of it is logged. It cannot be told
apart from forgetting. R8 covers only the tutor's own units.

### R11 The tutor's skill state (N; rank 12)

The file holds one KC model and no knowledge-tracing state. Whether KC(Default) is the model the tutor traced is not
stated in the file. Selection on the tutor's actual state beyond R3's reconstruction cannot be removed.

### R12 Gaming, abandonment and disengagement after breaks (H)

- Hint abuse on the gap row is excluded on U (hint-first rows).
- Rapid answers are excluded by SETTLING IN's readout (Wise & Kong, 2005, response-time effort).
- Whole-day disengagement is removed by R4.
- Abandonment is R2 (ii).
- **Not answerable as a validated construct:** gaming as a coded construct needs a reference coding (Baker et al.,
  2004; keeps it after flight 2).

### R13 Strata and residual artefacts (H)

Handled by:
- floor v3's 20 nulls in three families (N-centring, calibration, family clause);
- the bias-corrected T;
- the within-learner D_u.

Two smaller artefacts bias T toward 0 and do not threaten the claim:
- same rows include post-return rows;
- multi-KC combinations have a combination gap longer than their component KCs' gaps (5.7% of rows).

What the null families cannot plant (misfit tied to real structure) is R1's and R6's worlds.

### R14 Learner composition across gap lengths (H for T)

Learners with long gaps differ, but T is within learner. For the per-bin and dose readouts, a within-learner dose
(learners with returns in two or more bins) is the answerable version. It belongs with R7's dose checks.

## 3. What Amendment 5 would carry (proposal; nothing here is registered)

**Status.** Every answerable readout is report-only. Each is labelled with the rival it answers and enters no
verdict string. A PASS is worded "accounts for the drop at a return". It may say "forgetting" only for the rivals
whose readouts came out on the forgetting side, and the result names those.

**Before RUN-OPEN, from structure only:**
- add Problem Hierarchy and Step Start Time to the structure-only cache;
- count the positivity cells for R1, R2 (i), R4, R5, R6, R7 and R8;
- run the floors above on spent half A.

**In flight:** R2 (ii) and R3 (they need outcomes).

**Cost.** This changes the loader, so the pins change. That is already expected under.

## 4. Priors against outcomes

| prior (17816343) | P | outcome |
|---|---:|---|
| rivals listed beyond SETTLING IN | 10 expected | 14 |
| answerable | 5 expected | 8 |
| already handled | 2 expected | 3 |
| not answerable | 3 expected | 3 |
| tutor-scheduling rival answerable on half B's fields | .55 | answerable only approximately (mastery reconstructed from outcomes); its residue is listed N (R11) |
| verdict is RIVALS LISTED | .90 | yes |
| some rival ranked above SETTLING IN | .45 | yes (R1, because of fact 2) |

## 5. Sources (cards added where the abstract was read)

- **Read at abstract level (cards added):**
  - Wise & Kong (2005) [10.1207/s15324818ame1802_2](https://doi.org/10.1207/s15324818ame1802_2)
  - Cepeda et al. (2006) [10.1037/0033-2909.132.3.354](https://doi.org/10.1037/0033-2909.132.3.354)
  - Wixted (2004) [10.1146/annurev.psych.55.090902.141555](https://doi.org/10.1146/annurev.psych.55.090902.141555)
  - Soderstrom & Bjork (2015) [10.1177/1745691615569000](https://doi.org/10.1177/1745691615569000)
  - Baker et al. (2004) [10.1145/985692.985741](https://doi.org/10.1145/985692.985741)
- **Cited from metadata only.** Crossref confirmed title, first author and year; no abstract was available and none
  was read; no card:
  - Ritter et al. (2007) [10.3758/BF03194060](https://doi.org/10.3758/BF03194060)
  - Murray et al. (2013) [10.1007/978-3-642-39112-5_48](https://doi.org/10.1007/978-3-642-39112-5_48)
  - Adams (1961), warm-up decrement [10.1037/h0044798](https://doi.org/10.1037/h0044798)
- **Card already held:** Corbett & Anderson (1995) (`corbett-anderson-1995`).
