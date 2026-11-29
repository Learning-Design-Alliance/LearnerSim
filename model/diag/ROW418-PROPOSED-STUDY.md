# Proposed study: does knowledge of untaught content grow on its own during the school term?

*To be opened as a public GitHub issue at the V1 release, label `kind:experiment`, with the issues the list loads
(the maintainer's decision, 26 Nov 2026); it is hand-written, so `tools/issue_list.py` does not generate it.*

*Draft issue body. Any researcher, school, online course or lab may run it. Nothing here depends on one
platform. Sizes come from simulations of the model (see "Where the numbers come from"), not from data.*

## The question in plain words

Children aged 8-11 are taking a maths course. Take a topic the course has not taught yet and will not teach for
months. Does their score on a short check of that topic rise anyway over a term, with no lesson and no practice on it?
And does the same happen for a skill no course teaches at all?

## Why it matters for the model

This simulator's learners carry a small daily growth term on every skill: on each school day, every skill grows a
little in proportion to its level and to the room left below its ceiling. This is the logistic intrinsic growth of the
mutualism model (van der Maas et al., 2006, *Psychological Review* 113(4), 842-861, doi:10.1037/0033-295X.113.4.842).
The term's rate has no published source. A rival model drops the term: knowledge changes only through lessons,
practice and forgetting.

The two models give the same advice in every case tested. The rival does change how large one recommendation is:
- The comparison is massed restudy against massed retrieval practice, checked 30 days later.
- Both models favour practice.
- Without the term, the practice advantage is larger by about .07 SD (g about -.45 under the model, -.52 under the
  rival).

None of the published patterns the model is checked against can tell the two apart, so this study would be the first
evidence on the term.

## Design (primary: randomised timing of one check)

- **Population.** A maths course (classroom or online) for learners aged 8-11. The term's growth is predicted to
  depend on prior level, not on age as such. The study can also run with older learners, but the sizes below are for
  this age group.
- **Content.** A short check (we simulated 40 constructed-response items; 20-40 is fine) on 1-2 topics the course will
  not teach, review or assign practice on before the later check. Example: content scheduled for the following year.
  The topics should be appropriate to the age group, so that some items can be answered before teaching. A check at
  floor sees nothing.
- **Arms.** Learners randomised 1:1, individually or by class:
  - EARLY: take the check in the first weeks of term.
  - LATE: take the same check about 120 school days (about six months) later.
  - The course runs as usual for both arms.
  - Each learner takes the check once, which avoids a retest effect.
- **Primary outcome.** Mean proportion correct, LATE minus EARLY.
- **Secondary outcomes.**
  1. The same check on a skill no course teaches (we simulated chess knowledge; any untaught, age-appropriate skill
     the learners could plausibly know a little of).
  2. The primary outcome within terciles of the learners' current maths level at the start (course grades or a
     placement test).
  3. Optional: the same timing contrast across a summer holiday of matched length. The model predicts growth on school
     days only.
- **Measurement.** Machine-marked numeric answers if possible. If answers are human- or AI-marked, report the marker
  agreement on a double-marked sample. We assumed about a 5% chance that any one mark is wrong; that is an upper bound
  from examiner-versus-definitive item marking in national exams (Ofqual, 2016, *Marking consistency metrics*,
  Table 1). Report the check's reliability (KR-20 or alpha) in each arm. Our simulated check had about .55, close to
  the .50 typical of a teacher-made test (Frisbie, 1988).

## Simulated separating power and n

**Separating power (SP)** is the difference between the two models' predicted outcomes, divided by the study's own
sampling SE at n learners enrolled in total. n assumes individual randomisation. With class randomisation, multiply n
by the design effect 1 + (m - 1) ICC.

