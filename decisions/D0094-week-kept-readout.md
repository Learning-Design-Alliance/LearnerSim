# D0094 KW_change and KW_change_same: what is left of a new skill weeks after practice

Recorded 24 Dec 2026. Proposed and tested by an agent for the maintainer. A report-only reading in a module of its own; no default, output,
registry band, target, fast target, plant or reference changes.

**Why.** Rules for how new learning settles into lasting knowledge show in few of the statistics the simulator reports. A second look at forgetting was
needed: on new questions, so that memory for a question is not read as skill, and over weeks. Published studies of this are of two kinds, and
they answer differently.

| who sits the tests | studies | what they found |
|---|---|---|
| different learners at each delay | Rohrer, Dedrick & Stershic 2015 (https://doi.org/10.1037/edu0000001, grade 7, 1 and 30 days); Ebersbach & Barzagar Nazari 2020 (https://doi.org/10.3389/fpsyg.2020.00811, 1 and 5 weeks); Rohrer & Taylor 2006 (https://doi.org/10.1002/acp.1266, 1 and 4 weeks) | the later group does worse, often much worse |
| the same learners twice, no feedback | Barzagar Nazari & Ebersbach 2019 (https://doi.org/10.1002/acp.3485, grades 3 and 7, 1 and 6 weeks) | no loss |

Sitting the first test may itself keep the skill. So each kind is read with its own design, and the two are never pooled.

**What changes.** `model/week_kept.py` (new) teaches a maths skill the curriculum has not reached, gives nine practice attempts on one day or over three,
lets school go on, and tests new questions.
- `KW_change`: log odds of the mean share right five weeks after practice less one week after, for learners who sit one test only.
- `KW_change_same`: six weeks less one, where the first test is also worked as attempts and no answer is ever shown.
- Beside them, the shares right before the lessons and at both tests, and the three-day arm less the one-day arm at one week.

It runs on branches and streams of its own, takes about 10 to 15 seconds at 1,500 learners, and the pattern run does not call it.

**The bands, not in the registry.** Set by a reader who saw no simulated value (`model/reviews/2026-12-24-band-review-week-kept.md`).
`KW_change` -1.00, from -2.44 to .43, age match PART. `KW_change_same` .11, from -.79 to 1.00, age match ON. The review says to report both and tune
to neither.

**Simulated values.** 1,500 learners, spent seeds 0 to 5, read after the bands were set. An earlier form of the reading had been seen on seed 0 before.

| setting | `KW_change` | `KW_change_same` |
|---|---|---|
| defaults | -.45 | -.12 |
| the older form, nothing short-lived (`G9` 0) | -.06 | .05 |
| learning settles each night (`G9_CONS` 1) | -.07 | .07 |
| learning settles at each recall (`G9_CONS` 2) | -.41 | -.10 |
| four constants of forgetting at both ends of their ranges | -.53 to -.32 | -.18 to -.03 |

All are inside the bands, so nothing is ruled out. What the reading offers is a place where the forgetting rules differ. By default, both kinds
of published result come out in the right order: a clear loss when tested once, a small one when tested twice.

**What it cannot see.** Skill that fades within days is gone before the first test, so a small loss does not show that little was forgotten. Read
it beside `KW_week1`. The test holds this as a case.

**What it leaves out.** One short unit stands for units of a few days to three months. The simulated learners reach a lower share right than the
sources' learners did; log odds narrow that gap and do not remove it.

**Rivals, not adopted.** One statistic with both kinds of study pooled would average two different things. The share of the gain kept would need a
baseline the sources do not print. A registry entry waits for more school-age studies in which each learner is tested once.

**Test.** `checks/test_week_kept.py`, 27 of 27: both designs' days, attempts and feedback; no test teaches; the world handed in is unchanged; a loss
planted between the tests is found; with fading off there is none.
