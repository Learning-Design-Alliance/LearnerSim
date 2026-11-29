# Row 418: a study that would separate coupling/no-intrinsic-growth from the base (25 Nov 2026)

**Asked.** The rival coupling/no-intrinsic-growth (R_INTRINSIC 0) changes E3 (massed restudy against massed practice
at 30 days) by about -.07 SD on the release base, inside the same label (REFERENCE AHEAD), and no registered target
separates it (row 400: best separating power .57, pooled .69). Rows 425 and 426 leave it the only class (c) rival on
the agreed base. Which study could a course run on its own learners that would separate it, at a sample one could get?
Scope change during the row (David, 25 Nov): no platform experiment is available, so the output is a proposed study
that any researcher, school, online course or lab could run (`ROW418-PROPOSED-STUDY.md`, a draft issue body).

**Design.** `diag/row418_discriminating_design.py`; its docstring is the pre-registration, committed alone before any
run. Amendment 1 (framing only: the designs read as generic studies, plus the draft issue) was committed after the run
had started. When it was written the run's log showed only the clone line. By the time it was committed, one job line
(an ok flag) had appeared. No record or statistic was opened before it. Development evidence on spent seeds (31: 0-31
less 12). No held-out target, no corpus and no sealed data was read, and no model file or constant changed. Output:
`diag/out/row418/report.json`, `report.md`.

**Compute.** 144 jobs at N 1600 (and two at N 400 for the identity floor). 2 local workers, 1.05 h wall, no failures.
Peak memory was about 550 MB per job.

## What the rival removes

Each school day the base adds `R_INTRINSIC * theta * (1 - theta / L)` to every component of every learner, whether or
not it is taught or practised (the mutualism form of van der Maas et al. 2006; the rate .002 has no source). Delays run
through `decay_to` and the summer get forgetting and no growth. The rival keeps only lessons, practice and forgetting.
So its signature is this: **a component that is neither taught nor practised does not change across school days.**
Under the base it grows by about .18% of theta a day where theta / L is low.

## Result

```
ROW 418: FLOOR PASS
ROW 418: UNT120 SEPARATES THE RIVAL AT n 200 (SP 2.11)
ROW 418: AT n 500 (THE BRIEF'S BAR): UNT40, UNT120, UNT120-t3, DOM40, DOM120 SEPARATE
```

Floors:
- FN: the null (R_INTRINSIC at its own default) equals REL by digest.
- FT: the switch took in every record, and the rival differs from REL by digest at every seed.
- FI: E3AB at N 400 reproduces the harness's E3 g exactly (-.52217).
- FG: all 1,095 gradings flipped at EPS (.0531).
- FD: the deranged REL-against-REL control (S16 against A15) flags no design.
- FP: the synthetic plants read k exactly.
- FM: doubling the term (R_INTRINSIC .004) raises UNT120 by +.032 (SE .0012), the right sign.