| design | model's prediction (LATE - EARLY) | rival's | SP at n 200 | n 500 | n 1,000 | n for SP 1 | n for a .05 test, 80% power |
|---|---:|---:|---:|---:|---:|---:|---:|
| primary: untaught maths, 120 school days | +.027 (d about .3) | +.001 | 2.1 | 3.3 | 4.7 | 45 | about 350 |
| untaught maths, 40 school days | +.009 | +.001 | 0.7 | 1.1 | 1.5 | about 430 | about 3,300 |
| untaught skill (secondary 1), 120 days | +.024 | .000 | 2.1 | 3.3 | 4.6 | 47 | about 370 |
| restudy vs practice A/B, 30-day check (the advice itself) | g -.45 | g -.52 | 0.5 | 0.8 | 1.1 | about 900 | about 7,000 |
| retention of the unit just taught, 120 days | -.18 | -.19 | 0.2 | 0.3 | 0.4 | about 7,200 | about 57,000 |

**Recommended: the primary design with 200-400 learners over about six months.** The A/B that measures the advice
change directly would need about 7,000 learners. It also separates the models only by the size of an effect both
predict, so it depends on the rest of the model being right. The timing design separates them by whether growth exists
at all.

**How to read a result.**
- **No growth** on untaught content across a term (LATE - EARLY near 0, with a confidence interval excluding about
  +.02) is evidence against the growth term at the rate the model uses. That +.02 is in proportion correct on a check
  the simulated learners answer about 8% correct, and it scales with the term's rate, which no source sets; a null on
  a check at a very different level is weaker evidence. Nothing else in the model makes untaught content grow.
- **Growth** is what the term predicts, but it is not proof of it. Out-of-school learning, maturation or other classes
  could also raise the score.
- The secondary outcomes help tell these apart. By its construction (not read from a simulation run), the term
  implies:
  - no growth from the term over the summer, when the model applies forgetting only, so a decline is possible;
  - larger absolute growth for learners with a higher current maths level;
  - growth on the untaught skill as well (the simulation read +.024 there against +.027 on maths).

## Pre-registration it would need

Before the first LATE check, register:
- the topics and items;
- the primary outcome and its test: two-sided, difference in means, with CIs that account for class clustering if
  classes were randomised;
- the prediction and what would count against it. The growth term predicts LATE - EARLY > 0. A 95% CI entirely below
  +.02 proportion correct (about .25 SD) counts against it;
- exclusions: learners taught or assigned the topic in the interval, measured by a log or a teacher survey;
- the secondary outcomes as secondary;
- the stopping rule: none, a fixed n.

Consent and ethics review follow the runner's own institution and law; the learners are children, and this issue
does not establish the route. No individual data need leave the runner.

## What to report back (aggregates only)

Report the following for each arm (EARLY, LATE), each check (primary topic, untaught skill), and, where you have it,
each tercile of starting maths level:
- n;
- mean and SD of proportion correct;
- the check's reliability (KR-20 or alpha);
- the dates of each check and the number of school days between them;
- whether learners or classes were randomised, with the number of classes and the ICC if classes;
- the marker agreement if marking was not automatic;
- any exposure to the topics in the interval (count of learners).

For the optional summer arm, report the same with the holiday dates. Attach the pre-registration's link.

## Where the numbers come from

The simulator runs 1,600 simulated learners per world on 31 seeds, under the model and under the rival
(the growth term set to 0). The numbers come from these runs:
- the checks are taken at school day 46 and 120 school days later;
- marking error is added at 5.3% per item;
- SP uses the learner-level SDs of each world.

Controls passed:
- a null that changes nothing;
- the switch reaching every record;
- an exact reproduction of the model's own restudy-vs-practice test;
- a no-difference control between halves of the seeds;
- planted differences recovered exactly;
- doubling the term doubles the predicted growth.

The simulated world has no out-of-school learning, retest or season effects on untaught content; that is the reason
for the secondary outcomes. Details: `model/diag/ROW418-DISCRIMINATING-DESIGN.md` and
`model/diag/row418_discriminating_design.py`.
