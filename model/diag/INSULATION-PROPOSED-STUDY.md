# Proposed study: why does a learner's old deficit not reach new content in the model?

*To be opened as a public GitHub issue with the issues the list loads, label `kind:experiment`. It is hand-written, so
`tools/issue_list.py` does not generate it; `tools/load_issues.py` reads every `model/diag/*-PROPOSED-STUDY.md`.*

*Draft issue body. It has two parts: a modelling question anyone can work on with the simulator alone, and a data
question for anyone holding longitudinal test scores. Every number below comes from registered runs of the simulator,
listed under "Where the numbers come from".*

## The question in plain words

A child falls behind for a few months: a hard spell at home, or a school closure. A year later, is the child still
behind on what was taught then, and is the child also behind on what has been taught since?

Studies that follow children across years find both. A home shock (a parent's job loss, a divorce) lowers a child's
score and the child stays about that far behind on later tests, which cover new content. An eight-week closure leaves
.65 to 1.10 of its loss on tests a year later. Pre-school gains, by contrast, fade by about half or more within a year.

The model does the first and not the second. A learner who falls behind stays behind on the content that was missed
(.78 to .89 of the deficit a year later), but almost none of the deficit shows on the next year's content (.04 to .15
of it, against .65 to 1.10 observed). In the model, new content is insulated from an old deficit.

## What has been ruled out

Each of these was a registered run with its verdict written before it ran.

1. **Convergence on the old content.** The deficit does not close on the content it hit. Ruled out.
2. **The constants of the lesson path, one at a time.** How long an earlier topic counts as a foundation (10, 45, 180
   days), the chance a lesson encodes with no foundation (.3 and .1), the gain from an unencoded lesson (1/8 and 0),
   and the strength of the coupling between topics (.80 and .95). New-content carry stayed at or below about .08 in
   every case.
3. **The way the anchor is computed.** A lesson's anchor is coupled earlier knowledge divided by what those topics
   could hold. The division keeps .87 of the deficit, so it is not the cause.
4. **A cohort-wide shock as the test.** A lesson's gain is scaled by the learner's preparation relative to the
   cohort's mean, so shocking every learner at once cancels that route entirely. The studies compare a shocked child
   with unshocked classmates. Shocking half the cohort opens the route; new-content carry rises only to .11 [.01, .21].
5. **Structural changes to the lesson path.** A steeper encoding gate (its slope 16 and 32 against 8), the grade-3
   maths topics feeding the grade-4 ones two and four times as strongly, and both together. Carry stayed at or below
   .15. None moved the calibrated grade-3 or grade-4 test means by more than .05 SD.
6. **A ceiling effect on new content.** Learners reach about .12 of their ceiling on the new topics by the grade-3 test
   and about .41 by the grade-4 test (one seed, not registered), so they are not piled up against it.

## What is left

The insulation lies outside the lesson path. Between learners, the spread on new content seems to come mostly from
what each learner brings to every topic alike (a fixed per-learner ceiling, the learning rate, practice), and not from
what the learner knew of the earlier topics. A temporary shock leaves those untouched, so new content starts afresh.

Candidate mechanisms, none yet tested:
- **Ceilings that depend on history.** A learner's ceiling on a topic grows with mastery of earlier topics ("learning
  to learn"), so a deficit lowers later ceilings. The mutualism term already does this through the coupling; the
  question is whether it is too weak, or should be directed from earlier topics to later ones.
- **Practice that depends on success.** A learner who is behind succeeds less often, so practises less or less
  effectively, on new content too (an expectancy or self-concept path).
- **Lessons pitched at the class.** A lesson's gain could depend on the gap between the learner and where the lesson
  is pitched, so a learner behind the class gains less from every later lesson. This would also give individual
  absence a cost for falling behind the class's pace.
- **Measurement.** The model's new-content test reads only the new topics; real tests of later grades also reward
  earlier skills. A test that samples both would carry some of the deficit by construction.

A mechanism worth adopting has to carry losses into new content while still letting pre-school gains fade (about .4
of a gain left after a year), so the check is asymmetric, not only "does a deficit carry".

## The same weakness between schools

A population of 31 simulated schools, whose learning conditions were set so their grade-3 means differ as much as US
schools do (a between-school share of .24), loses a third of that difference by the grade-4 test (.17; observed about
.23), and after the previous year's score the schools differ in growth about a third as much as observed (.03-.05
against .13-.17). A school factor of the published value-added size (SD .10) restores the persistence of school
standing that US school data show, but not the growth differences. Differences that are not renewed fade from the
next year's content: the insulation above, seen at school level. The scripts for these runs and their outputs will be
added with the district work.

## What gain-side mechanisms did (28 Nov 2026, all registered)

Seven mechanisms that change what a learner gains, each with a half-class shock, a closure, a gain fade and the
spread: limits that follow earlier mastery (at most .21 of a deficit reaches new content); a learning rate that follows
earlier mastery (up to .72, but it compounds and widens the spread between learners a quarter to two-fifths in a year);
the same normalised (.52-.62); a one-off head start on each new topic (washes out, about .1); lesson gains set by
earlier mastery against a fixed level (up to .32); cognitive load in lessons, counted with the model's own rules (up to
.25, with losses carrying more than gains); a grade-4 test with a third of its items on earlier content (.28). Only
mechanisms that compound carry enough, and they fan the spread. The scripts and their outputs will be added with the district work.

**A candidate that follows from this: tasks that use earlier skills.** In the model, a grade-4 topic is a separate
piece of knowledge, and a grade-4 test item needs only grade-4 components. In real maths, grade-4 tasks exercise
grade-3 skills (multi-digit multiplication needs addition). If grade-4 practice and test items required grade-3
components as well, an old deficit would reach new content through the tasks themselves, at the size of the earlier
skill's share in them, without compounding. This is a change to the item structure, not to gains.

## Part one: the modelling study (simulator only)

1. Pre-register: for each candidate mechanism, the setting, the test (a half-cohort shock against unshocked
   classmates, read as the half-cohort catch-up script, to be added with the district work, reads it), and the verdict band (new-content carry .65-1.10,
   interval lower end at least .40).
2. Build the mechanism behind a switch that is off by default and byte-identical when off.
3. Run it on spent seeds with the calibration shift beside it.
4. Any setting that carries is checked against targets it was not fitted to: the closure's carry (.65-1.10), the
   pre-school fade (about .4 a year later), and the calibrated targets in full.

## Part two: a data question (longitudinal scores)

The model's own measurement suggests a cheap data check that needs no new collection. In a dataset with scores on a
child across at least two grades and an identifiable shock or closure between them, report separately:
- the deficit on test items covering content taught before the shock;
- the deficit on items covering content first taught after it.

If the later-content deficit is close to the earlier-content one, deficits do reach new content and the model needs a
mechanism. If it is much smaller, the observed persistence may come from tests that keep sampling old skills, and the
model's insulation may be closer to right than the overall scores suggest.

Report back (aggregates only): n, the two deficits with SEs, the reliability of each item set, the dates, and how the
shocked and comparison groups were defined.

## Where the numbers come from

The simulator's calibrated one-year world, 250 learners per world, spent seeds (8 or 15 per run), every run
registered before it ran. The scripts and their outputs, with the results and their verdicts, will be added with the
district work. The observed bands are the opportunity-to-learn literature
strand's: a home shock is a level shift with no recovery (later yearly gains within .03 SD of peers); a closure leaves
.65-1.10 of its loss; pre-school gains keep about .4 after a year.