Separating power under M1 (the world's own noise plus a binary grader with a 5.3% flip rate). n is the total number of
learners enrolled, randomised 1:1. D is base minus rival, in proportion correct for the probes and in g for the A/Bs.

| design | D (SE) | base / rival outcome | SP 200 | SP 500 | SP 1000 | SP 2000 | n for SP 1 | n for 80% power | days | separates by |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| UNT40: check on untaught maths, now vs 40 school days later | +.0081 (.0005) | +.0089 / +.0009 | 0.69 | 1.08 | 1.53 | 2.17 | 426 | 3,338 | 56 | presence |
| **UNT120**: the same, 120 school days later | +.0258 (.0009) | +.0266 / +.0008 | **2.11** | 3.33 | 4.71 | 6.67 | 45 | **353** | 168 | presence |
| UNT40-t3 (top tercile only) | +.0104 (.0009) | | 0.46 | 0.72 | 1.02 | 1.44 | 960 | 7,527 | 56 | presence |
| UNT120-t3 | +.0332 (.0014) | | 1.42 | 2.24 | 3.17 | 4.48 | 100 | 782 | 168 | presence |
| TAU40: retention of the unit just taught | +.0044 (.0007) | -.130 / -.134 | 0.13 | 0.20 | 0.29 | 0.41 | 12,154 | 95,288 | 56 | size |
| TAU120 | +.0055 (.0007) | -.183 / -.189 | 0.17 | 0.26 | 0.37 | 0.53 | 7,222 | 56,620 | 168 | size |
| DOM40: check on an untaught domain (chess) | +.0078 (.0005) | +.0078 / +.0001 | 0.68 | 1.08 | 1.53 | 2.16 | 428 | 3,355 | 56 | presence |
| DOM120 | +.0244 (.0010) | +.0242 / -.0002 | 2.06 | 3.26 | 4.61 | 6.52 | 47 | 369 | 168 | presence |
| E3AB: restudy vs practice A/B, harness delay | +.068 (.005) | g -.452 / -.520 | 0.47 | 0.75 | 1.06 | 1.50 | 894 | 7,006 | 44 | size |
| E3C: the same, course running through the delay | +.063 (.005) | g -.447 / -.510 | 0.44 | 0.70 | 0.99 | 1.40 | 1,023 | 8,017 | 44 | size |
| UNT40-paired (beside; retest confound) | +.0081 | | 1.33 | 2.11 | 2.98 | 4.22 | 112 | 880 | 56 | presence |
| UNT120-paired (beside) | +.0258 | | 4.15 | 6.57 | 9.29 | 13.13 | 12 | 91 | 168 | presence |

The M0 column (exact grader) and SP with the model's between-world spread added are in `report.md`. With the spread
added, UNT120 keeps SP 1.96 at n 200 and 2.84 at n 500, while E3AB falls to .68 at n 500 and 1.11 at n 2000. The
probes' alpha is about .55 under M1. That is near Frisbie's .50 for a teacher-made test, because the probes sit near
the constructed-response floor (about 8% correct). The unit-0 retention probe's alpha is .92.

## Reading

- **The term is visible only where nothing else moves the score.** On content nobody teaches, the base predicts a
  gain of about .027 proportion correct over 120 school days (d about .3 against a learner SD near .086). The rival
  predicts zero. Two arms of about 100 learners give SP 2. About 350 give a two-sided .05 test with 80% power. The
  half-year horizon is what makes it cheap. At 40 school days the gain is a third as large and needs about 3,300 for
  the same power.
- **The A/B that carries the advice change is the expensive one.** E3 itself (restudy against retrieval practice,
  30-day check) separates only at n about 900-1,000 (SP 1), and needs about 7,000-8,000 for 80% power. That would be a
  size difference between two negative effects, so it rests on the rest of the model being right about E3's level.
  The probe design separates by presence or absence.
- **Retention of taught content does not separate.** Forgetting and the curriculum's review swamp the term (SP below 1
  at n 5,000).
- **Unrelated domains behave like untaught maths.** DOM matches UNT, because the term acts on every component. In a
  real study that is a second prediction: the base says chess-like untaught skills grow on school days at the same
  relative rate.
- **Ceiling.** The simulated world has no other source of growth on untaught content: no home learning, maturation of
  test-taking, other classes or retest effect. In a real study, then, **a null** (no growth on untaught content across
  a term) **is evidence against the base**. Growth is necessary for the base but not sufficient, because other sources
  could cause it. Two features help tell those sources apart:
  - the base's term runs on school days only, so a matched summer interval would show no growth;
  - its growth is proportional to theta (1 - theta / L), so it is larger in absolute terms for learners with higher
    related knowledge.

  The proposed study asks for both as secondary outcomes. The paired (repeated-check) form is cheaper, but a real
  retest effect would add to both models' predictions, so it is reported and never counted.

## Recommendation (proposal, not made)

The cheapest study that separates the rival is **UNT120**: a randomised timing of one short check on content the course
has not taught and will not teach before the later check. Half the learners take it at the start of a term and half
about 120 school days later. Run it with at least 200 learners (SP 2.1), or 350-400 for a conventional powered test,
over about six months. Run it with an untaught-domain twin (DOM120) at no extra learners if the course can add a second
short check. The draft issue is `ROW418-PROPOSED-STUDY.md`. If David wants the advice change itself measured, E3AB
needs about 1,000 learners for SP 1 and about 7,000 for a powered test. It separates by size only.

## Caveats

Development evidence on spent seeds. Results are on the release base before the three-constant re-score. The switch
was tested as built: R_INTRINSIC 0 also removes the term in the pre-period, so the rival's worlds start at a slightly
lower level. The timing designs difference that out, and the A/Bs do not. The learners are the world's: ages 8-11,
school maths, classes of 25. Class clustering is not in the platform SE, so a real study that randomises whole classes
would need more learners (a design effect). The grader flip rate is Ofqual's examiner-vs-definitive disagreement on
items of up to 6 marks (2016, Table 1), which is an upper bound for binary items.
