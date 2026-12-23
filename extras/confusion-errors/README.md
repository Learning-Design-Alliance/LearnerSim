# Confusion answers after blocked vs interleaved practice (DataShop ds1190)

**Asked.** After blocked practice of two similar operations, do learners answer more test items with the *other*
operation's procedure than after interleaved practice? This is row DI1 of strand K49
(`a literature note`), whose only printed sample is
Taylor & Rohrer (2010). It is the one pattern found that would judge the simulator's confusion mechanism (`SIM_MAX`).
Plan, measure and verdict rule were fixed before any answer was read (`PREREGISTRATION.md`, "DI1 from data",
); the detection floor was committed before the arms were compared.

**Data.** DataShop dataset 1190, "Fraction Addition and Multiplication" (PI Rony Patel), transaction export of All Data
(supplied by the maintainer, 2 November). Licence: research use, no redistribution. Raw data stay outside the repository; `out/`
holds aggregates only. Arms as logged for Patel, Liu & Koedinger (2016) Exp. 2: interleaved (I), blocked addition →
multiplication (AM), blocked multiplication → addition (MA); Grade 6 fraction tutor with step feedback; test items scored
from each student's first attempt at the answer fields.

**Measure.** On an addition item, a *confusion* answer adds the numerators and adds the denominators (2/6 + 3/6 → 5/12):
multiplication's procedure with a plus sign. Per student, the share of their addition items answered that way, and the
share answered wrongly in any other way.

**Detection floor.** On synthetic answers with the real item counts per student: false positives .025; power .26, .56
and .82 for a true difference of 5, 10 and 15 points (`out/detection-floor.json`). A difference under about 10 points
cannot be told from no difference here.

**What came back** (`out/confusion-errors.json`; Posttest, addition items).

| | AM (blocked, addition first) | I (interleaved) | AM − I | one-sided p |
|---|---|---|---|---|
| students | 28 | 51 | | |
| confusion share | .188 | .083 | +.104 | .042 |
| other-error share | .232 | .149 | +.083 | |

**Pre-registered verdict: SUPPORTS DI1, narrowly.** The confusion difference clears p < .05 and is larger than the
other-error difference, as the rule requires, but only just: other errors rose almost as much (+.083 vs +.104). That is
unlike Taylor & Rohrer, where other errors did not move (15% vs 13%) and confusions fell from 46% to 10%.

**Secondary results (reported, not deciding).** Delayed posttest (3 days): no difference (AM .087, I .098). MA vs I on
addition items: .137 vs .083, p = .16. Multiplication items: no confusion difference (AM .054, MA .062, I .059), though
AM's other errors on multiplication are higher (.188 vs .069).

**Reading.** An independent sample, from data rather than print, points the same way as Taylor & Rohrer at the
immediate test, with a smaller effect (≈ 10 points against 36) and without their clean pattern (other errors rise too),
and it does not survive three days. As a target for the simulator it is weak: sign-only at the immediate test, with
the delayed test against it. DI1 is therefore **not counted-eligible from these data**. It stays report-only with two
samples that agree in direction at the immediate test.

**Not used.** `dissertation_data.csv` (from the dataset's files; 160 students, `instruction` × `order`, answers per
item) would give a larger second sample, but its condition codes are unlabelled and cannot be linked to the log's
anonymous IDs. It waits for the codebook. Its arms are not inferred from its answers.

**Script.** `confusion_errors.py` (docstring holds the design); run `--floor-only` first.
